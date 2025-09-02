import os


CONTACTS_FILE = "contacts.txt"


def clear():
    os.system("cls || clear")


def load_contacts():
    contacts = []
    try:
        with open(CONTACTS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                name, phone, email = line.strip().split(";")
                contacts.append({"name": name, "phone": phone, "email": email})
    except FileNotFoundError:
        pass
    return contacts


def save_contacts(contacts):
    with open(CONTACTS_FILE, "w", encoding="utf-8") as file:
        for c in contacts:
            file.write(f"{c['name']};{c['phone']};{c['email']}\n")
