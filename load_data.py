import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

load_dotenv()

def engine_for(db=None):
    url = URL.create("mysql+pymysql", username="root",
                     password=os.getenv("DB_PASSWORD"),
                     host="localhost", database=db)
    return create_engine(url)

if __name__ == "__main__":
    with engine_for().begin() as conn:
        conn.execute(text("CREATE DATABASE IF NOT EXISTS ab_test"))
    df = pd.read_csv("cookie_cats.csv")
    df.to_sql("cookie_cats", engine_for("ab_test"), if_exists="replace",
              index=False, chunksize=5000)
    print("Loaded", len(df))
