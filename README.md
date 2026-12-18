# autoresearch-skills

A minimal [Agent Skill](https://agentskills.io/specification) port of
[Andrej Karpathy's autoresearch](https://github.com/karpathy/autoresearch).

Start with a goal or a project `program.md`. The agent changes one thing, measures it
against the best result so far, and keeps useful improvements. Git holds the
experiments. An untracked `results.tsv` holds the scores.

[Read the skill](SKILL.md) · [Compare with upstream](UPSTREAM.md) · [Run the original GPU experiment](examples/original/program.md)

## Install

```sh
npx skills add smallyunet/autoresearch-skills -g
```

Choose your agent in the installer. The skill itself is Markdown.
It uses the agent's existing tools and the project's own evaluation command.

## Try it on a CPU

With Git and Python 3, create a disposable repository containing only
the [search example](examples/performance). Run these commands in one shell.

```sh
demo=$(mktemp -d)
git clone --depth 1 https://github.com/smallyunet/autoresearch-skills.git "$demo/source"
mkdir "$demo/search"
cd "$demo/search"
cp "$demo/source/examples/performance/"* .
git init -q
git add program.md search.py evaluate.py
git commit -qm "Start with linear search"
python3 -B evaluate.py
```

Expect `probes: 69701`. Open the new `search` directory in your agent.
In Codex, ask:

> $autoresearch Read program.md. Run the baseline and one candidate using
> Python's bisect_left. Check that the first matching index is correct.

After the run, inspect `results.tsv` and `git log --oneline`.
A lower-bound search with one final equality check takes **5,860 reads**
on these cases. This measures indexed reads, not elapsed time.

## Use your own project

> $autoresearch Reduce query latency using the local benchmark. Preserve
> the exact result set.

The agent infers the experiment from the repository, summarizes the setup
and starts safe local runs immediately. Defaults are HEAD, a baseline and
up to three candidate attempts with a ten-minute timeout each. Specify
different limits in your request or an optional [program.md](examples/performance/program.md).
Explicit approval requirements still apply. The agent asks when a missing
decision affects validity or an action needs permission.

The agent commits each trial locally and reverts rejected candidates.
Save the untracked results before retiring the checkout. Execution and
permissions depend on the host agent. The skill provides no sandbox or
background service.

Independent community port. [MIT](LICENSE).
