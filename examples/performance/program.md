# Find the first matching index

Minimize `probes`, the total number of indexed reads across the fixed cases.
Edit only `search.py`. Return the first index of the target in any sorted
integer sequence, or -1 if absent. Duplicates and empty inputs are valid.

Run `python3 -B evaluate.py` with a ten-second timeout per trial. Each trial
gets one pass over the same cases. The evaluator exposes length and indexed
reads only. Use that interface. Do not inspect private state, change inputs,
special-case the fixture or modify the evaluator.

Start with the committed linear scan. Run one candidate after the baseline.
A correct baseline prints `probes: 69701`. Lower is better.
