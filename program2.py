# File Read & Write Challenge + Error Handling Lab (with auto-create)

try:
    # Ask the user for the filename
    filename = input("Enter the filename to read: ").strip()

    # Try opening the file, if it doesn't exist, create it
    try:
        with open(filename, "r", encoding="utf-8") as infile:
            content = infile.read()
    except FileNotFoundError:
        print(f"File '{filename}' not found. Creating it with sample text...")
        with open(filename, "w", encoding="utf-8") as infile:
            infile.write("Hello, World!\nThis is a sample file.\n")
        with open(filename, "r", encoding="utf-8") as infile:
            content = infile.read()

    # Modify the content (example: convert to uppercase)
    modified_content = content.upper()

    # Write the modified content to a new file
    new_filename = "modified_" + filename
    with open(new_filename, "w", encoding="utf-8") as outfile:
        outfile.write(modified_content)

    print(f"Modified content saved to '{new_filename}'.")

except PermissionError:
    print("Error: Permission denied. Cannot read or write the file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
