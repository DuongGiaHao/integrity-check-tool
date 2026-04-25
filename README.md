# Log Integrity Check Tool

## Overview
This project is a simple command-line tool used to verify the integrity of log files.  
It uses the SHA-256 hashing algorithm to detect any unauthorized changes.

The tool helps improve security by ensuring that log files have not been modified or tampered with.

---

## Features
- Initialize and store file hashes
- Check file integrity
- Detect modified or new files
- Update stored hashes manually
- Works with both single files and directories

---

## Technologies Used
- Python
- SHA-256 (hashlib)
- JSON for storage

---

## How It Works
Each file is converted into a hash value using SHA-256.  
If the file changes, the hash will also change.

The system compares current hashes with stored hashes to detect modifications.

---

## Usage

### Initialize hashes
```bash
python main.py init logs/
