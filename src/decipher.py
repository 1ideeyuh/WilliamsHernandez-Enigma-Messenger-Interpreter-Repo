import re 
from cipher import Cipher
import os
import time 
import itertools

def load_dictionary(filepath="dict.txt"):
    """Load a dictionary of valid words from a file."""
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"Dictionary file not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as file:
        return set(word.strip().lower() for word in file if word.strip())
    
def load_conversation(filename, folder):
    """Return the decrypted conversation and the shift used to encrypt it."""
    path = os.path.join(folder, filename)
    with open(path, "r", encoding="utf-8") as file:
        return file.read()

def decipher_for_k(cipher, ciphertext, dict, k, timeout=None):
    """Decrypt a dictionary of messages using the provided cipher."""
    start_time = time.perf_counter()
    best_shift = None
    best_text = ""
    max_valid_words = -1

    for combo in itertools.product(range(26), repeat=k):
        if timeout is not None and (time.perf_counter() - start_time) > timeout:
            elapsed_time = time.perf_counter() - start_time
            return best_text, best_shift, elapsed_time, True

        decrypted_text = cipher(combo).decrypt(ciphertext)
        words = re.findall(r'\b\w+\b', decrypted_text.lower())
        valid_words_count = sum(1 for word in words if word in dict)

        if valid_words_count > max_valid_words:
            max_valid_words = valid_words_count
            best_shift = combo
            best_text = decrypted_text

    elapsed_time = time.perf_counter() - start_time
    return best_text, best_shift, elapsed_time, False
