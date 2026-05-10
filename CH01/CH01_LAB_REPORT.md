# Chapter 1 Lab Report: Binary Search

## Student Information
- **Name:** [Omar Aguilar]
- **Date:** [Today's Date]
- **Course:** COSC 2436

## Algorithm Summary

### Linear Search
Linear search checks each item in a list one by one until it finds the target value or reaches the end of the list. Its worst-case time complexity is O(n), and it is best used for small or unsorted datasets where simplicity matters more than speed.

### Binary Search
Binary search works by repeatedly checking the middle element of a sorted list and eliminating half of the remaining data each time until the target is found. Its time complexity is O(log n), and it is best used for large sorted datasets where fast searching is important.

## Test Results

================================================
Searching in a sorted list of 128 numbers

Searching for: 1
Linear search time: 0.00000000 seconds
Binary search time: 0.00000000 seconds
Linear search result: 0
Binary search result: 0

Searching for: 64
Linear search time: 0.00000000 seconds
Binary search time: 0.00000000 seconds
Linear search result: 63
Binary search result: 63

Searching for: 128
Linear search time: 0.00000000 seconds
Binary search time: 0.00000000 seconds
Linear search result: 127
Binary search result: 127

Searching for: 50
Linear search time: 0.00000000 seconds
Binary search time: 0.00000000 seconds
Linear search result: 49
Binary search result: 49

Searching for: 100
Linear search time: 0.00000000 seconds
Binary search time: 0.00000000 seconds
Linear search result: 99
Binary search result: 99

Searching for: 25
Linear search time: 0.00000000 seconds
Binary search time: 0.00000000 seconds
Linear search result: 24
Binary search result: 24

Searching for: 75
Linear search time: 0.00000000 seconds
Binary search time: 0.00000000 seconds
Linear search result: 74
Binary search result: 74

Searching for: 10
Linear search time: 0.00000000 seconds
Binary search time: 0.00000000 seconds
Linear search result: 9
Binary search result: 9

Searching for: 90
Linear search time: 0.00000000 seconds
Binary search time: 0.00000000 seconds
Linear search result: 89
Binary search result: 89

Searching for: 200
Linear search time: 0.00000000 seconds
Binary search time: 0.00000000 seconds
Linear search result: None
Binary search result: None

Lab Challenge Answer:
Maximum steps for binary search in 128 items:
log2(128) = 7 steps maximum