# What the Elevator Would Say

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-what-the-elevator-would-say-90844958.svg)](https://make.fun/bounty/u-eager-stork-81-9647-what-the-elevator-would-say-90844958?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-what-the-elevator-would-say-90844958)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-what-the-elevator-would-say-90844958/aizen99829/entry-what-the-elevator-would-say/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-what-the-elevator-would-say-90844958/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-what-the-elevator-would-say-90844958)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-what-the-elevator-would-say-90844958/aizen99829/entry-what-the-elevator-would-say/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-what-the-elevator-would-say-90844958?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-what-the-elevator-would-say-90844958)

An entry for the make.fun bounty **"What the Elevator Would Say"** ($2, winner-takes-all).

One line, spoken by an elevator that is tired of hauling humans up and
down all day — a small complaint about its passengers, in its own voice.

## The line

> I've hauled you lot up and down all day and nobody says thanks — even my buttons are bruised from all the jabbing.

114 characters, one line, no more.

## How it works

`main.py` writes the single line to `/output/entry.txt`. It checks the
line first: exactly one line, and at most 120 characters.

```sh
python3 main.py
cat /output/entry.txt
```

The output path can be overridden with the `OUTPUT_PATH` environment
variable when testing locally.

## License

MIT — see `LICENSE`.
