from .base import BaseReport
from .universal_core import UniversalCore


class PerformanceReport(BaseReport):
    """
    Отчет по эффективности сотрудников по должностям.
    Использует универсальное ядро для расчетов.
    """

    def generate(self, files):
        """Генерация отчета по эффективности с группировкой по должностям"""
        data = self.read_files(files)

        # Используем универсальное ядро для расчетов
        report_data = UniversalCore.calculate_aggregations(
            data=data,
            group_by_column="position",
            aggregate_configs=[
                {
                    "source": "performance",
                    "result": "performance",
                    "type": "avg",
                }
            ],
        )

        # ФИЛЬТР: исключаем группы где все значения performance невалидные (performance = 0)
        valid_report_data = [
            item for item in report_data if item.get("performance", 0) != 0
        ]

        # Используем универсальное ядро для сортировки и рейтинга
        ranked_data = UniversalCore.add_ranking(
            report_data=valid_report_data,
            sort_column="performance",
            descending=True,
        )

        # Форматируем вывод согласно ТЗ
        final_data = []
        for item in ranked_data:
            final_data.append(
                {
                    "rank": item["rank"],
                    "position": item["position"],
                    "performance": round(item["performance"], 2),
                }
            )

        return final_data
