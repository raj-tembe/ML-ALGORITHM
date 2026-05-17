import nbformat

path = "/home/toast/Storage/ML/ML-ALGORITHM/CNN/Binary_Classification_2D_CNN.ipynb"
print(f"Fixing notebook: {path}")
with open(path, "r", encoding="utf-8") as f:
    nb = nbformat.read(f, as_version=4)

# Remove widget metadata
if "widgets" in nb.metadata:
    del nb.metadata["widgets"]

with open(path, "w", encoding="utf-8") as f:
    nbformat.write(nb, f)

print(f"Fixed notebook saved: {path}")