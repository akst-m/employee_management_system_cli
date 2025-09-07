import pandas as pd
import random

DEPARTMENTS = ["Sales", "Management", "HR", "Accounts"]
CITIES = ["jaipur", "tonk", "ajmer", "amer"]
NAMES = [
    "Rajdeep", "Himanshu", "Hardik", "Richa", "Raman", "Sakshi", "Tanisha", "Lakshay", 
    "Minakshi", "Ramakant", "Pooja", "Pankaj", "Ankit", "Shivani", "Shivandra", "Nischay", 
    "Khushi", "Shivangi", "Prakhar", "Tanya", "Arun", "Payal", "Bhavya", "Bhavna", "Bharti", 
    "Aman", "Muskan", "Praveen", "Trupti", "Vaibhav"
]
GENDERS = ["M", "F"]


def generate_random_employee_data(num_rows):
    data = {
        "S_NO": [i + 1 for i in range(num_rows)],
        "Name": [random.choice(NAMES) for _ in range(num_rows)],
        "Age": [random.randint(21, 30) for _ in range(num_rows)],
        "Sex": [random.choice(GENDERS) for _ in range(num_rows)],
        "Department": [random.choice(DEPARTMENTS) for _ in range(num_rows)],
        "Address": [random.choice(CITIES) for _ in range(num_rows)],
        "Salary": [random.randint(20000, 40000) for _ in range(num_rows)],
        "Year_Of_Joining": [random.randint(2020, 2024) for _ in range(num_rows)],
    }
    return pd.DataFrame(data)

num_rows = 100
employee_data = generate_random_employee_data(num_rows)


output_file = "employee_data.csv"
employee_data.to_csv(output_file, index=False)

print(f"Random employee data {num_rows} -> '{output_file}'")