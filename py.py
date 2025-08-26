def read_and_write_file():
    filename = input("Please enter the filename: ")

    try:
        with open(filename, 'r') as file:
            content = file.read()
            modified_content = content.upper()  # Modify the content (e.g., convert to uppercase)

        with open('modified_' + filename, 'w') as new_file:
            new_file.write(modified_content)

        print(f"Modified content has been written to modified_{filename}")

    except FileNotFoundError:
        print(f"Sorry, the file {filename} does not exist.")

    except PermissionError:
        print(f"Sorry, you do not have permission to read or write the file {filename}.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    read_and_write_file()
