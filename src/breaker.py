"""brute-force breaker for k-rotating cipher
tries every possible key and keeps the first one whose decryption looks like English"""

import itertools
import re
import time

from cipher import Cipher

CANIDATE_SHIFTS = [s for s in range(1, Cipher.ALPHABET_SIZE) if s !=13]


def english_score(text, words):
    """Fraction of the words in `text` that appear in `words` (0.0 to 1.0)."""
    found = re.findall(r"[A-Za-z]+", text)
    if not found:
        return 0.0
    return sum(1 for w in found if w.lower() in words) / len(found)


def brute_force(ciphertext, words, k, threshold=0.9, time_limit=None):
#Try every k-shift key, in order, until one decrypts to English.
    start = time.perf_counter()
    tries = 0
    for shifts in itertools.product(CANDIDATE_SHIFTS, repeat=k):
        tries += 1
        text = Cipher(list(shifts)).decrypt(ciphertext)
        if english_score(text, words) >= threshold:
            return list(shifts), text, tries
        if time_limit is not None and tries % 1000 == 0:
            if time.perf_counter() - start > time_limit:
                raise TimeoutError(f"k={k}: gave up after {time_limit} seconds")
    raise ValueError(f"No {k}-shift key produced English")


def break_cipher(ciphertext, words, max_k=8, threshold=0.9, time_limit=None):
    """Try k = 1, 2, 3, ... because the real k is unknown.
        Returns (k, shifts, plaintext).
    """
    for k in range(1, max_k + 1):
        try:
            shifts, text, _ = brute_force(ciphertext, words, k, threshold, time_limit)
            return k, shifts, text
        except ValueError:
            continue
    raise ValueError(f"No key with k up to {max_k} produced English")
