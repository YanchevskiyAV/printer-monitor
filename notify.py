from monitor import PrinterStatus


class Notifier:
    """Проверяет уровень тонера и формирует сообщение."""

    def __init__(self, threshold: int = 20):
        self.threshold = threshold

    def check(self, status: PrinterStatus) -> bool:
        return status.is_low_toner(self.threshold)

    def message(self, status: PrinterStatus) -> str:
        if self.check(status):
            return f"ВНИМАНИЕ: низкий тонер ({status.toner_level}%)"
        return f"OK: тонер {status.toner_level}%"
