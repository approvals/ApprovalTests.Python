import os
import subprocess
import sys
from pathlib import Path

from approval_utilities.utilities.multiline_string_utils import remove_indentation_from
from approvaltests import Options, verify


def test_use_utc_timezone() -> None:
    """
    before: 1969-12-31 19:00:00
    inside: 1970-01-01 00:00:00
    after: 1969-12-31 19:00:00
    """
    script = remove_indentation_from("""
        from datetime import datetime
        from approval_utilities.utilities.time_utilities import use_utc_timezone

        print("before:", datetime.fromtimestamp(0))
        with use_utc_timezone():
            print("inside:", datetime.fromtimestamp(0))
        print("after:", datetime.fromtimestamp(0))
        """)
    result = subprocess.run(
        [sys.executable, "-c", script],
        cwd=Path(__file__).parents[2],
        env={**os.environ, "TZ": "EST5"},
        check=True,
        capture_output=True,
        text=True,
    )
    verify(result.stdout, options=Options().inline())
