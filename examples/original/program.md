# Original training experiment

Use the [pinned upstream program.md](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md)
in its own checkout. This page is a setup guide. Leave the original file in place.

On a machine with Git, uv and a compatible NVIDIA GPU:

```sh
git clone https://github.com/karpathy/autoresearch.git
cd autoresearch
git checkout --detach 228791fb499afffb54b46200aca536f79142f117
uv sync --frozen
uv run prepare.py
```

With the skill installed, open that checkout and ask:

> Use the autoresearch skill. Read program.md, propose a fresh tag and
> confirm setup. Run the baseline and one candidate only.

Check that both rows in `results.tsv` use the upstream header. Only
`train.py` may differ from the starting tree. Scores depend on the GPU.
