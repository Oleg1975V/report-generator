from collections import defaultdict


class UniversalCore:
    """
    Универсальное ядро для расчетов агрегаций в отчетах.
    Содержит переиспользуемую логику для группировки и агрегации данных.
    """

    @staticmethod
    def _safe_float_convert(value, default=0):
        """
        Безопасная конвертация в float

        Args:
            value: значение для конвертации
            default: значение по умолчанию при ошибке

        Returns:
            float значение или default при ошибке
        """
        try:
            return float(value)
        except (ValueError, TypeError):
            return default

    @staticmethod
    def calculate_aggregations(data, group_by_column, aggregate_configs):
        """
        Универсальный метод для расчетов агрегаций по группам

        Args:
            data: список словарей с данными
            group_by_column: колонка для группировки
            aggregate_configs: список конфигураций агрегаций
                [{'source': 'performance', 'result': 'performance', 'type': 'avg'}]

        Returns:
            список словарей с результатами агрегаций
        """
        grouped_data = defaultdict(list)

        # Группируем данные
        for row in data:
            group_key = row.get(group_by_column, "Unknown")
            grouped_data[group_key].append(row)

        # Применяем агрегации к каждой группе
        report_data = []
        for group_key, group_rows in grouped_data.items():
            result_row = {group_by_column: group_key}

            for config in aggregate_configs:
                source_col = config["source"]
                result_col = config["result"]
                agg_type = config["type"]

                if agg_type == "avg":
                    # Среднее арифметическое (игнорируем невалидные значения)
                    values = [
                        UniversalCore._safe_float_convert(
                            row.get(source_col, 0)
                        )
                        for row in group_rows
                    ]
                    # Используем только валидные значения (не нули по умолчанию)
                    valid_values = [v for v in values if v != 0]
                    result_row[result_col] = (
                        sum(valid_values) / len(valid_values)
                        if valid_values
                        else 0
                    )

                elif agg_type == "count":
                    # Подсчет количества
                    result_row[result_col] = len(group_rows)

                elif agg_type == "sum":
                    # Сумма значений (игнорируем невалидные значения)
                    values = [
                        UniversalCore._safe_float_convert(
                            row.get(source_col, 0)
                        )
                        for row in group_rows
                    ]
                    valid_values = [v for v in values if v != 0]
                    result_row[result_col] = sum(valid_values)

                elif agg_type == "first":
                    # Первое значение из группы
                    result_row[result_col] = (
                        group_rows[0].get(source_col, "") if group_rows else ""
                    )

            report_data.append(result_row)

        return report_data

    @staticmethod
    def add_ranking(report_data, sort_column, descending=True):
        """
        Добавляет рейтинг и сортирует данные

        Args:
            report_data: данные для сортировки
            sort_column: колонка для сортировки
            descending: сортировка по убыванию (True) или возрастанию (False)
        """
        if not report_data:
            return []

        # Сортировка (игнорируем строки без значения для сортировки)
        valid_data = [
            item for item in report_data if item.get(sort_column) is not None
        ]
        invalid_data = [
            item for item in report_data if item.get(sort_column) is None
        ]

        valid_data.sort(
            key=lambda x: x.get(sort_column, 0), reverse=descending
        )

        # Добавление рейтинга
        for i, item in enumerate(valid_data, 1):
            item["rank"] = i

        # Возвращаем валидные данные с рейтингом + невалидные без рейтинга
        return valid_data + invalid_data
