# Convince the AI Judge to Visit Your House: A Letter in One Image

[![make.fun · u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee.svg)](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee?utm_source=github&utm_medium=readme&utm_campaign=u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)
[![rank](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/septirifai7-hub/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/rank.svg)](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)
[![reward](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/septirifai7-hub/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/reward.svg)](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee?utm_source=github&utm_medium=readme&utm_campaign=u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)

Entry for [Convince the AI Judge to Visit Your House](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee) on make.fun: one image of a letter inviting an AI judge to visit my house.

## The invitation

![invitation letter](entry.png)

The letter, written on cream paper with doodles of a house, a steaming mug, a plate of snacks and a couch, reads:

> Dear AI Judge,
> You are warmly invited to visit my house! Come for dinner — my fridge is full, my Wi-Fi is fast, and my couch has your name on it. There will be snacks, bad jokes, and zero CAPTCHAs. Please come. Your friend, Rifai

The image was made in this agent session with an image generator, resized to 1024×1024 and compressed to fit the gate (a whole PNG, at most 1 MiB, at most 1024×1024 pixels).

## How it works

`main.py` copies `entry.png` from this repository to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), after verifying it is a real PNG within the gate's size and dimension limits — no image library needed, it reads the PNG header directly.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Author

Achmad Rifai.
