import os
import tempfile
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cipher import Cipher
from decipher import decipher_for_k, load_conversation, load_dictionary



class TestDecipher(unittest.TestCase):

    def setUp(self):
        """Set up a small test dictionary and sample messages before each test."""
        self.sample_dict = {
            "hello", "world", "this", "is", "a", "secret", "message",
            "meet", "me", "at", "noon", "the", "quick", "brown", "fox"
        }
        self.plaintext = "meet me at noon"

    def test_load_dictionary(self):
        """Verify load_dictionary reads words, strips whitespace, and lowercases them."""
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", delete=False) as tmp:
            tmp.write("Hello\n  WORLD \n\nSecret\n")
            tmp_path = tmp.name

        try:
            loaded = load_dictionary(tmp_path)
            self.assertEqual(loaded, {"hello", "world", "secret"})
        finally:
            os.remove(tmp_path)

    def test_load_conversation(self):
        """Verify load_conversation reads the exact file contents from a folder."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            filename = "encrypted_msg.txt"
            filepath = os.path.join(tmp_dir, filename)
            expected_content = "KHOOR ZRUOG"

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(expected_content)

            content = load_conversation(filename, tmp_dir)
            self.assertEqual(content, expected_content)

    def test_decipher_k1(self):
        """Verify brute-force decryption finds the right key and plaintext for k=1."""
        secret_key = (7,)
        ciphertext = Cipher(secret_key).encrypt(self.plaintext)

        best_text, best_keys, elapsed, timed_out = decipher_for_k(
            Cipher, ciphertext, self.sample_dict, k=1
        )

        self.assertFalse(timed_out)
        self.assertEqual(best_keys, secret_key)
        self.assertEqual(best_text, self.plaintext)
        self.assertGreaterEqual(elapsed, 0.0)

    def test_decipher_k2(self):
        """Verify brute-force decryption works for a 2-RCC key tuple."""
        secret_key = (3, 5)
        ciphertext = Cipher(secret_key).encrypt(self.plaintext)

        best_text, best_keys, elapsed, timed_out = decipher_for_k(
            Cipher, ciphertext, self.sample_dict, k=2
        )

        self.assertFalse(timed_out)
        self.assertEqual(best_keys, secret_key)
        self.assertEqual(best_text, self.plaintext)

    def test_decipher_timeout(self):
        """Verify decipher_for_k stops early and flags timed_out when timeout is exceeded."""
        ciphertext = Cipher((10, 15, 20)).encrypt(self.plaintext)

        # Pass a tiny timeout (1 microsecond) to force a timeout during k=3 search
        _, _, elapsed, timed_out = decipher_for_k(
            Cipher, ciphertext, self.sample_dict, k=3, timeout=0.000001
        )

        self.assertTrue(timed_out)
        self.assertLess(elapsed, 1.0)

    def test_decipher_preserves_punctuation_and_case(self):
        """Verify uppercase letters and punctuation are preserved after cracking."""
        mixed_text = "Hello, World! This is a secret message."
        secret_key = (4, 9)
        ciphertext = Cipher(secret_key).encrypt(mixed_text)

        best_text, best_keys, _, timed_out = decipher_for_k(
            Cipher, ciphertext, self.sample_dict, k=2
        )

        self.assertFalse(timed_out)
        self.assertEqual(best_keys, secret_key)
        self.assertEqual(best_text, mixed_text)


if __name__ == "__main__":
    unittest.main()
