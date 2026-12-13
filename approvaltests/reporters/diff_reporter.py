from approvaltests.core.reporter import Reporter
from approvaltests.core.reporter_factory import ReporterFactory
from approvaltests.reporters.generic_diff_reporter_factory import (
    GenericDiffReporterFactory,
)

from .diff_tools import (
    ReportWithDiffToolOnLinux,
    ReportWithDiffToolOnMac,
    ReportWithDiffToolOnWindows,
)
from .first_working_reporter import FirstWorkingReporter
from .intellij_reporter import ReportWithIntellijTools
from .python_native_reporter import PythonNativeReporter


class DiffReporter(FirstWorkingReporter):
    """
    The DiffReporter class goes through a chain of possible diffing tools,
    to find the first option installed on your system.

    If none are found, it falls back to writing the diffs on
    the console.

    At present, the default Reporter is the DiffReporter.
    """

    def __init__(self, reporter_factory: ReporterFactory | None = None) -> None:
        factory = reporter_factory or GenericDiffReporterFactory()

        reporters: list[Reporter] = []
        reporters.extend(factory.get_all_reporters_from_config())
        reporters.extend(
            [
                ReportWithIntellijTools(),
                ReportWithDiffToolOnWindows(),
                ReportWithDiffToolOnMac(),
                ReportWithDiffToolOnLinux(),
                PythonNativeReporter(),
            ]
        )
        super().__init__(*reporters)
