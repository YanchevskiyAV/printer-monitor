from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for

from monitor import Monitor
from notify import Notifier
from storage import Storage

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
HISTORY_PATH = DATA_DIR / "history.json"

app = Flask(__name__)


def list_sources():
    """Все CSV-файлы в data/."""
    return sorted(p.name for p in DATA_DIR.glob("*.csv"))


def load_history():
    """История из JSON (пустой список, если файла нет)."""
    import json
    if not HISTORY_PATH.exists():
        return []
    with open(HISTORY_PATH, encoding="utf-8") as f:
        return json.load(f)


@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    status = None

    source_name = request.values.get("source", "sample_printer.csv")
    try:
        threshold = int(request.values.get("threshold", 20))
    except ValueError:
        threshold = 20

    if request.method == "POST":
        try:
            source_path = DATA_DIR / source_name
            status = Monitor(str(source_path)).poll()
            Storage(str(HISTORY_PATH)).save(status)
        except FileNotFoundError:
            error = f"Файл не найден: {source_name}"
        except ValueError as e:
            error = f"Ошибка данных: {e}"
        except Exception as e:
            error = f"Неожиданная ошибка: {e}"

    notifier = Notifier(threshold)
    message = notifier.message(status) if status else None
    warning = notifier.check(status) if status else False

    return render_template(
        "index.html",
        sources=list_sources(),
        source_name=source_name,
        threshold=threshold,
        status=status,
        message=message,
        warning=warning,
        error=error,
        history=load_history(),
    )


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)