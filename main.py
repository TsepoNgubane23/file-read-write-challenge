

def read_file(filename):
    """
    Reads content from a file.
    Returns the content as a list of lines.
    """
    try:
        with open(filename, 'r') as file:
            lines = file.readlines()
        return lines
    except FileNotFoundError:
        print(f"⚠️ Error: The file '{filename}' does not exist.")
        return None
    except IOError:
        print(f"⚠️ Error: Cannot read the file '{filename}'.")
        return None


def write_file(filename, content):
    """
    Writes content to a new file.
    """
    try:
        with open(filename, 'w') as file:
            file.writelines(content)
        print(f"✅ Successfully wrote to '{filename}'")
    except IOError:
        print(f"⚠️ Error: Cannot write to the file '{filename}'.")


def modify_content(lines):
    """
    Modify the content of the file.
    Example modification: Convert all text to uppercase.
    """
    return [line.upper() for line in lines]


# --- Program Execution ---
if __name__ == "__main__":
    # Ask the user for input file
    input_file = input("Enter the filename to read: ")

    # Read the file content
    content = read_file(input_file)

    if content:
        # Modify the content
        modified_content = modify_content(content)

        # Ask the user for output filename
        output_file = input("Enter the filename to save modified content: ")

        # Write the modified content
        write_file(output_file, modified_content)
