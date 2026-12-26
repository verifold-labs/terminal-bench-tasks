# verifold-labs — Terminal-Bench tasks

Tasks built by verifold-labs for [Terminal-Bench](https://github.com/harbor-framework/terminal-bench-3), in the [Harbor](https://docs.harborframework.com/tasks/overview) task format.

Who we are, what we offer, and how to reach us: see our [organization profile](https://github.com/verifold-labs).

## Layout

- [`tasks/`](tasks/): one folder per task. [`tasks/README.md`](tasks/README.md) explains how to add one.
- [`TEMPLATE/`](TEMPLATE/): empty task skeleton to copy.
- [`.github/workflows/validate-tasks.yml`](.github/workflows/validate-tasks.yml): CI. For each changed task, the oracle must score 1 and the nop agent must score 0.
- [`.github/workflows/lint-tasks.yml`](.github/workflows/lint-tasks.yml): CI. `harbor lint` on each task a pull request changes, as upstream runs it.
- [`scripts/lint/`](scripts/lint/): upstream Terminal-Bench's lint rules, loaded by [`tasks/dataset.toml`](tasks/dataset.toml).
- [`.github/harbor-version`](.github/harbor-version): Harbor version used in CI (same as upstream).
