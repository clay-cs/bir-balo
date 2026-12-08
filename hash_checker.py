import hashlib
import argparse
from pathlib import Path


def hash_file(file_path, algorithm="sha256"):
    try:
        hasher = hashlib.new(algorithm)

        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                hasher.update(chunk)

        return hasher.hexdigest()

    except FileNotFoundError:
        print(f"[ERROR] File not found: {file_path}")
    except PermissionError:
        print(f"[ERROR] Permission denied: {file_path}")
    except OSError as error:
        print(f"[ERROR] Cannot read {file_path}: {error}")

    return None


def scan_directory(directory, algorithm="sha256"):
    directory = Path(directory)

    if not directory.exists():
        print(f"[ERROR] Directory does not exist: {directory}")
        return

    if not directory.is_dir():
        print(f"[ERROR] Not a directory: {directory}")
        return

    files = sorted(p for p in directory.rglob("*") if p.is_file())

    if not files:
        print("[INFO] No files found.")
        return

    print(f"\n[*] Directory: {directory}")
    print(f"[*] Algorithm: {algorithm.upper()}")
    print(f"[*] Files found: {len(files)}")
    print("=" * 70)

    for path in files:
        result = hash_file(path, algorithm)

        if result:
            print(f"[FILE] {path}")
            print(f"[HASH] {result}")
            print("-" * 70)

    print("[+] Scan completed!")


def main():
    parser = argparse.ArgumentParser(
        description="Python File Integrity Checker"
    )

    parser.add_argument(
        "-d", "--directory",
        default="test_folder"
    )

    parser.add_argument(
        "-a", "--algorithm",
        choices=["sha256", "sha1"],
        default="sha256"
    )

    args = parser.parse_args()
    scan_directory(args.directory, args.algorithm)


if __name__ == "__main__":
    main()
