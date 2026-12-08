# Python File Integrity Checker

A Python-based file integrity checker using SHA-256 and SHA-1.

## Features

- SHA-256 file hashing
- Optional SHA-1 support
- Recursive directory scanning
- Binary file reading
- 4096-byte chunk processing
- Error handling for missing and unreadable files

## Requirements

- Python 3
- No external dependencies

## Usage

Run the checker:

```bash
python3 hash_checker.py
```

Choose a directory:

```bash
python3 hash_checker.py -d test_folder
```

Use SHA-1:

```bash
python3 hash_checker.py -a sha1
```

## Test File Integrity

1. Run the script and record a file's hash.
2. Change one character in the file.
3. Run the script again.
4. Compare the hash values.

Example:

```bash
echo "Hello World!" > test_folder/file1.txt
python3 hash_checker.py
```

Verify using Linux:

```bash
sha256sum test_folder/file1.txt
```

## What I Learned

- Cryptographic hashing
- SHA-256 and SHA-1
- Python hashlib
- Binary file handling
- File integrity verification
- Processing files in chunks

## Ethical and Legal Notice

This tool is intended for educational purposes and for monitoring files in directories that I own or have explicit permission to access.

Scanning or attacking systems and folders without ownership or authorization may be illegal.

Only use this tool on files and systems you own or have permission to test.

## Author

Abdulloh Qurbonov

Built as part of the SkillMe Weekly Cybersecurity Challenge.
