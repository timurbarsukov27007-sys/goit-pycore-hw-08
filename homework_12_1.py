import re
import pickle


def save_data(book, filename="addressbook.pkl"):
    with open(filename, "wb") as file:
        pickle.dump(book, file)


def load_data(filename="addressbook.pkl"):
    try:
        with open(filename, "rb") as file:
            return pickle.load(file)
    except FileNotFoundError:
        return AddressBook()


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    def __init__(self, value):
        if not value:
            raise ValueError("Name cannot be empty")
        super().__init__(value)


class Phone(Field):
    def __init__(self, value):
        if not re.match(r"^\d{10}$", value):
            raise ValueError("Phone must be exactly 10 digits")
        super().__init__(value)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, number):
        self.phones.append(Phone(number))

    def remove_phone(self, number):
        for phone in self.phones:
            if phone.value == number:
                self.phones.remove(phone)
                return True
        return False

    def edit_phone(self, old, new):
        if self.remove_phone(old):
            self.add_phone(new)
            return True
        return False

    def find_phone(self, number):
        for phone in self.phones:
            if phone.value == number:
                return True
        return False

    def __str__(self):
        phones_str = "; ".join(str(p) for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones_str}"


class AddressBook:
    def __init__(self):
        self.data = {}

    def add_record(self, record):
        self.data[record.name.value] = record
        save_data(self)

    def delete(self, name):
        if name in self.data:
            del self.data[name]
            save_data(self)
            return True
        return False

    def find(self, name):
        result = []
        for key, record in self.data.items():
            if name.lower() in key.lower():
                result.append(record)
        return result
    
    def list_all(self):
        return list(self.data.values())


def main():
    book = load_data()

    while True:
        command = input("\nEnter command (add, delete, edit, find, list, exit): ").strip().lower()

        if command == "add":
            name = input("Enter name: ")
            phone = input("Enter phone (10 digits): ")
            try:
                record = Record(name)
                record.add_phone(phone)
                book.add_record(record)
                print("Contact added")
            except ValueError as e:
                print(f"Error: {e}")

        elif command == "delete":
            name = input("Enter name to delete: ")
            if book.delete(name):
                print("Contact deleted.")
            else:
                print("Contact not found.")

        elif command == "edit":
            name = input("Enter name to edit: ")
            if name in book.data:
                old_phone = input("Enter old phone number: ")
                new_phone = input("Enter new phone number: ")
                if book.data[name].edit_phone(old_phone, new_phone):
                    save_data(book)
                    print("Phone updated.")
                else:
                    print("Old phone number not found.")
            else:
                print("Contact not found.")

        elif command == "find":
            name = input("Enter name to search: ")
            results = book.find(name)
            if results:
                for r in results:
                    print(r)
            else:
                print("No contacts found.")

        elif command == "list":
            for r in book.list_all():
                print(r)

        elif command == "exit":
            save_data(book)
            print("Bye")
            break

        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()