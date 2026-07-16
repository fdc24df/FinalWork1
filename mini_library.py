class Book:
    def __init__(self, title, author, year, borrowed=False):
        self.title = title
        self.author = author
        self.year = year
        self.borrowed = borrowed

    def status(self):
        return "ნასესხები" if self.borrowed else "ხელმისაწვდომი"


class Library:
    def __init__(self):
        self.books = [
            Book("ყვარყვარე", "პოლიკარპე კაკაბაძე", 1927),
            Book("დათვგელა", "ნოდარ დუმბაძე", 1959),
            Book("მე, ბებია, ილიკო და ილარიონი", "ნოდარ დუმბაძე", 1960),
            Book("ლურჯა ცხენები", "ოთარ ჭილაძე", 1973),
            Book("გზააბნეული", "ვაჟა-ფშაველა", 1890),
            Book("სამანიშვილის დედინაცვალი", "დავით კლდიაშვილი", 1897),
            Book("ბუზი", "ერლომ ახვლედიანი", 1963),
            Book("ჰარი პოტერი და ფილოსოფიური ქვა", "ჯოან როულინგი", 1997),
            Book("მოხუცი და ზღვა", "ერნესტ ჰემინგუეი", 1952),
            Book("ცხრა მოთხრობა", "ჯერომ სელინჯერი", 1953),
        ]

    def count(self):
        return len(self.books)

    def add(self, title, author, year):
        self.books.append(Book(title, author, year))

    def find_by_author(self, author_query):
        result = []
        query = author_query.lower()
        for b in self.books:
            if query in b.author.lower():
                result.append(b)
        return result

    def find_by_title(self, title_query):
        for b in self.books:
            if b.title.lower() == title_query.lower():
                return b
        return None


def parse_entry(entry):
    title_author, year = entry.rsplit(" ", 1)
    title, author = title_author.split("/")
    return title.strip(), author.strip(), int(year.strip())


def add_book(library):
    entry = input("შეიყვანეთ წიგნი 'სახელი/ავტორი და წელი': ")
    try:
        title, author, year = parse_entry(entry)
        library.add(title, author, year)
        print(f"წიგნი დამატებულია! ბიბლიოთეკაში ახლა {library.count()} წიგნია.")
    except ValueError:
        print("ფორმატი არასწორია. მაგალითი: 'ძმები კარამაზოვები/ფიოდორ დოსტოევსკი 1880'")


def show_books(library):
    print(f"\n--- ბიბლიოთეკაში სულ {library.count()} წიგნია ---")
    index = 1
    for b in library.books:
        print(f"{index}. {b.title} / {b.author} ({b.year}) - {b.status()}")
        index += 1


def borrow_by_author(library):
    author = input("შეიყვანეთ ავტორის სახელი: ")
    matches = library.find_by_author(author)

    if not matches:
        print("ამ ავტორის წიგნი ვერ მოიძებნა.")
        return

    for b in matches:
        if b.borrowed:
            print(f"'{b.title}' უკვე ნასესხებია.")
        else:
            b.borrowed = True
            print(f"'{b.title}' ავტორის {b.author} ნასესხებად აღინიშნა.")


def return_book(library):
    title = input("შეიყვანეთ დასაბრუნებელი წიგნის სახელი: ")
    book = library.find_by_title(title)

    if book is None:
        print("ასეთი სახელწოდების წიგნი ვერ მოიძებნა.")
        return

    if not book.borrowed:
        print(f"'{book.title}' ისედაც არ არის ნასესხები.")
    else:
        book.borrowed = False
        print(f"'{book.title}' დაბრუნებულად აღინიშნა.")


MENU_ACTIONS = {
    "1": add_book,
    "2": show_books,
    "3": borrow_by_author,
    "4": return_book,
}


def run():
    library = Library()

    while True:
        print("\n=== მინი-ბიბლიოთეკა ===")
        print("1. წიგნის დამატება")
        print("2. ყველა წიგნის ნახვა")
        print("3. ავტორის ძებნა და სესხება")
        print("4. წიგნის დაბრუნება")
        print("5. გასვლა")
        choice = input("აირჩიეთ ოპერაცია: ")

        if choice == "5":
            print("ნახვამდის!")
            break

        action = MENU_ACTIONS.get(choice)
        if action is None:
            print("არასწორი არჩევანი, სცადეთ თავიდან.")
        else:
            action(library)


if __name__ == "__main__":
    run()