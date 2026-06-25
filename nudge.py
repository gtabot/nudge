import pyautogui
import random
import time
from datetime import datetime

INTERVAL = 60
JITTER   = 15
CHAR = 'f15'

count = 0
start = datetime.now()

try:
    while True:
        pyautogui.press(CHAR)
        count += 1
        elapsed = datetime.now() - start
        print(f"\rNudges sent: {count}  |  Last: {datetime.now().strftime('%H:%M:%S')}  |  Running: {str(elapsed).split('.')[0]}", end='', flush=True)
        time.sleep(INTERVAL + random.uniform(-JITTER, JITTER))
except KeyboardInterrupt:
    print(f"\n\nStopped after {count} nudges.")