from .performance_report import PerformanceReport


class ReportFactory:
    """Фабрика для создания отчетов разных типов"""

    @staticmethod
    def create_report(report_type, columns):
        """Создает генератор отчета указанного типа"""
        report_type = report_type.lower()

        if report_type == "performance":
            return PerformanceReport(columns)
        else:
            raise ValueError(f"Неизвестный тип отчета: {report_type}")
