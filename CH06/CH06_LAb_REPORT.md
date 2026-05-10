# Lab 06: 2436 Ch06

## Student Information
- **Name:** [Omar Aguilar]
- **Date:** [3/9/2026]

## Key Concepts
[A graph is just nodes connected by edges. In this lab the nodes were Texas cities and the edges were highways between them. BFS works by exploring all neighbors at the current level before moving to the next one, which is why it always finds the shortest path by number of edges.
]

## What I Learned
[I learned how BFS uses a queue to keep track of what to visit next. Because it processes nodes in the order they were added (FIFO), it naturally explores level by level. I also learned how an adjacency list stores the graph without wasting space.]

## Challenges
[Tracking the path back to the start was tricky. I solved it by storing the full path alongside each node in the queue so when we hit the destination we already have the route ready.]

## Reflection Questions
1. [BFS uses a queue because it needs to process nodes in the order they were discovered. A stack would go deep into one path first (that's DFS), which wouldn't guarantee the shortest path.
]
2.[BFS shortest path means fewest edges/hops, not the actual driving distance. Houston to El Paso is 2 edges in our graph but in reality it's over 700 miles.
]
3.[Use BFS when you need the shortest path or want to search level by level. Use DFS when you just need to check if something exists or when memory is limited since it doesn't store every level.
Share]
---
*Complete this lab report after finishing the coding portion. Your final commit should include both working code and a completed lab report.*
