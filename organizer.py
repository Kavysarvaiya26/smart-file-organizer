from pathlib import Path
import shutil
from config import FILE_CATEGORIES


def get_category(file_path):
    extension = file_path.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"

def organize_folder(folder_path, preview=False):
    folder = Path(folder_path)

    if not folder.is_dir():
        print("Invalid folder path!")
        return

    count = 0

    for file in folder.iterdir():
        if file.is_file():
            category = get_category(file)

            destination = folder / category
            if not preview:
                destination.mkdir(exist_ok=True)

            target = destination / file.name

            i = 1
            while target.exists():
                target = destination / f"{file.stem}_{i}{file.suffix}"
                i += 1

            if not preview:
                shutil.move(str(file), str(target))
            print(f"{file.name} -> {category}")
            count += 1

    if preview:
        print(f"\nPreview: {count} files would be organized")
    else:
        print(f"\nTotal files organized: {count}")