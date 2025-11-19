from .base import BaseReport
from collections import defaultdict


class PerformanceReport(BaseReport):
    """Отчет по эффективности сотрудников по должностям"""

    def generate(self, files):
        """Генерация отчета по эффективности с группировкой по должностям"""
        data = self.read_files(files)

        # Группировка по должности и расчет средней эффективности
        position_stats = defaultdict(list)

        for row in data:
            position = row["position"]
            try:
                performance = float(row["performance"])
                position_stats[position].append(performance)
            except (ValueError, KeyError):
                # Пропускаем строки с невалидными значениями эффективности
                continue

        # Расчет средних значений и подготовка данных отчета
        report_data = []
        for position, performances in position_stats.items():
            if performances:  # Избегаем деления на ноль
                avg_performance = sum(performances) / len(performances)
                report_data.append(
                    {
                        "position": position,
                        "performance": round(avg_performance, 2),
                    }
                )

        # Сортировка по эффективности (по убыванию)
        report_data.sort(key=lambda x: x["performance"], reverse=True)

        # Добавление рейтинга
        for i, item in enumerate(report_data, 1):
            item["rank"] = i

        # Переупорядочивание колонок чтобы рейтинг был первым
        final_data = []
        for item in report_data:
            final_data.append(
                {
                    "rank": item["rank"],
                    "position": item["position"],
                    "performance": item["performance"],
                }
            )

        return final_data
