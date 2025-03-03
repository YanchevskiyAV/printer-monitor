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
    assert "Низкий" in n.message(status)

def test_zero_threshold():
    s = PrinterStatus(timestamp=None, toner_level=0, paper_level=100, status="LOW")
    assert s.is_low_toner(0) is False