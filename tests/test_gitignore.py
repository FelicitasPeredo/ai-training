"""Tests for the security/data rules enforced by .gitignore.

Uses `git check-ignore --no-index`, so only the patterns are evaluated:
the paths do not need to exist and tracked files are not special-cased.
"""

import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent


def is_ignored(path: str) -> bool:
    result = subprocess.run(
        ["git", "check-ignore", "--no-index", "-q", path],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    if result.returncode not in (0, 1):
        raise RuntimeError(f"git check-ignore failed: {result.stderr}")
    return result.returncode == 0


@pytest.mark.parametrize(
    "path",
    [
        # Secrets and environment
        ".env",
        ".env.local",
        ".env.production",
        "server.pem",
        "private.key",
        "secrets/token.txt",
        "credentials.json",
        "credentials-prod.json",
        # Real/private data
        "data/users.csv",
        "data/raw/export.parquet",
        "data/train.jsonl",
        "exports/customers.csv",
        "notes.tsv",
        # Models and checkpoints
        "model.pt",
        "weights.safetensors",
        "checkpoints/epoch1.ckpt",
        "runs/exp1/events.out",
    ],
)
def test_sensitive_paths_are_ignored(path):
    assert is_ignored(path), f"{path} should be ignored by .gitignore"


@pytest.mark.parametrize(
    "path",
    [
        ".env.example",
        "data/README.md",
        "data/sample/.gitkeep",
        "data/sample/synthetic.csv",
        "data/sample/synthetic.jsonl",
        "configs/README.md",
        "README.md",
    ],
)
def test_allowed_paths_are_not_ignored(path):
    assert not is_ignored(path), f"{path} should NOT be ignored by .gitignore"
