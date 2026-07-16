import random
import logging

logging.basicConfig(
    filename="loto_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    encoding="utf-8",
)

JACKPOT = 1_000_000  # წინასწარ გაწერილი გასათამაშებელი თანხა (ლარი)


def draw_computer_numbers():
    return sorted(random.sample(range(1, 50), 6))


def get_player_numbers():
    numbers = []
    print("შეიყვანეთ თქვენი 6 რიცხვი (1-დან 49-მდე):")
    for i in range(1, 7):
        num = int(input(f"{i}-ე რიცხვი: "))
        numbers.append(num)
    return numbers


def count_matches(player_numbers, computer_numbers):
    return len(set(player_numbers) & set(computer_numbers))


def calculate_prize(matches):
    if matches == 6:
        return JACKPOT
    elif matches == 5:
        return JACKPOT * (1 - 0.40)
    elif matches == 4:
        return JACKPOT * (1 - 0.60)
    elif matches == 3:
        return JACKPOT * (1 - 0.80)
    else:
        return 0


def play_round():
    computer_numbers = draw_computer_numbers()
    player_numbers = get_player_numbers()
    matches = count_matches(player_numbers, computer_numbers)
    prize = calculate_prize(matches)

    print(f"\nგათამაშებული რიცხვები: {computer_numbers}")
    print(f"თქვენი რიცხვები: {player_numbers}")
    print(f"დამთხვევების რაოდენობა: {matches}")

    if matches == 6:
        print(f"გილოცავთ! თქვენ მოიგეთ JACKPOT — {prize:.2f} ლარი!")
    elif prize > 0:
        print(f"გილოცავთ! თქვენ მოიგეთ {prize:.2f} ლარი!")
    else:
        print("სამწუხაროდ, ამჯერად ვერაფერს ვერ მოიგებთ.")

    logging.info(
        f"გათამაშებული რიცხვები: {computer_numbers} | "
        f"მოთამაშის რიცხვები: {player_numbers} | "
        f"დამთხვევები: {matches} | მოგება: {prize:.2f} ლარი"
    )


def menu():
    while True:
        print("\n=== ლატარიის სიმულატორი ===")
        print("1. თამაშის დაწყება")
        print("2. გასვლა")
        choice = input("აირჩიეთ ოპერაცია: ")

        if choice == "1":
            play_round()
        elif choice == "2":
            print("ნახვამდის!")
            break


if __name__ == "__main__":
    menu()
