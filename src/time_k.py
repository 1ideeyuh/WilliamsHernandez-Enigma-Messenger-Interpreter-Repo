'''find the smallest k whose average brute-force break time is over 3 minutes'''

import itertools
import time

from breaker import CANIDATE_SHIFTS, brute_force, english_score
from cipher import Cipher

