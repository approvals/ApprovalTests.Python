from unittest.mock import patch

from approvaltests.reporters.report_to_diff_engine import ReportToDiffEngineTray


def test_report_returns_true_when_tray_receives_message() -> None:
    with patch("approvaltests.reporters.report_to_diff_engine.send_tcp_socket"):
        assert ReportToDiffEngineTray().report("received.txt", "approved.txt") is True


def test_report_returns_false_when_connection_refused() -> None:
    with patch(
        "approvaltests.reporters.report_to_diff_engine.send_tcp_socket",
        side_effect=ConnectionRefusedError,
    ):
        assert ReportToDiffEngineTray().report("received.txt", "approved.txt") is False
