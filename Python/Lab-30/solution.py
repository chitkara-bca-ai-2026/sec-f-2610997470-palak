import pandas as pd

print("=" * 40)
print("     STATISTICAL DATA ANALYSIS")
print("=" * 40)

df = pd.read_csv("campus_sales.csv")

print("\n--- Dataset ---")
print(df.to_string(index=False))

print("\n--- Numerical Column Statistics ---")
print("Units_Sold -> Mean:", format(df['Units_Sold'].mean(), ".2f"), "| Max:", df['Units_Sold'].max(), "| Min:", df['Units_Sold'].min())
print("Revenue -> Mean:", format(df['Revenue'].mean(), ".2f"), "| Max:", df['Revenue'].max(), "| Min:", df['Revenue'].min())

col = input("\nSelect column (Units_Sold / Revenue): ")

print("\n--- Summary for '" + col + "' ---")
print("Mean Value   :", format(df[col].mean(), ".2f"))
print("Maximum Value:", df[col].max())
print("Minimum Value:", df[col].min())

print("\n--- Record with Highest Value ---")
print(df.loc[df[col].idxmax()])

print("\n--- Record with Lowest Value ---")
print(df.loc[df[col].idxmin()])
print("=" * 40)
