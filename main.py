import os
import shutil

source_folder = "SourceImages"
destination_folder = "MovedImages"

image_extensions = (".jpg", ".jpeg", ".png", ".webp", ".gif")

try:
    if not os.path.exists(source_folder):
        os.makedirs(source_folder)
        print(f"'{source_folder}' folder created.")
        print("Please put image files inside it and run again.")
        exit()

    if not os.listdir(source_folder):
        print("SourceImages folder is empty.")
        print("Please add image files and run again.")
        exit()

    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    move_count = 0

    for file in os.listdir(source_folder):

        if file.lower().endswith(image_extensions):

            source_path = os.path.join(source_folder, file)
            destination_path = os.path.join(destination_folder, file)

            shutil.move(source_path, destination_path)

            print(f"Moved: {file}")
            
            move_count += 1

    print("TASK COMPLETED SUCCESSFULLY!!")
    print("Total image files moved:", move_count)

except FileNotFoundError:
    print("Error: Source folder not found.")

except PermissionError:
    print("Error: Permission denied while accessing files.")

except Exception as e:
    print("An unexpected error occurred:")
    print(e)