import os

def createFile(filename):
    try:
        with open(filename, "x") as f:
            print(f"File '{filename}' has been created successfully!")
    except FileExistsError:
        print(f"File '{filename}' already exists!")
    except Exception as e:
        print(f"An error occurred: {e}")

def viewFiles():
    files = [f for f in os.listdir() if os.path.isfile(f)]
    if not files:
        print("No files found!")
    else:
        print("Files in current directory:")
        for file in files:
            print(file)

def deleteFile(filename):
    try:
        os.remove(filename)
        print(f"File '{filename}' has been deleted successfully!")
    except FileNotFoundError:
        print("File not found!")
    except Exception as e:
        print(f"An error occurred: {e}")

def readFile(filename):
    try:
        with open(filename, "r") as f:
            content = f.read()
            print(f"\nContent of '{filename}':\n{content}")
    except FileNotFoundError:
        print("File not found!")
    except Exception as e:
        print(f"An error occurred: {e}")

def editFile(filename):
    try:
        with open(filename, "a") as f:
            content = input("Enter content to add: ")
            f.write(content + "\n")
            print(f"Content added to '{filename}' successfully!")
    except FileNotFoundError:
        print("File not found!")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    while True:
        print("\nFILE MANAGEMENT APP")
        print("1. Create File")
        print("2. View all Files")
        print("3. Delete File")
        print("4. Read File")
        print("5. Edit File")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            filename = input("Enter the filename to create: ")
            createFile(filename)
        elif choice == "2":
            viewFiles()
        elif choice == "3":
            filename = input("Enter the filename to delete: ")
            deleteFile(filename)
        elif choice == "4":
            filename = input("Enter the filename to read: ")
            readFile(filename)
        elif choice == "5":
            filename = input("Enter the filename to edit: ")
            editFile(filename)
        elif choice == "6":
            print("<<--App Closed-->>")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()