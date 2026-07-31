# ==========================================================
#              FILE AUTOMATION SCRIPT
# ==========================================================
# Internship Task - Python
# Objective:
# Move all .jpg files from Source Folder
# to Destination Folder Automatically
# ==========================================================

import os
import shutil
from datetime import datetime


# ----------------------------------------------------------
# Display Program Title
# ----------------------------------------------------------
def show_title():
    print("=" * 55)
    print("           FILE AUTOMATION SCRIPT")
    print("=" * 55)
    print("Moves all .jpg files automatically")
    print("=" * 55)


# ----------------------------------------------------------
# Get Folder Paths
# ----------------------------------------------------------
def get_paths():
    source = input("\nEnter Source Folder Path      : ")
    destination = input("Enter Destination Folder Path : ")

    return source, destination


# ----------------------------------------------------------
# Check Source Folder
# ----------------------------------------------------------
def validate_source(source):

    if not os.path.exists(source):
        print("\nERROR : Source folder not found.")
        return False

    return True


# ----------------------------------------------------------
# Create Destination Folder
# ----------------------------------------------------------
def create_destination(destination):

    if not os.path.exists(destination):
        os.makedirs(destination)
        print("\nDestination folder created successfully.")
    else:
        print("\nDestination folder already exists.")


# ----------------------------------------------------------
# Move JPG Files
# ----------------------------------------------------------
def move_jpg_files(source, destination):

    moved = 0
    skipped = 0
    errors = 0

    report = []

    start_time = datetime.now()

    print("\nScanning Files...\n")

    files = os.listdir(source)

    if len(files) == 0:
        print("Source folder is empty.")
        return moved, skipped, errors, report, datetime.now() - start_time

    print(f"Total Files Found : {len(files)}")
    print("-" * 50)

    for file in files:

        source_path = os.path.join(source, file)

        if not os.path.isfile(source_path):
            continue

        if file.lower().endswith(".jpg"):

            try:

                destination_path = os.path.join(destination, file)

                shutil.move(source_path, destination_path)

                print(f"MOVED    : {file}")

                report.append(f"MOVED    : {file}")

                moved += 1

            except Exception as e:

                print(f"ERROR    : {file}")

                report.append(f"ERROR    : {file} ({e})")

                errors += 1

        else:

            print(f"SKIPPED  : {file}")

            report.append(f"SKIPPED  : {file}")

            skipped += 1

    time_taken = datetime.now() - start_time

    return moved, skipped, errors, report, time_taken


# ----------------------------------------------------------
# Save Report
# ----------------------------------------------------------
def save_report(report, moved, skipped, errors, time_taken):

    filename = "automation_report.txt"

    with open(filename, "w") as file:

        file.write("FILE AUTOMATION REPORT\n")
        file.write("=" * 40 + "\n")

        file.write(f"Date : {datetime.now()}\n\n")

        for item in report:
            file.write(item + "\n")

        file.write("\n")
        file.write("=" * 40 + "\n")
        file.write("SUMMARY\n")
        file.write("=" * 40 + "\n")
        file.write(f"Files Moved   : {moved}\n")
        file.write(f"Files Skipped : {skipped}\n")
        file.write(f"Errors        : {errors}\n")
        file.write(f"Time Taken    : {time_taken}\n")

    print("\nReport Saved Successfully.")
    print(f"Report File : {filename}")


# ----------------------------------------------------------
# Display Summary
# ----------------------------------------------------------
def display_summary(moved, skipped, errors, time_taken):

    print("\n" + "=" * 55)
    print("SUMMARY REPORT")
    print("=" * 55)

    print(f"Files Moved      : {moved}")
    print(f"Files Skipped    : {skipped}")
    print(f"Errors           : {errors}")
    print(f"Execution Time   : {time_taken}")

    print("=" * 55)


# ----------------------------------------------------------
# Main Function
# ----------------------------------------------------------
def main():

    show_title()

    source, destination = get_paths()

    if not validate_source(source):
        return

    create_destination(destination)

    moved, skipped, errors, report, time_taken = move_jpg_files(
        source,
        destination
    )

    display_summary(
        moved,
        skipped,
        errors,
        time_taken
    )

    save_report(
        report,
        moved,
        skipped,
        errors,
        time_taken
    )

    print("\nProgram Completed Successfully.")


# ----------------------------------------------------------
# Run Program
# ----------------------------------------------------------
if __name__ == "__main__":
    main()