import logging

logging.basicConfig(
    filename="atm_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    encoding="utf-8",
)

balance = 500.0  # საწყისი ბალანსი ლარში

MAX_DEPOSIT = 1000


def show_balance():
    print(f"თქვენი ბალანსია: {balance:.2f} ლარი")


def withdraw():
    global balance
    amount = float(input("რა თანხის გატანა გსურთ (ლარი): "))

    if amount > balance:
        print("არასაკმარისი თანხაა ანგარიშზე, ოპერაცია ვერ შესრულდა.")
        logging.info(f"წარუმატებელი გატანა: {amount} ლარი (ბალანსზე მეტი). ბალანსი: {balance:.2f}")
        return

    balance -= amount
    print(f"გატანილია {amount:.2f} ლარი. ახალი ბალანსი: {balance:.2f} ლარი")
    logging.info(f"გატანა: {amount:.2f} ლარი. ახალი ბალანსი: {balance:.2f}")


def deposit():
    global balance
    amount = float(input("რა თანხის შემოტანა გსურთ (ლარი): "))

    if amount > MAX_DEPOSIT:
        print(f"ერთჯერადად ვერ შეიტანთ {MAX_DEPOSIT} ლარზე მეტს.")
        logging.info(f"წარუმატებელი შემოტანა: {amount} ლარი (ლიმიტზე მეტი). ბალანსი: {balance:.2f}")
        return

    balance += amount
    print(f"შემოტანილია {amount:.2f} ლარი. ახალი ბალანსი: {balance:.2f} ლარი")
    logging.info(f"შემოტანა: {amount:.2f} ლარი. ახალი ბალანსი: {balance:.2f}")


def menu():
    while True:
        print("\n=== ბანკომატი ===")
        print("1. ბალანსის ნახვა")
        print("2. თანხის გატანა")
        print("3. თანხის შემოტანა")
        print("4. გასვლა")
        choice = input("აირჩიეთ ოპერაცია: ")

        if choice == "1":
            show_balance()
        elif choice == "2":
            withdraw()
        elif choice == "3":
            deposit()
        elif choice == "4":
            print("ნახვამდის!")
            break


if __name__ == "__main__":
    menu()
