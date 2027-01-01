"""For the rough scripts: where everything is. What one of them keeps for the next one is in data/, which is not in git."""
import os
import sys
from pathlib import Path

ENCODER = str(Path(__file__).resolve().parent)
WORK = ENCODER + "/data"
DEEP = str(Path(ENCODER).parent)                  # the repository deep_ontology, with data/ and the memory of the talks
REPO = DEEP + "/semantic-associative-agency"      # Guy. The sheet and the engine are in DEEP/lean
SOFTWARE = str(Path(DEEP).parents[1])             # next to it: other_software/mavlink, GitRepos/inav_development
TALKS = Path(WORK, "talks.txt")                   # one line: a folder with private texts, not in git
sys.path[:0] = [ENCODER, ENCODER + "/sentences", ENCODER + "/protocols", ENCODER + "/decoder"]
os.chdir(WORK)


def code(name):
    """Some scripts take a part out of an earlier one."""
    return next(Path(ENCODER).glob(f"*/{name}"))
