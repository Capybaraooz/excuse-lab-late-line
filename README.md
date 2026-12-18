# excuse-lab-late-line

[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/Capybaraooz/excuse-lab-late-line/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/Capybaraooz/excuse-lab-late-line/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

One line, ≤160 characters: the funniest excuse for being late to work, pitched like an app-store listing for ExcuseLab — copy, send, sip coffee.

> Late again? ExcuseLab turns a snoozed alarm, unionized traffic and a key-stealing goat into a boss-ready alibi in one tap — copy, send, sip coffee.

![Preview](screenshot.png)

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` asserts the line is a single line of at most 160 characters, creates `/output` if needed, writes the line to `/output/entry.txt` (mode `0644`), and prints it. No dependencies — Python 3 standard library only.
