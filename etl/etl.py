import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv
from pathlib import Path

csv_file = "customers.csv"
df = pd.read_csv(csv_file)
print("Data Extracted:", df.shape)

df.drop_duplicates(subset='customer_id', inplace=True)

df['name'] = df['name'].fillna("Unknown")
df['email'] = df['email'].fillna("noemail@example.com")
df['country'] = df['country'].fillna("Unknown")
df['age'] = df['age'].fillna(df['age'].mean())

df['signup_date'] = pd.to_datetime(df['signup_date'], errors='coerce')

df['marketing_opt_in'] = df['marketing_opt_in'].astype(str).str.lower().isin(['true', '1', 'yes'])

df = df[(df['age'] >= 18) & (df['age'] <= 100)]

df['customer_category'] = df['age'].apply(lambda x: 'Senior' if x >= 60 else 'Adult' if x >= 30 else 'Youth')

print("Data Transformed:", df.shape)

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
db = os.getenv("DB_NAME")

engine = create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}")

df.to_sql("customers_clean", engine, if_exists="replace", index=False)

print("Data Loaded into PostgreSQL successfully")
