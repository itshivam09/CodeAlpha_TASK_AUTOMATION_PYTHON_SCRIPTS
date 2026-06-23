# Automated Image File Organizer

## Overview

Automated Image File Organizer is a Python-based task automation project that helps users organize image files efficiently. The script scans a source folder, identifies supported image formats, and automatically moves them to a destination folder.

The project demonstrates the use of Python's file handling capabilities, directory management, automation techniques, and exception handling to simplify repetitive file organization tasks.

## Features

* Automatically detects image files in a source folder
* Supports multiple image formats:

  * JPG
  * JPEG
  * PNG
  * WEBP
  * GIF
* Creates source and destination folders if required
* Checks for empty source folders
* Handles common errors using exception handling
* Displays the total number of files moved

## Technologies Used

* Python 3
* os module
* shutil module

## Project Structure

TASK_AUTOMATION_PYTHON_SCRIPTS/

├── main.py

├── SourceImages/

└── MovedImages/

## How It Works

1. The program checks whether the source folder exists.
2. If the folder does not exist, it creates it automatically.
3. The program verifies that the source folder contains files.
4. Supported image files are identified based on their extensions.
5. Matching files are moved to the destination folder.
6. A summary of moved files is displayed.

## Sample Output

TASK COMPLETED SUCCESSFULLY!!

Total image files moved: 5

## Learning Outcomes

* File and directory handling in Python
* Task automation using Python scripts
* Working with the os and shutil modules
* Exception handling and error management
* Building real-world automation projects

## Future Enhancements

* GUI using Tkinter
* File logging system
* Duplicate file detection
* Date-wise image organization
* Support for additional file formats
