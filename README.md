# Report Generator

**Скрипт для генерации отчетов по данным сотрудников из CSV файлов. Позволяет анализировать эффективность работы по различным параметрам.**

## Установка зависимостей
```bash
pip install -r requirements.txt
```
## Основной пример запуска
```bash
python main.py --files employees1.csv employees2.csv --report performance position performance
```
## Примеры запуска

### Файлы в текущей директории
```bash
python main.py --files data.csv --report performance position performance
```
### Файлы в подпапках
```bash
python main.py --files data/team1.csv data/team2.csv --report performance position performance
```
### Абсолютные пути
```bash
python main.py --files /home/user/data/employees.csv --report performance position performance
```
### Несколько файлов из разных мест
```bash
python main.py --files ./local.csv /var/data/remote.csv --report performance position performance
```
## Запуск тестов

### Все тесты
```bash
pytest tests/ -v
```
```bash
python -m pytest -v
```
### Только быстрые юнит-тесты
```bash
pytest -m unit -v
```
### Только интеграционные тесты
```bash
pytest -m integration -v
```
### С покрытием кода
```bash
pytest --cov=report_generator tests/
```
## Добавление новых отчетов

**Чтобы добавить новый тип отчета, по примеру `performance_report.py`:**

### 1. Создайте класс в `report_generator/`, унаследованный от `BaseReport`

**report_generator/skills_report.py**
```python
from .base import BaseReport
from .universal_core import UniversalCore


class SkillsReport(BaseReport):
    """Отчет по технологическим навыкам сотрудников"""
    
    def generate(self, files):
        """Генерация отчета по навыкам с группировкой по технологиям"""
        data = self.read_files(files)

        # Используем универсальное ядро для расчетов
        report_data = UniversalCore.calculate_aggregations(
            data=data,
            group_by_column="skills",  # Группируем по навыкам
            aggregate_configs=[
                {'source': 'name', 'result': 'employee_count', 'type': 'count'}
            ]
        )

        # ФИЛЬТР: исключаем группы где все значения невалидные
        valid_report_data = [
            item for item in report_data if item.get('employee_count', 0) != 0
        ]

        # Используем универсальное ядро для сортировки и рейтинга
        ranked_data = UniversalCore.add_ranking(
            report_data=valid_report_data,
            sort_column='employee_count',
            descending=True
        )

        # Форматируем вывод согласно ТЗ
        final_data = []
        for item in ranked_data:
            final_data.append({
                'rank': item['rank'],
                'technology': item['skills'],
                'employee_count': item['employee_count']
            })

        return final_data
```

2. Добавьте отчет в фабрику  
**report_generator/report_factory.py**

```python
from .performance_report import PerformanceReport
from .skills_report import SkillsReport

class ReportFactory:
    @staticmethod
    def create_report(report_type, columns):
        report_type = report_type.lower()

        if report_type == "performance":
            return PerformanceReport(columns)
        elif report_type == "skills":
            return SkillsReport(columns)
        else:
            raise ValueError(f"Неизвестный тип отчета: {report_type}")
```
3. Обновите импорты  
**report_generator/init.py**

```python
from .base import BaseReport
from .performance_report import PerformanceReport
from .skills_report import SkillsReport   # Добавляем
from .report_factory import ReportFactory
from .universal_core import UniversalCore

__all__ = [
    "BaseReport",
    "PerformanceReport",
    "ReportFactory",
    "UniversalCore",
    "SkillsReport",     # Добавляем
]

__version__ = "1.0.0"
```

## Архитектура

Проект использует модульную архитектуру:  
BaseReport - базовый класс для всех отчетов  
UniversalCore - универсальное ядро для расчетов  
ReportFactory - фабрика для создания отчетов  
Все основные сценарии покрыты тестами (покрытие >80%).

## Скриншоты

### Основной сценарий
![Основной запуск](examples/screenshots/main_usage.png)

### Тестирование
![Тесты](examples/screenshots/tests_passing.png)

### Покрытие кода
![Покрытие](examples/screenshots/coverage_report.png)
