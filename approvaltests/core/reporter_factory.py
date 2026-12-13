from collections.abc import Iterable
from typing import Protocol

from approvaltests.core.reporter import Reporter


class ReporterFactory(Protocol):
    def get_all_reporters_from_config(self) -> Iterable[Reporter]: ...
