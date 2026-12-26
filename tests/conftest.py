import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
BUILD_PY = ROOT / "build.py"


@pytest.fixture
def project(tmp_path):
    """A temp dir with its own build.py, so ROOT (= build.py's own dirname)
    resolves inside it and every generated path stays isolated from the real
    repo."""
    shutil.copy2(BUILD_PY, tmp_path / "build.py")
    return tmp_path
