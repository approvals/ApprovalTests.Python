# use_utc_timezone changes the local time zone

`use_utc_timezone()` (`approval_utilities/utilities/time_utilities.py`) makes local time be UTC inside a `with` block, on every platform.

## Problem
It sets the `TZ` environment variable but never tells the C runtime to read it again.

Seen on Windows:
- If the process has already converted a local time, the block has no effect.
- If the first conversion happens inside the block, UTC stays in effect after the block ends.

## Behavior
- Inside the block, local time conversions such as `datetime.fromtimestamp()` and `datetime.now()` give UTC.
- After the block, including when it raises, `TZ` and local time are as they were before.

## Implementation
After each change to `TZ`, both on enter and on exit, reload the time zone:
- Windows: `_tzset()` from `ucrtbase`, through `ctypes`, because `time.tzset` does not exist there.
- Other platforms: `time.tzset()`.

## Limitation
On Windows, `time.timezone`, `time.altzone`, `time.daylight` and `time.tzname` keep the values they had when Python started.

## Test
Run a separate Python process that starts with `TZ=EST5` and converts a time before, inside and after the block.
This does not depend on the machine's time zone (CI machines are normally on UTC) and does not leak into other tests.
