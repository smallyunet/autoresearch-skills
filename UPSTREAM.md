# Upstream

This independent port follows Andrej Karpathy's [autoresearch](https://github.com/karpathy/autoresearch).
The sole protocol source is [program.md at 228791f](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md).

```sh
rev=228791fb499afffb54b46200aca536f79142f117
curl -fsSL "https://raw.githubusercontent.com/karpathy/autoresearch/$rev/program.md" | shasum -a 256
```

Expected SHA-256 of the raw file:

```text
86cf987a5c381e46eefe0d0a82765223fd766d8d7acdc2afacfbbce15ecacece
```

## Adaptations

| Upstream | Port | Reason |
| --- | --- | --- |
| Training instructions in program.md | Agent Skills metadata and a shared loop in SKILL.md | Discoverability across agents |
| master, train.py, prepare.py, fixed training command | Default to HEAD and infer missing settings from project evidence | Reuse the same procedure on other workloads |
| val_bpb and GPU memory | Local metric name and direction, blank memory when unavailable | Preserve five TSV fields on CPU |
| Reset rejected commits | Revert only the current trial on a dedicated clean branch | Keep discarded hashes inspectable and protect unrelated work |
| Confirm setup | Start safe local runs immediately unless approval is required | Allow a goal alone to define the experiment |
| Continuous execution | If unspecified, one baseline and up to three candidates, ten minutes each | Bound unattended work |

For ties the skill follows upstream's simplicity criterion. Timeouts are
discarded. A failed baseline blocks comparison. The example evaluator and
its input cases belong only to the CPU example.

## Updating

Compare the pinned program with the proposed revision in an upstream clone
using `git diff OLD NEW -- program.md`. Review changes by hand. Update the
pin, checksum, original example and affected instructions together. Repeat
the CPU example and record which environments were actually tested. Keep
project-specific research methods in the project's own program.md.
