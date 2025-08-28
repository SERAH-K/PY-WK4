def file_read_write():
    # Ask user for the filename
    filename = input("Enter the filename to read: ")

    try:
        # Try to open and read the file
        with open(filename, "r") as file:
            content = file.read()
            print("\n✅ File read successfully!\n")
    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename and try again.")
        return
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
        return
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")
        return

    # Modify the content (example: convert to uppercase)
    modified_content = content.upper()

    # Write to a new file
    new_filename = "modified_" + filename
    try:
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)
        print(f"✅ Modified content written to {new_filename}")
    except Exception as e:
        print(f"❌ Failed to write the file: {e}")


# Run the program
file_read_write()
