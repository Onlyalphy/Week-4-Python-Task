# File Read & Write Challenge + Error Handling Lab

try:
    # Ask the user for the filename
    filename = input("Enter the filename to read: ").strip()

    # Try opening and reading the file
    with open(filename, "r", encoding="utf-8") as infile:
        content = infile.read()

    # Modify the content (example: convert to uppercase)
    modified_content = content.upper()

    # Write the modified content to a new file
    new_filename = "modified_" + filename
    with open(new_filename, "w", encoding="utf-8") as outfile:
        outfile.write(modified_content)

    print(f"Modified content saved to '{new_filename}'.")

except FileNotFoundError:
    print("Error: The file does not exist.")
except PermissionError:
    print("Error: Permission denied. Cannot read the file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
