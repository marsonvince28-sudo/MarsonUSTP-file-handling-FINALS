def write_note():
    message = input("ENTER A SHORT NOTE: ").strip()
    
    with open("notes.txt", "w") as file:
        file.write(message + "\n")
    
    print("\n NOTE SAVED SUCCESSFULLY!")


def read_notes():
    try:
        with open("notes.txt", "r") as file:
            content = file.read()
            print("\n File Content:")
            print(content if content else "(NO CONTENT)")
    except FileNotFoundError:
        print("\n FILE NOT FOUND!")


def append_note():
    new_message = input("\nENTER ANOTHER NOTE: ").strip()
    
    with open("notes.txt", "a") as file:
        file.write(new_message + "\n")
    
    print("\n NOTE ADDED SUCCESSFULLY!")


def main():
    try:
        
        write_note()

   
        read_notes()

        
        append_note()

        
        read_notes()

    except Exception as e:
        print("\n An error occurred:", e)



main()