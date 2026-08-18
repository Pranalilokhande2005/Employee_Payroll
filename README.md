# Employee Payroll Management System

## 📌 Project Overview

The **Employee Payroll Management System** is a backend application developed using **FastAPI, Python, and MySQL**.

The system manages employee information, salary details, bonuses, deductions, tax calculations, and payslip generation.

The main purpose of this project is to provide a simple and structured backend for managing employee payroll information.

---

## 🚀 Features

* Employee registration and management
* Store employee details
* Store employee salary information
* Manage monthly bonuses
* Manage salary deductions
* Calculate gross salary
* Calculate tax
* Calculate net salary
* Generate employee payslip information
* MySQL database integration
* REST API using FastAPI
* Interactive API documentation using Swagger UI

---

## 🛠️ Technologies Used

| Technology    | Purpose                         |
| ------------- | ------------------------------- |
| Python        | Backend programming             |
| FastAPI       | REST API framework              |
| SQLAlchemy    | Database ORM                    |
| MySQL         | Database                        |
| PyMySQL       | MySQL database driver           |
| Pydantic      | Data validation                 |
| Uvicorn       | Application server              |
| python-dotenv | Environment variable management |

---

## 📂 Project Structure

```text
employee_payroll/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── crud.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

### File Description

* `main.py` - Main FastAPI application and API routes
* `database.py` - MySQL database connection and SQLAlchemy configuration
* `models.py` - Database table models
* `schemas.py` - Pydantic request and response schemas
* `crud.py` - Database operations and payroll calculations
* `.env` - Database configuration
* `requirements.txt` - Python dependencies
* `README.md` - Project documentation

---

## 🗄️ Database

The project uses **MySQL** as the database.

### Create Database

Open MySQL:

```bash
mysql -u root -p
```

Then create the database:

```sql
CREATE DATABASE payroll_system;
```

Select the database:

```sql
USE payroll_system;
```

Create the employee table:

```sql
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    designation VARCHAR(100),
    join_date DATE,
    base_salary DECIMAL(10,2)
);
```

Create the salary details table:

```sql
CREATE TABLE salary_details (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT,
    bonus DECIMAL(10,2),
    deduction DECIMAL(10,2),
    month VARCHAR(20),
    year INT,
    FOREIGN KEY (employee_id)
        REFERENCES employees(id)
        ON DELETE CASCADE
);
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Pranalilokhande2005/Employee_Payroll.git
```

Move into the project:

```bash
cd Employee_Payroll
```

---

### 2. Create Virtual Environment

Windows:

```cmd
python -m venv venv
```

Activate it:

```cmd
venv\Scripts\activate
```

You should see:

```text
(venv)
```

before your command prompt.

---

### 3. Install Dependencies

```cmd
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the project root.

Example:

```env
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost/payroll_system
```

Replace `YOUR_PASSWORD` with your MySQL password.

### Important

Do not upload `.env` to GitHub because it may contain your database credentials.

The `.gitignore` file should contain:

```text
venv/
__pycache__/
*.pyc
.env
```

---

## ▶️ Running the Application

Activate the virtual environment:

```cmd
venv\Scripts\activate
```

Run the FastAPI server:

```cmd
uvicorn app.main:app --reload
```

The application will run at:

```text
http://127.0.0.1:8000
```

---

## 📚 API Documentation

FastAPI automatically provides interactive API documentation.

Open:

```text
http://127.0.0.1:8000/docs
```

You can use Swagger UI to test the APIs without requiring a separate frontend.

---

## 🔗 API Endpoints

### 1. Add Employee

```http
POST /employees/
```

Example request:

```json
{
    "name": "Rahul Sharma",
    "email": "rahul@gmail.com",
    "designation": "Software Engineer",
    "join_date": "2026-08-18",
    "base_salary": 50000
}
```

---

### 2. Add Salary Details

```http
POST /salary/
```

Example:

```json
{
    "employee_id": 1,
    "bonus": 5000,
    "deduction": 2000,
    "month": "August",
    "year": 2026
}
```

---

### 3. Generate Payslip

```http
GET /payslip/{emp_id}/{month}/{year}
```

Example:

```text
GET /payslip/1/August/2026
```

Example response:

```json
{
    "employee": "Rahul Sharma",
    "month": "August",
    "year": 2026,
    "gross_salary": 53000,
    "tax": 5300,
    "net_salary": 47700
}
```

---

## 💰 Payroll Calculation

The current system calculates salary using:

```text
Gross Salary = Base Salary + Bonus - Deduction
```

Tax is then calculated based on the current tax logic implemented in the backend.

Finally:

```text
Net Salary = Gross Salary - Tax
```

### Example

```text
Base Salary = ₹50,000
Bonus       = ₹5,000
Deduction   = ₹2,000

Gross Salary = ₹50,000 + ₹5,000 - ₹2,000
             = ₹53,000

Tax = ₹5,300

Net Salary = ₹53,000 - ₹5,300
           = ₹47,700
```

---

## 🧪 Testing

The APIs can be tested using:

* FastAPI Swagger UI
* Postman
* Thunder Client
* Any REST API client

Swagger:

```text
http://127.0.0.1:8000/docs
```

---

## 🔮 Future Improvements

The project can be extended with:

* Employee login and authentication
* Admin dashboard
* Employee dashboard
* Role-based access control
* Attendance management
* Leave management
* Salary components and allowances
* Professional tax calculation
* Provident Fund (PF) calculation
* Employee-specific tax slabs
* PDF payslip generation
* Monthly payroll reports
* Email payslip delivery
* React frontend
* Search and filtering
* Payroll history
* Deployment to cloud

---

## 👩‍💻 Author

**Pranali Lokhande**

Employee Payroll Management System
Built using Python, FastAPI, SQLAlchemy, and MySQL.
