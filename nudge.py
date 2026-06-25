import argparse
import pyautogui
import random
import time
from datetime import datetime

INTERVAL = 60
JITTER = 15
KEYS = ['f16']


def parse_args():
    parser = argparse.ArgumentParser(description="Keep-awake utility: presses a key at a randomized interval.")
    parser.add_argument('-i', '--interval', type=float, default=INTERVAL,
                        help=f'Base seconds between nudges (default: {INTERVAL}).')
    parser.add_argument('-j', '--jitter', type=float, default=JITTER,
                        help=f'Max random +/- variation on the interval (default: {JITTER}).')
    parser.add_argument('-k', '--keys', nargs='+', default=KEYS,
                        help=f'One or more keys to choose from each nudge (default: {KEYS}).')
    return parser.parse_args()


def main():
    args = parse_args()

    invalid = [k for k in args.keys if k not in pyautogui.KEYBOARD_KEYS]
    if invalid:
        raise SystemExit(f"Unknown key(s): {', '.join(invalid)}. See pyautogui key names for valid options.")

    count = 0
    start = datetime.now()

    try:
        while True:
            key = random.choice(args.keys)
            pyautogui.press(key)
            count += 1
            elapsed = datetime.now() - start
            print(f"\rNudges sent: {count}  |  Last key: {key}  |  Last: {datetime.now().strftime('%H:%M:%S')}  |  Running: {str(elapsed).split('.')[0]}", end='', flush=True)
            time.sleep(args.interval + random.uniform(-args.jitter, args.jitter))
    except KeyboardInterrupt:
        print(f"\n\nStopped after {count} nudges.")


if __name__ == '__main__':
    main()
