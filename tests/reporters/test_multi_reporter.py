from typing_extensions import override

from approvaltests.core.reporter import Reporter
from approvaltests.reporters.multi_reporter import MultiReporter


class Works(Reporter):
    @override
    def report(self, received_path: str, approved_path: str) -> bool:
        return True


def test_multi_reporter_returns_true_when_a_reporter_works() -> None:
    assert MultiReporter(Works()).report("r.received.txt", "r.approved.txt") is True
