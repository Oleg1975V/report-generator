#!/usr/bin/env python3
import argparse
from report_generator.report_factory import ReportFactory


def main():
    # Парсинг аргументов командной строки
    parser = argparse.ArgumentParser(
        description="Генерация отчетов из данных сотрудников"
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Список CSV файлов для обработки",
    )
    parser.add_argument(
        "--report", nargs="+", required=True, help="Тип отчета и колонки"
    )

    args = parser.parse_args()

    # Проверка что передано достаточно аргументов для отчета
    if len(args.report) < 2:
        print(
            "Ошибка: Отчет должен включать тип отчета и хотя бы одну колонку"
        )
        return

    report_type = args.report[0]
    columns = args.report[1:]

    try:
        # Создание генератора отчета и вывод результатов
        report_generator = ReportFactory.create_report(report_type, columns)
        report_data = report_generator.generate(args.files)
        report_generator.display(report_data)
    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()
