import pytest
import subprocess
import sys


class TestMainCLI:
    """Интеграционные тесты CLI интерфейса"""

    @pytest.mark.integration
    def test_main_successful_execution(self):
        """Тест успешного выполнения main.py"""
        result = subprocess.run(
            [
                sys.executable,
                "main.py",
                "--files",
                "employees1.csv",
                "--report",
                "performance",
                "position",
                "performance",
            ],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert "rank" in result.stdout
        assert "position" in result.stdout
        assert "performance" in result.stdout

    @pytest.mark.integration
    def test_main_with_nonexistent_file(self):
        """Тест main.py с несуществующим файлом"""
        result = subprocess.run(
            [
                sys.executable,
                "main.py",
                "--files",
                "nonexistent.csv",
                "--report",
                "performance",
                "position",
                "performance",
            ],
            capture_output=True,
            text=True,
        )
        assert result.returncode != 0
        # Проверяем оба вывода, так как поведение может различаться
        error_message = "Файл nonexistent.csv не найден"
        assert error_message in result.stdout or error_message in result.stderr

    @pytest.mark.integration
    def test_main_with_nonexistent_folder(self):
        """Тест main.py с несуществующей папкой"""
        result = subprocess.run(
            [
                sys.executable,
                "main.py",
                "--files",
                "wrong_folder/file.csv",
                "--report",
                "performance",
                "position",
                "performance",
            ],
            capture_output=True,
            text=True,
        )
        assert result.returncode != 0
        # Проверяем оба вывода
        error_message = "Файл wrong_folder/file.csv не найден"
        assert error_message in result.stdout or error_message in result.stderr

    @pytest.mark.integration
    def test_main_with_insufficient_report_params(self):
        """Тест main.py с недостаточными параметрами отчета"""
        result = subprocess.run(
            [
                sys.executable,
                "main.py",
                "--files",
                "employees1.csv",
                "--report",
                "performance",
            ],
            capture_output=True,
            text=True,
        )
        assert result.returncode != 0
        # Проверяем оба вывода
        error_message = (
            "Отчет должен включать тип отчета и хотя бы одну колонку"
        )
        assert error_message in result.stdout or error_message in result.stderr

    @pytest.mark.integration
    def test_main_with_no_report_params(self):
        """Тест main.py без параметров отчета"""
        result = subprocess.run(
            [
                sys.executable,
                "main.py",
                "--files",
                "employees1.csv",
                "--report",
            ],
            capture_output=True,
            text=True,
        )
        assert result.returncode != 0

    @pytest.mark.integration
    def test_main_with_unknown_report_type(self):
        """Тест main.py с неизвестным типом отчета"""
        result = subprocess.run(
            [
                sys.executable,
                "main.py",
                "--files",
                "employees1.csv",
                "--report",
                "unknown_type",
                "position",
                "performance",
            ],
            capture_output=True,
            text=True,
        )
        assert result.returncode != 0
        # Проверяем оба вывода
        error_message = "Неизвестный тип отчета"
        assert error_message in result.stdout or error_message in result.stderr
