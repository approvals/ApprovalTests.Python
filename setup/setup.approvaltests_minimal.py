import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).parent.resolve()

sys.path.insert(0, str(_SCRIPT_DIR / "setup"))
from setup_utils import get_requirements_from_file, setup_approvaltests

required = get_requirements_from_file("../requirements.prod.required.txt")

extras_require = {
    # begin-snippet: approvaltests_minimal_extras
    "ClipboardReporter": ["pyperclip"],
    "verify_html": ["beautifulsoup4"],
    "PairwiseCombinations": ["allpairspy"],
    # end-snippet
}

setup_approvaltests(
    package_name="approvaltests_minimal",
    package_description="Assertion/verification library to aid testing with the fewer required dependencies + the ability to opt in for the others ",
    required=required,
    extras_require=extras_require,
)
