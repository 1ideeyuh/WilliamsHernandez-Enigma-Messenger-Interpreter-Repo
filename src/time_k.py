'''find the smallest k whose average brute-force break time is over 3 minutes'''

import itertools
import time

from breaker import CANIDATE_SHIFTS, brute_force, english_score
from cipher import Cipher


# A message about the size of a real one, in plain English.
PLAINTEXT = "hello how are you doing today i am fine thanks for asking about it"
WORDS = set(PLAINTEXT.split())
RUNS = 5               # runs per k (random key each time)
TIME_LIMIT = 200       # give up on one run after this many seconds
TARGET = 180           # 3 minutes
MAX_K = 8


def measure_rate(k=3, seconds=1.0):
    """How many keys per second this computer can test."""
    ct = Cipher(Cipher.random_shifts(k)).encrypt(PLAINTEXT)
    tries = 0
    start = time.perf_counter()
    for shifts in itertools.product(CANIDATE_SHIFTS, repeat=k):
        english_score(Cipher(list(shifts)).decrypt(ct), WORDS)
        tries += 1
        if time.perf_counter() - start > seconds:
            break
    return tries / (time.perf_counter() - start)


def main():
    rate = measure_rate()
    print(f"This computer tests about {rate:,.0f} keys per second.\n")
    print(f"{'k':>2} {'keys':>16} {'measured avg (s)':>18} {'estimated avg (s)':>19}")
    best = None
    for k in range(1, MAX_K + 1):
        keys = len(CANIDATE_SHIFTS) ** k
        estimate = (keys / 2) / rate          # on average half the keys are tried
        measured = ""
        if estimate < TIME_LIMIT / 2:
            times = []
            for _ in range(RUNS):
                ct = Cipher(Cipher.random_shifts(k)).encrypt(PLAINTEXT)
                start = time.perf_counter()
                try:
                    brute_force(ct, WORDS, k, time_limit=TIME_LIMIT)
                except TimeoutError:
                    break
                times.append(time.perf_counter() - start)
            if times:
                measured = f"{sum(times) / len(times):.2f}"
        print(f"{k:>2} {keys:>16,} {measured:>18} {estimate:>19.2f}")
        if best is None and estimate > TARGET:
            best = k
            print(f"\n=> smallest k with an estimated average over {TARGET}s: k = {k}")
            print("   (a measured run for this k is too slow to repeat many times;")
            print("    say in your README that this number is an estimate)\n")
            break


if __name__ == "__main__":
    main()