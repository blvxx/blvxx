# Contributing

This repository publishes the GitHub profile README and its supporting visual assets. Keep contributions focused on clarity, factual accuracy, accessibility, and maintainability.

## Before changing files

- Read AGENTS.md and the relevant sections of README.md.
- Check that featured project claims still match the source repositories.
- Preserve image attribution and licensing information.
- Do not add private contact details, credentials, or personal identifiers.
- Prefer relative paths for repository-owned images.

## Validation

Run the dependency-free profile checks:

    python -m unittest discover -s tests -p "test_*.py" -v

Also inspect the rendered README on GitHub and verify changed external project links manually. The automated test validates local references; it does not guarantee external URLs or project status claims are current.

## Pull requests

Include the purpose, visible README changes, local validation result, and screenshots when the visual layout changes. Keep each change focused and avoid adding build dependencies to this static profile repository.
