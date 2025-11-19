import pytest
from report_generator.report_factory import ReportFactory
from report_generator.performance_report import PerformanceReport


class TestReportFactory:
    def test_create_performance_report(self):
        """Тест создания отчета по эффективности"""
        report = ReportFactory.create_report(
            "performance", ["position", "performance"]
        )
        assert isinstance(report, PerformanceReport)

    def test_create_unknown_report(self):
        """Тест создания отчета неизвестного типа"""
        # Теперь проверяем русскоязычное сообщение об ошибке
        with pytest.raises(ValueError, match="Неизвестный тип отчета"):
            ReportFactory.create_report("unknown", ["column1", "column2"])
