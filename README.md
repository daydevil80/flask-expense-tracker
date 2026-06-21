# Personal Expense Tracker

Personal Expense Tracker is a Flask web application for tracking income and expenses. It uses PostgreSQL for data storage and Docker Compose for running PostgreSQL and pgAdmin.

## Tech Stack

- Python
- Flask
- PostgreSQL
- pgAdmin
- Docker Compose
- HTML
- CSS

## Features

- Add income records
- Add expense records
- View all transactions in a table
- Search transactions by category
- Delete a transaction
- View total income, total expenses, and balance
- Store records in PostgreSQL

## Project Structure

```text
personal-expense-tracker/
  web_app.py
  db.py
  docker-compose.yml
  requirements.txt
  .env.example
  static/
    style.css
  templates/
    index.html
  sql/
    init.sql
```

## Setup

### 1. Create the environment file

```powershell
Copy-Item .env.example .env
```

### 2. Start PostgreSQL and pgAdmin

```powershell
docker compose up -d
```

### 3. Install Python packages

```powershell
pip install -r requirements.txt
```

### 4. Run the website

```powershell
python web_app.py
```

Open the website:

```text
http://127.0.0.1:5000
```

## pgAdmin

Open pgAdmin:

```text
http://localhost:5050
```

Login:

```text
Email: admin@example.com
Password: admin123
```

Register a new server:

```text
Name: Expense Tracker
Host: postgres
Port: 5432
Maintenance database: expense_tracker
Username: expense_user
Password: expense_password
```

The app connects from Windows using port `5433`. pgAdmin connects inside Docker using port `5432`.

## Future Improvements

- Add an update transaction feature
- Add monthly summaries
- Export transactions to CSV
- Add charts for spending by category
