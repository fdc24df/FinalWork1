"""
unittest ტესტები Customer.pay_for_booking() და Hotel.book_room_for_customer()-სთვის
გაშვება: python -m unittest test_hotel_booking_agency.py -v
"""

import unittest
from datetime import date
from hotel_booking_agency import Room, Customer, Hotel


class TestCustomerPayForBooking(unittest.TestCase):

    def test_successful_payment_reduces_budget(self):
        customer = Customer("გიორგი", 500)
        result = customer.pay_for_booking(200)
        self.assertTrue(result)
        self.assertEqual(customer.budget, 300)

    def test_insufficient_budget_fails(self):
        customer = Customer("ნინო", 100)
        result = customer.pay_for_booking(150)
        self.assertFalse(result)
        self.assertEqual(customer.budget, 100)  # ბიუჯეტი არ უნდა შეიცვალოს

    def test_exact_budget_allows_payment(self):
        customer = Customer("ლუკა", 100)
        result = customer.pay_for_booking(100)
        self.assertTrue(result)
        self.assertEqual(customer.budget, 0)

    def test_negative_or_zero_price_rejected(self):
        customer = Customer("სოფო", 100)
        self.assertFalse(customer.pay_for_booking(0))
        self.assertFalse(customer.pay_for_booking(-50))
        self.assertEqual(customer.budget, 100)


class TestHotelBookRoomForCustomer(unittest.TestCase):

    def setUp(self):
        self.hotel = Hotel("სატესტო სასტუმრო")
        # neutral-season თარიღი, რომ მულტიპლიკატორი 1.0 იყოს ტესტში
        self.neutral_date = date(2026, 4, 15)
        self.room = Room(101, "Single", 100, 1)
        self.hotel.add_room(self.room)

    def test_booking_available_room_succeeds(self):
        customer = Customer("დათო", 1000)
        result = self.hotel.book_room_for_customer(customer, 101, 2)
        self.assertTrue(result)
        self.assertFalse(self.room.is_available)
        self.assertIn(self.room, customer.booked_rooms)

    def test_cannot_book_already_booked_room(self):
        customer1 = Customer("დათო", 1000)
        customer2 = Customer("მარი", 1000)

        first = self.hotel.book_room_for_customer(customer1, 101, 2)
        second = self.hotel.book_room_for_customer(customer2, 101, 1)

        self.assertTrue(first)
        self.assertFalse(second)
        self.assertNotIn(self.room, customer2.booked_rooms)

    def test_booking_fails_with_insufficient_budget(self):
        customer = Customer("პაატა", 10)
        result = self.hotel.book_room_for_customer(customer, 101, 5)
        self.assertFalse(result)
        self.assertTrue(self.room.is_available)  # ოთახი უნდა დარჩეს თავისუფალი

    def test_booking_nonexistent_room_fails(self):
        customer = Customer("ეკა", 1000)
        result = self.hotel.book_room_for_customer(customer, 999, 1)
        self.assertFalse(result)

    def test_cancel_booking_frees_room(self):
        customer = Customer("ირაკლი", 1000)
        self.hotel.book_room_for_customer(customer, 101, 2)
        self.hotel.cancel_booking(customer, 101)
        self.assertTrue(self.room.is_available)
        self.assertNotIn(self.room, customer.booked_rooms)


if __name__ == "__main__":
    unittest.main()
