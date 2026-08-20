import pandas as pd
import numpy as np
import os


# creating the folder data
os.makedirs("data",exist_ok=True)

print("---STEP 1A:GENERATING ENTERPRISE-SCALE TRADE DATA (5,000 ROWS)---")

#setting random seed so our data looks consistent

np.random.seed(42)
n_rows = 5000


#generating realistic attributes based on EAT corridors

shipment_ids = range(1001, 1001 + n_rows)
origins = np.random.choice(["Mombasa", "Dar es Salaam", "Nairobi"], size=n_rows, p=[0.5, 0.3, 0.2])
destinations = np.random.choice(["Kampala", "Kigali", "Juba", "Bujumbura", "Nairobi"], size=n_rows)
carriers = np.random.choice(["SwiftLogistics", "TransEast Hauliers", "RiftValley Cargo", "NileTransport", "CentralLine Express"], size=n_rows)

# Generate cargo weight (in KG), injecting 150 intentional NaN (missing) values to test our cleaning tools later!
weights = np.random.uniform(5000, 45000, size=n_rows)
missing_indices = np.random.choice(n_rows, size=150, replace=False)
weights[missing_indices] = np.nan

# Generate cargo value in USD (proportional to weight)
values = weights * np.random.uniform(3.5, 8.2, size=n_rows)

# Create raw shipments dataframe
df_ship_raw = pd.DataFrame({
    "ShipmentID": shipment_ids,
    "Origin": origins,
    "Destination": destinations,
    "Carrier": carriers,
    "Weight_KG": weights,
    "Value_USD": values
})

# Save as CSV (Simulating enterprise data lake raw storage)
df_ship_raw.to_csv("data/shipments.csv", index=False)


# 2. Generate corresponding customs log records
statuses = np.random.choice(["Cleared", "Delayed", "Inspected", "Exempt"], size=n_rows, p=[0.6, 0.25, 0.1, 0.05])
delay_hours = np.where(statuses == "Delayed", np.random.randint(24, 120, size=n_rows), np.random.randint(0, 8, size=n_rows))

df_cust_raw = pd.DataFrame({
    "ShipmentID": shipment_ids,
    "ClearanceStatus": statuses,
    "DelayHours": delay_hours
})

# Save as Excel
df_cust_raw.to_excel("data/customs_logs.xlsx", index=False)

print("5,000 enterprise rows generated and saved to the 'data' folder!\n")


print("--- STEP 1B: IMPORTING DATA USING YOUR CHEAT SHEET ---")

# 3. Ingesting CSV data (Cheat Sheet Item 01: pd.read_csv)
df_shipments = pd.read_csv("data/shipments.csv")

# 4. Ingesting Excel data (Cheat Sheet Item 02: pd.read_excel)
df_customs = pd.read_excel("data/customs_logs.xlsx")

print("Data successfully imported into Pandas DataFrames!")
print("\nFirst 5 rows of imported shipments:")
print(df_shipments.head()) # Cheat Sheet Item 03: head()