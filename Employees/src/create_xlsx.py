import os
import pandas as pd
from datetime import datetime


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_FILE = os.path.join(BASE_DIR, 'data', 'employees.csv')
XLSX_FILE = os.path.join(BASE_DIR, 'data', 'employees.xlsx')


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

    except Exception:
        print("Помилка: CSV файл не знайдено або не відкривається")
        return

    try:
        
        df['Дата народження'] = pd.to_datetime(df['Дата народження'])

        
        df['Вік'] = df['Дата народження'].apply(calculate_age)

        
        df['Категорія'] = df['Вік'].apply(get_category)

        
        with pd.ExcelWriter(XLSX_FILE, engine='openpyxl') as writer:

            
            df.to_excel(writer, sheet_name='all', index=False)

            
            df[df['Категорія'] == 'younger_18'].to_excel(writer, sheet_name='younger_18', index=False)
            df[df['Категорія'] == '18-45'].to_excel(writer, sheet_name='18-45', index=False)
            df[df['Категорія'] == '45-70'].to_excel(writer, sheet_name='45-70', index=False)
            df[df['Категорія'] == 'older_70'].to_excel(writer, sheet_name='older_70', index=False)

        print("Ok")

    except Exception as e:
        print("Помилка при створенні XLSX:", e)


if __name__ == "__main__":
    main()