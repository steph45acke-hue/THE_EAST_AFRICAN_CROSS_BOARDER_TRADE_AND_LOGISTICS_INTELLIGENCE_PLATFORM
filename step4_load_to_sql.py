import pandas as pd
from sqlalchemy import create_engine, text

print("--- STARTING STEP 4: SQL DATABASE LOADING ---")

# 1. Load the master dataset created in Step 3
df_master = pd.read_csv("data/master_trade_data.csv")
print(f"[LOADED] Master dataset loaded with {df_master.shape[0]} rows and {df_master.shape[1]} columns.")

# 2. Configure connection credentials
db_user = "root"
db_password = "stephen0111301468"  
db_host = "localhost"
db_database = "eac_logistics_db"

# 3. Connect to MySQL server (without selecting a database yet) to ensure it exists
root_engine = create_engine(f"mysql+mysqlconnector://{db_user}:{db_password}@{db_host}/")
with root_engine.begin() as conn:
    conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {db_database};"))
print(f"[SUCCESS] Database `{db_database}` verified/created.")

# 4. Now create the engine connected directly to our target database
engine = create_engine(f"mysql+mysqlconnector://{db_user}:{db_password}@{db_host}/{db_database}")

# 5. Push DataFrame directly to a SQL table named 'fact_shipments'
table_name = "fact_shipments"
with engine.begin() as connection:
    df_master.to_sql(table_name, con=connection, if_exists="replace", index=False)

print(f"[SUCCESS] Table `{table_name}` successfully created and populated in database `{db_database}`!")
print("--- STEP 4 COMPLETE ---")