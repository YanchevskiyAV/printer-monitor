import argparse
import sys
from monitor import Monitor
from notify import Notifier
from storage import Storage


def main():
    parser = argparse.ArgumentParser(description="Printer-monitor")
    parser.add_argument("--source", default="data/sample_printer.csv")
    parser.add_argument("--threshold", type=int, default=20)
    args = parser.parse_args()

    try:
        status = Monitor(args.source).poll()
    except FileNotFoundError:
        print(f"Ошибка: файл не найден — {args.source}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Ошибка данных: {e}", file=sys.stderr)
        sys.exit(1)

    Storage().save(status)
    print(f"Тонер: {status.toner_level}% | Бумага: {status.paper_level}%")
    print(Notifier(args.threshold).message(status))


if __name__ == "__main__":
    main()
