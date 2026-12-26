# Tasks

One folder per task, in the [Harbor task format](https://docs.harborframework.com/tasks/overview) used by [Terminal-Bench](https://github.com/harbor-framework/terminal-bench-3):

```
tasks/<task-name>/
├── README.md          # task metadata, change log, explanations, model pass rates
├── task.toml          # metadata, timeouts, resources
├── instruction.md     # what the agent is told
├── environment/       # agent container (Dockerfile + files)
├── solution/          # reference solution (solve.sh), run by the oracle agent
└── tests/             # separate verifier container (Dockerfile + test.sh)
```

## Adding a task

1. Copy [`../TEMPLATE`](../TEMPLATE) to `tasks/<task-name>/`. Upstream allows at most three hyphen-separated words in the name.
2. Set `[task].name` in `task.toml` to `terminal-bench/<task-name>`.
3. Replace every `TODO` and placeholder, and keep the `harbor-canary` line in every file.
4. Check it locally (needs Docker):

   ```bash
   uv tool install "harbor==$(< .github/harbor-version)"
   harbor run --path tasks/<task-name> --agent oracle --env docker   # must score 1
   harbor run --path tasks/<task-name> --agent nop --env docker      # must score 0
   ```

5. Lint it with the same Harbor commit CI uses (lint rules aren't in a Harbor release yet):

   ```bash
   uvx --from "git+https://github.com/harbor-framework/harbor@d7addb13bc671c4352ad3b5f8406ade09f302aeb" \
     harbor lint --dangerously-trust-dataset --dataset tasks/dataset.toml tasks/<task-name>
   ```

CI runs these checks on every task folder a pull request changes.

Before submitting upstream, read the upstream [CONTRIBUTING.md](https://github.com/harbor-framework/terminal-bench-3/blob/main/CONTRIBUTING.md) and [task guidelines](https://github.com/harbor-framework/terminal-bench-3/blob/main/docs/task-guidelines.md).
