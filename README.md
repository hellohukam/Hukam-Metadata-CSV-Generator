# Hukam Metadata CSV Generator Pro

[![GitHub Release](https://img.shields.io/github/v/release/hellohukam/Hukam-Metadata-CSV-Generator?color=e67e22&logo=github)](https://github.com/hellohukam/Hukam-Metadata-CSV-Generator/releases)
[![Platform](https://img.shields.io/badge/platform-Windows%20x64-blue.svg)](https://github.com/hellohukam/Hukam-Metadata-CSV-Generator/releases)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A high-productivity standalone Windows desktop tool designed for stock contributors, photographers, and digital artists to generate standardized, upload-ready metadata CSVs for major stock agencies (Adobe Stock, Freepik, Shutterstock, Vecteezy, etc.).

---

## Key Features

- **Recursive Directory Scanning**: Scans nested folders for popular image and vector formats (`.jpg`, `.jpeg`, `.png`, `.svg`, `.eps`, `.ai`).
- **Smart Auto-Indexing**: Automatically prefixes and indexes Base Titles across all discovered files in chronological/alphabetical sequence.
- **Dynamic Tag & Keyword Injection**: Injects customizable default tags, generates clean comma-separated keywords, and automatically includes file extensions as search metadata.
- **Stock Agency Standardized CSVs**: Produces RFC 4180 compliant `stock_metadata.csv` files formatted directly for batch stock uploads.
- **Thread-Safe Modern GUI**: Built with Tkinter featuring real-time processing log, progress bar, and instant stop button.
- **Zero Runtime Dependencies**: Fully packaged Windows `.exe` executable — no Python or external libraries required.

---

## Quick Start (Pre-built Binary)

1. Download `HukamCSVGenerator.exe` from the [Releases](https://github.com/hellohukam/Hukam-Metadata-CSV-Generator/releases) page.
2. Run `HukamCSVGenerator.exe`.
3. Select your root **Assets Directory**.
4. Set your desired **Base Title** and comma-separated **Default Tags**.
5. Click **GENERATE CSV**.
6. The generated `stock_metadata.csv` will be saved directly inside your selected assets directory.

---

## Running from Source

### Prerequisites
- Python 3.10+

### Installation

```bash
# Clone the repository
git clone https://github.com/hellohukam/Hukam-Metadata-CSV-Generator.git
cd Hukam-Metadata-CSV-Generator

# Install build dependencies
pip install pyinstaller
```

### Run Application
```bash
python src/main.py
```

---

## Building Standalone Executable

To compile into a standalone Windows `.exe`:

```bash
pyinstaller HukamCSVGenerator.spec
```

The resulting executable will be created in the `dist/` folder.

---

## Technical Stack

- **GUI Framework**: Tkinter / TTK
- **File System & CSV**: Python `pathlib`, `csv`
- **Packaging**: PyInstaller

---

## License & Author

Developed and maintained by [hellohukam](https://github.com/hellohukam). Released under the MIT License.
