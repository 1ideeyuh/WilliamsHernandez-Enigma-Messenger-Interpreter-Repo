import os
import subprocess
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "USAO-Enigma-Messenger-Repo")))
from Git import pull_repo, push_repo

UEMR_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "USAO-Enigma-Messenger-Repo"))  # Path to the UEMR folder

def pull_repo(repo_url):
    """Pull the latest changes from the UEMR repository."""
    try:
        subprocess.run(["git", "-C", str(UEMR_FOLDER), "pull", repo_url,  'main'], check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Failed to pull from {repo_url}: {e}")
def push_repo(repo_url):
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
