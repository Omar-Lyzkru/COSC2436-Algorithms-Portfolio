

## Student Information
- **Name:** Omar Aguilar
- **Date:** March 1, 2026

## Key Concepts
- A hash table stores key-value pairs and uses a hash function to calculate exactly where to put them in an array. This makes lookups really fast since you dont have to search through everything, you just jump straight to the index.
- Linear probing is a way to handle collisions. When two keys hash to the same index, linear probing just moves forward one slot at a time until it finds an empty one. Search has to follow the same steps or it will miss keys that are actually there.

## Tracing Exercise
- Assume a hash table of size 10. Each key is hashed using `hash(key) % 10`.

**Insert 'apple' -> hashes to index 0**
```
[('apple',100), None, None, None, None, None, None, None, None, None]
```

**Insert 'banana' -> hashes to index 1**
```
[('apple',100), ('banana',200), None, None, None, None, None, None, None, None]
```

**Insert 'orange' -> hashes to index 0, collision! probes to index 2**
```
[('apple',100), ('banana',200), ('orange',300), None, None, None, None, None, None, None]
```

> Note: exact indices depend on Python's hash() output which can vary, but this shows how linear probing works when a collision happens.

## Complexity Analysis
| Operation | Average Case | Worst Case |
|---|---|---|
| Insert | O(1) | O(n) |
| Search | O(1) | O(n) |

## Reflection Questions
1. Hash tables are really fast for inserting and looking up data, usually O(1) on average. They are also flexible since they can store almost any type of key.
2. A bad hash function can send too many keys to the same index which causes a lot of collisions and slows everything down. A good one spreads keys out evenly so collisions stay rare.
3. Chaining uses a linked list at each slot to store multiple values. Quadratic probing jumps by increasing amounts instead of one slot at a time. Double hashing uses a second hash function to decide how far to jump.