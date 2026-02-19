import pandas as pd
from datetime import datetime

csv_file = "employees.csv"
xlsx_file = "employees.xlsx"


try:
    df = pd.read_csv(csv_file)
except Exception:
    print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV.")
    exit()


def calculate_age(dob_str):
    dob = datetime.strptime(dob_str, "%Y-%m-%d")
    today = datetime.now()
    return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))


df['Вік'] = df['Дата народження'].apply(calculate_age)


younger_18 = df[df['Вік'] < 18]
age_18_45 = df[(df['Вік'] >= 18) & (df['Вік'] <= 45)]
age_45_70 = df[(df['Вік'] > 45) & (df['Вік'] <= 70)]
older_70 = df[df['Вік'] > 70]


try:
    with pd.ExcelWriter(xlsx_file, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name="all", index=False)
        younger_18.to_excel(writer, sheet_name="younger_18", index=False)
        age_18_45.to_excel(writer, sheet_name="18-45", index=False)
        age_45_70.to_excel(writer, sheet_name="45-70", index=False)
        older_70.to_excel(writer, sheet_name="older_70", index=False)
    print("Ok")
except Exception:
    print("Повідомлення про неможливість створення XLSX файлу.")