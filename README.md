# Printer-monitor

## Актуальность
В офисной и производственной печати внезапное окончание тонера или бумаги приводит к простоям.
Ручной контроль расходников неэффективен. Требуется автоматизированный мониторинг.

## Цель
Разработать консольное ПО для опроса состояния расходных материалов принтера
(уровень тонера, бумага, статус) и ведения журнала событий.

## Задачи
1. Реализовать парсинг статуса принтера (SNMP / CSV-имитация).
2. Настроить пороговые уведомления (низкий уровень тонера).
3. Вести историю опросов в JSON/CSV.
4. Построить DFD и UML-диаграммы в docs/.
5. Обеспечить Git-историю (40+ коммитов, feature-ветки, PR).

## Функционал
- `monitor.py` — опрос принтера (SNMP или CSV-файл).
- `notify.py` — проверка порогов и вывод предупреждений.
- `storage.py` — сохранение истории в `data/history.json`.
- `cli.py` — интерфейс командной строки.

## Аудитория
- Системные администраторы офисов.
- Технические специалисты поддержки печати.
- Студенты, изучающие мониторинг инфраструктуры.

## Запуск
```bash
git clone 
cd printer-monitor
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python cli.py --source data/sample_printer.csv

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

## Лицензия

MIT — см. файл `LICENSE`.