import pytest
import tempfile
import os
from report_generator.performance_report import PerformanceReport


def create_temp_csv(content, suffix=".csv"):
    """Создание временного CSV файла для тестирования"""
    temp_file = tempfile.NamedTemporaryFile(
        mode="w", suffix=suffix, delete=False, encoding="utf-8"
    )
    temp_file.write(content)
    temp_file.close()
    return temp_file.name


class TestPerformanceReport:
    def test_generate_report_basic(self):
        """Тест базовой генерации отчета"""
        csv_content = """name,position,completed_tasks,performance,skills,team,experience_years
Alex Ivanov,Backend Developer,45,4.8,"Python, Django",API Team,5
Maria Petrova,Frontend Developer,38,4.7,"React, TypeScript",Web Team,4"""

        temp_file = create_temp_csv(csv_content)

        try:
            report = PerformanceReport(["position", "performance"])
            result = report.generate([temp_file])

            assert len(result) == 2
            assert result[0]["position"] == "Backend Developer"
            assert result[0]["performance"] == 4.8
            assert result[1]["position"] == "Frontend Developer"
            assert result[1]["performance"] == 4.7
        finally:
            os.unlink(temp_file)

    def test_generate_report_multiple_files(self):
        """Тест генерации отчета из нескольких файлов"""
        csv_content1 = """name,position,completed_tasks,performance,skills,team,experience_years
Alex Ivanov,Backend Developer,45,4.8,"Python, Django",API Team,5"""

        csv_content2 = """name,position,completed_tasks,performance,skills,team,experience_years
Maria Petrova,Backend Developer,38,4.6,"React, TypeScript",Web Team,4"""

        temp_file1 = create_temp_csv(csv_content1)
        temp_file2 = create_temp_csv(csv_content2)

        try:
            report = PerformanceReport(["position", "performance"])
            result = report.generate([temp_file1, temp_file2])

            # Одна позиция из обоих файлов
            assert len(result) == 1
            assert result[0]["position"] == "Backend Developer"
            # Среднее значение 4.8 и 4.6
            assert result[0]["performance"] == 4.7
        finally:
            os.unlink(temp_file1)
            os.unlink(temp_file2)

    def test_generate_report_sorting(self):
        """Тест сортировки результатов по эффективности"""
        csv_content = """name,position,completed_tasks,performance,skills,team,experience_years
Dev1,Position A,45,4.5,"Skills",Team,5
Dev2,Position B,38,4.8,"Skills",Team,4
Dev3,Position C,29,4.6,"Skills",Team,3"""

        temp_file = create_temp_csv(csv_content)

        try:
            report = PerformanceReport(["position", "performance"])
            result = report.generate([temp_file])

            assert result[0]["performance"] == 4.8
            assert result[1]["performance"] == 4.6
            assert result[2]["performance"] == 4.5
        finally:
            os.unlink(temp_file)

    def test_file_not_found(self):
        """Тест обработки отсутствующих файлов"""
        report = PerformanceReport(["position", "performance"])

        with pytest.raises(FileNotFoundError):
            report.generate(["nonexistent_file.csv"])

    def test_invalid_performance_values(self):
        """Тест обработки невалидных значений эффективности"""
        csv_content = """name,position,completed_tasks,performance,skills,team,experience_years
Dev1,Position A,45,invalid,"Skills",Team,5
Dev2,Position B,38,4.8,"Skills",Team,4"""

        temp_file = create_temp_csv(csv_content)

        try:
            report = PerformanceReport(["position", "performance"])
            result = report.generate([temp_file])

            # Должны включаться только валидные значения эффективности
            assert len(result) == 1
            assert result[0]["position"] == "Position B"
            assert result[0]["performance"] == 4.8
        finally:
            os.unlink(temp_file)
