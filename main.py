import os

def create_folders_from_file(file_path, base_dir=None):
    if base_dir is None:
        base_dir = os.getcwd()

    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        return

    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    for line in lines:
        folder_name = line.strip()
        if not folder_name:
            continue 

        folder_path = os.path.join(base_dir, folder_name)

        try:
            os.makedirs(folder_path, exist_ok=True)
            print(f"✅ Created: {folder_path}")
        except Exception as e:
            print(f"⚠️ Failed to create {folder_path}: {e}")

if __name__ == "__main__":
    text_file = "folders.txt"  
    target_directory = r"D:\Drive\Perahera Drive"  
    create_folders_from_file(text_file, target_directory)
