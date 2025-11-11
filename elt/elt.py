##slow

# from sqlalchemy import create_engine
# import pandas as pd

# csv_file = "custom_1988_2020.csv"  
# user = "myuser"
# password = "Ch%40it%40ny%40gammaedge123"
# host = "localhost"
# port = "5432"
# db = "analytics_db"

# df_sample = pd.read_csv(csv_file, nrows=5)
# print(df_sample.head())

# engine = create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}")

# chunksize = 100000 

# for chunk in pd.read_csv(csv_file, chunksize=chunksize):
#     chunk.to_sql("customers_raw", engine, if_exists="append", index=False)
#     print("Loaded chunk")

# print("Raw data loaded into PostgreSQL (table: customers_raw)")


#fast:

import psycopg2
import time
from dotenv import load_dotenv
import os
from pathlib import Path

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

csv_file = "custom_1988_2020.csv"
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
db = os.getenv("DB_NAME")
table_name = "customers_raw"

print("Connecting to PostgreSQL...")
conn = psycopg2.connect(
    dbname=db,
    user=user,
    password=password,
    host=host,
    port=port
)
cur = conn.cursor()
print("Connected")


cur.execute(f"DROP TABLE IF EXISTS {table_name};")
conn.commit()

create_table_query = f"""
CREATE TABLE {table_name} (
    year INT,
    month INT,
    day INT,
    product_id INT,
    customer_id BIGINT,
    sales_amount NUMERIC,
    quantity INT,
    discount INT
);
"""
cur.execute(create_table_query)
conn.commit()
print("Table created")

start = time.time()
with open(csv_file, "r") as f:
    next(f)  
    print("Loading CSV into PostgreSQL")
    cur.copy_expert(f"COPY {table_name} FROM STDIN WITH CSV HEADER", f)
conn.commit()
end = time.time()

print(f"Data loaded successfully in {round(end - start, 2)} seconds")


cur.close()
conn.close()
print("Connection closed.")
