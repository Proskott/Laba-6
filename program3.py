import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

csv_file = "employees.csv"

try:
    df = pd.read_csv(csv_file)
    print("Ok")
except Exception:
    print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV.")
    exit()


def calculate_age(dob_str):
    dob = datetime.strptime(dob_str, "%Y-%m-%d")
    today = datetime.now()
    return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))

def get_age_category(age):
    if age < 18: return "younger_18"
    elif 18 <= age <= 45: return "18-45"
    elif 45 < age <= 70: return "45-70"
    else: return "older_70"

df['Вік'] = df['Дата народження'].apply(calculate_age)
df['Вікова категорія'] = df['Вік'].apply(get_age_category)


gender_counts = df['Стать'].value_counts()
print("\n--- Кількість за статтю ---")
print(gender_counts)

plt.figure(figsize=(7, 7))
gender_counts.plot(kind='pie', autopct='%1.1f%%', colors=['#66b3ff', '#ff9999'])
plt.title('Співвідношення статей')
plt.ylabel('')
plt.show()


age_counts = df['Вікова категорія'].value_counts()
print("\n--- Кількість за віковими категоріями ---")
print(age_counts)

plt.figure(figsize=(8, 5))
age_counts.plot(kind='bar', color='lightgreen')
plt.title('Розподіл за віковими категоріями')
plt.xlabel('Категорія')
plt.ylabel('Кількість')
plt.xticks(rotation=0)
plt.show()


gender_age_counts = df.groupby(['Вікова категорія', 'Стать']).size().unstack(fill_value=0)
print("\n--- Розподіл статі в кожній віковій категорії ---")
print(gender_age_counts)

gender_age_counts.plot(kind='bar', figsize=(10, 6), color=['#ff9999', '#66b3ff'])
plt.title('Розподіл статі всередині вікових категорій')
plt.xlabel('Вікова категорія')
plt.ylabel('Кількість')
plt.xticks(rotation=0)
plt.legend(title='Стать')
plt.show()