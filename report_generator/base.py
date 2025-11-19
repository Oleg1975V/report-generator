import csv
from abc import ABC, abstractmethod
from tabulate import tabulate


class BaseReport(ABC):
    """Базовый класс для всех типов отчетов"""

    def __init__(self, columns):
        self.columns = columns

    def read_files(self, files):
        """Чтение данных из нескольких CSV файлов"""
        data = []
        for file in files:
            try:
                with open(file, "r", encoding="utf-8") as f:
                    reader = csv.DictReader(f)
                    data.extend(list(reader))
            except FileNotFoundError:
                raise FileNotFoundError(f"Файл {file} не найден")
            except Exception as e:
                raise Exception(f"Ошибка чтения файла {file}: {e}")

        if not data:
            raise ValueError("В указанных файлах не найдено данных")

        return data

    @abstractmethod
    def generate(self, files):
        """Абстрактный метод для генерации отчета"""
        pass

    def display(self, data):
        """Отображение данных отчета в табличном формате"""
        if not data:
            print("Нет данных для отображения")
            return

        headers = list(data[0].keys())
        table_data = [[row[header] for header in headers] for row in data]
        print(tabulate(table_data, headers=headers, tablefmt="plain"))
