import ctypes
import os
import time
from types import TracebackType

from typing_extensions import ContextManager


def _reload_timezone() -> None:
    if hasattr(time, "tzset"):
        time.tzset()
    else:
        # Windows has no time.tzset, so call the C runtime that Python uses
        ctypes.CDLL("ucrtbase")._tzset()


def use_utc_timezone() -> ContextManager[None]:
    class TimeZoneSwap:
        def __init__(self) -> None:
            self.timezone: str | None = ""

        def __enter__(self) -> None:
            self.timezone = os.environ.get("TZ")
            os.environ["TZ"] = "UTC"
            _reload_timezone()

        def __exit__(
            self,
            exc_type: type[BaseException] | None,
            exc_val: BaseException | None,
            exc_tb: TracebackType | None,
        ) -> None:
            if self.timezone is None:
                os.environ.pop("TZ")
            else:
                os.environ["TZ"] = self.timezone
            _reload_timezone()

    return TimeZoneSwap()
