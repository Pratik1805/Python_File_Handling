# File Operations in Python

This project demonstrates basic file handling operations in Python. It includes functions to read, write, and append content to files, with robust error handling for common issues like missing files or unexpected errors.

## Features

- **Read File**: Reads and displays the content of a specified file.
- **Write to File**: Allows the user to write content to a specified file, overwriting any existing content.
- **Append to File**: (Partially implemented) Will allow appending content to an existing file.

## Functions

1. **`read_file(file_name)`**  
   Reads the content of the specified file and prints it to the console.  
   - Handles `FileNotFoundError` if the file does not exist.  
   - Catches and displays any other exceptions.

2. **`write_to_file(file_name)`**  
   Prompts the user to input content and writes it to the specified file.  
   - Overwrites the file if it already exists.  
   - Handles `FileNotFoundError` and other exceptions.

3. **`append_to_file(file_name)`**  
   (Currently under development) Will allow appending content to an existing file.

## How to Use

1. Clone the repository or download the script.
2. Run the script using Python:
   ```bash
   python File_OPerations.py
   Call the desired function (read_file, write_to_file, or append_to_file) and provide the required file name as an argument.


Example Usage

    # Reading a file
    read_file("example.txt")

    # Writing to a file
    write_to_file("example.txt")

    # Appending to a file (future implementation)
    append_to_file("example.txt")


Error Handling
    * If the specified file does not exist, the script will notify the user with an appropriate error message.
    * Any unexpected errors are caught and displayed to ensure the program does not crash.

Requirements
    * Python 3.x
    * No additional libraries are required.

Notes
    * Ensure you have the necessary permissions to read/write files in the directory where the script is executed.
    * The append_to_file function is currently under development.

License
This project is open-source and available under the MIT License. ```