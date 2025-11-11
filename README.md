# Data Pipeline Project — ETL & ELT using PostgreSQL and Python

# Overview
This project demonstrates two core data engineering patterns:

- **ETL (Extract–Transform–Load):** Data is extracted from a CSV file, transformed using Python (Pandas), and then loaded into PostgreSQL.
- **ELT (Extract–Load–Transform):** Large datasets are first loaded into PostgreSQL, and then transformations are applied directly using SQL.

This dual setup highlights when and why to use each approach based on dataset size and complexity.


## Tech Stack
| Component | Tool |
|------------|------|
| Language | Python 3.11+ |
| Database | PostgreSQL 14 |
| Libraries | pandas, SQLAlchemy, psycopg2, python-dotenv |
| Environment | VS Code + virtualenv |
| Dataset | customers.csv (small) & custom_1988_2020.csv (large) |

# Create .env file:
DB_USER=myuser
DB_PASSWORD=YourPasswordHere
DB_HOST=localhost
DB_PORT=5432
DB_NAME=analytics_db
