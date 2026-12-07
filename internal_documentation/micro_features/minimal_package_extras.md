# `approvaltests_minimal` extras install their packages

`approvaltests_minimal` leaves optional packages out, so users can opt in to the ones they need.

## Behavior

| Install                                         | Also installs    |
|-------------------------------------------------|------------------|
| `approvaltests_minimal[ClipboardReporter]`      | `pyperclip`      |
| `approvaltests_minimal[verify_html]`            | `beautifulsoup4` |
| `approvaltests_minimal[PairwiseCombinations]`   | `allpairspy`     |

- Installing `approvaltests_minimal` without extras installs only the required packages.
- `approvaltests` requires all of these already and declares no extras.

## Implementation
Pass `extras_require` to setuptools, and use that name for the parameter and variable too.

## Test
Run `setup/setup.approvaltests_minimal.py egg_info` in a separate process, writing to a temporary directory,
and verify the extras listed in the generated `requires.txt`.
This uses the real setuptools, needs no network, and leaves out the version number, which changes every release.

## Not included
- Minimum versions for the extras (`requirements.prod.extras.txt` has them, the extras do not).
- Extras for `verify_logging` (`testfixtures`) and `IntelliJReporter` (`psutil`).
