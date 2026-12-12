import os

UEMR_repo = os.path.abspath(os.path.join(os.path.dirname(__file__),"..", "..", "USAO-Enigma-Messenger-Repo"))



def get_file_path(filename):
    """Return the absolute path for a file relative to the project folder."""
    if filename is None:
        raise ValueError("filename cannot be None")
    if not isinstance(filename, (str, os.PathLike)):
        raise ValueError("filename must be a string or path-like object")

    filename = os.fspath(filename)
    if not isinstance(filename, str):
        raise ValueError("filename must resolve to a string")

    if filename == "":
        return UEMR_repo

    path = os.path.abspath(os.path.join(UEMR_repo, filename))
    if os.path.commonpath((UEMR_repo, path)) != UEMR_repo:
        raise ValueError("filename must be inside the project folder")
    return path


def file_exists(filename):
    """Check if a file exists in the project folder."""
    path = get_file_path(filename)
    return os.path.isfile(path)


def read_file(filename):
    """Read the contents of a file in the project folder."""
    path = get_file_path(filename)
    if not os.path.isfile(path):
        raise FileNotFoundError(f"File not found: {filename}")
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def write_file(filename, encrypted_content):
    """Write text content to a file in the project folder."""
    path = get_file_path(filename)
    with open(path, "w", encoding="utf-8") as file:
        file.write(encrypted_content)

