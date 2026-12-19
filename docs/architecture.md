# Архитектура Printer-monitor

## Компоненты

| Компонент | Файл | Назначение |
|-----------|------|------------|
| Monitor | `monitor.py` | Читает CSV, возвращает `PrinterStatus` |
| Notifier | `notify.py` | Проверяет порог тонера, формирует сообщение |
| Storage | `storage.py` | Сохраняет историю в `data/history.json` |
| CLI | `cli.py` | Командная строка: `--source`, `--threshold` |
| Web | `app.py`, `templates/index.html` | Веб-интерфейс на Flask |

## Потоки данных

1. Оператор запускает `cli.py` или открывает веб-страницу.
2. `Monitor` читает CSV и возвращает `PrinterStatus`.
3. `Notifier` сравнивает `toner_level` с порогом.
4. `Storage` дописывает запись в `data/history.json`.
5. Оператор видит статус и предупреждение.

## Диаграммы

- `dfd_level0.puml` — контекстная DFD.
- `dfd_level1.puml` — декомпозиция DFD.
- `uml_classes.puml` — UML-диаграмма классов.

## Открыть диаграммы

Скопируй содержимое `.puml`-файла и вставь на <https://www.plantuml.com/plantuml/>.
