# Lab Report — AVL Trees

## Student Information

**Name:** Omar Aguilar  
**Date:** 4/3/2026  

---

## Algorithm Analysis

### AVL Trees
AVL Trees are self-balancing binary search trees that automatically maintain balance after insertions and deletions.

### Balance Factor Range
-1, 0, or 1

### Why Rebalance?
Without rebalancing, a binary search tree can degrade into a linked list when values are inserted in sorted order, causing operations to become O(n). AVL rotations maintain the tree height at O(log n).

### Time Complexity
| Operation | Complexity |
|---|---|
| Search | O(log n) |
| Insert | O(log n) |
| Delete | O(log n) |

---

## Rotation Cases

| Case | Imbalance | Fix |
|---|---|---|
| LL | `bf > 1` and value `<` left child value | Single right rotation |
| RR | `bf < -1` and value `>` right child value | Single left rotation |
| LR | `bf > 1` and value `>` left child value | Left rotate left child, then right rotate |
| RL | `bf < -1` and value `<` right child value | Right rotate right child, then left rotate |

---

## Reflection Questions

### 1. Why is an unbalanced BST bad?
Inserting sorted values causes the tree to become similar to a linked list. Search, insert, and delete operations degrade to O(n), removing the efficiency advantage of a binary search tree.

### 2. How do rotations maintain the BST property?
Rotations only rearrange parent and child pointers without violating value order. The in-order traversal remains the same before and after the rotation.

### 3. What other self-balancing trees exist?

- **Red-Black Tree:** Uses color properties to maintain balance and requires fewer rotations than AVL trees.
- **Splay Tree:** Frequently accessed nodes move toward the root for faster repeated access.
- **B-Tree / B+ Tree:** Stores many keys per node and is commonly used in databases and filesystems.
- **2-3 Tree:** Every node has either 2 or 3 children and helps maintain balanced height.