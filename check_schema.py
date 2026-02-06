import pandas as pd
from db import engine

# Get column information
df = pd.read_sql("SELECT column_name, data_type FROM information_schema.columns WHERE table_name = 'insurance';", engine)
print("Columns in 'insurance' table:")
print(df.to_string(index=False))

# Get sample data
print("\n\nSample data:")
sample = pd.read_sql("SELECT * FROM insurance LIMIT 5;", engine)
print(sample)
