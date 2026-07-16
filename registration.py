import re

stored_data = {
    "ელ-ფოსტა": "user@mail.com",
    "სახელი": None,
    "ზედმეტსახელი": "george777",
    "პაროლი": "password123",
}


def classify_input(value):
    has_non_latin_letter = any(c.isalpha() and not c.isascii() for c in value)
    has_digit = any(c.isdigit() for c in value)
    has_upper = any(c.isupper() and c.isascii() for c in value)
    has_lower_latin = any(c.islower() and c.isascii() for c in value)
    has_symbol = any(not c.isalnum() and not c.isspace() for c in value)

    if has_non_latin_letter:
        return "OTHER_LANGUAGE"
    if has_digit and not has_lower_latin and not has_upper and not has_symbol:
        return "NUMERIC"
    if has_symbol and not has_lower_latin and not has_upper and not has_digit:
        return "SYMBOLS"
    if has_upper:
        return "UPPERCASE"
    if has_digit or has_symbol:
        return "MIXED"
    if has_lower_latin:
        return "VALID"
    return "EMPTY"


def get_name():
    while True:
        value = input("შეიყვანეთ სახელი: ").strip()
        kind = classify_input(value)

        if kind == "NUMERIC":
            print("შემოყვანილია რიცხვითი მნიშვნელობა, შემოიტანეთ მხოლოდ string პატარა რეგისტრში")
        elif kind == "SYMBOLS":
            print("შემოყვანილია სიმბოლოები, შემოიტანეთ მხოლოდ string პატარა რეგისტრში")
        elif kind == "OTHER_LANGUAGE":
            print("შემოყვანილია სხვა ენის სიმბოლოები, შემოიტანეთ მხოლოდ ლათინური ასოები")
        elif kind == "UPPERCASE":
            print("შემოყვანილია დიდი ასოები, შემოიტანეთ მხოლოდ string პატარა რეგისტრში")
        elif kind == "MIXED":
            print("შემოყვანილია შერეული ტიპის მონაცემი, შემოიტანეთ მხოლოდ string პატარა რეგისტრში")
        elif kind == "EMPTY":
            print("ველი ცარიელია, შემოიტანეთ string პატარა რეგისტრში")
        else:
            return value


def register():
    name = get_name()
    stored_data["სახელი"] = name

    print("\nრეგისტრაცია წარმატებით დასრულდა!")
    print("--- მომხმარებლის მონაცემები ---")
    for field, value in stored_data.items():
        print(f"{field}: {value}")


if __name__ == "__main__":
    register()
