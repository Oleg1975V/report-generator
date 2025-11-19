import pytest
from report_generator.universal_core import UniversalCore


class TestUniversalCore:
    """Юнит-тесты для универсального ядра расчетов"""

    def test_safe_float_convert_valid(self):
        """Тест безопасной конвертации валидных значений"""
        assert UniversalCore._safe_float_convert("4.5") == 4.5
        assert UniversalCore._safe_float_convert("10") == 10.0
        assert UniversalCore._safe_float_convert("-3.2") == -3.2

    def test_safe_float_convert_invalid(self, universal_core_instance):
        """Тест безопасной конвертации невалидных значений"""
        core = universal_core_instance
        assert core._safe_float_convert("invalid") == 0
        assert core._safe_float_convert("") == 0
        assert core._safe_float_convert(None) == 0

    def test_calculate_aggregations_avg(self, csv_data_factory):
        """Тест расчета средних значений"""
        data = [
            {"position": "Dev", "performance": "4.5"},
            {"position": "Dev", "performance": "3.5"},
            {"position": "QA", "performance": "4.0"},
        ]

        result = UniversalCore.calculate_aggregations(
            data=data,
            group_by_column="position",
            aggregate_configs=[
                {"source": "performance", "result": "avg_perf", "type": "avg"}
            ],
        )

        assert len(result) == 2
        dev_result = next(item for item in result if item["position"] == "Dev")
        assert dev_result["avg_perf"] == 4.0

    @pytest.mark.unit
    def test_calculate_aggregations_count(self):
        """Тест подсчета количества"""
        data = [
            {"position": "Dev", "name": "Alice"},
            {"position": "Dev", "name": "Bob"},
            {"position": "QA", "name": "Charlie"},
        ]

        result = UniversalCore.calculate_aggregations(
            data=data,
            group_by_column="position",
            aggregate_configs=[
                {"source": "name", "result": "count", "type": "count"}
            ],
        )

        dev_result = next(item for item in result if item["position"] == "Dev")
        assert dev_result["count"] == 2

    @pytest.mark.unit
    def test_add_ranking(self):
        """Тест добавления рейтинга"""
        data = [
            {"position": "A", "performance": 4.8},
            {"position": "B", "performance": 4.5},
            {"position": "C", "performance": 4.9},
        ]

        result = UniversalCore.add_ranking(
            data, "performance", descending=True
        )

        assert result[0]["rank"] == 1
        assert result[0]["performance"] == 4.9
        assert result[1]["rank"] == 2
        assert result[2]["rank"] == 3
