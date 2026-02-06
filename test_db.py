import pandas as pd
from db import engine

# Test connection by querying the database
try:
    # Get list of tables in the database
    df = pd.read_sql("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public';", engine)
    print("✅ Connection Successful!")
    print("\n📋 Tables in insurance_db:")
    print(df)
    
    # If you have an 'employees' table, uncomment below:
    # df_employees = pd.read_sql("SELECT * FROM employees LIMIT 5;", engine)
    # print("\n👥 Sample data from employees:")
    # print(df_employees)
    
except Exception as e:
    print("❌ Connection Failed!")
    print(f"Error: {e}")
