# Last Slice, One Line

[![make.fun](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)
[![rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/vedreal/last-slice-01/rank.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)
[![reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/vedreal/last-slice-01/reward.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)

Entry for the [make.fun bounty "Last Slice, One Line"](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5): one line, in the voice of the last slice of pizza left in the box that nobody took.

## The line

> I've watched four slices get eaten, two get boxed, and one get dropped, and somehow I'm the one with commitment issues.

119 characters. The joke turns on an inversion: the slice that was abandoned by everyone is the one accused of commitment issues. The whole night is in the list, four eaten, two boxed, one dropped, and the punch lands on the last words.

## How it works

`main.py` writes that single line to `/output/entry.txt`. It is deterministic, no randomness, no network, no input, and it self-checks the gate (1-140 characters, not only whitespace) before writing.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
