# E-Commerce Order Linked List

## Overview

In this project, I created a Python program that stores e-commerce orders in a singly linked list.

The original list stores orders in the order they were received. The goal is to reverse the linked list so the most recent orders are processed first.

---

## Problem

We are given:

orders → a singly linked list of customer orders

The goal is to reverse the list so that the last order added becomes the first order processed.

## Approach

I created an Order class to store information about each order.

Each order is stored inside a Node.

The OrderLinkedList class keeps track of the head of the list and includes methods to:

- append a new order
- display all orders
- reverse the list
- convert the list to a Python list for testing

The reverse method changes the links between nodes instead of creating a brand new linked list.

## Clarifying Questions

Before solving, I thought about:

- Should the most recent order be the last one added? Assumed yes.
- Can the linked list be empty? Yes.
- Can there be only one order? Yes.
- Should the reversal change the actual links between nodes? Yes.
- Should order IDs be unique? Assumed yes.

## Test Cases

I used Python’s unittest to test my code.

## Normal Cases

- Reverse a list with multiple orders
- Add orders and check that they are stored in the original order
- Reverse a list with four orders

## Edge Cases

- Empty list
- List with one order
- Reversing the list twice returns it to the original order

## Time and Space Complexity

Time Complexity: O(n)

The reverse function visits each node one time.

Space Complexity: O(1)

The reverse function only uses a few extra variables and does not create another linked list.

## Files

- order_linked_list.py → main solution
- test_order_linked_list.py → unit tests
- flowchart.md → simple diagram of how the algorithm works

## Notes

This problem helped me practice:

- creating classes in Python
- building a singly linked list
- reversing node links
- writing unit tests
- thinking about normal cases and edge cases
