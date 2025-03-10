import logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
import argparse
from monitor import Monitor
from notify import Notifier
from storage import Storage


def main():
    parser = argparse.ArgumentParser(description="Printer-monitor")
description="Printer-monitor: мониторинг расходников принтера"
    parser.add_argument("--source", default="data/sample_printer.csv")
    parser.add_argument("--threshold", type=int, default=20)
    args = parser.parse_args()

    status = Monitor(args.source).poll()
    Storage().save(status)
    print(f"Тонер: {status.toner_level}% | Бумага: {status.paper_level}%")
    print(Notifier(args.threshold).message(status))


if __name__ == "__main__":
    main()