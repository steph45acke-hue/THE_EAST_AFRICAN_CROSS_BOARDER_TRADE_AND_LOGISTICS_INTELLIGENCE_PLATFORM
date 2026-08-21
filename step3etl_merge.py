import pandas as pd

print("--- STARTING STEP 3: MERGING & GROUPING ---")

# 1. Load our cleaned shipments data and the customs logs
df_shipments = pd.read_csv("data/shipments_cleaned.csv")
df_customs = pd.read_excel("data/customs_logs.xlsx")

# Ensure ShipmentID data types match perfectly for the merge
df_shipments["ShipmentID"] = df_shipments["ShipmentID"].astype(str)
df_customs["ShipmentID"] = df_customs["ShipmentID"].astype(str)

# 2. Merge datasets using pd.merge
# We join them on 'ShipmentID' so every shipment matches its customs clearance status
df_master = pd.merge(df_shipments, df_customs, on="ShipmentID", how="inner")
print(f"\n[SUCCESS] Master dataset created via merge! Total rows: {df_master.shape[0]}")

# 3. Advanced Grouping
# Insight 1: Which Destination has the highest average delay hours?
print("\n[INSIGHT 1] Average Customs Delay Hours by Destination:")
delay_by_destination = df_master.groupby("Destination")["DelayHours"].mean().reset_index()
print(delay_by_destination)

# Insight 2: Which Carrier moves the most total cargo weight?
print("\n[INSIGHT 2] Total Cargo Weight Handled by Each Carrier (KG):")
weight_by_carrier = df_master.groupby("Carrier")["Weight_KG"].sum().reset_index()
print(weight_by_carrier)

# 4. Save the master analytics table
df_master.to_csv("data/master_trade_data.csv", index=False)
print("\nMaster dataset successfully saved as 'data/master_trade_data.csv'!")
print("--- STEP 3 COMPLETE ---")