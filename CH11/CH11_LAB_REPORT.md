# LAB_REPORT.md

## Student Information
**Name:** Omar Aguilar  
**Date:** 4/20/2026  
**Algorithm Analysis:** Knapsack Problem — Dynamic Programming  

---

## Problem Overview

The knapsack problem involves choosing the best combination of items that maximizes value while staying within a fixed weight limit. Dynamic programming solves this efficiently by storing solutions to smaller subproblems and reusing them instead of recalculating everything repeatedly.

---

## Items and Constraints

| Item | Weight | Value |
|------|--------|-------|
| GUITAR | 1 kg | $1500 |
| STEREO | 4 kg | $3000 |
| LAPTOP | 3 kg | $2000 |
| iPHONE | 1 kg | $2000 |
| BOOK | 2 kg | $100 |
| GOLD BAR | 1 kg | $30000 |

Knapsack Capacity: 6 kg

---

## Dynamic Programming Concept

Dynamic programming works by breaking a large problem into smaller overlapping problems. A DP grid is used where each cell stores the best possible combination of items for a certain weight limit and set of available items.

The algorithm repeatedly decides between:
- Including the current item
- Excluding the current item

The better choice is stored in the grid.

---

## DP Grid Explanation

Each grid cell represents:

```text
grid[i][w]