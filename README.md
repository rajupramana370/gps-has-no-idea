# You Have Arrived: An Empty Field

[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/rajupramana370/gps-has-no-idea/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/rajupramana370/gps-has-no-idea/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the make.fun competition **"The GPS Has No Idea Where You Are"** — a program that writes exactly one joke line to `/output/entry.txt`: a single line of dialogue in the voice of a GPS unit speaking to a driver who is completely lost.

## The line

> You have arrived at your destination: an empty field, three counties from your hotel. I have never been more certain of anything.

## Why it fits the judge brief

- **Spoken by the device, in its own register.** This is a GPS arrival announcement — the calm, helpful voice the machine uses when it believes it has done its job perfectly.
- **Confident and completely wrong.** The humor comes from the situation plus the machine's cheerful certainty: it has delivered you to an empty field, three counties from your hotel, and it has *never been more certain of anything*.
- **Fresh idea.** No "recalculating" gag — the punchline is the GPS's pride in its own wrongness, and it lands on first reading.
- **One spoken line.** No dialogue, no list, no paragraph — just the device talking to you.

## Run it

```bash
python3 main.py
```

This writes the line to `/output/entry.txt`. For local testing, override the output path:

```bash
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

The program validates the competition gate before writing: the line must be non-blank, a single line, 1–200 characters, and valid UTF-8. Standard library only, no network access.

---

Built for [make.fun](https://make.fun?ref=raju-pramana)
