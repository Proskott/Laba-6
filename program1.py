import csv
import random
from faker import Faker
from datetime import datetime


fake = Faker(locale='uk_UA')


patronymics_male = [
    "Олександрович", "Іванович", "Петрович", "Сергійович", "Миколайович", 
    "Володимирович", "Михайлович", "Дмитрович", "Васильович", "Вікторович", 
    "Анатолійович", "Юрійович", "Андрійович", "Євгенович", "Максимович", 
    "Олегович", "Романович", "Богданович", "Тарасович", "Ярославович"
]

patronymics_female = [
    "Олександрівна", "Іванівна", "Петрівна", "Сергіївна", "Миколаївна", 
    "Володимирівна", "Михайлівна", "Дмитрівна", "Василівна", "Вікторівна", 
    "Анатоліївна", "Юріївна", "Андріївна", "Євгенівна", "Максимівна", 
    "Олегівна", "Романівна", "Богданівна", "Тарасівна", "Ярославівна"
]

records = []


for _ in range(200):
    records.append({
        "Прізвище": fake.last_name_female(),
        "Ім’я": fake.first_name_female(),
        "По батькові": random.choice(patronymics_female),
        "Стать": "Жіноча",
        "Дата народження": fake.date_between_dates(date_start=datetime(1938, 1, 1), date_end=datetime(2008, 12, 31)).strftime("%Y-%m-%d"),
        "Посада": fake.job(),
        "Місто": fake.city(),
        "Телефон": fake.phone_number(),
        "Email": fake.email()
    })


for _ in range(300):
    records.append({
        "Прізвище": fake.last_name_male(),
        "Ім’я": fake.first_name_male(),
        "По батькові": random.choice(patronymics_male),
        "Стать": "Чоловіча",
        "Дата народження": fake.date_between_dates(date_start=datetime(1938, 1, 1), date_end=datetime(2008, 12, 31)).strftime("%Y-%m-%d"),
        "Посада": fake.job(),
        "Місто": fake.city(),
        "Телефон": fake.phone_number(),
        "Email": fake.email()
    })


random.shuffle(records)


with open("employees.csv", "w", encoding="utf-8", newline="") as file:
    fieldnames = records[0].keys()
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records)

print("Файл employees.csv успішно згенеровано!")