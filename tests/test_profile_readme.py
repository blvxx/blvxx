from __future__ import annotations

import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"


class ReadmeMarkupParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.images: list[dict[str, str]] = []
        self.references: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {key: value or "" for key, value in attrs}
        if tag.lower() == "img":
            self.images.append(values)
        for attribute in ("src", "href"):
            target = values.get(attribute, "").strip()
            if target:
                self.references.append(target)


def local_target(reference: str) -> Path | None:
    parsed = urlsplit(reference.strip())
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None

    target = (ROOT / unquote(parsed.path)).resolve()
    try:
        target.relative_to(ROOT.resolve())
    except ValueError as exc:
        raise AssertionError(f"README reference escapes the repository: {reference}") from exc
    return target


class ProfileReadmeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.readme = README.read_text(encoding="utf-8")
        cls.parser = ReadmeMarkupParser()
        cls.parser.feed(cls.readme)

    def test_readme_contains_images_with_meaningful_alt_text(self) -> None:
        self.assertTrue(self.parser.images, "README should contain at least one image.")
        for image in self.parser.images:
            self.assertTrue(image.get("src"), "Every HTML image must have a src attribute.")
            self.assertTrue(image.get("alt", "").strip(), "Every HTML image must have meaningful alt text.")

    def test_all_local_html_and_markdown_references_exist(self) -> None:
        references = list(self.parser.references)
        references.extend(
            match.group(1).strip("<>")
            for match in re.finditer(r"!?(?:\[[^\]]*\])\(([^)\s]+)", self.readme)
        )

        missing: list[str] = []
        for reference in references:
            target = local_target(reference)
            if target is not None and not target.exists():
                missing.append(reference)

        self.assertFalse(missing, "Broken local README references: " + ", ".join(missing))

    def test_first_profile_image_is_a_repository_asset(self) -> None:
        first_image = self.parser.images[0]
        target = local_target(first_image.get("src", ""))
        self.assertIsNotNone(target, "The profile hero image should be stored in this repository.")
        self.assertTrue(target.is_file(), "The profile hero image must exist as a file.")


if __name__ == "__main__":
    unittest.main()
