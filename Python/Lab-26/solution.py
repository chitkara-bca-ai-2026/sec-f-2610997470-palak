import numpy as np

print("========================================")
print("    IMAGE DATA PROCESSING TOOL")
print("========================================")
print()

pixels = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160])
image = pixels.reshape(4, 4)

print("--- 1. Original 4x4 Pixel Grid ---")
print(image)
print(f"Shape     : {image.shape}")
print(f"Dimensions: {image.ndim}")
print()

print("--- 2. Pixel Indexing ---")
print(f"Top-left pixel [0, 0]   : {image[0, 0]}")
print(f"Bottom-right pixel [-1, -1]: {image[-1, -1]}")

row = int(input("Enter row index (0-3) to inspect: "))
col = int(input("Enter column index (0-3) to inspect: "))

if row >= 0 and row <= 3 and col >= 0 and col <= 3:
    print(f"Pixel at ({row}, {col}) = {image[row, col]}")
else:
    print("Invalid index! Row and column must be between 0 and 3.")
print()

print("--- 3. Slicing & Cropping ---")
col_index = int(input("Enter column index (0-3) to extract full column: "))

if col_index >= 0 and col_index <= 3:
    print(f"Column {col_index} pixels: {image[:, col_index]}")
else:
    print("Invalid column index!")
print()

print("Cropped Top-Left 2x2 Region:")
crop = image[0:2, 0:2].copy()
print(crop)

brightness = int(input("Enter brightness value to add to cropped patch (e.g., 25): "))
brightened = crop + brightness

print("Brightened Crop:")
print(brightened)
print(f"Original Image Top-Left [0, 0] Still Unchanged: {image[0, 0]}")
print()

print("--- 4. Reshaping & Orientation ---")
reshaped = image.reshape(2, 8)
print("Reshaped (2x8):")
print(reshaped)

print("Transposed (.T):")
print(image.T)

flattened = image.flatten()
print(f"Flattened Back to 1D: {flattened}")
print(f"Flattened Shape     : {flattened.shape}")
print("========================================")


