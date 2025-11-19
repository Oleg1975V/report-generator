import pytest
import tempfile
import os
import sys
from pathlib import Path

# Добавляем корень проекта в PYTHONPATH для импортов
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


def pytest_configure(config):
    """Конфигурация pytest - настройка для всех тестов"""
    # Добавляем пользовательские маркеры
    config.addinivalue_line("markers", "unit: пометить тест как юнит-тест")
    config.addinivalue_line(
        "markers", "integration: пометить тест как интеграционный тест"
    )
    config.addinivalue_line("markers", "slow: пометить медленный тест")


@pytest.fixture
def sample_csv_content():
    """Фикстура с примером содержимого CSV файла"""
    return """name,position,completed_tasks,performance,skills,team,experience_years
Alex Ivanov,Backend Developer,45,4.8,"Python, Django, PostgreSQL, Docker",API Team,5
Maria Petrova,Frontend Developer,38,4.7,"React, TypeScript, Redux, CSS",Web Team,4
John Smith,Data Scientist,29,4.6,"Python, ML, SQL, Pandas",AI Team,3
Anna Lee,DevOps Engineer,52,4.9,"AWS, Kubernetes, Terraform, Ansible",Infrastructure Team,6
Mike Brown,QA Engineer,41,4.5,"Selenium, Jest, Cypress, Postman",Testing Team,4"""


@pytest.fixture
def sample_csv_content_with_invalid_data():
    """Фикстура с CSV содержащим невалидные данные"""
    return """name,position,completed_tasks,performance,skills,team,experience_years
Dev1,Position A,45,invalid,"Python, SQL",Team A,3
Dev2,Position B,38,4.8,"JavaScript, React",Team B,2
Dev3,Position A,50,4.9,"Python, Django",Team A,4"""


@pytest.fixture
def sample_csv_content_multiple_positions():
    """Фикстура с несколькими сотрудниками на одной позиции"""
    return """name,position,completed_tasks,performance,skills,team,experience_years
Dev1,Backend Developer,45,4.8,"Python, Django",API Team,5
Dev2,Backend Developer,38,4.6,"Java, Spring",API Team,4
Dev3,Frontend Developer,42,4.7,"React, JavaScript",Web Team,3
Dev4,Frontend Developer,35,4.5,"Vue, TypeScript",Web Team,2"""


@pytest.fixture
def temp_csv_file(sample_csv_content):
    """Фикстура для создания временного CSV файла"""

    def _create_temp_csv(content=None, suffix=".csv"):
        content = content or sample_csv_content
        temp_file = tempfile.NamedTemporaryFile(
            mode="w", suffix=suffix, delete=False, encoding="utf-8"
        )
        temp_file.write(content)
        temp_file.close()
        return temp_file.name

    return _create_temp_csv


@pytest.fixture
def temp_csv_file_cleanup():
    """Фикстура для автоматической очистки временных файлов"""
    temp_files = []

    def _create_temp_file(content, suffix=".csv"):
        temp_file = tempfile.NamedTemporaryFile(
            mode="w", suffix=suffix, delete=False, encoding="utf-8"
        )
        temp_file.write(content)
        temp_file.close()
        temp_files.append(temp_file.name)
        return temp_file.name

    yield _create_temp_file

    # Очистка после выполнения теста
    for temp_file in temp_files:
        try:
            os.unlink(temp_file)
        except OSError:
            pass  # Файл уже удален


@pytest.fixture
def performance_report_instance():
    """Фикстура для создания экземпляра PerformanceReport"""
    from report_generator.performance_report import PerformanceReport

    return PerformanceReport(["position", "performance"])


@pytest.fixture
def universal_core_instance():
    """Фикстура для доступа к UniversalCore"""
    from report_generator.universal_core import UniversalCore

    return UniversalCore


class CSVDataFactory:
    """Фабрика для создания тестовых CSV данных"""

    @staticmethod
    def create_simple_data():
        return """name,position,performance
Alice,Developer,4.5
Bob,Developer,4.7
Charlie,QA,4.3"""

    @staticmethod
    def create_data_with_teams():
        return """name,position,performance,team
Alice,Backend,4.8,API
Bob,Backend,4.6,API
Charlie,Frontend,4.7,Web
Diana,Frontend,4.9,Web"""

    @staticmethod
    def create_data_for_aggregation():
        return """name,position,completed_tasks,performance
Dev1,Backend,45,4.5
Dev2,Backend,38,4.7
Dev3,Frontend,42,4.6
Dev4,Frontend,35,4.8"""


@pytest.fixture
def csv_data_factory():
    """Фикстура для фабрики тестовых данных"""
    return CSVDataFactory
