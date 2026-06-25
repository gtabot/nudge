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
Nudges sent: 12  |  Last: 14:33:07  |  Running: 0:12:04
```

Stop it any time with `Ctrl+C`.

## Configuration

Edit the constants at the top of `nudge.py`:

| Setting    | Default | Description                                            |
| ---------- | ------- | ------------------------------------------------------ |
| `INTERVAL` | `60`    | Base time between nudges, in seconds.                  |
| `JITTER`   | `15`    | Max random variation (±) added to the interval.        |
| `CHAR`     | `'f15'` | The key to press. See `pyautogui` key names for options.|

## Disclaimer

Use responsibly and in accordance with your employer's and any service's
policies. This tool is provided as-is for personal convenience.
