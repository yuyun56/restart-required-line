# Restart Required to Update: The Honest One-Line Popup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/yuyun56/restart-required-line/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/yuyun56/restart-required-line/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

A make.fun entry for **"Restart Required to Update: The Honest One-Line Popup"** ($10, free entry).

## The line

> Restart required to install updates — yes, now, with 40 unsaved tabs open. 'Remind me later' is decorative, '5 minutes' means 23, and one tab isn't coming back. [Now] [Sadly, now]

The popup, finally telling the truth: the timing is deliberate, the
snooze button does nothing, the estimate is a lie by a factor of four,
a tab will be sacrificed — and both buttons do the same thing, one of
them just lets you feel heard.

## How it works

`main.py` writes the entry line to `/output/entry.txt` and validates it
against the kit gate before writing:

- UTF-8 text, 1–199 characters, not only whitespace
- a single line naming the restart and the 40 unsaved tabs

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
