# Printer-monitor
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Flask](https://img.shields.io/badge/Flask-3.x-green)
![pytest](https://img.shields.io/badge/tests-pytest-orange)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

Консольная и веб-программа на Python для мониторинга расходных материалов принтера:
читает CSV со статусом, предупреждает о низком тонере, ведёт историю в JSON.

## Актуальность

Внезапное окончание тонера или бумаги останавливает печать и приводит к простоям.
Ручной контроль расходников неудобен и не даёт вовремя заметить проблему.
Автоматический опрос состояния принтера решает эту задачу.

## Цель

Разработать программное средство для автоматизированного мониторинга
расходных материалов принтера (тонер, бумага, статус) с ведением журнала событий.

## Задачи

- Читать данные о состоянии принтера из CSV-файла.
- Проверять уровень тонера и выдавать предупреждение при низком уровне.
- Вести историю опросов в формате JSON.
- Предоставить два интерфейса: командную строку и веб-страницу.
- Подготовить проектную документацию: DFD и UML-диаграммы.
- Оформить Git-историю с ветвлением и Pull Request.

## Функционал

| Файл | Назначение |
|------|------------|
| `monitor.py` | Класс `Monitor`: чтение CSV, возврат `PrinterStatus` |
| `notify.py` | Класс `Notifier`: проверка порога тонера, формирование сообщения |
| `storage.py` | Класс `Storage`: запись истории опросов в `data/history.json` |
| `cli.py` | Командная строка: аргументы `--source`, `--threshold` |
| `app.py` | Веб-интерфейс на Flask: форма опроса, карточка статуса, таблица истории |
| `templates/index.html` | HTML-шаблон веб-интерфейса |
| `data/sample_printer.csv` | Пример входных данных |
| `docs/` | Диаграммы DFD, UML и описание архитектуры |
| `tests/` | Модульные тесты (`pytest`) |

## Аудитория

- Системные администраторы офисов.
- Специалисты технической поддержки печати.
- Студенты, изучающие мониторинг инфраструктуры и Git-разработку.

## Структура проекта

```mermaid
flowchart TD
    Root[printer-monitor]
    Root --> App[app.py]
    Root --> CLI[cli.py]
    Root --> Core[monitor.py / notify.py / storage.py]
    Root --> Req[requirements.txt]
    Root --> Readme[README.md]
    Root --> Data[data/]
    Root --> Docs[docs/]
    Root --> Templates[templates/]
    Root --> Tests[tests/]

    Data --> CSV[sample_printer.csv]
    Docs --> Arch[architecture.md]
    Docs --> DFD0[dfd_level0.puml]
    Docs --> DFD1[dfd_level1.puml]
    Docs --> UML[uml_classes.puml]
    Templates --> Index[index.html]
    Tests --> TMon[test_monitor.py]
    Tests --> TApp[test_app.py]
```

## Запуск

```bash
git clone https://github.com/YanchevskiyAV/printer-monitor.git
cd printer-monitor
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python cli.py --source data/sample_printer.csv
```

## Параметры командной строки

```bash
python cli.py --source data/sample_printer.csv --threshold 20
```

- `--source` — путь к CSV-файлу (по умолчанию `data/sample_printer.csv`).
- `--threshold` — порог низкого тонера в процентах (по умолчанию `20`).

## Веб-интерфейс

```bash
python app.py
```

[![Веб-интерфейс](docs/img/web-ui.png)](docs/img/web-ui.png)

Открыть в браузере: <http://127.0.0.1:5000>

## Тесты

```bash
python -m pytest -v
```

## Диаграммы

### DFD Level 0 — контекстная

```mermaid
flowchart LR
    User[Оператор] -->|команда опроса| Sys[Printer-monitor]
    Sys -->|запрос статуса| Printer[Принтер CSV]
    Printer -->|данные| Sys
    Sys -->|сохранить| DB[(history.json)]
    Sys -->|отчёт / предупреждение| User
```

### DFD Level 1 — декомпозиция

```mermaid
flowchart LR
    User[Оператор] --> Collect[1. Сбор данных]
    Collect --> Printer[Принтер CSV]
    Printer --> Collect
    Collect --> Analyze[2. Анализ порогов]
    Analyze --> Save[3. Сохранение]
    Save --> DB[(history.json)]
    Analyze -->|предупреждение| User
```

### UML — классы

```mermaid
classDiagram
    class PrinterStatus {
      +datetime timestamp
      +int toner_level
      +int paper_level
      +str status
      +is_low_toner(threshold) bool
    }
    class Monitor {
      -str source
      +poll() PrinterStatus
      +poll_all() list
    }
    class Notifier {
      -int threshold
      +check(PrinterStatus) bool
      +message(PrinterStatus) str
    }
    class Storage {
      -str path
      +save(PrinterStatus)
    }
    class CLI {
      +main()
    }
    class WebApp {
      +index()
    }
    Monitor --> PrinterStatus
    Notifier --> PrinterStatus
    Storage --> PrinterStatus
    CLI --> Monitor
    CLI --> Notifier
    CLI --> Storage
    WebApp --> Monitor
    WebApp --> Notifier
    WebApp --> Storage
```

## Документация

- `docs/architecture.md` — описание архитектуры.
- `docs/dfd_level0.puml` — контекстная DFD.
- `docs/dfd_level1.puml` — декомпозиция DFD.
- `docs/uml_classes.puml` — UML-диаграмма классов.

## Лицензия

MIT — см. файл `LICENSE`.
EOF