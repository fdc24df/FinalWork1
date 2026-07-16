"""
სასტუმროს დაჯავშნის სააგენტო - Back-End (Python)

კლასები: Room, Customer, Hotel
ფუნქციონალი: ოთახების მართვა, დაჯავშნა, გადახდა, სეზონური ფასდაკლება/დამატება,
reward points, ლოგირება ფაილში, დაჯავშნის გაუქმება.
"""

import logging
from datetime import date

logging.basicConfig(
    filename="hotel_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    encoding="utf-8",
)


# ---------------------------------------------------------------------------
# Room
# ---------------------------------------------------------------------------
class Room:
    """თითო ოთახი სასტუმროში."""

    # თვის მიხედვით სეზონური კოეფიციენტი (მაისი-სექტემბერი = მაღალი სეზონი)
    HIGH_SEASON_MONTHS = {6, 7, 8}
    LOW_SEASON_MONTHS = {12, 1, 2}
    HIGH_SEASON_MULTIPLIER = 1.3
    LOW_SEASON_MULTIPLIER = 0.8

    def __init__(self, room_number: int, room_type: str, price_per_night: float,
                 max_guests: int, is_available: bool = True):
        self.room_number = room_number
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.is_available = is_available
        self.max_guests = max_guests

    def book_room(self):
        self.is_available = False

    def release_room(self):
        self.is_available = True

    def _season_multiplier(self, on_date: date = None) -> float:
        on_date = on_date or date.today()
        if on_date.month in self.HIGH_SEASON_MONTHS:
            return self.HIGH_SEASON_MULTIPLIER
        if on_date.month in self.LOW_SEASON_MONTHS:
            return self.LOW_SEASON_MULTIPLIER
        return 1.0

    def calculate_price(self, nights: int, on_date: date = None) -> float:
        """ფასი გათვალისწინებული ღამეების რაოდენობით და მიმდინარე სეზონით."""
        multiplier = self._season_multiplier(on_date)
        return round(self.price_per_night * nights * multiplier, 2)

    def __str__(self):
        status = "თავისუფალია" if self.is_available else "დაკავებულია"
        return (f"ოთახი #{self.room_number} ({self.room_type}) - "
                f"{self.price_per_night} ლარი/ღამე, მაქს. {self.max_guests} სტუმარი - {status}")


# ---------------------------------------------------------------------------
# Customer
# ---------------------------------------------------------------------------
class Customer:
    """მომხმარებელი, რომელიც ოთახებს ჯავშნის."""

    def __init__(self, name: str, budget: float):
        self.name = name
        self.budget = budget
        self.booked_rooms = []
        self.reward_points = 0

    def add_room(self, room: Room):
        self.booked_rooms.append(room)

    def remove_room(self, room: Room):
        if room in self.booked_rooms:
            self.booked_rooms.remove(room)

    def pay_for_booking(self, total_price: float) -> bool:
        """ამოწმებს ბიუჯეტს და ახდენს გადახდას, თუ საკმარისია."""
        if total_price <= 0:
            return False
        if self.budget >= total_price:
            self.budget -= total_price
            return True
        return False

    def show_booking_summary(self) -> str:
        if not self.booked_rooms:
            return f"{self.name}-ს არცერთი დაჯავშნილი ოთახი არ აქვს."

        lines = [f"{self.name}-ის დაჯავშნები:"]
        for room in self.booked_rooms:
            lines.append(f"  - {room}")
        lines.append(f"დარჩენილი ბიუჯეტი: {self.budget:.2f} ლარი")
        lines.append(f"reward ქულები: {self.reward_points}")
        return "\n".join(lines)


# ---------------------------------------------------------------------------
# Hotel
# ---------------------------------------------------------------------------
class Hotel:
    """სასტუმროს მართვის კლასი."""

    POINTS_PER_GEL = 0.1  # 1 დახარჯულ ლარზე 0.1 ქულა ერიცხება

    def __init__(self, name: str):
        self.name = name
        self.rooms = []
        self.bookings_log = []

    def add_room(self, room: Room):
        self.rooms.append(room)

    def find_room(self, room_number: int) -> Room:
        for room in self.rooms:
            if room.room_number == room_number:
                return room
        return None

    def show_available_rooms(self, room_type: str = None) -> list:
        available = [r for r in self.rooms if r.is_available]
        if room_type:
            available = [r for r in available if r.room_type.lower() == room_type.lower()]
        return available

    def calculate_total_booking(self, room_number: int, nights: int) -> float:
        room = self.find_room(room_number)
        if room is None:
            return 0.0
        return room.calculate_price(nights)

    def book_room_for_customer(self, customer: Customer, room_number: int, nights: int) -> bool:
        room = self.find_room(room_number)

        if room is None or not room.is_available:
            print("ეს ოთახი ხელმისაწვდომი არ არის.")
            return False

        total_price = self.calculate_total_booking(room_number, nights)

        if not customer.pay_for_booking(total_price):
            print("ბიუჯეტი არასაკმარისია დაჯავშნისთვის.")
            return False

        room.book_room()
        customer.add_room(room)
        customer.reward_points += int(total_price * self.POINTS_PER_GEL)
        self.log_booking(customer, room, total_price)
        return True

    def log_booking(self, customer: Customer, room: Room, total_price: float):
        entry = {
            "customer": customer.name,
            "room_number": room.room_number,
            "room_type": room.room_type,
            "total_price": total_price,
            "date": date.today().isoformat(),
        }
        self.bookings_log.append(entry)
        logging.info(
            f"დაჯავშნა: მომხმარებელი={customer.name}, ოთახი=#{room.room_number} "
            f"({room.room_type}), ჯამი={total_price:.2f} ლარი"
        )

    def cancel_booking(self, customer: Customer, room_number: int):
        room = self.find_room(room_number)

        if room is None or room not in customer.booked_rooms:
            print("ეს ოთახი მომხმარებელს არ აქვს დაჯავშნილი.")
            return False

        room.release_room()
        customer.remove_room(room)
        logging.info(
            f"გაუქმება: მომხმარებელი={customer.name}, ოთახი=#{room.room_number} ({room.room_type})"
        )
        print(f"ოთახი #{room.room_number} დაჯავშნა გაუქმდა.")
        return True


# ---------------------------------------------------------------------------
# CLI დემო
# ---------------------------------------------------------------------------
def seed_hotel() -> Hotel:
    hotel = Hotel("თბილისი გრანდ ჰოტელი")
    hotel.add_room(Room(101, "Single", 80, 1))
    hotel.add_room(Room(102, "Single", 85, 1))
    hotel.add_room(Room(201, "Double", 130, 2))
    hotel.add_room(Room(202, "Double", 140, 2))
    hotel.add_room(Room(301, "Suite", 250, 4))
    return hotel


def menu():
    hotel = seed_hotel()
    customer = None

    while True:
        print(f"\n=== {hotel.name} - დაჯავშნის სისტემა ===")
        print("1. მომხმარებლის შექმნა")
        print("2. თავისუფალი ოთახების ნახვა")
        print("3. ოთახის დაჯავშნა")
        print("4. დაჯავშნის გაუქმება")
        print("5. ჩემი დაჯავშნების ნახვა")
        print("6. გასვლა")
        choice = input("აირჩიეთ ოპერაცია: ")

        if choice == "1":
            name = input("სახელი: ")
            budget = float(input("ბიუჯეტი (ლარი): "))
            customer = Customer(name, budget)
            print(f"მომხმარებელი {name} შეიქმნა, ბიუჯეტი: {budget:.2f} ლარი")

        elif choice == "2":
            room_type = input("ოთახის ტიპი (Single/Double/Suite, ან Enter ყველასთვის): ").strip()
            room_type = room_type or None
            available = hotel.show_available_rooms(room_type)
            if not available:
                print("თავისუფალი ოთახები ვერ მოიძებნა.")
            else:
                for room in available:
                    print(room)

        elif choice == "3":
            if customer is None:
                print("ჯერ შექმენით მომხმარებელი (1-ლი პუნქტი).")
                continue
            room_number = int(input("ოთახის ნომერი: "))
            nights = int(input("ღამეების რაოდენობა: "))
            total = hotel.calculate_total_booking(room_number, nights)
            print(f"სავარაუდო ჯამური ღირებულება: {total:.2f} ლარი")
            success = hotel.book_room_for_customer(customer, room_number, nights)
            if success:
                print("დაჯავშნა წარმატებულია!")

        elif choice == "4":
            if customer is None:
                print("ჯერ შექმენით მომხმარებელი (1-ლი პუნქტი).")
                continue
            room_number = int(input("გასაუქმებელი ოთახის ნომერი: "))
            hotel.cancel_booking(customer, room_number)

        elif choice == "5":
            if customer is None:
                print("ჯერ შექმენით მომხმარებელი (1-ლი პუნქტი).")
                continue
            print(customer.show_booking_summary())

        elif choice == "6":
            print("ნახვამდის!")
            break


if __name__ == "__main__":
    menu()
