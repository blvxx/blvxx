# AGENTS.md — GitHub Profile Repository

This repository publishes the GitHub profile README and its static visual assets. It is a presentation surface, not the source of truth for product implementation.

## First reads
Read README.md, assets/, and the repository workflow before changing anything.

## Rules
- Keep featured projects aligned with current source repository status and the engineering portfolio.
- Never describe an open PR, unverified local build, prototype, design-only feature or retired deployment as shipped.
- Link test counts to current successful CI evidence; omit numbers that cannot be re-verified.
- Preserve image provenance/licensing notes and avoid committing copyrighted or third-party artwork without rights.
- Keep alt text meaningful and image paths relative.
- Keep contact details only when already intentionally public; never add private identifiers or credentials.
- No build system is assumed. Verify Markdown rendering and every relative asset/link after changes.

## Verification
Run the dependency-free profile README checks before publishing changes:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

The check validates local README references, image paths and non-empty HTML image alt text. It does not claim that external GitHub links or project status claims are live-verified.
