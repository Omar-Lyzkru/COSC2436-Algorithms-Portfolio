# Lab Report Template (create and insert into a new file named: LAB_REPORT.md)

## Student Information
**Name:** [Omar Aguilar]  
**Date:** [4/12/2026]  
**Algorithm Analysis:** Greedy Truck Packing Algorithm  

# LAB_REPORT.md

## Student Information
**Name:** Omar Aguilar  
**Date:** 4/12/2026  
**Algorithm Analysis:** Greedy Truck Packing Algorithm  

---

## Algorithm Overview

The Greedy Truck Packing Algorithm packs items into a truck by repeatedly choosing the largest item that can still fit into the remaining space. It is called a greedy algorithm because it makes the best immediate choice at each step without checking all possible combinations.

---

## How the Algorithm Works

1. Sort the items by size or weight.
2. Start with an empty truck.
3. Add the largest item that still fits.
4. Repeat until no more items can fit.
5. Return the packed truck and remaining space.

---

## Time Complexity

| Operation | Complexity |
|-----------|------------|
| Sorting items | O(n log n) |
| Packing items | O(n) |
| Overall Complexity | O(n log n) |

---

## Advantages

- Fast and simple to implement
- Works well for many real-world packing problems
- Efficient for large datasets

---

## Disadvantages

- Does not always produce the optimal solution
- May leave unused truck space
- Greedy choices can prevent better overall packing later

---

## Example

Truck Capacity: 10

Items: [6, 5, 4, 3]

Step 1: Add 6 → Remaining space = 4  
Step 2: 5 does not fit  
Step 3: Add 4 → Remaining space = 0  

Final Packed Items: [6, 4]

---

## Reflection Questions

### Why is this considered a greedy algorithm?

It is considered greedy because it always chooses the best immediate option without considering future possibilities.

### What is the main weakness of greedy algorithms?

Greedy algorithms may miss the best overall solution because they only focus on local decisions.

### When would a greedy algorithm be a good choice?

A greedy algorithm is useful when speed and simplicity are more important than always finding the perfect solution.

### Can greedy algorithms guarantee the optimal solution?

Not always. Some problems can be solved optimally with greedy methods, but many cannot.