# printer-monitor
testbhjl
# Printer-monitor

## Актуальность
Внезапное окончание тонера останавливает печать. Ручной контроль неудобен.

## Цель
Консольная программа на Python для мониторинга расходников принтера.

## Задачи
- Читать CSV с данными принтера.
- Предупреждать о низком тонере.
- Вести историю в JSON.
- Подготовить DFD и UML-диаграммы.

## Функционал
- `monitor.py` — парсинг CSV.
- `notify.py` — проверка порога.
- `storage.py` — запись истории в JSON.
- `cli.py` — CLI.

## Аудитория
Системные администраторы, техподдержка, студенты.

## Запуск
```bash
git clone https://github.com/ТВОЙ_ЛОГИН/printer-monitor.git
cd printer-monitor
pip install -r requirements.txt
python cli.py
pytest