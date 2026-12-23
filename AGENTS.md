# AGENTS.md — GitHub Profile Repository

This repository publishes the GitHub profile README and its static visual assets. It is a presentation surface, not the source of truth for product implementation.

## First reads
Read README.md, assets/, and the repository workflow before changing anything.

## Rules
- Keep featured projects aligned with current source repository status and the engineering portfolio.
- Never describe an open PR, unverified local build, prototype, design-only feature or retired deployment as shipped.
- Link test counts to current successful CI evidence; omit numbers that cannot be re-verified.
- Preserve image provenance/licensing notes and avoid committing copyrighted or third-party artwork without rights.
- Keep alt text meaningful. Prefer repository-relative paths for owned artwork; externally sourced photos must use HTTPS from an approved image host and include a visible author/source credit plus license link.
- Keep contact details only when already intentionally public; never add private identifiers or credentials.
- No build system is assumed. Verify Markdown rendering and every relative asset/link after changes.

## Verification
Run the dependency-free profile README checks before publishing changes:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

The check validates local README references and image alt text. The profile hero may be a repository asset or a credited Pexels CDN photo; external photos must include the Pexels license link and matching source-page attribution. The check does not claim that external image delivery or project status claims are live-verified.
