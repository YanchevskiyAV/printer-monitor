import json
import os
from datetime import datetime
from monitor import PrinterStatus

class Storage:
    """Сохраняет историю опросов в JSON-файл."""
    def __init__(self, path: str = "data/history.json"):
        self.path = path
        os.makedirs(os.path.dirname(path), exist_ok=True)

        def save(self, history):
            try:
                with open(self.path, 'w', encoding='utf-8') as f:
                    json.dump(history, f, ensure_ascii=False, indent=2)
            except PermissionError:
                raise RuntimeError(f"Нет доступа к файлу: {self.path}")
                history = []
        if os.path.exists(self.path):
            with open(self.path, encoding='utf-8') as f:
                history = json.load(f)
        history.append(record)
        with open(self.path, 'w', encoding='utf-8') as f:
            json.dump(history, f, ensure_ascii=False, indent=2)