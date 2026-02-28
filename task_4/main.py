from function import parse_input, add_contact, change_contact, show_all, show_phone

def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    commands = {
        "hello": lambda _: "How can I help you?",
        "add": lambda args: add_contact(args, contacts),
        "change": lambda args: change_contact(args, contacts),
        "phone": lambda args: show_phone(args, contacts),
        "all": lambda args: show_all(contacts)
    }

    while True:
        user_input = input("Enter a command: ").strip()
        if not user_input:
            continue

        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        action = commands.get(command)

        if action:
            print(action(args))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()