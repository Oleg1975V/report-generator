# Report Generator

Скрипт для генерации отчетов по данным сотрудников из CSV файлов. Позволяет анализировать эффективность работы по различным параметрам.

## Установка зависимостей
pip install -r requirements.txt

## Основной пример запуска
python main.py --files employees1.csv employees2.csv --report performance position performance

## Примеры запуска

### Файлы в текущей директории
python main.py --files data.csv --report performance position performance

### Файлы в подпапках
python main.py --files data/team1.csv data/team2.csv --report performance position performance

### Абсолютные пути
python main.py --files /home/user/data/employees.csv --report performance position performance

### Несколько файлов из разных мест
python main.py --files ./local.csv /var/data/remote.csv --report performance position performance

## Запуск тестов

### Все тесты
pytest tests/
python -m pytest tests/ -v

### Только юнит-тесты
pytest tests/unit/

### Только интеграционные тесты
pytest tests/integration/

### С покрытием кода
pytest --cov=report_generator tests/

## Добавление новых отчетов
Чтобы добавить новый тип отчета:
1. Создайте класс в report_generator/, унаследованный от BaseReport

# report_generator/skills_report.py
from .base import BaseReport

class SkillsReport(BaseReport):
    def generate(self, files):
        data = self.read_files(files)
        # логика отчета по навыкам
        return formatted_data

2. Реализуйте метод generate() с бизнес-логикой

def generate(self, files):
    data = self.read_files(files)
    # Пример: отчет по технологическим навыкам
    skills_analysis = {}
    for employee in data:
        skills = employee['skills'].split(',')
        for skill in skills:
            skills_analysis[skill.strip()] = skills_analysis.get(skill.strip(), 0) + 1
    return skills_analysis

3. Добавьте создание отчета в ReportFactory.create_report()

# report_generator/report_factory.py
from .skills_report import SkillsReport

class ReportFactory:
    @staticmethod
    def create_report(report_type, columns):
        if report_type == "skills":
            return SkillsReport(columns)
        # существующие отчеты...

 Полный пример нового отчета:

 # report_generator/team_report.py
from .base import BaseReport
from .universal_core import UniversalCore

class TeamReport(BaseReport):
    def generate(self, files):
        data = self.read_files(files)
        
        report_data = UniversalCore.calculate_aggregations(
            data=data,
            group_by_column="team",
            aggregate_configs=[
                {'source': 'performance', 'result': 'avg_performance', 'type': 'avg'},
                {'source': 'completed_tasks', 'result': 'total_tasks', 'type': 'sum'}
            ]
        )
        
        report_data = UniversalCore.add_ranking(report_data, 'total_tasks')
        return report_data

## Архитектура
Проект использует модульную архитектуру:
BaseReport - базовый класс для всех отчетов
UniversalCore - универсальное ядро для расчетов
ReportFactory - фабрика для создания отчетов
Все основные сценарии покрыты тестами (покрытие >80%).