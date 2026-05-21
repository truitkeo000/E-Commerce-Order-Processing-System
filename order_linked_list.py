"""
File: order_linked_list.py
Author: Keona Truitt
Course: AD 325
Description:
This program creates a singly linked list of e-commerce orders
and reverses the list so the most recent orders are processed first.
"""

class Order:
    def __init__(self, order_id, customer, order_details):
        self.order_id = order_id
        self.customer = customer
        self.order_details = order_details

    def __str__(self):
        return f"Order ID: {self.order_id}, Customer: {self.customer}, Details: {self.order_details}"


class Node:
    def __init__(self, order):
        self.order = order
        self.next = None


class OrderLinkedList:
    def __init__(self):
        self.head = None

    def append(self, order):
        new_node = Node(order)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        if current is None:
            print("No orders in the list.")
            return

        while current is not None:
            print(current.order)
            current = current.next

    def to_list(self):
        orders = []
        current = self.head

        while current is not None:
            orders.append(current.order.order_id)
            current = current.next

        return orders

    def reverse(self):
        previous = None
        current = self.head

        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        self.head = previous


# Examples
if __name__ == "__main__":
    orders = OrderLinkedList()

    orders.append(Order(101, "Ava", "Laptop case"))
    orders.append(Order(102, "Mia", "Wireless mouse"))
    orders.append(Order(103, "Noah", "Phone charger"))

    print("Orders in original order:")
    orders.display()

    orders.reverse()

    print("\nOrders after reversal:")
    orders.display()
