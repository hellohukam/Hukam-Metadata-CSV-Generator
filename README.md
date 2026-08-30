# Hukam Metadata CSV Generator Pro

A standalone desktop utility to automatically generate bulk metadata CSV files for stock asset contributor workflows (Adobe Stock, Shutterstock, Freepik).

## Features
* **Recursive Scanning:** Scans target directories for `.jpg`, `.png`, `.svg`, `.eps`, and `.ai` files.
* **Smart Auto-Indexing:** Automatically numbers Base Titles for each file.
* **Tag Injection:** Adds customizable default tags and automatically appends the file extension as a keyword.
* **Standardized CSV Export:** Generates a ready-to-upload `stock_metadata.csv` matching industry standards.
* **Thread-Safe GUI:** Clean interface built with Tkinter, featuring a safe abort button.

## Usage
1. Open `HukamCSVGenerator.exe`.
2. Browse and select your root `Assets Directory`.
3. Configure the Base Title and Default Tags.
4. Click **GENERATE CSV**.
5. The `stock_metadata.csv` will be created inside the selected Assets Directory.
