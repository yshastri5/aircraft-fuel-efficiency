import os

# Base folder name
base_dir = "aircraft-fuel-efficiency"

# Subfolders inside the base directory
subfolders = [
    "data",             # raw datasets
    "notebooks",        # Jupyter notebooks
    "reports/figures",  # output plots/figures
    "src"               # helper scripts
]

# Create base directory
os.makedirs(base_dir, exist_ok=True)

# Create each subfolder
for sub in subfolders:
    os.makedirs(os.path.join(base_dir, sub), exist_ok=True)

print(f"✅ Project folder structure created at: {os.path.abspath(base_dir)}")