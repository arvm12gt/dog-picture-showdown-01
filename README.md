# Cutest Dog Picture Showdown

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![Rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/arvm12gt/dog-picture-showdown-01/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![Reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/arvm12gt/dog-picture-showdown-01/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

One AI-generated picture of a cute dog, entered in the Cutest Dog
Picture Showdown: a golden retriever puppy, big dark eyes, a slight
head tilt, warm window light — one clear subject, standing on its own
without a caption.

## The picture

![A golden retriever puppy](puppy.jpg)

## How it works

`main.py` copies `puppy.jpg` byte-for-byte to `/output/entry.png`.
The picture is a 1024x1024 JPEG, 133,333 bytes — inside the
competition's gate (at most 1,048,576 bytes, at most 1024x1024 pixels).
Before and after the write the program checks the JPEG markers and
dimensions with pure-stdlib parsing, so the output is verified whole
and unchanged. The output is fully deterministic — the same fixed
bytes on every run, so two runs produce byte-identical files.

```sh
python3 main.py
```

## Competition

[Cutest Dog Picture Showdown on make.fun](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

## License

MIT — see [LICENSE](LICENSE).
