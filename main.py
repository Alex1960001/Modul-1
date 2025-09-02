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


def input_name():
    while True:
        name = input("Введите имя: ").strip()
        if name:
            return name
        print("Имя не может быть пустым!")


def input_phone():
    while True:
        phone = input("Введите телефон (12 цифр): ").strip()
        if phone.isdigit() and len(phone) == 12:
            return phone
        print("Телефон должен содержать только 12 цифр!")


def input_email():
    while True:
        email = input("Введите email: ").strip()
        if "@" in email and "." in email:
            return email
        print("Неверный формат email!")


def add_contact(contacts):
    clear()
    name = input_name()
    phone = input_phone()
    email = input_email()
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    clear()
    print("Контакт успешно добавлен!")


def find_contacts(contacts):
    clear()
    query = input("Введите имя или телефон или email: ").strip()
    found = [c for c in contacts if c["name"] ==
             query or c["phone"] == query or c["email"] == query]
    clear()
    if found:
        for c in found:
            print(f"{c['name']} | {c['phone']} | {c['email']}")
    else:
        print("Контакт не найден.")


def delete_contact(contacts):
    clear()
    query = input("Введите имя или телефон либо email: ").strip()
    new_contacts = [c for c in contacts if c["name"]
                    != query and c["phone"] != query and c["email"] != query]
    clear()
    if len(new_contacts) != len(contacts):
        save_contacts(new_contacts)
        print("Контакт удалён!")
    else:
        print("Контакт не найден.")
    return new_contacts


def update_contact(contacts):
    clear()
    query = input(
        "Введите имя, телефон или email контакта для обновления: ").strip()
    for c in contacts:
        if c["name"] == query or c["phone"] == query or c["email"] == query:
            print("Введите новые данные:")
            c["name"] = input_name()
            c["phone"] = input_phone()
            c["email"] = input_email()
            save_contacts(contacts)
            clear()
            print("Контакт обновлён!")
            return

    print("Контакт не найден.")


def show_contacts(contacts):
    clear()
    if not contacts:
        print("Список пуст.")
        return
    print("Все контакты:")
    for c in sorted(contacts, key=lambda x: x["name"].lower()):
        print(f"Имя: {c['name']}")
        print(f"Телефон: {c['phone']}")
        print(f"Email: {c['email']}")
        print("-" * 25)


def main():
    contacts = load_contacts()
    while True:
        clear()
        print("\n Контактная книга")
        print("1. Добавить контакт")
        print("2. Найти контакт")
        print("3. Удалить контакт")
        print("4. Обновить контакт")
        print("5. Просмотреть контакты")
        print("6. Выйти")

        choice = input("Выберите: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            find_contacts(contacts)
        elif choice == "3":
            contacts = delete_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            show_contacts(contacts)
        elif choice == "6":
            clear()
            print("Программа завершена. До свидания!")
            break
        else:

            print("Неверный выбор. Попробуйте снова.")

        input("\nНажмите Enter...")
        clear()


if __name__ == "__main__":
    main()
