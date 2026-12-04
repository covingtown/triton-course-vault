# CSE 21 — Lecture 05: Graph Algorithms & Shortest Paths

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the fundamental algorithmic and theoretical foundations of graph theory, graph traversal, single-source shortest paths, and combinatorial optimization (specifically the Traveling Salesperson Problem). The curriculum bridges structural graph taxonomy—including directed/undirected multigraphs, hypercubes, bipartite graphs, and DAGs—with exact algorithmic paradigms for pathfinding and network optimization. Core algorithmic engines examined include Breadth-First Search (BFS), Depth-First Search (DFS), Bellman-Ford, Dijkstra's algorithm, Topological Sorting, and Bellman's algorithm for acyclic networks. Special emphasis is placed on computational complexity, dynamic programming formulations, distance relaxation mechanics, negative cycle detection, and polynomial-time versus NP-complete optimization barriers (e.g., Euler Tours vs. Hamilton Tours and TSP approximations).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Graph Theory & Structural Taxonomies (Slides 1–23)
- **Graph Definitions & Formal Notation**: A directed graph $G = (V, E)$ consists of a finite set of vertices $n = |V|$ and a finite set of directed edges (arcs) $m = |E|$. Each edge $e = (u, v)$ connects an initial vertex $u$ to a terminal vertex $v$, where $u$ and $v$ are adjacent or neighbors `(Slides 8)`.
- **Degree Mechanics**: 
  - In-degree $\text{indeg}(v) = \text{deg}^{-}(v)$ counts incoming terminal edges (loops contribute 1) `(Slides 8)`.
  - Out-degree $\text{outdeg}(v) = \text{deg}^{+}(v)$ counts outgoing initial edges (loops contributes 1) `(Slides 8)`.
  - Sources satisfy $\text{indeg}(u) = 0$; sinks satisfy $\text{outdeg}(v) = 0$ `(Slides 8)`.
  - For undirected graphs, degree $\text{deg}(v)$ counts all incident edges (loops contribute twice) `(Slides 9)`.
- **Graph Classes**:
  - *Simple Graph*: Undirected graph with no loops and no parallel edges `(Slides 10)`.
  - *Multigraph*: Undirected graph with no loops but multiple edges between pairs of vertices `(Slides 10)`.
  - *Complete Graph ($K_n$)*: Simple graph containing exactly one edge between each pair of distinct vertices `(Slides 14)`.
  - *Hypercube ($Q_n$)*: Graph representing $2^n$ bit strings of length $n$, where vertices are adjacent iff they differ in exactly one bit position `(Slides 15)`.
  - *Bipartite Graph*: Simple graph whose vertex set $V$ partitions into two disjoint sets $V_1, V_2$ such that every edge connects $V_1$ to $V_2$ `(Slides 16)`.
- **Connected Components**: An undirected graph is connected if a path exists between every pair of distinct vertices `(Slides 17)`. A directed graph is *strongly connected* if paths exist mutually between $a$ and $b$; it is *weakly connected* if its underlying undirected graph is connected `(Slides 18)`.
- **Matrix vs. List Representations**: 
  - *Adjacency Matrix*: $n \times n$ matrix requiring $\mathcal{O}(n^2)$ space `(Slides 21)`. Inefficient for sparse graphs where edge density is low.
  - *Adjacency List*: Array of linked lists requiring $\mathcal{O}(n + m)$ space, highly efficient for sparse networks `(Slides 23)`.

### Graph Search, Euler, and Hamilton Tours (Stages 24–43)
- **Euler Tours & Fleury's Algorithm**:
  - *Euler Circuit*: A path traversing each edge exactly once, existing iff every vertex has an even degree `(Slides 30, 31)`.
  - *Euler Path*: Exists iff there are exactly two odd-degree vertices `(Slides 32)`.
  - *Fleury's Algorithm*: Constructs Euler circuits/paths by successively choosing edges that are *not* bridges unless no alternative exists, running in polynomial time `(Slides 30–32)`.
- **Hamilton Tours & NP-Completeness**:
  - *Hamilton Tour*: A path where each vertex occurs exactly once `(Slides 33)`.
  - Finding a Hamilton cycle has exponential worst-case time complexity and is **NP-complete** (associated with the Traveling Salesperson Problem) `(Slides 33)`.
- **Graph Search Primitives (BFS & DFS)**:
  - *Breadth-First Search (BFS)*: Explores graph level by level using a queue, calculating shortest distances in unweighted graphs in $\mathcal{O}(n + m)$ time `(Slides 36, 40)`.
  - *Depth-First Search (DFS)*: Explores deeply using recursion/stacks. Identifies connected components, cycles, articulation points, and topological orderings, but fails to find shortest paths in weighted graphs `(Slides 42–43)`.

### Topological Sorting & DAGs (Slides 64–71)
- **Directed Acyclic Graphs (DAGs)**: Directed graphs with no cycles. Every DAG has at least one source $s$, and $G$ is a DAG iff $G - s$ is a DAG `(Slides 65)`.
- **Topological Ordering**: Linear ordering of vertices such that for every directed edge $v \to w$, $v$ precedes $w$ `(Slides 65)`.
- **Kahn's In-Degree Algorithm**: Maintains a set/queue $S$ of all nodes with incoming degree zero, iteratively removing nodes and decrementing incoming edges of neighbors, running in $\mathcal{O}(n + m)$ time `(Slides 66)`.

### Single-Source Shortest Paths (Slides 72–120)
- **Problem Statement**: Given a directed graph $G = (V, E)$, a designated start node $s$, and edge costs $c(u, v)$ (which can be negative), find the shortest path length $\delta(s, v)$ to all nodes `(Slides 74)`. Path failure conditions occur if no path exists or if the path traverses a **negative cycle** `(Slides 77)`.
- **Core Subroutines**: All shortest path algorithms rely on `initialize(G, s)` and `relax(u, v)` `(Slides 78)`:
  - `initialize(G, s)` sets $d[s] = 0$ and $d[v] = \infty$ for all $v \neq s$ `(Slides 78)`.
  - `relax(u, v)` checks if $d[v] > d[u] + c(u, v)$, updating $d[v] = d[u] + c(u, v)$ if true `(Slides 78)`.
- **Algorithm 1: Bellman-Ford Algorithm** (`(Slides 80–93)`):
  - *Mechanics*: Performs $n-1$ iterations over all edges. Iteration $n$ detects negative cycles if any distance value changes `(Slides 80, 91)`.
  - *Runtime*: $\mathcal{O}(n \cdot m)$ `(Slides 74)`.
- **Algorithm 2: Dijkstra's Algorithm** (`(Slides 95–107)`):
  - *Mechanics*: Greedy approach operating exclusively on non-negative edge weights $c(u, v) \ge 0$. Extracted via min-priority queues.
  - *Runtime*: $\mathcal{O}(n \log n + m)$ `(Slides 74)`.
- **Algorithm 3: Bellman's Algorithm for Acyclic Networks (DAG Shortest Paths)** (`(Slides 110–120)`):
  - *Mechanics*: Relaxes edges in topological sort order. Processes each vertex once in linear order.
  - *Runtime*: $\mathcal{O}(n + m)$ `(Slides 74, 116)`.

### Combinatorial Optimization: Traveling Salesperson Problem (Slides 121–135)
- **Problem Definition**: Find the shortest possible roundtrip visiting each city exactly once and returning to the origin `(Slides 121)`.
- **Computational Intractability**: With $n$ vertices besides start node $O$, there are $\frac{(n-1)!}{2}$ possible roundtrips in undirected graphs `(Slides 125, 126)`. Complete enumeration scales exponentially, rendering $n \ge 33$ computationally infeasible relative to the age of the universe `(Slides 127–128)`.
- **Approximation Algorithms**:
  - *MST-Algorithm*: Achieves an approximation factor of $2$ by doubling MST edges, constructing an Eulerian circuit, and applying triangle inequality shortcuts `(Slides 130–135)`.
  - *Christofides' Algorithm*: Achieves an approximation factor of $1.5$ `(Slides 130)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Edge Relaxation (`relax(u,v)`)** | Fundamental operation checking whether path length to $v$ can be shortened via $u$: if $d[v] > d[u] + c(u, v)$, update $d[v] \gets d[u] + c(u, v)$ `(Slides 78)`. |
| **Euler Circuit** | A closed walk traversing every edge of a graph exactly once; exists if and only if every vertex in the connected component has an even degree `(Slides 30–31)`. |
| **Hamilton Tour** | A closed cycle visiting every vertex in the graph exactly once (except the start/end vertex); finding or verifying existence is NP-complete `(Slides 33)`. |
| **Bellman-Ford Algorithm** | Single-source shortest path algorithm handling negative edge weights; performs $n-1$ edge relaxation passes and detects negative cycles on the $n$-th pass with $\mathcal{O}(n \cdot m)$ runtime `(Slides 74, 80, 91)`. |
| **Dijkstra's Algorithm** | Greedy shortest path algorithm restricted to non-negative edge weights ($c(u, v) \ge 0$), expanding vertices in order of minimum tentative distance with $\mathcal{O}(n \log n + m)$ runtime `(Slides 74, 95)`. |
| **Bellman's Algorithm (DAG)** | Linear-time single-source shortest path algorithm for directed acyclic graphs; relaxes edges by visiting vertices strictly in topological sort order, achieving $\mathcal{O}(n + m)$ runtime `(Slides 74, 116)`. |
| **Topological Ordering** | A linear ordering of vertices in a directed acyclic graph such that for every directed edge $v \to w$, vertex $v$ appears before $w$ in the sequence `(Slides 65)`. |
| **Traveling Salesperson Problem (TSP)** | Combinatorial optimization problem seeking the minimum-cost Hamilton cycle visiting all vertices and returning to the origin; intractable ($\mathcal{O}(n!)$ search space) `(Slides 121, 126)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Single-Source Shortest Path Problem"] --> B["Check Edge Weights & Graph Topology"]
    
    B -->|"Contains Negative Edge Weights"| C["Bellman-Ford Algorithm"]
    C -->|"O(n * m) Runtime"| C1["Performs n-1 relaxation passes + nth pass for negative cycle detection"]
    
    B -->|"Non-Negative Edge Weights Only (c >= 0)"| D["Dijkstra's Algorithm"]
    D -->|"O(n log n + m) Runtime"| D1["Greedy min-priority queue extraction of minimum distance vertices"]
    
    B -->|"Directed Acyclic Graph (DAG)"| E["Bellman's Algorithm for DAGs"]
    E -->|"O(n + m) Runtime"| E1["Relax edges in strict Topological Sort order"]
```

---

## 4. Quantitative & Statistical Formalism

- **Shortest Path Subpath Lemma**: Subpaths of shortest paths are themselves shortest paths `(Slides 78)`:
  $$\delta(s, v) = \delta(s, u) + c(u, v) \quad \text{for edge } (u, v) \in E$$
- **Bellman-Ford Dynamic Programming Recurrence**: Minimum distance to vertex $v$ with at most $k$ jumps:
  $$\text{dist}_k(s, v) = \min \left( \text{dist}_{k-1}(s, v), \min_{(u,v) \in E} \left( \text{dist}_{k-1}(s, u) + c(u, v) \right) \right)$$
- **Triangle Inequality for Metric Spaces & TSP Approximations**:
  $$\delta(u, x) + \delta(x, v) \ge \delta(u, v)$$
- **Combinatorial Roundtrip Enumeration Size**:
  $$\text{Total Roundtrips} = \frac{(n-1)!}{2} \quad (\text{for undirected graphs with } n \text{ vertices plus origin } O)$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Shortest Path Algorithm Selection
> You are given a directed graph $G = (V, E)$ containing negative edge weights, but guaranteed to have **no negative cycles**. Which of the following algorithms can correctly compute single-source shortest paths, and what is its asymptotic runtime?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** The **Bellman-Ford algorithm** must be used because Dijkstra's algorithm fails when negative edge weights are present (due to its greedy assumptions). Bellman-Ford correctly handles negative edge weights and runs in **$\mathcal{O}(n \cdot m)$** time by performing $n-1$ iterations over all graph edges `(Slides 74, 80)`.

---

> [!question] Drill 2: Negative Cycle Detection Mechanics
> Explain the exact mechanism by which the Bellman-Ford algorithm detects the presence of a negative cycle reachable from the source $s$.
> 
> > [!faq]- Click to reveal solution
> > **Answer:** Given that any simple shortest path contains at most $n-1$ edges, Bellman-Ford executes exactly $n-1$ relaxation iterations to find all shortest paths in the absence of negative cycles `(Slides 90)`. To detect a negative cycle, the algorithm runs for **one additional iteration (iteration $n$)**. If any distance value $d[v]$ is successfully updated (decreased) during iteration $n$, a negative cycle is definitively present in the graph `(Slides 91)`.

---

> [!question] Drill 3: Topological Sorting & DAG Shortest Paths
> Why is Bellman's algorithm for acyclic networks significantly faster ($\mathcal{O}(n + m)$) than Bellman-Ford ($\mathcal{O}(n \cdot m)$)? What structural property of DAGs enables this efficiency?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** DAGs contain no cycles, allowing vertices to be linearly ordered via **Topological Sorting** in $\mathcal{O}(n + m)$ time `(Slides 65, 116)`. By processing and relaxing outgoing edges strictly in topological order, each vertex is visited exactly once with absolute certainty that no subsequent incoming path updates will arrive, eliminating the need for $n-1$ brute-force global edge scans `(Slides 118)`.