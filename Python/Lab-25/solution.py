import numpy as np

print("================================================")
print("        SCIENTIFIC DATA PROCESSING TOOL")
print("================================================")

n = int(input("\nHow many readings do you want to enter? "))

readings_list = []
for i in range(1, n + 1):
    readings_list.append(float(input(f"Enter reading {i}: ")))

readings = np.array(readings_list)
baseline = np.zeros(n)

print("\n--- Array Details ---")
print(f"Original Readings : {readings}")
print(f"Dimensions (ndim): {readings.ndim}")
print(f"Shape            : {readings.shape}")
print(f"Total Items (size): {readings.size}")
print(f"Data Type (dtype): {readings.dtype}")
print(f"Baseline (Zeros) : {baseline}")

print("\n--- Adjust Readings ---")
offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
multiplier = float(input("Enter multiplier value to scale (e.g., 1.5): "))

print("\n--- Adjusted Arrays ---")
print(f"After adding {offset}    : {readings + offset}")
print(f"After multiplying by {multiplier}: {readings * multiplier}")
print("================================================")


