contacts = {}

def main():
    print("Welcome to the assistant bot!")
    while True:
        # Get input data
        user_input = input("Enter a command: ")
        # Parse input data
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            if not contacts:
                print("No contacts found.")
                continue
            print(contacts)
        else:
            print("Invalid command.")

def add_contact(args, contacts):
    try: 
        name, phone = args
    except ValueError:
        return "Invalid command. Use 'add <name> <phone>'"
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    try:
        name, phone = args
    except ValueError:
        return "Invalid command. Use 'change <name> <phone>'"
    try:
        contacts[name] = phone
    except KeyError:
        return "Contact with name '{name}' was not found."
    return "Contact changed."

def show_phone(args, contacts):
    try:
        name = args[0]
    except ValueError:
        return "Invalid command. Use 'phone <name>'"
    try:
        return contacts[name]
    except KeyError:
        return "Contact with name '{name}' was not found."

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

if __name__ == "__main__":
    main()
