# File Integrity Checker

A Python-based cybersecurity project that detects file modifications using SHA-256 hashing.

## Features

- SHA-256 file hashing
- Recursive folder scanning
- JSON-based baseline storage
- Detection of new, deleted and modified files
- Memory-efficient file hashing
- Tkinter graphical user interface
- Basic error handling

## Technologies Used

- Python
- Tkinter
- hashlib
- JSON
- OS module

## Requirements

- Python 3
- Tkinter

No external pip packages are required.

## How to Run

Clone the repository or download it as a ZIP file.

Open the project folder in a terminal and run:

`python main.py`

## How to Use

1. Select a folder.
2. Save the original baseline.
3. Modify a disposable test file.
4. Click Verify Integrity.
5. Review the scan results.

## Limitations

The application checks file contents against a saved baseline. It does not prevent modifications or provide real-time monitoring. The baseline must be kept trustworthy.

## Future Improvements

- Protected baseline storage
- Background scanning
- Exportable reports
- Scan history
- Improved user interface
