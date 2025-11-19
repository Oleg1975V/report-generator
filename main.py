#!/usr/bin/env python3
import argparse
import sys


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
            "Ошибка: Отчет должен включать тип отчета и хотя бы одну колонку",
            file=sys.stderr,
        )
        return 1

    report_type = args.report[0]
    columns = args.report[1:]

    try:
        from report_generator.report_factory import ReportFactory

        # Создание генератора отчета и вывод результатов
        report_generator = ReportFactory.create_report(report_type, columns)
        report_data = report_generator.generate(args.files)
        report_generator.display(report_data)
        return 0
    except Exception as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
