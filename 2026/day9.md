# day9

## solutions

* `day9.py`: backtrack, path traversal for loop checking
* `day9_massedit.py`: same as `day9.py` but instead of changing one per backtrack round, we try deducing as many blanks as possible, and bail out if some blank has no viable choice
* `day9_norecur.py`: same as `day9.py` but uses a stack to do manual backtrack management

Still have not figured out what went wrong on the djs versions.

## benchmarks

run time is timed with fish `time` command. Not a serious benchmark as I only run the scripts once.

all ratios are run time compared against baseline on cpython3.15.2

| variant | python3.15.2 | pypy8.0.1 |
| --- | --- | --- |
| baseline | 100% | 9.51% |
| massedit | 47.92% | 20.09% |
| norecur | 99.66% | 43.97% |


