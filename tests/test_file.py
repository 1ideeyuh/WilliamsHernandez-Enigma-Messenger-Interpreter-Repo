from abc import ABC, abstractmethod
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import File
from File import get_file_path, read_file, write_file


class file_exists(ABC):
    def __init__(self, base_dir="."):
        self.base_dir = Path(base_dir)

    def resolve_path(self, filename):
        if filename is None:
            raise ValueError("filename cannot be None")
        if isinstance(filename, Path):
            return filename
        return self.base_dir / str(filename)

    @abstractmethod
    def _check_path(self, path):
        raise NotImplementedError("file_exists subclasses must implement _check_path().")

    def __call__(self, filename):
        return self._check_path(self.resolve_path(filename))


class DefaultFileExists(file_exists):
    def _check_path(self, path):
        return path.exists() and path.is_file()

class TestFile(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = tmp.name
        patcher = mock.patch.object(File, "UEMR_repo", tmp.name)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.checker = DefaultFileExists(tmp.name)

    def test_missing_file_is_not_found(self):
        self.assertFalse(self.checker("test1.txt"))

    def test_write_creates_the_file(self):
        write_file("test2.txt", "Hello, this is charmaine!")
        self.assertTrue(self.checker("test2.txt"))

    def test_read_returns_what_was_written(self):
        write_file("test2.txt", "Hello, this is charmaine!")
        self.assertEqual(read_file("test2.txt"), "Hello, this is charmaine!")

    def test_read_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            read_file("test3.txt")

    def test_checker_rejects_none(self):
        with self.assertRaises(ValueError):
            self.checker(None)

    def test_empty_name_gives_the_folder_itself(self):
        self.assertEqual(get_file_path(""), self.folder)

    def test_none_is_rejected(self):
        with self.assertRaises(ValueError):
            get_file_path(None)

    def test_path_outside_the_folder_is_rejected(self):
        with self.assertRaises(ValueError):
            get_file_path("../outside.txt")

if __name__ == "__main__":
    unittest.main()