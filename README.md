# nudge

A tiny keep-awake utility. `nudge` presses a key at a randomized interval so your machine stays active and doesn't go idle.

## Requirements

- Python 3.7+
- [`pyautogui`](https://pypi.org/project/pyautogui/)

Install the dependency:

```bash
pip install pyautogui
```

> **macOS note:** `pyautogui` controls the keyboard, so you'll need to grant
> permission under **System Settings → Privacy & Security → Accessibility** for
> your terminal (or whatever app runs the script).

## Usage

```bash
python nudge.py
```

You'll see a status line like:

```
Nudges sent: 12  |  Last key: f16  |  Last: 14:33:07  |  Running: 0:12:04
```

Stop it any time with `Ctrl+C`.

### Options

You can override the defaults with command-line flags:

```bash
python nudge.py                          # presses f16 every ~60s (default)
python nudge.py -k f16 f17 f18           # randomly picks one of these each nudge
python nudge.py -k f16 -i 120 -j 30      # single key, every ~2 min, ±30s
```

| Flag             | Default   | Description                                              |
| ---------------- | --------- | ------------------------------------------------------- |
| `-i`, `--interval` | `60`    | Base time between nudges, in seconds.                   |
| `-j`, `--jitter`   | `15`    | Max random variation (±) added to the interval.         |
| `-k`, `--keys`     | `f15`   | One or more keys to choose from; one is picked at random each nudge. See `pyautogui` key names for options. |

> **Tip:** the keystroke goes to whatever window currently has focus, so stick to
> non-operative keys like `f13`–`f24` that register activity without typing
> anything or triggering shortcuts.

## Configuration

The defaults live as constants at the top of `nudge.py` (`INTERVAL`, `JITTER`,
`KEYS`) and can be edited directly, or overridden per-run with the flags above.
