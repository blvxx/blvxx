# GitHub Profile Repository — project audit

**Audit date:** 2026-12-19

## Current shape
A compact profile repository containing the public GitHub profile README and visual/technology assets. It has no application runtime.

## Strengths
- Clear engineering focus and prioritized flagship projects.
- Strong visual identity supported by local assets.
- Links to engineering portfolio, case studies and project map.
- Transparency principles separate synthetic work from real deployments.

## Gaps and risks
1. Project descriptions and test counts can age quickly; external project status and CI evidence still need periodic review.
2. Profile README and portfolio repeat some project descriptions.
3. Artwork and technology graphics need clear source/license tracking.
4. Relative image/link targets were previously untested; local README references are now covered by a dependency-free test and GitHub Actions workflow.

## Changes verified on 2026-12-19
- Corrected the stale API Automation test count in this profile and the Python backend portfolio README.
- Added tests for local README references, existing image assets and non-empty HTML image alt text.
- Added a GitHub Actions workflow to run those checks on README, asset, test and workflow changes.

The new workflow checks repository-local references only. It does not verify external GitHub URLs, current CI counts or project release status.

## Priority
Keep this repository short, current and evidence-based. Use the portfolio for longer explanations and link to source project READMEs for technical detail.
