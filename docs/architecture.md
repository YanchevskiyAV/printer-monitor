# Архитектура Printer-monitor

## Компоненты
- **Monitor** — получает данные из CSV (имитация SNMP) или через SNMP-библиотеку.
- **Notifier** — сравнивает уровень тонера с порогом (по умолчанию 20%).
- **Storage** — добавляет запись в `data/history.json`.

## Потоки данных (DFD)
См. `dfd_level0.puml` и `dfd_level1.puml`.

## UML-классы
См. `uml_classes.puml`.