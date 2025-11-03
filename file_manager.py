#!/usr/bin/env python3
"""
file_manager.py

Implements file management tasks described in instructions.txt.
Interactive script: prompts the user for input. (Removed automatic --auto test mode.)
"""

import os
import sys
import shutil
from datetime import datetime, date

STUDENT_DIR_NAME = "StudentFiles"
LOG_FILENAME = "activity_log.txt"


def ensure_student_dir(base_dir):
    path = os.path.join(base_dir, STUDENT_DIR_NAME)
    try:
        if not os.path.exists(path):
            os.mkdir(path)
        abs_path = os.path.abspath(path)
        print(f"StudentFiles folder path: {abs_path}")
        return path
    except Exception as e:
        print(f"Failed to create or access '{STUDENT_DIR_NAME}': {e}")
        sys.exit(1)


def write_student_file(folder, names):
    today = date.today().isoformat()
    filename = f"records_{today}.txt"
    filepath = os.path.join(folder, filename)
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            for name in names:
                f.write(name.strip() + "\n")
        created_at = datetime.now()
        print(f"Successfully created {filename} at {created_at}")
        return filepath, filename, created_at
    except Exception as e:
        raise


def read_and_info(filepath):
    try:
        print("\nContents of the file:")
        with open(filepath, "r", encoding="utf-8") as f:
            contents = f.read()
        print(contents)

        size = os.path.getsize(filepath)
        mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
        print(f"Size: {size} bytes")
        print(f"Last modified: {mtime}")
    except Exception:
        raise


def backup_and_archive(folder, filename):
    try:
        src = os.path.join(folder, filename)
        # create a temporary backup in the same folder
        backup_name = f"backup_{filename}"
        backup_path = os.path.join(folder, backup_name)
        shutil.copy(src, backup_path)

        archive_dir = os.path.join(folder, "Archive")
        if not os.path.exists(archive_dir):
            os.mkdir(archive_dir)

        dest_path = os.path.join(archive_dir, backup_name)
        # if a file with same name exists in Archive, append timestamp to avoid collision
        if os.path.exists(dest_path):
            now_str = datetime.now().strftime("%Y%m%d%H%M%S")
            base, ext = os.path.splitext(backup_name)
            backup_name = f"{base}_{now_str}{ext}"
            dest_path = os.path.join(archive_dir, backup_name)

        moved_path = shutil.move(backup_path, dest_path)
        print(f"Backup moved to Archive: {os.path.basename(moved_path)}")

        archived_files = os.listdir(archive_dir)
        print("Files in Archive:")
        for f in archived_files:
            print(f)
        return True
    except Exception:
        raise


def append_log(folder, message):
    try:
        log_path = os.path.join(folder, LOG_FILENAME)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(log_path, "a", encoding="utf-8") as logf:
            logf.write(f"[{timestamp}] {message}\n")
    except Exception as e:
        print(f"Failed to write to log: {e}")


def prompt_delete(folder):
    try:
        # Gather files in root of StudentFiles (excluding Archive folder itself)
        root_files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]

        # Gather files in Archive (if exists)
        archive_dir = os.path.join(folder, "Archive")
        archive_files = []
        if os.path.exists(archive_dir) and os.path.isdir(archive_dir):
            archive_files = os.listdir(archive_dir)

        all_choices = []
        print("\nFiles available for deletion:")
        idx = 1
        for f in root_files:
            print(f"  {idx}. {f}")
            all_choices.append((f, "root"))
            idx += 1
        for f in archive_files:
            print(f"  {idx}. Archive/{f}")
            all_choices.append((f, "archive"))
            idx += 1

        if not all_choices:
            print("No files available to delete.")
            return

        resp = input("Would you like to delete one of the above files? (Yes/No): ")
        if resp.strip().lower() != "yes":
            print("No deletion performed.")
            return

        while True:
            choice = input(f"Enter the number (1-{len(all_choices)}) of the file to delete, or 0 to cancel: ")
            if not choice.isdigit():
                print("Please enter a valid number.")
                continue
            num = int(choice)
            if num == 0:
                print("Canceled.")
                return
            if 1 <= num <= len(all_choices):
                sel_name, sel_area = all_choices[num - 1]
                if sel_area == "root":
                    target_path = os.path.join(folder, sel_name)
                    display_name = sel_name
                else:
                    target_path = os.path.join(archive_dir, sel_name)
                    display_name = f"Archive/{sel_name}"

                confirm = input(f"Are you sure you want to delete '{display_name}'? (yes to confirm): ")
                if confirm.strip().lower() == "yes":
                    try:
                        os.remove(target_path)
                        append_log(folder, f"{display_name} deleted successfully.")
                        print(f"Deleted {display_name}")
                    except FileNotFoundError:
                        append_log(folder, f"Attempted to delete {display_name} but file not found.")
                        print("File not found; nothing deleted.")
                else:
                    print("Deletion not confirmed. No changes made.")
                break
            else:
                print("Number out of range; try again.")

        # Show remaining files (including Archive contents)
        print("\nRemaining files in StudentFiles:")
        for f in os.listdir(folder):
            print(f)

    except Exception as e:
        # Log any unexpected error and re-raise
        append_log(folder, f"Error during deletion prompt: {e}")
        raise


def main():
    base_dir = os.getcwd()
    # TASK 1: ensure directory
    student_folder = ensure_student_dir(base_dir)

    # TASK 2: create file
    try:
        print("Enter five student names:")
        names = []
        for i in range(5):
            names.append(input(f"Student {i+1}: "))

        filepath, filename, created_at = write_student_file(student_folder, names)

        # TASK 3: read and show file info
        read_and_info(filepath)

        # TASK 4: backup and archive
        backup_and_archive(student_folder, filename)

        # TASK 5: logging success (include creation time so created_at isn't unused)
        append_log(student_folder, f"{filename} created at {created_at.strftime('%Y-%m-%d %H:%M:%S')} and archived successfully.")

        # TASK 6: deletion prompt
        prompt_delete(student_folder)

    except Exception as e:
        # write error to log
        append_log(student_folder, f"Error: {e}")
        print(f"An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
