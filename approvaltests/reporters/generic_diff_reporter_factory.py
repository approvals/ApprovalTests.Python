import builtins
import json
from collections.abc import Iterator

from typing_extensions import override

from approval_utilities.utilities.deprecated import deprecated
from approval_utilities.utils import get_adjacent_file
from approvaltests.core.reporter import Reporter
from approvaltests.core.reporter_factory import ReporterFactory
from approvaltests.reporters.generic_diff_reporter import GenericDiffReporter
from approvaltests.reporters.generic_diff_reporter_config import (
    GenericDiffReporterConfig,
    create_config,
)


class NoConfigReporter(Reporter):
    @override
    def report(self, received_path: str, approved_path: str) -> bool:
        raise RuntimeError("This machine has no reporter configuration")


class GenericDiffReporterFactory(ReporterFactory):
    reporter_configs: list[GenericDiffReporterConfig] = []

    def __init__(self) -> None:
        self.load(get_adjacent_file("reporters.json"))

    def add_default_reporter_config(self, config: list[str]) -> None:
        self.reporter_configs.insert(0, create_config(config))

    def list(self) -> list[str]:
        return [r.name for r in self.reporter_configs]

    def get(self, reporter_name: str) -> Reporter:
        return self.get_from_json_config(reporter_name)

    def get_from_json_config(self, reporter_name: str) -> Reporter:
        config = next(
            (r for r in self.reporter_configs if r.name == reporter_name), None
        )
        if not config:
            return NoConfigReporter()
        return self._create_reporter(config)

    @staticmethod
    def _create_reporter(config: GenericDiffReporterConfig) -> GenericDiffReporter:
        return GenericDiffReporter(config)

    def save(self, file_name: str) -> str:
        with open(file_name, "w", encoding="utf8") as file:
            json.dump(
                [reporter.serialize() for reporter in self.reporter_configs],
                file,
                sort_keys=True,
                indent=2,
                separators=(",", ": "),
            )
        return file_name

    def load(self, file_name: str) -> builtins.list[GenericDiffReporterConfig]:
        with open(file_name, encoding="utf8") as file:
            configs = json.load(file)
        self.reporter_configs = [create_config(config) for config in configs]
        return self.reporter_configs

    def get_first_working(self) -> GenericDiffReporter | None:
        working = (i for i in self.get_all_reporters_from_config() if i.is_working())
        return next(working, None)

    @deprecated(reason="Please use get_all_reporters_from_json()")
    def get_all_reporters(self) -> Iterator[GenericDiffReporter]:
        return self.get_all_reporters_from_config()

    @override
    def get_all_reporters_from_config(self) -> Iterator[GenericDiffReporter]:
        instances = (self._create_reporter(r) for r in self.reporter_configs)
        return instances

    def remove(self, reporter_name: str) -> None:
        self.reporter_configs = [
            r for r in self.reporter_configs if r.name != reporter_name
        ]
