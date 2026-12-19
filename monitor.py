import csv
from datetime import datetime
from dataclasses import dataclass
from typing import List

@dataclass
class PrinterStatus:
    timestamp: datetime
    toner_level: int
    paper_level: int
    status: str

    def is_low_toner(self, threshold: int = 20) -> bool:
        return self.toner_level < threshold

class Monitor:
    """Читает CSV со статусом принтера и возвращает PrinterStatus."""
    def __init__(self, source: str):
        self.source = source

    def poll(self) -> PrinterStatus:
        with open(self.source, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        if not rows:
            raise ValueError("CSV пуст")
        last = rows[-1]
        return PrinterStatus(
            timestamp=datetime.fromisoformat(last['timestamp']),
            toner_level=int(last['toner_level']),
            paper_level=int(last['paper_level']),
            status=last['status']
        )

    def poll_all(self) -> List[PrinterStatus]:
        with open(self.source, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return [
                PrinterStatus(
                    timestamp=datetime.fromisoformat(r['timestamp']),
                    toner_level=int(r['toner_level']),
                    paper_level=int(r['paper_level']),
                    status=r['status']
                ) for r in reader
            ]