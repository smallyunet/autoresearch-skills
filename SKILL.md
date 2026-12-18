---
name: autoresearch
description: Run Karpathy-style autonomous experiments in a Git checkout using the project's program.md. Use when asked to iterate on editable code against a fixed evaluator, log trials in results.tsv, and retain improvements.
---

# Autoresearch

Read the project's `program.md` first. It defines the experiment. In
[Karpathy's repository](https://github.com/karpathy/autoresearch), use its
training protocol directly. In other projects, map the same loop to the
files, command and metric in the local brief.

## Set up once

1. Read the README, editable files and evaluator. Identify the fixed inputs,
   dependencies, metric, direction, constraints, per-trial budget and timeout.
   Resolve missing details with the user before changing code.
2. Agree on a run tag, starting commit and stopping condition. Use a clean,
   dedicated checkout. Check for existing logs, even ignored ones. Never
   overwrite prior runs. Create a fresh branch `autoresearch/<tag>`.
3. Check prerequisites and data. Keep the evaluator, dependencies, inputs
   and budget fixed. Confirm setup with the user before running.
4. Create untracked `results.tsv` with this tab-separated header. Replace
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
   Continue without asking between trials until interrupted, the agreed
   limit is reached, or a blocker prevents valid measurements.

Respect host permissions throughout. Leave results on the experiment branch.
