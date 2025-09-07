# Employee Management System (CLI)
A comprehensive, command-line interface (CLI) application built with Python for managing employee data. This tool provides full CRUD (Create, Read, Update, Delete) functionality, data visualization, and data export capabilities, all powered by the popular Pandas and Matplotlib libraries.

This project was developed as a foundational exercise in data handling, user interface design, and practical Python scripting.


## Features
Role-Based Access: Secure admin access with a password to modify data, and a viewer mode for read-only access.

Full CRUD Functionality:

**Create**: Add new employee records to the system.

**Read**: View all records or search for specific employees by any attribute.

**Update**: Modify existing employee records.

**Delete**: Remove employee records from the system.

**Data Visualization**: Dynamically generate graphs using Matplotlib to analyze data, including:

Gender distribution (Bar or Pie chart).

Employee count by department (Bar or Pie chart).

Salary analysis across employees.

Custom graph creation by selecting any two columns for the X and Y axes.

Data Export: Export the entire employee dataset to an Excel (.xlsx) file.

Automated Backups: Automatically creates a timestamped CSV backup of the data before any modification (add, update, or delete) to prevent accidental data loss.

## Technologies Used
Language: Python 3

Libraries:

**Pandas**: For all data manipulation, including reading/writing CSVs and data structuring.

**Matplotlib**: For creating and displaying all data visualizations.

**NumPy**: Core dependency for Pandas and Matplotlib.

**openpyxl**: Required by Pandas to handle Excel file exports.

## Setup and Installation
Follow these steps to get the project running on your local machine.

### 1. Prerequisites

Make sure you have Python 3 installed on your system. You can download it from python.org.

### 2. Clone the Repository

git clone [https://github.com/](https://github.com/)akst-m/employee_management_system_cli.git
cd employee_management_system_cli

### 3. Create a Virtual Environment (Recommended)

A virtual environment keeps your project dependencies isolated.

For Windows
python -m venv venv
venv\Scripts\activate

For macOS/Linux
python3 -m venv venv
source venv/bin/activate

### 4. Install Dependencies

The requirements.txt file lists all the necessary Python packages.

pip install -r requirements.txt

### 5. Prepare the Data File

The program requires an employee_csv.csv file in the same directory to run. To create the file run dataset_genrator_5000.py .



#**# How to Run
Navigate to the project directory in your terminal.

Ensure your virtual environment is activated.

Run the main script:

python script.py

Follow the on-screen prompts to log in and navigate the menus.

Role: admin or viewer

Admin Password: admin123