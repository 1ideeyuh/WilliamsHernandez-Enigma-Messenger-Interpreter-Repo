import os
import subprocess
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "USAO-Enigma-Messenger-Repo")))
from Git import pull_repo, push_repo

UEMR_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "USAO-Enigma-Messenger-Repo"))  # Path to the UEMR folder

def _check_on_main():
    """stop with a clear message if the UEMR clone isnt on the main branch"""
    result = subprocess.run(
        ["git", "-C", str(UEMR_repo), "branch", "--show-current"],
        capture_output=True,
        text=True,
    )
    branch = result.stdout.strip()
    if branch != "main":
        raise RuntimeError(
            f"The UEMR folder is on branch {branch!r}, not 'main'."
            f"Run: git -C {UEMR_repo} checkout main"
        )
    
def pull_uemr(repo_url):
    """Pull the latest changes from the UEMR repository."""
    try:
        _check_on_main()
        subprocess.run(["git", "-C", str(UEMR_repo), "pull", repo_url,  'main'], check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Failed to pull from {repo_url}: {e}")
def push_uemr(repo_url):
    _check_on_main()
    """Push local changes to the UEMR repository."""
    try:
        subprocess.run(["git", "-C", str(UEMR_FOLDER), "add", "--all"], check=True)
        status = subprocess.run(["git", "-C", str(UEMR_FOLDER), "status"], capture_output=True, text=True)
        if "nothing to commit" in status.stdout:
            print("No changes to commit.")
            return
        subprocess.run(["git", "-C", str(UEMR_FOLDER), "commit", "-m", "Update"], check=True)
        subprocess.run(["git", "-C", str(UEMR_FOLDER), "pull",  '--rebase', repo_url, "main"], check=True)
        subprocess.run(["git", "-C", str(UEMR_FOLDER), "push", repo_url, "main"], check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Failed to push to {repo_url}: {e}")
