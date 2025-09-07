import os


def read_file(file_name):
    try:
        file=open(file_name,'r')
        content=file.read()
        print("\n------ File Content -----\n")
        print(content)
        file.close()
    except FileNotFoundError:
        print(f"[Error]! the file '{file_name}' does not exist.")
    except Exception as e:
        print(f"[Error]! An error occurred: {e}")
    

def write_to_file(file_name):
    try:
        content=input("Enter the content to write to the file:\n")
        file=open(file_name,'w')
        file.write(content)
        print(f"Content written to '{file_name}' successfully.")
        file.close()
    except FileNotFoundError:
        print(f"[Error]! the file '{file_name}' does not exist.")
    except Exception as e:
        print(f"[Error]! An error occured: {e}")


def append_to_file(file_name):
    try:
        content=input("Enter the content to write to the file:\n")
        file=open(file_name,'w')
        file.write(content)
        print(f"Content written to '{file_name}' successfully.")
        file.close()
    except FileNotFoundError:
        print(f"[Error]! the file '{file_name}' does not exist.")
    except Exception as e:
        print(f"[Error]! An error occured: {e}")


def rename_file(file_name):
    try:
        new_name=input("Enter the new file name: ")
        os.rename(file_name,new_name)
        print(f"File renamed to '{new_name}' successfully.")    
    except FileNotFoundError:
        print(f"[Error]! the file '{file_name}' does not exist.")
    except Exception as e:
        print(f"[Error]! An error occured: {e}")

def delete_file(file_name):
    try:
        os.remove(file_name)
        print(f"File '{file_name}' deleted successfully.")
    except FileNotFoundError:
        print(f"[Error]! the file '{file_name}' does not exist.")
    except Exception as e:
        print(f"[Error]! An error occurred: {e}")


def main():
    while True:
        print("------ File Operations Menu ------")
        print("1. Read a file")
        print("2. Write to a file")
        print("3. Append to a file")
        print("4. Rename a file")
        print("5. Delete a file")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        match choice:
            case '1':
                file_name = input("Enter the file name to read: ")
                read_file(file_name)
                break
            case '2':
                file_name = input("Enter the file name to write: ")
                write_to_file(file_name)
                break
            case '3':
                file_name = input("Enter the file name to Append: ")
                append_to_file(file_name)
                break
            case '4':
                file_name = input("Enter the file name to rename: ")
                rename_file(file_name)
                break
            case '5':
                file_name = input("Enter the file name to delete: ")
                delete_file(file_name)
                break
            case '6':
                print("Exiting the program.")
                break
            case _:
                print("[Error]! Invalid choice! Please try again.")




if __name__=="__main__":
    main()