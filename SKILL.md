---
name: autoresearch
description: Run Karpathy-style autonomous experiments in a Git checkout from a user goal or project program.md. Use when asked to iterate on editable code against a fixed evaluator, log trials in results.tsv, and retain improvements.
---

# Autoresearch

## Set up once

1. Read `program.md` if present. Honor explicit limits and approval gates,
   including those when running [Karpathy's original protocol](https://github.com/karpathy/autoresearch).
   For analysis-only requests, leave the checkout unchanged.
2. Infer missing settings from the goal, README, code, tests and benchmarks.
   Inspect the actual command and its side effects. Choose the narrowest
   editable scope, fixed inputs, evaluator, metric, direction and correctness
   checks that cover the goal. Keep dependencies and evaluation fixed.
   No brief is required. Do not create one unless requested.
3. Default to HEAD, a unique date-based tag, and one baseline plus up to
   three candidate attempts, ten minutes each, unless otherwise specified.
   State the inferred settings briefly and start safe, isolated local runs
   immediately. Do not ask for routine setup confirmation.
4. If a material ambiguity prevents valid measurement or a necessary action
   needs authorization, ask only about that blocker. Prefer local fixtures.
   Never infer permission for destructive, paid or production actions.
5. Use a clean dedicated checkout on a fresh `autoresearch/<tag>` branch.
   Preserve unrelated edits and existing logs, including ignored files.
   Verify prerequisites and data before measuring.
6. Create untracked `results.tsv` with this tab-separated header. Replace
   `val_bpb` with the local metric name when appropriate.

```tsv
commit	val_bpb	memory_gb	status	description
```

Measure the unchanged starting commit first. Record it as `keep` with
description `baseline`. Stop if the baseline fails.

## Repeat

1. Check the branch and HEAD. From the last accepted code, try one idea
   within scope. Commit only the intended edits before measuring.
2. Run the same command as the baseline, redirecting both streams to
   `run.log`. Inspect the summary. For upstream, minimize `val_bpb` after
   five minutes of training and stop the trial after ten minutes total.
3. Check exit status, constraints and a finite metric. On failure inspect
   the last 50 log lines. Stop only the timed-out experiment. Record failed
   attempts before retrying a simple fix. Move on after a few failed tries.
4. Append one row per measured commit. Use its seven-character hash,
   metric, peak VRAM in MiB divided by 1024 to one decimal (blank if
   unavailable), decision and a short single-line description.
   - `keep` an improvement worth its complexity. Prefer simpler solutions.
     A substantial simplification at equal quality can also qualify.
   - `discard` regressions, unhelpful ties, constraint violations and
     timeouts. Use zeroes for missing timeout measurements.
   - `crash` on execution errors or unusable metrics. Enter zeroes for
     metric and memory. Never compare failure placeholders as scores.
5. For a rejection, undo only the candidate commit with
   `git revert --no-edit <candidate>` after checking that HEAD still points
   to it on the run branch and tracked files are clean. Stop on unexpected
   changes or conflicts. Verify the prior tree is restored before continuing.
6. Keep both logs out of Git. Use the history to choose the next idea.
   Continue without asking between trials until interrupted, the run
   limit is reached, or a blocker prevents valid measurements.

Respect host permissions throughout. Leave results on the experiment branch.
