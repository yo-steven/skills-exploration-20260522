# skills-exploration-20260522

This repo is a learning experiment by Steven Li based on [NVIDIA/skills](https://github.com/NVIDIA/skills).

It is not affiliated with the original project. It records one day's experiment with the codebase.

## What's different from upstream

- Added `.github/workflows/verify-signed-skills.yml` (new file, ~120 lines). It runs `model_signing verify certificate` against every `*.oms.sig` file in the skills directory. Triggers on pull request, push to main, and daily at 09:00 UTC.
- Added `.github/scripts/validate_workflow_yaml.py` (~40 lines) to check that the new workflow YAML parses correctly.

## Status

This repo is not maintained. Issues filed here will not be addressed. If you want the maintained version of the project, use [the upstream repo](https://github.com/NVIDIA/skills).

If something here is useful, port it upstream yourself or open an issue on the upstream repo with a link to this work.

The original project workflow files are stored in `UPSTREAM_WORKFLOWS_DISABLED/` for reference. They are not active in this snapshot.

## License

The original LICENSE file is preserved verbatim in this repository.

## Upstream attribution

Original project: NVIDIA/skills
Upstream commit at fork time: 94fd24602cc5c02b2017492633f67575adc27485
