import pandas as pd
from db import engine

def run_query(sql):
    return pd.read_sql(sql, engine)
