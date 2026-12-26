import pandas as pd

print("=" * 40)
print("        SALES DATA ANALYSIS")
print("=" * 40)

df = pd.read_csv("sales_data.csv")

print("\n--- 1. All Sales Transactions ---")
print(df.to_string(index=False))

print("\nDataset Shape:", df.shape)
print("First 5 Rows:")
print(df.head().to_string(index=False))

min_amt = float(input("\nEnter minimum amount to filter: "))

print("\n--- 2. Transactions with Amount >= " + format(min_amt, ".2f") + " ---")
filtered = df[df["Amount"] >= min_amt]
print(filtered.to_string(index=False))
print("Total Matching Records:", len(filtered))

city = input("\nEnter City name to filter: ")

print("\n--- 3. Transactions in '" + city + "' with Amount >= " + format(min_amt, ".2f") + " ---")
combined = df[(df["City"] == city) & (df["Amount"] >= min_amt)]
print(combined.to_string(index=False))
print("Total Matching Records:", len(combined))
print("=" * 40)
