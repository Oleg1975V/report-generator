"""
Report Generator - пакет для генерации отчетов из CSV файлов с данными сотрудников.

Основные компоненты:
- BaseReport: базовый класс для всех отчетов
- PerformanceReport: отчет по эффективности сотрудников
- ReportFactory: фабрика для создания отчетов
- UniversalCore: универсальное ядро для расчетов
"""

from .base import BaseReport
from .performance_report import PerformanceReport
from .report_factory import ReportFactory
from .universal_core import UniversalCore

__all__ = [
    "BaseReport",
    "PerformanceReport",
    "ReportFactory",
    "UniversalCore",
]

__version__ = "1.0.0"
