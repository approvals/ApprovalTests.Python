import subprocess
import sys
import tempfile
from pathlib import Path

from approvaltests import Options, verify

REPOSITORY_ROOT = Path(__file__).parent.parent


def test_approvaltests_minimal_extras() -> None:
    """
    [ClipboardReporter]
    pyperclip

    [PairwiseCombinations]
    allpairspy

    [verify_html]
    beautifulsoup4
    """
    requirements = _generate_requirements("setup.approvaltests_minimal.py")
    verify(_extract_extras(requirements), options=Options().inline())


def _generate_requirements(setup_file: str) -> str:
    with tempfile.TemporaryDirectory() as _temporary_directory:
        temporary_directory = Path(_temporary_directory)
        subprocess.check_call(
            [
                sys.executable,
                REPOSITORY_ROOT / "setup" / setup_file,
                "--quiet",
                "egg_info",
                "--egg-base",
                temporary_directory,
            ],
            cwd=REPOSITORY_ROOT,
        )
        return next(temporary_directory.glob("*.egg-info/requires.txt")).read_text()


def _extract_extras(requirements: str) -> str:
    _, section_start, extras = requirements.partition("[")
    return section_start + extras
