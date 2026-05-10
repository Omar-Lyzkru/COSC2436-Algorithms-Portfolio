# Lab 04: Quicksort

## Student Information
- **Name:** [Omar Aguilar]
- **Date:** [2/25/2026]

## Quicksort Concepts

### Divide and Conquer
Quicksort uses divide-and-conquer by splitting a list into smaller parts around a pivot, sorting those smaller parts, and combining them into a fully sorted list.

### The Three Steps
1. **Choose pivot:** Pick one element from the list to compare the other values against.

2. **Partition:** Place smaller values into a “less” list and larger values into a “greater” list.

3. **Recurse and combine:** Apply quicksort to the smaller lists and combine them with the pivot in the middle.

## Tracing Quicksort

### Trace: quicksort([3, 5, 2, 1, 4])

Pivot = 3  
Less = [2, 1]  
Greater = [5, 4]

quicksort([2, 1])

Pivot = 2  
Less = [1]  
Greater = []

quicksort([1]) = [1]  
quicksort([]) = []

Combined = [1, 2]

quicksort([5, 4])

Pivot = 5  
Less = [4]  
Greater = []

quicksort([4]) = [4]  
quicksort([]) = []

Combined = [4, 5]

Final Combined = [1, 2] + [3] + [4, 5]

Sorted List = [1, 2, 3, 4, 5]

## Complexity Analysis

| Case | Time Complexity | Why? |
|------|----------------|------|
| Best | O(n log n) | The pivot splits the array evenly each time. |
| Average | O(n log n) | Most partitions are fairly balanced. |
| Worst | O(n²) | The pivot creates very uneven partitions every time. |

## Reflection Questions

1. What happens if the array is already sorted and you always pick the first element as pivot?

Quicksort becomes inefficient because the partitions are uneven, leading to O(n²) time complexity.

2. How could you improve pivot selection to avoid worst-case performance?

You can choose a random pivot or use the median-of-three method for better balance.

3. How does quicksort compare to other sorting algorithms you know (e.g., bubble sort, merge sort)?

Quicksort is much faster than bubble sort and usually very efficient, while merge sort guarantees consistent O(n log n) performance.

4. Why do we use `array[1:]` instead of `array` when building the less and greater lists?

We use `array[1:]` to exclude the pivot so it is not compared with itself again.