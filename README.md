# Enterprise Database Management & Monitoring System

A Python and MySQL-based database management system that provides database operations, user access management, and an interactive monitoring dashboard.

## Features

- **Database Management:** MySQL database with relational tables, constraints and relationships.
- **CRUD Operations:** Insert, retrieve, update and delete employee records using Python.
- **Database Security:** User accounts, roles and permission management.
- **Database Monitoring:** Interactive dashboard built using Streamlit.
- **Server Monitoring:** Monitor MySQL uptime, active connections and query statistics.
- **Storage Monitoring:** View database and table-wise storage information.
- **Query Performance:** Display query execution statistics using MySQL Performance Schema.

## Technologies Used

- Python
- MySQL
- Streamlit
- Plotly
- Pandas
- MySQL Connector/Python

## Project Structure

```text
Enterprise-Database-Management-System/
├── config/
├── database/
├── operations/
├── monitoring/
├── backup/
├── reports/
├── sql/
├── screenshots/
├── main.py
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd Enterprise-Database-Management-System
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=enterprise_db
DB_PORT=3306
```

4. Create the MySQL database and execute the SQL scripts provided in the `sql/` directory.

5. Start the application:

```bash
python main.py
```

6. Launch the monitoring dashboard:

```bash
python -m streamlit run monitoring/dashboard.py
```

## Database Monitoring Dashboard

The dashboard provides database connectivity status, server uptime, active connections, storage usage and query performance statistics.

## Future Improvements

- Automated database backup and recovery.
- Scheduled database health checks.
- Advanced performance monitoring and reporting.

## Author

Nilakshi Kuldhar
