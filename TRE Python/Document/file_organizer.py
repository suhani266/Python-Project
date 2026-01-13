import os
import shutil

# -------- SETTINGS --------
# Path of the folder you want to organize
TARGET_DIR = r"C:\Users\sweet\OneDrive\Desktop\TRE Python\Images"

# File type categories
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Audio": [".mp3", ".wav"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Archives": [".zip", ".rar", ".7z"],
    "Others": []  # Everything else
}

# --------------------------


def organize_files():
    # Loop through each item in the directory
    for file_name in os.listdir(TARGET_DIR):
        file_path = os.path.join(TARGET_DIR, file_name)

        # Skip directories
        if os.path.isdir(file_path):
            continue

        # Extract file extension
        _, ext = os.path.splitext(file_name)
        ext = ext.lower()

        # Determine category folder
        moved = False
        for category, extensions in FILE_CATEGORIES.items():
            if ext in extensions:
                move_file(file_path, category)
                moved = True
                break

        # If extension doesn't match any category, put it in "Others"
        if not moved:
            move_file(file_path, "Others")

def move_file(file_path, category):
    folder_path = os.path.join(TARGET_DIR, category)

    # Create folder if it doesn't exist
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

    try:
        shutil.move(file_path, folder_path)
        print(f"Moved: {os.path.basename(file_path)} → {category}")
    except Exception as e:
        print(f"Error moving {file_path}: {e}")


if __name__ == "__main__":
    organize_files()
    print("\n✔ File organization complete.")