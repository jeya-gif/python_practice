import os
import shutil

# Path of the folder to organize
FOLDER_PATH = r"D:\bezhominds\python basics\task5"


# File type categories
IMAGE_EXTENSIONS = ('.jpg', '.png')
DOCUMENT_EXTENSIONS = ('.pdf', '.docx', '.txt')
VIDEO_EXTENSIONS = ('.mp4')

# Loop through each item in the folder
for item in os.listdir(FOLDER_PATH):

    item_path = os.path.join(FOLDER_PATH, item)

    # Process only files (ignore folders)
    if os.path.isfile(item_path):

        # Get file extension
        _, extension = os.path.splitext(item)
        extension = extension.lower()

        # Decide destination folder
        if extension in IMAGE_EXTENSIONS:
            target_folder = "Images"

        elif extension in DOCUMENT_EXTENSIONS:
            target_folder = "Documents"

        elif extension in VIDEO_EXTENSIONS:
            target_folder = "Videos"

        else:
            continue  # Skip unknown file types

        # Create destination folder if it doesn't exist
        destination_path = os.path.join(FOLDER_PATH, target_folder)
        if not os.path.exists(destination_path):
            os.mkdir(destination_path)

        # Move file to the destination folder
        shutil.move(item_path, destination_path)

print("Files organized successfully!")
