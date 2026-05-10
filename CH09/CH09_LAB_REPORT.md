# Lab Report — Dijkstra's Shortest Path

## Student Information

**Name:** Omar Aguilar  
**Date:** 3/30/2026  
**Algorithm Analysis:** Dijkstra's Algorithm  

---

## Algorithm Understanding

### What type of graph does this program build?
The program builds an undirected weighted graph.

### Why must all edge weights be non-negative for Dijkstra's to work?
Dijkstra’s algorithm assumes the shortest path found so far will never become smaller later, which fails when negative weights exist.

### Time Complexity
- **Simple array scan for minimum node:** O(V²)
- **Min-heap / priority queue:** O((V + E) log V)

---

## Core Data Structures

| Structure | Variable Name | What It Stores |
|---|---|---|
| Adjacency Dictionary | `graph` | Nodes and edge weights between them |
| Cost Table | `costs` | Current shortest known cost to each node |
| Parent Table | `parents` | Previous node used to reach each node |
| Visited List | `processed` | Nodes already processed |

---

## Algorithm Trace

Given nodes A, B, C, D and edges:

- A-B (1)
- A-C (4)
- B-C (2)
- B-D (6)
- C-D (3)

Trace Dijkstra’s algorithm from A to D.

| Iteration | Current Node | costs[A] | costs[B] | costs[C] | costs[D] | processed |
|---|---|---|---|---|---|---|
| Init | — | 0 | 1 | 4 | ∞ | [] |
| 1 | B | 0 | 1 | 3 | 7 | [B] |
| 2 | C | 0 | 1 | 3 | 6 | [B, C] |
| 3 | D | 0 | 1 | 3 | 6 | [B, C, D] |
| 4 | A | 0 | 1 | 3 | 6 | [A, B, C, D] |

### Shortest Path
A → B → C → D

### Total Cost
6

---

## Reflection Questions

### Why does the algorithm initialize all node costs to infinity except the start node?
Infinity represents nodes that have not been reached yet, while the start node begins at cost 0 because it costs nothing to start there.

### Why do we store edges in both directions (`graph[a][b]` and `graph[b][a]`)?
Storing both directions makes the graph undirected, allowing movement both ways between nodes. If only one direction were stored, some paths would become unreachable.

### How would using a priority queue improve performance?
A priority queue finds the smallest cost node much faster, reducing runtime and making the algorithm efficient for very large graphs.

### What happens if negative edge weights are introduced?
Dijkstra’s may incorrectly assume a path is already shortest before checking a negative edge. The Bellman-Ford algorithm handles negative weights correctly.

### How does the parents dictionary allow path reconstruction?
The parents dictionary stores the previous node for each step in the path, allowing the route to be traced backward from destination to source. The path is reversed at the end because reconstruction starts from the destination.

### What happens if the source and destination are disconnected?
No valid path will exist, so the destination cost remains infinity. The code detects this because the destination node is never updated or reached.