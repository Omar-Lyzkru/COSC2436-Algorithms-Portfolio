# Lab 2: Selection Sort

## Student Information
- **Name:** [Omar Aguilar]
- **Date:** [2/8/2026]

## Algorithm Summary

### Selection Sort
- **Time Complexity:** O(n²)
- **Space Complexity:** O(1)
- **How it works:** [Selection sort divides the list into a sorted and an unsorted portion. For each position in the list, the algorithm searches the remaining unsorted elements to find the smallest value and swaps it into the correct position. This process repeats until all elements are sorted.]

## Array vs Linked List Analysis

| Operation | Array | Linked List | Why? |
|-----------|-------|-------------|------|
| Read      | O(1)  | O(n)        |    Arrays support random access using indices, while linked lists require sequential traversal.  |
| Insert    | O(n)  | O(1)        |   Arrays may require shifting elements, while linked lists only need pointer updates.   |
| Delete    | O(n)  | O(1)        |    Arrays may require shifting elements, while linked lists adjust pointers instead.  |

## Test Results
[Document your sorting results]

## Reflection Questions

1. Why is selection sort O(n²)?
Selection sort is O(n²) because it uses nested loops, repeatedly scanning the remaining unsorted elements to find the smallest value during each pass through the list.
2. When would you choose a linked list over an array?
You would choose a linked list over an array when you need frequent insertions or deletions because linked lists can add or remove elements without shifting the rest of the data.
3. Why does Python use arrays (lists) as the default sequence type?
Python uses arrays (lists) as the default sequence type because they provide fast indexing, dynamic resizing, and efficient general-purpose performance for most programming tasks.

