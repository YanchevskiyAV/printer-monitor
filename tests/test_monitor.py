import pytest
from monitor import Monitor, PrinterStatus
from notify import Notifier


def test_low_toner_detection():
    status = PrinterStatus(
        timestamp=None, toner_level=15, paper_level=100, status="LOW"
    )
    assert status.is_low_toner(20) is True


def test_normal_toner():
    status = PrinterStatus(
        timestamp=None, toner_level=50, paper_level=100, status="OK"
    )
    assert status.is_low_toner(20) is False


def test_notifier_message():
    n = Notifier(20)
    status = PrinterStatus(timestamp=None, toner_level=10, paper_level=100, status="LOW")
    assert "ВНИМАНИЕ" in n.message(status)


def test_ok_toner():
    s = PrinterStatus(timestamp=None, toner_level=50, paper_level=100, status="OK")
    assert s.is_low_toner(20) is False


def test_message():
    s = PrinterStatus(timestamp=None, toner_level=10, paper_level=100, status="LOW")
    assert "ВНИМАНИЕ" in Notifier(20).message(s)


def test_empty_csv_raises():
    with pytest.raises(ValueError):
        Monitor("data/empty.csv").poll()


def test_max_threshold():
    s = PrinterStatus(timestamp=None, toner_level=99, paper_level=100, status="OK")
    assert s.is_low_toner(100) is True


def test_zero_threshold():
    s = PrinterStatus(timestamp=None, toner_level=0, paper_level=100, status="LOW")
    assert s.is_low_toner(0) is False