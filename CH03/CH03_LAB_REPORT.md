
# Lab 3: Recursion

## Student Information
- **Name:** [Omar Aguilar]
- **Date:** [2/28/2026]

## Recursion Concepts

### Two Parts of Every Recursive Function
1. **Base Case:** The condition that stops the recursion from continuing forever.

2. **Recursive Case:** The part where the function calls itself with a smaller or simpler problem.

### The Call Stack
The call stack stores each recursive function call until the base case is reached. For example, fact(4) calls fact(3), then fact(2), then fact(1), and after reaching the base case the stack returns the answers back upward.

## Function Analysis

| Function | Base Case | Recursive Case | Time Complexity |
|----------|-----------|----------------|-----------------|
| countdown | i <= 0 | countdown(i-1) | O(n) |
| fact | x <= 1 | x * fact(x-1) | O(n) |
| recursive_sum | empty list | first + sum(rest) | O(n) |
| recursive_count | empty list | 1 + count(rest) | O(n) |
| recursive_max | single item | max(first, max(rest)) | O(n) |

## Reflection Questions

1. What happens if you forget the base case?

The recursion never stops and eventually causes a stack overflow error.

2. Why is the naive Fibonacci implementation inefficient?

It repeats the same calculations many times, wasting time and memory.

3. Draw the call stack for fact(4).

fact(4)  
→ fact(3)  
→ fact(2)  
→ fact(1)  

Returns:

fact(1) = 1  
fact(2) = 2  
fact(3) = 6  
fact(4) = 24

## 10. Submission Checklist

- [ ] All 5 functions implemented in `recursion.py`
- [ ] Click ▶ Run on `main.py` — all functions show ✅
- [ ] Click **Commit** — autograder shows ✅ (green check)
- [ ] Lab report completed in `README.md`
- [ ] Final commit with completed lab report
