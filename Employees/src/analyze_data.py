import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_FILE = os.path.join(BASE_DIR, 'data', 'employees.csv')


def calculate_age(birth_date):
    today = datetime.today()
    return today.year - birth_date.year - (
        (today.month, today.day) < (birth_date.month, birth_date.day)
    )


def get_category(age):
    if age < 18:
        return "younger_18"
    elif age <= 45:
        return "18-45"
    elif age <= 70:
        return "45-70"
    else:
        return "older_70"


def main():
    try:
        df = pd.read_csv(CSV_FILE)
        print("Ok")
    except Exception:
        print("Помилка: CSV файл не знайдено або не відкривається")
        return

    
    df['Дата народження'] = pd.to_datetime(df['Дата народження'])
    df['Вік'] = df['Дата народження'].apply(calculate_age)
    df['Категорія'] = df['Вік'].apply(get_category)


    gender_counts = df['Стать'].value_counts()
    print("\nСтать:")
    print(gender_counts)

    gender_counts.plot(kind='bar', title='Кількість за статтю')
    plt.show()


    category_counts = df['Категорія'].value_counts()
    print("\nВікові категорії:")
    print(category_counts)

    category_counts.plot(kind='bar', title='Вікові категорії')
    plt.show()


    gender_category = df.groupby(['Категорія', 'Стать']).size().unstack()

    print("\nСтать + Вікова категорія:")
    print(gender_category)

    gender_category.plot(kind='bar', title='Стать по віковим категоріям')
    plt.show()


if __name__ == "__main__":
    main()