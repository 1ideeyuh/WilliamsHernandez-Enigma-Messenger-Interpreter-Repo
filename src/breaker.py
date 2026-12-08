"""brute-force breaker for k-rotating cipher
tries every possible key and keeps the first one whose decryption looks like English"""

import itertools
import re
import time

from cipher import Cipher

CANIDATE_SHIFTS = [s for s in range(1, Cipher.ALPHABET_SIZE) if s !=13]

