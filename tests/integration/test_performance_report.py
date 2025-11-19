import pytest
from report_generator.performance_report import PerformanceReport


class TestPerformanceReport:
    """Интеграционные тесты для отчета по эффективности"""

    @pytest.mark.integration
    def test_generate_report_basic(
        self, temp_csv_file_cleanup, sample_csv_content
    ):
        """Тест базовой генерации отчета"""
        temp_file = temp_csv_file_cleanup(sample_csv_content)

        report = PerformanceReport(["position", "performance"])
        result = report.generate([temp_file])

        assert len(result) == 5
        assert result[0]["position"] == "DevOps Engineer"
        assert result[0]["performance"] == 4.9

    @pytest.mark.integration
    def test_generate_report_multiple_files(
        self, temp_csv_file_cleanup, csv_data_factory
    ):
        """Тест генерации отчета из нескольких файлов"""
        content1 = csv_data_factory.create_simple_data()
        content2 = """name,position,performance
David,Developer,4.6
Eve,QA,4.4"""

        temp_file1 = temp_csv_file_cleanup(content1)
        temp_file2 = temp_csv_file_cleanup(content2)

        report = PerformanceReport(["position", "performance"])
        result = report.generate([temp_file1, temp_file2])

        # Должны быть 2 позиции: Developer и QA
        assert len(result) == 2
        dev_result = next(
            item for item in result if item["position"] == "Developer"
        )
        assert dev_result["performance"] == 4.6  # (4.5 + 4.7 + 4.6) / 3

    @pytest.mark.integration
    def test_file_not_found(self, performance_report_instance):
        """Тест обработки отсутствующих файлов"""
        report = performance_report_instance
        with pytest.raises(FileNotFoundError):
            report.generate(["nonexistent_file.csv"])
