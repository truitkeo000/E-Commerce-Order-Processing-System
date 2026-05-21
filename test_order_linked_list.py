"""
File: test_order_linked_list.py
Author: Keona Truitt
Course: AD 325
Description:
Unit tests for reversing a singly linked list of e-commerce orders.
"""

import unittest
from order_linked_list import Order, OrderLinkedList


class TestOrderLinkedList(unittest.TestCase):

    # -------- Normal Cases --------
    def test_reverse_multiple_orders(self):
        orders = OrderLinkedList()
        orders.append(Order(101, "Ava", "Laptop case"))
        orders.append(Order(102, "Mia", "Wireless mouse"))
        orders.append(Order(103, "Noah", "Phone charger"))

        orders.reverse()

        self.assertEqual(orders.to_list(), [103, 102, 101])

    def test_append_orders_original_order(self):
        orders = OrderLinkedList()
        orders.append(Order(201, "Liam", "Keyboard"))
        orders.append(Order(202, "Emma", "Monitor"))

        self.assertEqual(orders.to_list(), [201, 202])

    def test_reverse_four_orders(self):
        orders = OrderLinkedList()
        orders.append(Order(301, "Sophia", "Headphones"))
        orders.append(Order(302, "Jackson", "Webcam"))
        orders.append(Order(303, "Olivia", "Desk lamp"))
        orders.append(Order(304, "Lucas", "USB cable"))

        orders.reverse()

        self.assertEqual(orders.to_list(), [304, 303, 302, 301])

    # -------- Edge Cases --------
    def test_empty_list(self):
        orders = OrderLinkedList()

        orders.reverse()

        self.assertEqual(orders.to_list(), [])

    def test_single_order(self):
        orders = OrderLinkedList()
        orders.append(Order(401, "Harper", "Notebook"))

        orders.reverse()

        self.assertEqual(orders.to_list(), [401])

    def test_reverse_twice_returns_original_order(self):
        orders = OrderLinkedList()
        orders.append(Order(501, "Ethan", "Tablet"))
        orders.append(Order(502, "Amelia", "Phone stand"))
        orders.append(Order(503, "James", "Charging cord"))

        orders.reverse()
        orders.reverse()

        self.assertEqual(orders.to_list(), [501, 502, 503])


if __name__ == "__main__":
    unittest.main()
