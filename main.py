import os
import shutil

DOWNLOADS = os.path.join(os.path.expanduser("~"), "Downloads")

FILE_TYPES = {
    "Images": [".png", ".jpg", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"]
}


def get_folder(extension):
    for folder, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return folder
    return "Others"


def move_file(file, dest_folder):
    dest_path = os.path.join(DOWNLOADS, dest_folder)
    os.makedirs(dest_path, exist_ok=True)

    src = os.path.join(DOWNLOADS, file)
    dest = os.path.join(dest_path, file)

    base, ext = os.path.splitext(file)
    counter = 1
    while os.path.exists(dest):
        dest = os.path.join(dest_path, f"{base}_{counter}{ext}")
        counter += 1

    shutil.move(src, dest)
    print(f"Moved: {file} → {dest_folder}")


def clean_downloads():
    for file in os.listdir(DOWNLOADS):
        file_path = os.path.join(DOWNLOADS, file)

        if os.path.isdir(file_path):
            continue

        ext = os.path.splitext(file)[1]
        folder = get_folder(ext)

        move_file(file, folder)


if __name__ == "__main__":
    print("Cleaning Downloads... 🚀")
    clean_downloads()
    print("Done ✅")