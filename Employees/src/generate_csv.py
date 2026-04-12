import os
import csv
import random
from datetime import date
from faker import Faker

from utils.patronymics import male_patronymics, female_patronymics


fake = Faker('uk_UA')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_FILE = os.path.join(BASE_DIR, 'data', 'employees.csv')
RECORDS_COUNT = 500


def generate_gender():
    
    return 'Чоловіча' if random.random() < 0.6 else 'Жіноча'


def generate_birth_date():
    
    start_date = date(1946, 1, 1)
    end_date = date(2011, 12, 31)
    return fake.date_between(start_date=start_date, end_date=end_date)


def generate_patronymic(gender):
    if gender == 'Чоловіча':
        return random.choice(male_patronymics)
    else:
        return random.choice(female_patronymics)


def generate_row():
    gender = generate_gender()

    if gender == 'Чоловіча':
        first_name = fake.first_name_male()
        last_name = fake.last_name_male()
    else:
        first_name = fake.first_name_female()
        last_name = fake.last_name_female()

    return {
        'Прізвище': last_name,
        'Ім’я': first_name,
        'По батькові': generate_patronymic(gender),
        'Стать': gender,
        'Дата народження': generate_birth_date().strftime('%Y-%m-%d'),
        'Посада': fake.job(),
        'Місто проживання': fake.city(),
        'Адреса проживання': fake.address().replace('\n', ', '),
        'Телефон': fake.phone_number(),
        'Email': fake.email()
    }


def main():
    try:
        with open(OUTPUT_FILE, mode='w', newline='', encoding='utf-8') as file:
            fieldnames = [
                'Прізвище',
                'Ім’я',
                'По батькові',
                'Стать',
                'Дата народження',
                'Посада',
                'Місто проживання',
                'Адреса проживання',
                'Телефон',
                'Email'
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for _ in range(RECORDS_COUNT):
                writer.writerow(generate_row())

        print("Ok")

    except Exception as e:
        print("Помилка при створенні CSV:", e)


if __name__ == "__main__":
    main()