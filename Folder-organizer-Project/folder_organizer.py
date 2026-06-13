import os
import shutil
import datetime
from datetime import datetime

def create_default_mapping():
    """
    Defines a comprehensive dictionary mapping folders to their extensions.
    This manages the file directory classifications.
    """
    return {
        "Documents": [
            ".pdf", ".docx", ".doc", ".txt", ".rtf", ".odt", 
            ".xlsx", ".xls", ".csv", ".pptx", ".ppt", ".key"
        ],
        "Images": [
            ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", 
            ".tiff", ".ico", ".webp", ".psd", ".ai"
        ],
        "Videos": [
            ".mp4", ".mkv", ".mov", ".avi", ".flv", ".wmv", 
            ".webm", ".mpeg", ".3gp"
        ],
        "Audio": [
            ".mp3", ".wav", ".aac", ".flac", ".ogg", ".wma", 
            ".m4a"
        ],
        "Zipped_Files": [
            ".zip", ".tar", ".gz", ".rar", ".7z", ".pkg", 
            ".deb", ".rpm"
        ],
        "Installers_and_Executables": [
            ".exe", ".msi", ".apk", ".dmg", ".bat", ".sh"
        ],
        "Code_Files": [
            ".py", ".java", ".c", ".cpp", ".html", ".css", 
            ".js", ".json", ".xml", ".php", ".r", ".sql"
        ]
    }

def resolve_duplicate_name(destination_folder, file_name):
    """
    Handles file name collisions. If 'photo.png' exists,
    it renames the incoming file to 'photo_1.png', 'photo_2.png', etc.
    """
    name, extension = os.path.splitext(file_name)
    counter = 1
    new_file_name = file_name
    new_destination_path = os.path.join(destination_folder, new_file_name)
    
    # Keep looping and incrementing counter until a unique name is found
    while os.path.exists(new_destination_path):
        new_file_name = f"{name}_{counter}{extension}"
        new_destination_path = os.path.join(destination_folder, new_file_name)
        counter += 1
        
    return new_destination_path, new_file_name

def write_to_log(log_file_path, message):
    """
    Demonstrates FILE HANDLING (Writing Mode).
    Appends execution details and history directly into a log text file.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_message = f"[{timestamp}] {message}\n"
    
    try:
        # Open file in 'append' mode so old logs aren't deleted
        with open(log_file_path, mode="a", encoding="utf-8") as log_file:
            log_file.write(formatted_message)
    except Exception as e:
        print(f"Critial Error writing to system log file: {e}")

def initialize_log_file(log_file_path):
    """
    Demonstrates FILE HANDLING (Writing Mode).
    Creates a brand new file session block when the script fires up.
    """
    border = "=" * 60 + "\n"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    header = f"{border}NEW FOLDER ORGANIZATION SESSION STARTED AT: {timestamp}\n{border}"
    
    try:
        with open(log_file_path, mode="a", encoding="utf-8") as log_file:
            log_file.write(header)
    except Exception as e:
        print(f"Could not initialize system log file: {e}")

def display_summary_report(stats, total_processed, ignored_count, failed_count):
    """
    Generates an aesthetic dashboard reporting layout directly inside 
    the command line interface terminal window.
    """
    print("\n" + "=" * 50)
    print("        DAILY DIRECTORY ORGANIZATION REPORT        ")
    print("=" * 50)
    print(f" Total Items Analyzed: {total_processed}")
    print(f" Successfully Sorted:  {sum(stats.values())}")
    print(f" Folders Ignored:     {ignored_count}")
    print(f" Processing Failures:  {failed_count}")
    print("-" * 50)
    print(" CATEGORY BREAKDOWN:")
    
    for folder, count in stats.items():
        if count > 0:
            # Create a simple visual bar chart using text blocks
            visual_bar = "■" * count
            print(f"  • {folder:<25} : {count} {visual_bar}")
            
    print("=" * 50)
    print("Detailed tracking details successfully written to 'organization_log.txt'\n")

def run_advanced_folder_organizer(target_dir):
    """
    The core driver system managing scanning, validation, category loops,
    directory creation, and file transfers.
    """
    print("\nInitializing Automation Script...")
    
    # Validate the directory target path string
    if not os.path.exists(target_dir):
        print(f"Error: The target directory directory '{target_dir}' does not exist.")
        return
        
    if not os.path.isdir(target_dir):
        print(f"Error: The path '{target_dir}' is a file, not an active folder directory.")
        return

    # Setup file handling log paths
    log_file_name = "organization_log.txt"
    log_file_path = os.path.join(target_dir, log_file_name)
    initialize_log_file(log_file_path)
    
    file_extensions_mapping = create_default_mapping()
    
    # Initialize trackers for analytics engine reporting
    tracking_statistics = {folder: 0 for folder in file_extensions_mapping.keys()}
    tracking_statistics["Others"] = 0
    
    total_items_scanned = 0
    folders_skipped_count = 0
    failed_operations_count = 0

    try:
        # Scan everything inside the target folder path
        directory_contents = os.listdir(target_dir)
    except Exception as error:
        print(f"Fatal Error reading contents of directory: {error}")
        write_to_log(log_file_path, f"CRITICAL: Failed to read target directory path framework. Error: {error}")
        return

    # Core Execution Loop
    for item in directory_contents:
        # Skip the tracking log file itself to avoid recursive loops
        if item == log_file_name:
            continue
            
        full_item_path = os.path.join(target_dir, item)
        total_items_scanned += 1

        # Check if item is a subdirectory folder
        if os.path.isdir(full_item_path):
            folders_skipped_count += 1
            write_to_log(log_file_path, f"IGNORED: '{item}' is a subdirectory folder entity.")
            continue

        # Extract file extension safely
        raw_name, file_extension = os.path.splitext(item)
        file_extension = file_extension.lower().strip()

        # Handle empty system/config extensions safely
        if file_extension == "":
            file_extension = ".unknown"

        was_file_sorted = False

        # Process standard dictionary mappings
        for destination_folder_name, matched_extensions in file_extensions_mapping.items():
            if file_extension in matched_extensions:
                try:
                    target_subfolder_path = os.path.join(target_dir, destination_folder_name)
                    
                    # File Directory Topic: Make directory if missing
                    if not os.path.exists(target_subfolder_path):
                        os.makedirs(target_subfolder_path)
                        write_to_log(log_file_path, f"DIRECTORY CREATED: Generated active folder location at '{target_subfolder_path}'")

                    # Handle duplicate naming conventions
                    final_destination_path, clean_name = resolve_duplicate_name(target_subfolder_path, item)
                    
                    if clean_name != item:
                        write_to_log(log_file_path, f"COLLISION: File renamed from '{item}' to '{clean_name}' to protect file integrity.")

                    # File Handling Topic: Move data safely
                    shutil.move(full_item_path, final_destination_path)
                    
                    tracking_statistics[destination_folder_name] += 1
                    write_to_log(log_file_path, f"SUCCESS: Relocated '{item}' into targeting location '{destination_folder_name}/'")
                    was_file_sorted = True
                    break
                    
                except Exception as file_error:
                    failed_operations_count += 1
                    print(f"Failed to process item: {item}. Review log file for detailed notes.")
                    write_to_log(log_file_path, f"FAILURE: Unable to transfer item '{item}'. Error detail: {file_error}")
                    was_file_sorted = True
                    break

        # If file extension didn't fit standard map, move to 'Others'
        if not was_file_sorted:
            try:
                misc_folder_path = os.path.join(target_dir, "Others")
                
                if not os.path.exists(misc_folder_path):
                    os.makedirs(misc_folder_path)
                    write_to_log(log_file_path, "DIRECTORY CREATED: Generated active folder location for unknown formats ('Others/')")

                final_destination_path, clean_name = resolve_duplicate_name(misc_folder_path, item)
                
                shutil.move(full_item_path, final_destination_path)
                tracking_statistics["Others"] += 1
                write_to_log(log_file_path, f"MISC SORT: Relocated unmapped item '{item}' safely into 'Others/' directory storage.")
                
            except Exception as misc_error:
                failed_operations_count += 1
                print(f"Failed to process unmapped item: {item}.")
                write_to_log(log_file_path, f"FAILURE: Unmapped routing failed for item '{item}'. Error detail: {misc_error}")

    # Mark completion in log file
    write_to_log(log_file_path, f"SESSION FINISHED. Scanned {total_items_scanned} items total.\n" + "-"*60 + "\n")
    
    # Display the final summary dashboard in the terminal
    display_summary_report(tracking_statistics, total_items_scanned, folders_skipped_count, failed_operations_count)


# --- EXECUTING THE SYSTEM SCRIPT ---
if __name__ == "__main__":
    # INSTRUCTIONS: Change the path configuration below to target a test folder location on your laptop!
    # Example for Windows laptop path structure: r"C:\Users\YourComputerName\Desktop\CleanTestFolder"
    # Example for Mac laptop path structure: "/Users/YourComputerName/Desktop/CleanTestFolder"
    
    my_target_workspace_directory = r"C:\Users\acer\Desktop\TextFolder"
    
    run_advanced_folder_organizer(my_target_workspace_directory)