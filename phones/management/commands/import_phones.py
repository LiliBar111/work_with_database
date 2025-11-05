import csv
from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):
    help = 'Импорт телефонов из CSV-файла в базу данных'

    def handle(self, *args, **options):
        # Путь к CSV-файлу (скорректируйте, если файл в другом месте, например, 'data/phones.csv')
        csv_file_path = 'phones.csv'

        try:
            with open(csv_file_path, newline='', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    # Создание объекта Phone
                    phone = Phone(
                        name=row['name'],
                        price=row['price'],
                        image=row['image'],
                        release_date=row['release_date'],  # Формат: YYYY-MM-DD
                        lte_exists=row['lte_exists'].lower() == 'true'  # Преобразование в boolean
                    )
                    phone.save()  # Slug генерируется автоматически
                    self.stdout.write(self.style.SUCCESS(f'Импортирован: {phone.name}'))

            self.stdout.write(self.style.SUCCESS('Импорт завершён успешно'))
        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(f'Файл {csv_file_path} не найден'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Ошибка импорта: {str(e)}'))
