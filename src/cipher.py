
import random
from message import Message
import re


class Cipher:
    """Encrypts and decrypts text with a k-rotating Caesar cipher.

    Attributes:
        shifts (list[int]): the k base shifts, each stored as 0-25.
    """

    ALPHABET_SIZE = 26

    def __init__(self, shift=None, k=1):
        """Build a cipher.

        shift: an int (k = 1), a list/tuple of ints (k = its length), or
               None to pick random shifts. `k` is only used when shift is None.
        """
        if shift is None:
            shift = Cipher.random_shifts(k)
        if isinstance(shift, (list, tuple)):
            values = list(shift)
        else:
            values = [shift]
        if not values:
            raise ValueError("at least one shift is required")
        for value in values:
            if not isinstance(value, int) or isinstance(value, bool):
                raise ValueError("shift must be an integer")
        # Reducing mod 26 gives exactly the same result, because every
        # letter's shift is (base * pass_number) mod 26.
        self._shifts = [v % Cipher.ALPHABET_SIZE for v in values]

    # picking shifts
    @staticmethod
    def random_shift():
        """Pick a random shift from 1-25.

        13 is skipped on purpose: 13 * 2 = 26, so every second pass would
        leave a letter unchanged. 0 is skipped because it does nothing.
        """
        choices = [s for s in range(1, Cipher.ALPHABET_SIZE) if s != 13]
        return random.choice(choices)

    @staticmethod
    def random_shifts(k):
        """Pick k random shifts (a k-RCC key)."""
        if not isinstance(k, int) or isinstance(k, bool) or k < 1:
            raise ValueError("k must be a positive integer")
        return [Cipher.random_shift() for _ in range(k)]

    # getters
    def get_shift(self):
        """The first base shift (for k = 1 this is THE shift)."""
        return self._shifts[0]

    def get_shifts(self):
        """A copy of the list of k base shifts."""
        return list(self._shifts)

    def get_k(self):
        return len(self._shifts)

    # working with plain text
    def encrypt(self, text):
        """Return `text` with the rotating shifts applied."""
        return self._rotate(text, self._shifts, 1)

    def decrypt(self, text):
        """Undo encrypt()."""
        return self._rotate(text, self._shifts, -1)

    # working with Message objects
    def encrypt_message(self, message):
        """Encrypt a Message's content in place and mark it as encrypted."""
        self._check_message(message)
        if message.is_encrypted():
            raise ValueError("Message is already encrypted")
        message.set_content(self.encrypt(message.get_content()), encrypted=True)
        return message

    def decrypt_message(self, message):
        """Decrypt a Message's content in place and mark it as not encrypted."""
        self._check_message(message)
        if not message.is_encrypted():
            raise ValueError("Message is not encrypted")
        message.set_content(self.decrypt(message.get_content()), encrypted=False)
        return message

    # breaking a k = 1 cipher
    @staticmethod
    def crack(ciphertext, words):
        """Try every possible single shift; return (shift, plaintext)
        with the most English words. Only works for k = 1."""
        best_shift, best_text, best_score = None, "", 0
        for shift in range(1, Cipher.ALPHABET_SIZE):
            if shift == 13:
                continue
            text = Cipher(shift).decrypt(ciphertext)
            score = sum(1 for w in re.findall(r"[A-Za-z]+", text) if w.lower() in words)
            if score > best_score:
                best_shift, best_text, best_score = shift, text, score
        if best_shift is None:
            raise ValueError("Could not decrypt: no shift produced English words")
        return best_shift, best_text

    # helpers
    @staticmethod
    def _check_message(message):
        if not isinstance(message, Message):
            raise ValueError("Expected a Message object")

    @staticmethod
    def _rotate(text, shifts, direction):
        """direction is 1 to encrypt and -1 to decrypt."""
        if not isinstance(text, str):
            raise ValueError("text must be a string")

        k = len(shifts)
        result = []
        letters_seen = 0  # only letters use up a shift
        for ch in text:
            if "a" <= ch <= "z":
                start = ord("a")
            elif "A" <= ch <= "Z":
                start = ord("A")
            else:
                result.append(ch)  # not a letter: leave it, don't advance
                continue
            base = shifts[letters_seen % k]
            amount = base * (letters_seen // k + 1)
            position = (ord(ch) - start + direction * amount) % Cipher.ALPHABET_SIZE
            result.append(chr(start + position))
            letters_seen += 1
        return "".join(result)