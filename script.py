import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
import getpass
from datetime import datetime


location = str(os.getcwd()) + "/employee_csv.csv"


def save_backup(df):
    backup_folder = "backup"
    os.makedirs(backup_folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = os.path.join(backup_folder, f"backup_{timestamp}.csv")
    df.to_csv(backup_file, index=False)
    print(f"Backup saved as {backup_file}\n")


def show_graph(x, y, title, graph_type="bar"):
    plt.figure(figsize=(10, 6))
    if graph_type == "bar":
        plt.bar(x, y, color='skyblue')
    elif graph_type == "line":
        plt.plot(x, y, marker='o', color='green')
    elif graph_type == "barh":
        plt.barh(x, y, color='orange')
    elif graph_type == "pie":
        plt.pie(y, labels=x, autopct='%1.1f%%', startangle=140)
    plt.title(title)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def get_graph_type():
    while True:
        print("-" * 50)
        print("\nSelect graph type:")
        print("-" * 50)
        print("1. Bar")
        print("2. Line")
        print("3. Horizontal Bar")
        print("4. Pie")
        print("-" * 50)
        graph_choice = input("Enter your choice (1-4): ")
        if graph_choice == '1':
            return "bar"
        elif graph_choice == '2':
            return "line"
        elif graph_choice == '3':
            return "barh"
        elif graph_choice == '4':
            return "pie"
        else:
            print("Invalid choice! Please select a valid graph type.")


def graph_menu(df):
    while True:
        print("-" * 50)
        print("\nGraph Menu:")
        print("-" * 50)
        print("1. Gender Graph (Bar/Pie)")
        print("2. Department Graph (Bar/Pie)")
        print("3. Salary Graph (Bar)")
        print("4. Custom Graph")
        print("5. Back")
        print("-" * 50)

        choice = input("Enter your choice: ")
        if choice == '1':
            counts = df['Sex'].value_counts()
            graph_type = input("Select graph type (1. Bar, 2. Pie): ")
            if graph_type == '1':
                show_graph(counts.index, counts.values, "Gender Graph", "bar")
            elif graph_type == '2':
                show_graph(counts.index, counts.values, "Gender Graph", "pie")
            else:
                print("Invalid graph type!")
        elif choice == '2':
            counts = df['Department'].value_counts()
            graph_type = input("Select graph type (1. Bar, 2. Pie): ")
            if graph_type == '1':
                show_graph(counts.index, counts.values, "Department Graph", "bar")
            elif graph_type == '2':
                show_graph(counts.index, counts.values, "Department Graph", "pie")
            else:
                print("Invalid graph type!")
        elif choice == '3':
            show_graph(df['Name'], df['Salary'], "Salary Analysis", "bar")
        elif choice == '4':
            x_col = input(f"Select column for X-axis ({', '.join(df.columns)}): ")
            y_col = input(f"Select column for Y-axis ({', '.join(df.columns)}): ")
            if x_col in df.columns and y_col in df.columns:
                print("Select graph type:")
                print("1. Bar\n2. Line\n3. Horizontal Bar\n4. Pie")
                graph_type_choice = input("Enter your choice (1-4): ")
                graph_type = {"1": "bar", "2": "line", "3": "barh", "4": "pie"}.get(graph_type_choice)
                if graph_type:
                    if graph_type == "pie" and not pd.api.types.is_numeric_dtype(df[y_col]):
                        print("Pie chart requires numeric data for Y-axis!")
                    else:
                        show_graph(df[x_col], df[y_col], f"{x_col} vs {y_col}", graph_type)
                else:
                    print("Invalid graph type!")
            else:
                print("Invalid column selection!")
        elif choice == '5':
            break
        else:
            print("Invalid choice!")


def data_analysis(df):
    while True:
        print("-" * 50)
        print("\nData Analysis Menu:")
        print("-" * 50)
        print("1. View All Records")
        print("2. Search Records")
        print("3. Add a Record")
        print("4. Modify a Record")
        print("5. Delete a Record")
        print("6. Export to Excel")
        print("7. Graph Options")
        print("8. Back")
        print("-" * 50)

        choice = input("Enter your choice: ")
        if choice == '1':
            print(df)
        elif choice == '2':
            column = input(f"Search by column ({', '.join(df.columns)}): ")
            if column in df.columns:
                value = input("Enter value to search: ")
                print(df[df[column].astype(str).str.contains(value, case=False)])
            else:
                print("Invalid column!")
        elif choice == '3':
            save_backup(df)
            row = {**{"S_NO": len(df) + 1},**{col: (float(value) if value.isdigit() else value) for col in df.columns[1:] for value in [input(f"Enter {col}: ")]}}
            pd.concat([df,pd.DataFrame([row])],ignore_index=True)
            df.to_csv(location, index=False)
            print("Record added successfully!")
        elif choice == '4':
            save_backup(df)
            index = int(input("Enter the record S.No. to modify: "))
            index-=1
            if 0 <= index < len(df):
                for col in df.columns[1:]:
                    value = input(f"Enter new value for {col} (leave blank to keep current): ")
                    if value:
                        df.at[index, col] = value
                df.to_csv(location, index=False)
                print("Record updated successfully!")
            else:
                print("Invalid index!")
        elif choice == '5':
            save_backup(df)
            index = int(input("Enter the record S.No. to Delete: "))
            index-=1
            if 0 <= index < len(df):
                df = df.drop(index).reset_index(drop=True)
                df.to_csv(location, index=False)
                print("Record deleted successfully!")
            else:
                print("Invalid index!")
        elif choice == '6':
            export_file = input("Enter the file name to export : ")
            export_file = export_file + ".xlsx"
            df.to_excel(export_file, index=False)
            print(f"Data exported to {export_file} successfully!")
        elif choice == '7':
            graph_menu(df)
        elif choice == '8':
            break
        else:
            print("Invalid choice!")


def main_menu():
    print("\nWelcome to Employee Management System\n")
    print("-" * 50)
    role = input("Enter your role (Admin/Viewer): ").strip().lower()
    if role == 'admin':
        password = getpass.getpass("Enter Admin Password: ")
        if password != "admin123":
            print("Incorrect password!")
            return
    elif role != 'viewer':
        print("Invalid role!")
        return

    try:
        df = pd.read_csv(location)
    except FileNotFoundError:
        print("Employee data file not found!")
        return

    if role == 'admin':
        data_analysis(df)
    else:
        print("-"*50,"\n")
        print(df)
        graph_menu(df)



main_menu()