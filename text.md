
---

## 2. docs/ — диаграммы (PlantUML) и описание архитектуры

### docs/dfd_level0.puml (Контекстная DFD)

```plantuml
@startuml
rectangle "Оператор" as User
rectangle "Printer-monitor" as System
rectangle "Принтер (источник данных)" as Printer
database "Хранилище истории" as DB

User --> System : команда опроса
System --> Printer : запрос статуса
Printer --> System : данные (тонер, бумага, статус)
System --> DB : сохранить запись
System --> User : отчёт / предупреждение
@enduml