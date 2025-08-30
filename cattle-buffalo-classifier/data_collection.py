import os

# Create dataset folder structure
def create_folders():
    folders = [
        "dataset/cattle/breed1",
        "dataset/cattle/breed2",
        "dataset/buffalo/breed1",
        "dataset/buffalo/breed2"
    ]
    
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"Created: {folder}")

if __name__ == "__main__":
    create_folders()
