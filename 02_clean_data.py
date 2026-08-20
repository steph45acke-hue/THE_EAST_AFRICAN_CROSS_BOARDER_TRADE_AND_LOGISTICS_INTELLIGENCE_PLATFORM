import pandas as pd
print("--- STARTING DATA INSPECTION AND CLEANING ---")

#loading our dataset

df_shipments = pd.read_csv("data/shipments.csv")
print("Raw shipments data successfully loaded.")

#2.structural inspection
print("\n[INFO] 1.Dataset Shape (Rows,Columns):")
print(df_shipments.shape)

print("\n[INFO] 2.column data types and non-null counts:")
print(df_shipments.info())

print("\n[SUMMARY] 3.statistical summary of Numerical Columns:")
print(df_shipments.describe())

#3.checking for missing values
print("\n[CHECK] 4.Counting Missing Values per Column:")
print(df_shipments.isnull().sum())

#4.Data cleaning and transformations
#A.fixing weights using median value
median_weight = df_shipments["Weight_KG"].median()
df_shipments["Weight_KG"] = df_shipments["Weight_KG"].fillna(median_weight)

#B.cast ShipmentID properly into a string (text) format
df_shipments["ShipmentID"] = df_shipments["ShipmentID"].astype(str)

print("\n[SUCCESS] 5 .Missing values after cleaning")
print(df_shipments["Weight_KG"].isnull().sum())

#5.save the cleaned dataset 
df_shipments.to_csv("data/shipments_cleaned.csv",index=False)
print("\nCleaned dataset successfully saved as 'data/shipments_cleaned.csv'!")
print("--- STEP 2 COMPLETE ---")









