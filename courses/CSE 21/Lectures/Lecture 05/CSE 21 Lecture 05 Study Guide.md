# CSE 21 Lecture 05: Graph Algorithms

## What this lecture is about

Graphs capture relationships between objects in a visual way, and they are important in many applications [[CSE21 5 Graph Algorithms.pdf#page=2|S2]] [[CSE21 5 Graph Algorithms.pdf#page=3|S3]]. This material builds the vocabulary of graphs, with $n=|V|$ and $m=|E|$ for the numbers of vertices and edges [[CSE21 5 Graph Algorithms.pdf#page=8|S8]], and then runs the basic graph algorithms by hand on small examples.

## Where graph theory started

In 1736 Euler asked whether a path exists that crosses each of the seven bridges of Königsberg exactly once [[CSE21 5 Graph Algorithms.pdf#page=4|S4]]. His idea was that it does not matter where exactly you are inside a land area: you must come and go via a bridge, so collapse each whole area to a point [[CSE21 5 Graph Algorithms.pdf#page=7|S7]]. The four land areas become the vertices $a$, $b$, $c$, $d$ and the seven bridges become edges, with two parallel edges between $a$ and $b$ and two between $b$ and $c$.

```mermaid
flowchart LR
    a --- b
    a --- b
    b --- c
    b --- c
    a --- d
    b --- d
    c --- d
```
The collapsed Königsberg multigraph, as drawn on [[CSE21 5 Graph Algorithms.pdf#page=7|S7]].

An **Euler tour** of a graph is a path where each edge occurs exactly once [[CSE21 5 Graph Algorithms.pdf#page=29|S29]]. The Königsberg question is therefore the question whether this multigraph has an Euler tour (the rules for answering it are below).

## Graph vocabulary

### Directed graphs

A directed graph is $G = (V,E)$, where $V$ is a finite set of vertices with $n=|V|$ and $E$ is a finite set of edges with $m=|E|$ [[CSE21 5 Graph Algorithms.pdf#page=8|S8]]. An edge is an ordered pair $e = (u,v)$ [[CSE21 5 Graph Algorithms.pdf#page=8|S8]]. The example has $V=\{A, B, C, D\}$ and five edges: $e_1=(D,B)$, $e_2=(B,C)$, $e_3=(C,D)$, $e_4=(D,A)$, $e_5=(B,D)$ [[CSE21 5 Graph Algorithms.pdf#page=8|S8]].

```mermaid
flowchart LR
    D -->|e1| B
    B -->|e2| C
    C -->|e3| D
    D -->|e4| A
    B -->|e5| D
```
The example digraph, as drawn on [[CSE21 5 Graph Algorithms.pdf#page=8|S8]].

> [!definition] Directed-graph terms
> For an edge $e=(u,v)$: $u$ and $v$ are **adjacent** (neighbors); $u$ is the **initial vertex** and $v$ the **terminal vertex**; $e$ connects $u$ and $v$ and is **incident** with both; if $u=v$, $e$ is a **loop** [[CSE21 5 Graph Algorithms.pdf#page=8|S8]].
> $indeg(v) = deg^-(v)$, the in-degree, is the number of edges with $v$ as their terminal vertex; $outdeg(v) = deg^+(v)$, the out-degree, is the number of edges with $v$ as their initial vertex. A loop contributes 1 to each [[CSE21 5 Graph Algorithms.pdf#page=8|S8]].
> If $indeg(u)=0$, $u$ is a **source**; if $outdeg(v)=0$, $v$ is a **sink** [[CSE21 5 Graph Algorithms.pdf#page=8|S8]].

### Undirected graphs

In an undirected graph an edge from $u$ to $v$ is also an edge from $v$ to $u$, so edges carry no arrows and are assumed to go both ways [[CSE21 5 Graph Algorithms.pdf#page=9|S9]]. An edge is written $e=\{u,v\}$, and $u$ and $v$ are its **endpoints** [[CSE21 5 Graph Algorithms.pdf#page=9|S9]]. The degree $deg(v)$ is the number of edges incident with $v$, and a loop contributes **twice** [[CSE21 5 Graph Algorithms.pdf#page=9|S9]]. The example uses $e_1=\{B,D\}$, $e_2=\{B,C\}$, $e_3=\{C,D\}$, $e_4=\{A,D\}$ [[CSE21 5 Graph Algorithms.pdf#page=9|S9]].

```mermaid
flowchart LR
    B --- D
    B --- C
    C --- D
    A --- D
```
The example undirected graph, as drawn on [[CSE21 5 Graph Algorithms.pdf#page=9|S9]].

> [!warning] Common confusion
> A loop adds 1 to a directed vertex's in-degree and 1 to its out-degree, but adds 2 to an undirected vertex's degree [[CSE21 5 Graph Algorithms.pdf#page=8|S8]] [[CSE21 5 Graph Algorithms.pdf#page=9|S9]].

### Simple graphs and multigraphs

| Name | Definition |
| --- | --- |
| Simple graph | undirected graph with no loops and no parallel edges [[CSE21 5 Graph Algorithms.pdf#page=10\|S10]] |
| Simple directed graph | directed graph with no loops and no parallel edges [[CSE21 5 Graph Algorithms.pdf#page=10\|S10]] |
| Multigraph | undirected graph with no loops but multiple edges between a pair of vertices [[CSE21 5 Graph Algorithms.pdf#page=10\|S10]] |

### Paths, circuits and cycles

A path $x_0, x_1, \ldots, x_n$ from $u=x_0$ to $v=x_n$ of length $n \ge 1$ is a sequence of $n$ edges; its length is the number of edges [[CSE21 5 Graph Algorithms.pdf#page=11|S11]]. Three special kinds of path [[CSE21 5 Graph Algorithms.pdf#page=11|S11]]:

| Term | Condition |
| --- | --- |
| simple path | does not contain the same edge more than once |
| circuit | begins and ends at the same vertex $u$ and has length $\ge 1$ [[CSE21 5 Graph Algorithms.pdf#page=11\|S11]] |
| cycle | a circuit that does not repeat vertices (besides $u$) [[CSE21 5 Graph Algorithms.pdf#page=11\|S11]] |

> [!warning] Common confusion
> "Simple" for a path is about repeated **edges**. The condition about repeated **vertices** is what makes a circuit a cycle [[CSE21 5 Graph Algorithms.pdf#page=11|S11]].

### How many edges can a graph have?

Two multiple-choice questions ask for the maximum number of edges: one for a simple undirected graph on $n$ vertices (options $n^2$, $n^2/2$, $n(n-1)/2$, $n(n+1)/2$, $n$) and one for the number of ordered pairs $(u,v)$ in a directed graph on $n$ vertices (options $n$, $2n$, $n^2$, $n(n-1)/2$, $2^n$). Each is to be proved by induction [[CSE21 5 Graph Algorithms.pdf#page=12|S12]] [[CSE21 5 Graph Algorithms.pdf#page=13|S13]]. Neither slide marks an answer, so the directed answer is not given in the materials. For the undirected case, the number of edges satisfies $m < n(n-1)/2$ [[CSE21 5 Graph Algorithms.pdf#page=63|S63]].

## Families of graphs

**Complete graphs.** A complete graph on $n$ vertices, $K_n$, is a simple graph with exactly one edge between each pair of distinct vertices. A simple graph with at least one pair of distinct vertices not joined by an edge is **noncomplete** [[CSE21 5 Graph Algorithms.pdf#page=14|S14]].

> [!figure] Drawings: complete graphs K1 through K6
> $K_1$ is a single dot, $K_2$ a single edge, $K_3$ a triangle, $K_4$ a square with both diagonals; $K_5$ and $K_6$ are pentagon and hexagon drawings with every pair joined. [[CSE21 5 Graph Algorithms.pdf#page=14|S14]]

**Hypercubes.** The $n$-dimensional hypercube $Q_n$ has vertices representing the $2^n$ bit strings of length $n$, and two vertices are adjacent if and only if their bit strings differ in exactly one bit position [[CSE21 5 Graph Algorithms.pdf#page=15|S15]].

> [!figure] Drawings: hypercubes Q1, Q2, Q3
> $Q_1$ is an edge joining 0 and 1. $Q_2$ is a square on 00, 01, 10, 11. $Q_3$ is a cube whose eight corners are labelled 000 through 111. [[CSE21 5 Graph Algorithms.pdf#page=15|S15]]

**Bipartite graphs.** A simple graph $G$ is bipartite if its vertex set $V$ can be partitioned into two disjoint sets $V_1$ and $V_2$ so that every edge connects a vertex in $V_1$ to a vertex in $V_2$; no edge joins two vertices in $V_1$ or two in $V_2$. The pair $(V_1,V_2)$ is a **bipartition** [[CSE21 5 Graph Algorithms.pdf#page=16|S16]]. The complete bipartite graph $K_{m,n}$ has its vertices split into subsets of $m$ and $n$ vertices, with an edge between two vertices if and only if one is in the first subset and the other in the second [[CSE21 5 Graph Algorithms.pdf#page=16|S16]].

> [!figure] Drawings: complete bipartite graphs K2,3, K3,3, K3,5, K2,6
> Each is drawn as two rows of dots, with every dot in the top row joined to every dot in the bottom row. [[CSE21 5 Graph Algorithms.pdf#page=16|S16]]

## Connectivity and trees

An undirected graph is **connected** if there is a path between every pair of distinct vertices. A disconnected graph breaks into pieces that are each connected, called **connected components** [[CSE21 5 Graph Algorithms.pdf#page=17|S17]].

For directed graphs there are two notions [[CSE21 5 Graph Algorithms.pdf#page=18|S18]]:

| Term | Condition |
| --- | --- |
| strongly connected | there is a path from $a$ to $b$ and from $b$ to $a$ whenever $a$ and $b$ are vertices in the graph [[CSE21 5 Graph Algorithms.pdf#page=18\|S18]] |
| weakly connected | there is a path between every two vertices in the underlying undirected graph [[CSE21 5 Graph Algorithms.pdf#page=18\|S18]] |

> [!figure] Drawings: a strongly connected and a weakly connected digraph on a, b, c, d, e
> The top graph is a loop of arrows a, b, d, e, with a triangle detour through c between b and d, so every vertex can reach every other. In the bottom graph some arrows point the other way, so you cannot get from every vertex back to every other, yet ignoring arrow directions still connects all five vertices. [[CSE21 5 Graph Algorithms.pdf#page=18|S18]]

### Trees

An undirected **tree** is a connected undirected graph with no cycles. Any tree is a simple graph, has a unique simple path between any two vertices, and a tree with $n$ vertices has $n-1$ edges [[CSE21 5 Graph Algorithms.pdf#page=19|S19]]. Four small drawings (a) to (d) are posed as "which of them are trees?", with no answers marked [[CSE21 5 Graph Algorithms.pdf#page=19|S19]].

A **rooted** (directed) tree designates one vertex as the root and directs each edge away from it, so every vertex has exactly one edge pointing to it except the root, which has none [[CSE21 5 Graph Algorithms.pdf#page=19|S19]]. If $u$ is the unique vertex with a directed edge to $v$, then $u$ is the **parent** of $v$ and $v$ is a **child** of $u$. A **leaf** has no children; vertices with children are **internal** [[CSE21 5 Graph Algorithms.pdf#page=19|S19]].

Vocabulary for rooted and binary trees [[CSE21 5 Graph Algorithms.pdf#page=20|S20]]:

| Term | Meaning |
| --- | --- |
| level of $v$ | length of the unique path from the root to $v$; the root has level 0 [[CSE21 5 Graph Algorithms.pdf#page=20\|S20]] |
| height | maximum level of any vertex |
| binary tree | rooted tree where every vertex has no more than two children [[CSE21 5 Graph Algorithms.pdf#page=20\|S20]] |
| balanced (height $h$) | all leaves are at levels $h$ or $h-1$ [[CSE21 5 Graph Algorithms.pdf#page=20\|S20]] |
| full binary tree | every internal vertex has exactly two children |
| complete binary tree | a full binary tree in which every leaf is at the same level [[CSE21 5 Graph Algorithms.pdf#page=20\|S20]] |

A binary tree of height $h$ has at most $2^h$ leaves and between $h+1$ and $2^{h+1}-1$ vertices, and a full binary tree with $i$ internal vertices has $n=2i+1$ vertices [[CSE21 5 Graph Algorithms.pdf#page=20|S20]].

## Representing graphs

An **adjacency matrix** stores a graph in $O(n^2)$ space [[CSE21 5 Graph Algorithms.pdf#page=21|S21]]. Entry $(i,j)$ is 1 when there is an edge from $i$ to $j$ and 0 otherwise. Here is the directed example, whose vertex 5 carries a loop, as given [[CSE21 5 Graph Algorithms.pdf#page=21|S21]]:

| | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1 | 0 | 0 | 1 | 0 | 1 |
| 4 | 1 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 1 | 0 | 1 | 0 |
| 6 | 0 | 1 | 0 | 1 | 1 | 0 |

The undirected example is symmetric, because every edge runs both ways [[CSE21 5 Graph Algorithms.pdf#page=21|S21]]:

| | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 1 | 1 | 0 | 0 |
| 2 | 1 | 0 | 0 | 0 | 0 | 1 |
| 3 | 1 | 0 | 0 | 1 | 1 | 1 |
| 4 | 1 | 0 | 1 | 0 | 0 | 1 |
| 5 | 0 | 0 | 1 | 0 | 0 | 1 |
| 6 | 0 | 1 | 1 | 1 | 1 | 0 |

A matrix is inefficient for a graph without many edges, meaning one whose edge density is low compared with the number of vertices [[CSE21 5 Graph Algorithms.pdf#page=22|S22]]. For such graphs use an **adjacency list**, which takes $O(n+m)$ space [[CSE21 5 Graph Algorithms.pdf#page=22|S22]] [[CSE21 5 Graph Algorithms.pdf#page=23|S23]]: each vertex has a list of its neighbors (for the directed graph, its out-neighbors).

| Vertex | Directed example: list | Undirected example: list |
| --- | --- | --- |
| 1 | 2, 3 | 2, 3, 4 |
| 2 | (empty) | 1, 6 |
| 3 | 1, 4, 6 | 1, 4, 5, 6 |
| 4 | 1 | 1, 3, 6 |
| 5 | 3, 5 | 3, 6 |
| 6 | 2, 4, 5 | 2, 3, 4, 5 |

Both lists are read off [[CSE21 5 Graph Algorithms.pdf#page=23|S23]].

## Euler and Hamilton tours

### Euler tours

Whether a graph has an Euler tour depends only on vertex degrees [[CSE21 5 Graph Algorithms.pdf#page=30|S30]]:

| Degrees | Result |
| --- | --- |
| only even-degree vertices | Euler circuit |
| exactly two odd-degree vertices | Euler path |
| three or more odd-degree vertices | neither an Euler circuit nor an Euler path [[CSE21 5 Graph Algorithms.pdf#page=30\|S30]] |

Finding an Euler circuit or Euler path is fast, solvable in polynomial time, by Fleury's algorithm (1883) [[CSE21 5 Graph Algorithms.pdf#page=30|S30]].

**Fleury's algorithm, for a circuit** (all degrees even): choose an arbitrary vertex of a connected multigraph and form a circuit by choosing edges one after another. Once an edge is chosen, it is removed [[CSE21 5 Graph Algorithms.pdf#page=31|S31]].

**Fleury's algorithm, for a path** (exactly two odd vertices): start at a vertex of odd degree, then choose edges successively so that each edge begins where the last one ends, and so that the chosen edge is not a bridge unless there is no alternative [[CSE21 5 Graph Algorithms.pdf#page=32|S32]]. A **bridge** is an edge whose removal would disconnect $G$; in the example, removing $(4,5)$ would do so [[CSE21 5 Graph Algorithms.pdf#page=32|S32]].

> [!figure] Graph: two four-cycles joined by the bridge (4,5)
> Vertices 1, 2, 4, 3 form one cycle and vertices 5, 7, 8, 6 form another, joined only by the edge (4,5), which is highlighted as the bridge. In the circuit version, a second parallel edge joins 4 and 5. [[CSE21 5 Graph Algorithms.pdf#page=32|S32]] [[CSE21 5 Graph Algorithms.pdf#page=31|S31]]

### Hamilton tours

A **Hamilton tour** of a graph is a path where each vertex occurs exactly once [[CSE21 5 Graph Algorithms.pdf#page=33|S33]]. The best known algorithms for finding a Hamilton cycle, or deciding that none exists, have exponential worst-case time in the number of vertices, and the problem is NP-complete; it leads to the Travelling Salesperson Problem (TSP) [[CSE21 5 Graph Algorithms.pdf#page=33|S33]].

| | Euler tour | Hamilton tour |
| --- | --- | --- |
| each ... occurs exactly once | edge | vertex |
| deciding whether one exists | by vertex degrees, fast (polynomial) [[CSE21 5 Graph Algorithms.pdf#page=30\|S30]] | NP-complete, exponential worst case [[CSE21 5 Graph Algorithms.pdf#page=33\|S33]] |

Both rows come from [[CSE21 5 Graph Algorithms.pdf#page=29|S29]] [[CSE21 5 Graph Algorithms.pdf#page=30|S30]] [[CSE21 5 Graph Algorithms.pdf#page=33|S33]].

Two drawing exercises close the topic: a graph with a Hamiltonian cycle but no Euler circuit, and a graph with an Euler circuit but no Hamiltonian cycle [[CSE21 5 Graph Algorithms.pdf#page=33|S33]].

> [!figure] Drawings: the two exercise graphs
> The first drawing is four vertices at the corners of a square joined by all sides and both diagonals; the second is a bowtie, two triangles that share a center vertex. [[CSE21 5 Graph Algorithms.pdf#page=33|S33]]

## Graph search: BFS and DFS

### Distance

In a graph with at least two vertices $u$ and $v$, the **distance** from $u$ to $v$ is the length of the shortest path from $u$ to $v$. If there is no path the distance is infinite, and the distance from a vertex to itself is 0 [[CSE21 5 Graph Algorithms.pdf#page=35|S35]].

### Breadth-first search (BFS)

BFS works on directed or undirected graphs. Given $G=(V,E)$ and a start vertex $s$, it computes $dist(u)$, the distance from $s$ to every reachable $u$, and leaves $dist(u)=\infty$ for unreachable vertices [[CSE21 5 Graph Algorithms.pdf#page=36|S36]].

```text
procedure BFS(G, s)
for each vertex u in V:
    dist(u) = ∞
dist(s) = 0
Q = [s]                      (queue just containing s)
while Q is not empty
    u = eject(Q)
    for all edges (u,v) in E
        if dist(v) = ∞ then
            inject(Q, v)
            dist(v) = dist(u) + 1
```
The example graph and queue, as shown on [[CSE21 5 Graph Algorithms.pdf#page=36|S36]].

Eject means de-queue and inject means en-queue [[CSE21 5 Graph Algorithms.pdf#page=36|S36]]. The queue starts with just $s$, the only node at distance 0. For each later distance there is a point when the queue holds all the nodes at distance $d$ and nothing else; as these nodes are ejected, their undiscovered neighbors are injected at the end of the queue [[CSE21 5 Graph Algorithms.pdf#page=36|S36]].

The example graph and the queue contents at each distance:

```mermaid
flowchart LR
    s --> A
    s --> B
    A --> C
    A --> E
    A --> B
    C --> E
    E --> B
    B --> D
    D --> E
```
The example graph and queue, as shown on [[CSE21 5 Graph Algorithms.pdf#page=36|S36]].

| Queue | Distance |
| --- | --- |
| s | dist = 0 |
| A B | dist = 1 |
| C E D | dist = 2 |
| empty | |

The example graph and queue, as shown on [[CSE21 5 Graph Algorithms.pdf#page=36|S36]].

**Correctness.** The proof is by induction on the distance $d$ [[CSE21 5 Graph Algorithms.pdf#page=37|S37]].

> [!definition] Loop invariant for BFS
> For each $d=0, 1, 2, \ldots$ there is a moment after an iteration through the while-loop at which (1) all nodes at distance $< d$ from $s$ have their distances correctly set, (2) all other nodes have their distances set to infinity, and (3) the queue contains exactly the nodes at distance $d$ [[CSE21 5 Graph Algorithms.pdf#page=37|S37]].

Induction base: $d=0$ and $dist(s)=0$. Inductive hypothesis: the invariant for $d-1$. Inductive step: during the $d$-th run through the while-loop, a vertex $u$ with distance $d-1$ from $s$ is ejected; among its adjacent vertices $v$, only those with $dist(v)=\infty$ are injected, and each gets $dist(v) = dist(u)+1 = d-1+1 = d$ [[CSE21 5 Graph Algorithms.pdf#page=37|S37]].

**Running time** is $O(n+m)$ [[CSE21 5 Graph Algorithms.pdf#page=38|S38]]. Count the work against the pseudocode, with $n=|V|$ and $m=|E|$ [[CSE21 5 Graph Algorithms.pdf#page=38|S38]]:

| Work | Count |
| --- | --- |
| initialization | $n$ [[CSE21 5 Graph Algorithms.pdf#page=38\|S38]] |
| injections | $n$ [[CSE21 5 Graph Algorithms.pdf#page=38\|S38]] |
| ejections | $n$ [[CSE21 5 Graph Algorithms.pdf#page=38\|S38]] |
| increasing distance values | $n$ [[CSE21 5 Graph Algorithms.pdf#page=38\|S38]] |
| looking at each edge exactly one time | $m$ [[CSE21 5 Graph Algorithms.pdf#page=38\|S38]] |

Each vertex is injected exactly once and ejected exactly once. In the solution tree each tree edge corresponds to a graph edge, but a vertex can appear twice in the tree when there are two paths to it (B in the example) [[CSE21 5 Graph Algorithms.pdf#page=38|S38]].

**Shortest path tree.** Recording $prev(v)=u$ whenever $v$ is injected from $u$ lets BFS output the shortest path tree along with the $dist$ values [[CSE21 5 Graph Algorithms.pdf#page=39|S39]].

### Depth-first search (DFS)

DFS is a method to explore a graph in a systematic way; this version is for directed graphs [[CSE21 5 Graph Algorithms.pdf#page=41|S41]].

```text
procedure DFS(G)
t = 0
for all u in V do
    if color(u) = white then DFS-Visit

procedure DFS-Visit(u)
color(u) = gray
t++
d[u] = t
for all v in V with (u,v) in E do
    if color(v) = white then
        DFS-Visit(v)
color(u) = black
```
The pseudocode above, as printed on [[CSE21 5 Graph Algorithms.pdf#page=41|S41]].

Because it is recursive, DFS uses a stack, and its running time is $O(n+m)$ [[CSE21 5 Graph Algorithms.pdf#page=41|S41]]. Finding the DFS loop invariant and proving correctness are left as an exercise, as is the time analysis [[CSE21 5 Graph Algorithms.pdf#page=41|S41]].

The informal versions to run by hand: BFS marks all unmarked adjacent vertices of the current vertex in lexicographic order, left to right, and repeats; DFS marks the neighbor of the current vertex with the smallest number (if not yet marked) and repeats, until all vertices are marked [[CSE21 5 Graph Algorithms.pdf#page=40|S40]] [[CSE21 5 Graph Algorithms.pdf#page=42|S42]].

> [!figure] Graph: practice graph for tracing BFS and DFS from s
> Directed graph on the vertices s, K, M, E, D, C, B, T, P. Arrows run s to K, s to M, s to D, K to M, K to C, M to E, D to B, B to s, T to s, T to C, P to T, P to B. No traversal order is shown. [[CSE21 5 Graph Algorithms.pdf#page=40|S40]] [[CSE21 5 Graph Algorithms.pdf#page=42|S42]]

**What search is good for** [[CSE21 5 Graph Algorithms.pdf#page=43|S43]]: determining if a graph has a circuit, finding strongly connected components of a directed graph, finding which vertices a given vertex can reach, finding a spanning tree, finding a path from a vertex $s$ to a vertex $v$, carrying out a topological sort, and finding sinks and sources in directed acyclic graphs. DFS is not good for finding shortest distances between vertices. BFS does not restart at other connected components, since all vertices not connected to the start vertex are at distance infinity [[CSE21 5 Graph Algorithms.pdf#page=43|S43]].

## Minimum spanning trees

A **spanning tree** of a simple graph $G$ is a subgraph of $G$ (a subset of its edges) that is a tree containing every vertex of $G$. A **minimum spanning tree** in a connected weighted graph is a spanning tree with the smallest possible sum of edge weights [[CSE21 5 Graph Algorithms.pdf#page=45|S45]].

Motivation: a business leasing phone lines to connect its offices wants the lines to connect all offices at minimum total cost. The result should be a spanning tree, because if a network is not a tree you can always remove edges and save money. The same problem arises for electrical, hydraulic, TV cable, computer, road and water-pipe networks, so minimum spanning trees play a crucial role in network design [[CSE21 5 Graph Algorithms.pdf#page=46|S46]].

### Prim's algorithm

Prim's algorithm grows the tree outward from a start vertex, keeping a priority queue $Q$ of the vertices not yet in the tree. Each vertex's `key` is the cheapest edge cost connecting it to the tree so far [[CSE21 5 Graph Algorithms.pdf#page=47|S47]].

```text
procedure MST(G,s)
V := set of vertices of G;
S := set of vertices in the MST;
// maintain PQ Q on V\S where
// v.key = min{c(u,v) | u in S}
// initially, Q stores V (start vertex s)
s.key := 0;
v.key := ∞ for v in V\{S};

while (Q is not empty)
    u := ExtractMin(Q);
    for all {u,v}
        if (v in Q and c(u,v) < v.key)
        then
        {
            v.key := c(u,v);    // decrease_key
            v.parent := u;
        }

return {v, v.parent} | v in V};
```
The example graph and pseudocode, as shown on [[CSE21 5 Graph Algorithms.pdf#page=47|S47]].

Each pass extracts the vertex with the smallest key, then looks only at the direct neighbors of that vertex and lowers any key it can improve [[CSE21 5 Graph Algorithms.pdf#page=48|S48]]. The example graph, started from $B$:

```mermaid
flowchart LR
    T ---|3| M
    T ---|4| K
    T ---|4| B
    B ---|2| K
    B ---|5| S
    K ---|3| M
    K ---|4| S
    K ---|5| N
    M ---|4| N
    S ---|6| N
```
The example graph and pseudocode, as shown on [[CSE21 5 Graph Algorithms.pdf#page=47|S47]].

Each row of the table is one pass; the label on the right is the vertex extracted, and a dash marks a vertex already in the tree [[CSE21 5 Graph Algorithms.pdf#page=53|S53]]:

| B | K | M | N | S | T | |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | ∞ | ∞ | ∞ | ∞ | ∞ | B |
| — | 2 | ∞ | ∞ | 5 | 4 | K |
| — | — | 3 | 5 | 4 | 4 | M |
| — | — | — | 4 | 4 | 3 | T |
| — | — | — | 4 | 4 | — | N |
| — | — | — | — | 4 | — | S |
| — | — | — | — | — | — | |

When two keys tie, the alphabetically earlier vertex is extracted first ($N$ before $S$ in the fifth row) [[CSE21 5 Graph Algorithms.pdf#page=51|S51]]. The final picture highlights four edges in red: $B$–$K$, $K$–$M$, $M$–$T$ and $K$–$S$; the table adds $N$ through $M$–$N$ (cost 4) [[CSE21 5 Graph Algorithms.pdf#page=53|S53]] [[CSE21 5 Graph Algorithms.pdf#page=51|S51]].

**Rules for the table version** [[CSE21 5 Graph Algorithms.pdf#page=55|S55]]: break ties by alphabetical order, and update a row value only if the new value is strictly smaller. In this second instance each entry shows the key with its parent in parentheses, and the last column lists the MST edge added [[CSE21 5 Graph Algorithms.pdf#page=55|S55]]:

| O | A | B | C | D | E | F | G | H | MST |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | O |
| X | 7 (O) | ∞ | ∞ | ∞ | 5 (O) | ∞ | 7 (O) | ∞ | O-E |
| X | 6 (E) | ∞ | ∞ | ∞ | X | 1 (E) | 2 (E) | 9 (E) | E-F |
| X | 2 (F) | 3 (F) | 4 (F) | 2 (F) | X | X | 2 (E) | 4 (F) | F-A |
| X | X | 3 (F) | 4 (F) | 2 (F) | X | X | 2 (E) | 4 (F) | F-D |
| X | X | 3 (F) | 4 (F) | X | X | X | 2 (E) | 1 (D) | D-H |
| X | X | 3 (F) | 4 (F) | X | X | X | 2 (E) | X | E-G |
| X | X | 3 (F) | 4 (F) | X | X | X | X | X | F-B |
| X | X | X | 4 (F) | X | X | X | X | X | F-C |
| X | X | X | X | X | X | X | X | X | |

The graph for this table [[CSE21 5 Graph Algorithms.pdf#page=55|S55]]:

```mermaid
flowchart LR
    O ---|7| A
    O ---|5| E
    O ---|7| G
    A ---|4| B
    A ---|6| E
    A ---|2| F
    B ---|6| C
    B ---|3| F
    C ---|4| F
    C ---|5| D
    D ---|2| F
    D ---|1| H
    E ---|1| F
    E ---|2| G
    E ---|9| H
    F ---|3| H
    G ---|5| H
```
The second Prim instance, as shown on [[CSE21 5 Graph Algorithms.pdf#page=55|S55]].

> [!figure] Photos: two more Prim instances worked on a chalkboard
> One chalkboard shows a weighted graph on S, A, B, C, D, E, F, G (edge weights such as 6, 12, 9, 5, 7, 14, 8, 3, 10, 15) beside a handwritten Prim table of key values, with X marking finished vertices [[CSE21 5 Graph Algorithms.pdf#page=56|S56]]. The other shows a weighted graph on O, F, G, H, A, N, I, J, K, M, C with edge weights (such as 8, 3, 7, 4, 2, 5, 6, 10, 13, 11, 12) and the chosen tree edges drawn as wavy lines [[CSE21 5 Graph Algorithms.pdf#page=57|S57]].

**Running time.** With a Fibonacci heap (Fredman/Tarjan), the priority queue supports extract_min in $O(\log n)$ and decrease_key in $O(1)$ amortized [[CSE21 5 Graph Algorithms.pdf#page=54|S54]].

| Work | Cost |
| --- | --- |
| initializing the PQ | $O(n)$ [[CSE21 5 Graph Algorithms.pdf#page=54\|S54]] |
| finding the adjacent vertices (with an adjacency list) | $O(m)$ [[CSE21 5 Graph Algorithms.pdf#page=54\|S54]] |
| $m \times$ decrease_key (Fibonacci heaps) | $O(m)$ [[CSE21 5 Graph Algorithms.pdf#page=54\|S54]] |
| $n \times$ ExtractMin | $O(n \log n)$ [[CSE21 5 Graph Algorithms.pdf#page=54\|S54]] |
| together | $O(n \log n + m)$ [[CSE21 5 Graph Algorithms.pdf#page=54\|S54]] |

The cost breakdown above, as given on [[CSE21 5 Graph Algorithms.pdf#page=54|S54]].

### Why Prim's algorithm is correct

Prim's algorithm is a **greedy** algorithm: it repeatedly makes the locally best choice, ignoring effects in the future. A graph can have an exponential number $O(2^m)$ of spanning trees, so trying them all is not an option [[CSE21 5 Graph Algorithms.pdf#page=58|S58]]. Greedy algorithms rely on two properties [[CSE21 5 Graph Algorithms.pdf#page=58|S58]] [[CSE21 5 Graph Algorithms.pdf#page=59|S59]]:

- **Optimal substructure:** when you can solve subproblems optimally, you get an optimal solution to the original problem [[CSE21 5 Graph Algorithms.pdf#page=58|S58]].
- **Greedy-choice property:** locally optimal choices lead to a globally optimal solution [[CSE21 5 Graph Algorithms.pdf#page=58|S58]].

For MST, a tree is a connected, acyclic (undirected) graph; a spanning tree of $G$ is a subset of the edges of $G$ that form a tree and touch all vertices; and the MST problem is: given $G=(V,E)$ and edge weights $w: E \to \mathbb{R}$, find a spanning tree $T$ of minimum weight $\sum_{e \in T} w(e)$ [[CSE21 5 Graph Algorithms.pdf#page=59|S59]].

**1. Optimal substructure.** Suppose $e=\{u,v\}$ is an edge of some MST. Merge $u$ and $v$ (contract the edge $e$) to get $G' = G/e$. The claim is that if you can find an MST $T'$ in $G/e$, then you get an MST in $G$ just by adding $e$. The proof compares weights: $T' \cup \{e\}$ weighs $w(T') + w(e)$, and $w(T')$ is at most the weight of an optimal tree of $G$ with $e$ removed, so $T' \cup \{e\}$ weighs no more than the optimal tree of $G$, hence it is an MST [[CSE21 5 Graph Algorithms.pdf#page=60|S60]].

**2. Greedy-choice property.** Let $e$ be a *crossing edge*: $e=\{u,v\}$ with $u \in S$ and $v \in V \setminus S$. Claim: if $e$ is a minimum-weight crossing edge, then $e$ is in an MST [[CSE21 5 Graph Algorithms.pdf#page=61|S61]]. Proof by contradiction: assume $e \notin T^*$. Then $T^*$ must contain at least one other crossing edge $e'$. Removing $e'$ and adding $e$ gives a spanning tree, and

$$w(T^*) - w(e') + w(e) \le w(T^*) \quad\text{because}\quad w(e) \le w(e')$$ [[CSE21 5 Graph Algorithms.pdf#page=61|S61]]

so the new tree must also be an MST [[CSE21 5 Graph Algorithms.pdf#page=61|S61]]. Here $T^*$ is an MST that does not contain $e$ and $w$ is the edge-weight function; $T^*$ is not defined in words.

### Prim and Kruskal compared

Computing an MST was first described by Boruvka in 1926; Prim's algorithm was also found by Jarnik and by Dijkstra. Kruskal's is another popular algorithm. Prim's and Kruskal's are both greedy algorithms, deciding only with easy, local optimality criteria [[CSE21 5 Graph Algorithms.pdf#page=62|S62]].

Prim needs $O(n \log n + m)$ with a Fibonacci heap, and Kruskal needs $O(m \log m)$ because the edges have to be sorted [[CSE21 5 Graph Algorithms.pdf#page=63|S63]]. Which is better depends [[CSE21 5 Graph Algorithms.pdf#page=63|S63]]:

1. $m$ can range from about $n$ to $n(n-1)/2$ in reasonable problem settings, so analyze the running times across that range [[CSE21 5 Graph Algorithms.pdf#page=63|S63]].
2. If the edge costs are small integers that can be sorted in linear time, Kruskal needs only $O(n+m\,\alpha(n, m/n))$, almost linear time, where $\alpha$ is the extremely slowly growing inverse of the Ackermann function [[CSE21 5 Graph Algorithms.pdf#page=63|S63]].

## Topological sorting

Applications include project management and shortest paths in networks [[CSE21 5 Graph Algorithms.pdf#page=65|S65]].

> [!definition] DAG and topological ordering
> A directed graph with no cycles is a **directed acyclic graph (DAG)**. Every DAG has a source $s$, and $G$ is a DAG if and only if $G - s$ is a DAG. In a **topological ordering**, for every edge $v \to w$, $v$ comes before $w$ [[CSE21 5 Graph Algorithms.pdf#page=65|S65]].

If activity A must be finished before B starts and so on, the project can only be accomplished when there is no cycle; whenever there is a cycle, no prerequisite ordering exists [[CSE21 5 Graph Algorithms.pdf#page=65|S65]].

```mermaid
flowchart LR
    A --> B
    B --> C
    C --> D
    D --> B
```
The cycle example, as drawn on [[CSE21 5 Graph Algorithms.pdf#page=65|S65]].

The cycle $B \to C \to D \to B$ means this project cannot be accomplished [[CSE21 5 Graph Algorithms.pdf#page=65|S65]].

### Kahn's algorithm

```text
procedure TopSort(G)
L := empty list that will contain the sorted elements;
S := set of all nodes with no incoming edge;
while S is not empty
    remove a node u from S and add it to L;
    for all (u,v) do
        remove edge (u,v) from the graph
        if indegree(v) = 0 then insert v into S;
if there exists any remaining edge in the graph G
    return "no topological sort, G has at least one cycle";
else
    return L;    // a topologically sorted order
```
The algorithm above, as printed on [[CSE21 5 Graph Algorithms.pdf#page=66|S66]].

Implementation: keep an integer array `InDegree[]`, where `InDegree[i]` is the number of incoming edges to vertex $i$, and keep the set of sources $S$ as a stack or a queue [[CSE21 5 Graph Algorithms.pdf#page=66|S66]]. If edges remain after $S$ runs empty, the graph has a cycle and there is no topological sort [[CSE21 5 Graph Algorithms.pdf#page=66|S66]].

### Worked table: building activities

Five activities: A building walls, B roof timbering, C roof tiling, D rendering inside, E rendering outside, with 9 dependencies: A before B, C, D, E; B before C, D, E; C before D, E [[CSE21 5 Graph Algorithms.pdf#page=67|S67]].

```mermaid
flowchart LR
    A --> B
    A --> C
    A --> D
    A --> E
    B --> C
    B --> D
    B --> E
    C --> D
    C --> E
```
The activity graph, as drawn on [[CSE21 5 Graph Algorithms.pdf#page=67|S67]].

Each column lists every vertex's in-degree at one stage; the column header names the vertices with in-degree 0 at that stage (the current sources). The last row of the first column is the total number of dependencies [[CSE21 5 Graph Algorithms.pdf#page=69|S69]]:

| | A | B | C | {D,E} |
| --- | --- | --- | --- | --- |
| A | 0 | - | - | - |
| B | 1 | 0 | - | - |
| C | 2 | 1 | 0 | - |
| D | 3 | 2 | 1 | 0 |
| E | 3 | 2 | 1 | 0 |
| | 9 | | | |

A second, larger instance has vertices A through I and 13 edges [[CSE21 5 Graph Algorithms.pdf#page=71|S71]]:

```mermaid
flowchart LR
    A --> B
    A --> C
    A --> E
    B --> D
    C --> D
    C --> F
    C --> H
    D --> F
    D --> I
    E --> F
    G --> E
    G --> H
    H --> I
```
The nine-vertex example, as drawn on [[CSE21 5 Graph Algorithms.pdf#page=71|S71]].

| | {A,G} | {B,C,E} | {D,H} | {F,I} |
| --- | --- | --- | --- | --- |
| A | 0 | - | - | - |
| B | 1 | 0 | - | - |
| C | 1 | 0 | - | - |
| D | 2 | 2 | 0 | - |
| E | 2 | 0 | - | - |
| F | 3 | 3 | 1 | 0 |
| G | 0 | - | - | - |
| H | 2 | 1 | 0 | - |
| I | 2 | 2 | 2 | 0 |
| | 13 | | | |

## Single-source shortest paths

### The problem

Given a directed graph $G=(V,E)$ with $n$ nodes, a designated start node $s$, and $m$ edges (arcs), each edge $e=(u,v)$ has a length $c(u,v)$: the cost, time, or distance to get from $u$ to $v$, which might be negative. For a path $P$, the length $c(P)$ is the sum of the costs of its edges. The goal is the shortest path from $s$ to every other node [[CSE21 5 Graph Algorithms.pdf#page=74|S74]]. Write $\delta(v)=\delta(s,v)$ for the length of the shortest path from $s$ to $v$, the distance from $s$ to $v$ [[CSE21 5 Graph Algorithms.pdf#page=73|S73]].

```mermaid
flowchart LR
    s -->|3| a
    s -->|6| u
    a -->|-4| b
    a -->|-2| u
    u -->|1| b
    u -->|1| v
```
The example network, as drawn on [[CSE21 5 Graph Algorithms.pdf#page=73|S73]].

An undirected graph is handled by replacing each undirected edge with two directed edges [[CSE21 5 Graph Algorithms.pdf#page=74|S74]]. Three algorithms are covered [[CSE21 5 Graph Algorithms.pdf#page=74|S74]]:

| Algorithm | Works for | Runtime |
| --- | --- | --- |
| Bellman-Ford | general networks | $O(n \cdot m)$ [[CSE21 5 Graph Algorithms.pdf#page=74\|S74]] |
| Dijkstra | non-negative networks | $O(n \log n + m)$ [[CSE21 5 Graph Algorithms.pdf#page=74\|S74]] |
| Bellman | acyclic networks | $O(n+m)$ [[CSE21 5 Graph Algorithms.pdf#page=74\|S74]] |

**When there is no shortest path.** Two cases: there is no path from $s$ to $v$, or the path from $s$ to $v$ contains a negative cycle [[CSE21 5 Graph Algorithms.pdf#page=77|S77]].

Two observations help prove correctness [[CSE21 5 Graph Algorithms.pdf#page=78|S78]]:

- **Lemma 1:** for each edge $(u,v) \in E$, $\delta(v) \le \delta(u) + c(u,v)$ [[CSE21 5 Graph Algorithms.pdf#page=78|S78]].
- **Lemma 2:** subpaths of shortest paths are shortest paths [[CSE21 5 Graph Algorithms.pdf#page=78|S78]].

### The two shared operations

All three algorithms use `initialize` and `relax`; $d[v]$ is the length of a path from $s$ to $v$, with $d[s]=0$ [[CSE21 5 Graph Algorithms.pdf#page=79|S79]].

```text
initialize(G, s)
d[s] = 0;
for all (v in V \ {s}) do d[v] = ∞;

relax(u, v)
if (d[v] > d[u] + c(u,v))
then d[v] = d[u] + c(u,v);
```
The two operations above, as printed on [[CSE21 5 Graph Algorithms.pdf#page=79|S79]].

### Bellman-Ford (general case)

The basic idea: iteration 1 gets the minimum distance to all vertices at most 1 jump away, iteration 2 to those at most 2 jumps away, and so on up to iteration $n-1$ for at most $n-1$ jumps. Iteration $n$ detects negative cycles: if a distance value changes in that iteration, there must be a negative cycle somewhere [[CSE21 5 Graph Algorithms.pdf#page=80|S80]]. The dynamic-programming form: the distance to $v$ with $k$ jumps is the minimum of the distance to $v$ with at most $k-1$ jumps and, over all $(u,v) \in E$, the distance to $u$ with at most $k-1$ jumps plus $c(u,v)$ [[CSE21 5 Graph Algorithms.pdf#page=80|S80]].

```text
BellmanFord(G, s)
initialize(G, s);
for (k = 1..n-1)
    for all (u,v) in E relax(u,v);
```
The algorithm above, as printed on [[CSE21 5 Graph Algorithms.pdf#page=83|S83]].

Running time is $O(n \cdot m)$: $n-1$ phases, each needing $O(m)$ time. When it terminates, $d[v]=\delta(v)$ for all $v \in V$ with $\delta(v) > -\infty$ [[CSE21 5 Graph Algorithms.pdf#page=83|S83]].

The version used in the examples is slightly modified so that this loop invariant holds: after $k$ iterations, the current distance values of all vertices at most $k$ steps from $s$ are computed correctly. They are "current" because a vertex might be visited again after $l>k$ iterations. In `relax(u, v)` use the value $d[u]$ from the **previous** iteration; otherwise you could take two steps away from $s$ in one iteration. You also need not relax every edge: only relax $(a,b)$ for vertices $a$ whose distance value changed in the previous iteration [[CSE21 5 Graph Algorithms.pdf#page=84|S84]].

**Why $n-1$ iterations suffice.** A shortest path does not run through a positive cycle (it is simple), and with no negative cycles a shortest path from $s$ to $u$ has at most $n-1$ edges [[CSE21 5 Graph Algorithms.pdf#page=90|S90]].

**Negative cycles.** If the distance value of a node changes in phase $n$, there must be a negative cycle, so Bellman-Ford can detect negative cycles: let it run for one more iteration and check whether a distance value changes [[CSE21 5 Graph Algorithms.pdf#page=91|S91]].

**Example 1.** Edges, in the order they are relaxed: $(s,x)$ 10, $(s,z)$ 3, $(u,z)$ 1, $(v,s)$ 3, $(v,u)$ 2, $(x,v)$ 1, $(z,v)$ 9, $(z,x)$ 4 [[CSE21 5 Graph Algorithms.pdf#page=85|S85]].

```mermaid
flowchart LR
    s -->|10| x
    s -->|3| z
    u -->|1| z
    v -->|3| s
    v -->|2| u
    x -->|1| v
    z -->|9| v
    z -->|4| x
```
The example network and relax list, as shown on [[CSE21 5 Graph Algorithms.pdf#page=85|S85]].

Each phase row shows only the distances that changed in that phase; blank means no change [[CSE21 5 Graph Algorithms.pdf#page=89|S89]]:

| | s | u | v | x | z |
| --- | --- | --- | --- | --- | --- |
| Init | 0 | ∞ | ∞ | ∞ | ∞ |
| Phase 1 | | | | 10 | 3 |
| Phase 2 | | | 11 | 7 | |
| Phase 3 | | 13 | 8 | | |
| Phase 4 | | 10 | | | |

> [!example] Worked example: why Phase 2 gives $v=11$, not 8
> After Phase 1, $d[x]=10$ and $d[z]=3$. In Phase 2, edge $(x,v)$ of cost 1 uses the previous value 10, so $v$ becomes $10+1=11$. At the same time $(z,x)$ of cost 4 improves $x$ to $3+4=7$. The better value for $v$ only appears in Phase 3, when $x=7$ gives $v = 7+1 = 8$. Using the previous iteration's values is what keeps each phase to one more step from $s$ [[CSE21 5 Graph Algorithms.pdf#page=84|S84]] [[CSE21 5 Graph Algorithms.pdf#page=89|S89]].

**Example 2.** The graph below is used for both Bellman-Ford and Dijkstra, starting from $B$; the relax list is $(A,C)$ 7, $(A,D)$ 2, $(B,D)$ 5, $(B,E)$ 1, $(C,F)$ 5, $(C,G)$ 4, $(D,C)$ 3, $(D,G)$ 3, $(E,D)$ 2, $(E,G)$ 6, $(F,G)$ 1, $(F,H)$ 3, $(G,I)$ 9, $(H,I)$ 2 [[CSE21 5 Graph Algorithms.pdf#page=93|S93]].

```mermaid
flowchart LR
    A -->|7| C
    A -->|2| D
    B -->|5| D
    B -->|1| E
    C -->|5| F
    C -->|4| G
    D -->|3| C
    D -->|3| G
    E -->|2| D
    E -->|6| G
    F -->|1| G
    F -->|3| H
    G -->|9| I
    H -->|2| I
```
The example network and relax list, as shown on [[CSE21 5 Graph Algorithms.pdf#page=93|S93]].

| | A | B | C | D | E | F | G | H | I |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Init | ∞ | 0 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ |
| Phase 1 | | | | 5 | 1 | | | | |
| Phase 2 | | | 8 | 3 | | | 7 | | |
| Phase 3 | | | 6 | | | 13 | 6 | | 16 |
| Phase 4 | | | | | | 11 | | 16 | 15 |
| Phase 5 | | | | | | | | 14 | |
| Phase 6 | | | | | | | | | |

Phases 7 and 8 are crossed out as unnecessary [[CSE21 5 Graph Algorithms.pdf#page=93|S93]].

The dynamic-programming view of Bellman-Ford is referenced to Kleinberg/Tardos, Ch. 6.8; no further content is given [[CSE21 5 Graph Algorithms.pdf#page=94|S94]].

### Dijkstra (non-negative networks)

Dijkstra's algorithm repeatedly picks the unfinished vertex with the smallest distance value and relaxes its outgoing edges [[CSE21 5 Graph Algorithms.pdf#page=96|S96]].

```text
Dijkstra(G, s)
initialize(G, s);
V* = V;
while (V* ≠ ∅)
    choose u in V* with d[u] minimal and delete u from V*;
    for all (u,v) in E relax(u,v);
```
The algorithm above, as printed on [[CSE21 5 Graph Algorithms.pdf#page=96|S96]].

The running time is $O(n \log n + m)$, depending on how $V^*$ is implemented, and when it terminates $d[v]=\delta(v)$ for all $v$ with $\delta(v) > -\infty$ [[CSE21 5 Graph Algorithms.pdf#page=96|S96]]. In the phases below, only vertices $a$ whose distance value is minimal to the start vertex $s$ serve as start vertices of $relax(a,b)$ [[CSE21 5 Graph Algorithms.pdf#page=100|S100]].

**Example 1** (same graph as Bellman-Ford Example 1). The solution tree shows each vertex's tentative distance, with a number (1. to 5.) giving the order in which vertices are finalized; crossed-out boxes are longer paths that do not improve the value [[CSE21 5 Graph Algorithms.pdf#page=98|S98]]:

```mermaid
flowchart TD
    s["s: 0 (1.)"] -->|10| x1["x: 10 (crossed out)"]
    s -->|3| z["z: 3 (2.)"]
    z -->|9| v1["v: 12 (crossed out)"]
    z -->|4| x["x: 7 (3.)"]
    x -->|1| v["v: 8 (4.)"]
    v -->|3| s2["s: 11 (crossed out)"]
    v -->|2| u["u: 10 (5.)"]
    u -->|1| z2["z: 11 (crossed out)"]
```
The solution tree, as drawn on [[CSE21 5 Graph Algorithms.pdf#page=98|S98]].

| | s | u | v | x | z |
| --- | --- | --- | --- | --- | --- |
| Init | 0 | ∞ | ∞ | ∞ | ∞ |
| Phase 1 | | | | 10 | 3 |
| Phase 2 | | | 12 | 7 | |
| Phase 3 | | | 8 | | |
| Phase 4 | | 10 | | | |

The phase table, as given on [[CSE21 5 Graph Algorithms.pdf#page=103|S103]].

Compare Phase 2 and Phase 3 with Bellman-Ford's table: Dijkstra relaxes from the vertex it just finalized using that vertex's current value, so its row entries differ from Bellman-Ford's even though the final distances agree [[CSE21 5 Graph Algorithms.pdf#page=89|S89]] [[CSE21 5 Graph Algorithms.pdf#page=103|S103]].

**Example 2** (graph above, start $B$). Numbers in parentheses give the order in which vertices are finalized [[CSE21 5 Graph Algorithms.pdf#page=107|S107]]:

| | A | B | C | D | E | F | G | H | I |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Init | ∞ | 0 (1.) | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ |
| Phase 1 | ∞ | - | ∞ | 5 | 1 (2.) | ∞ | ∞ | ∞ | ∞ |
| Phase 2 | ∞ | - | ∞ | 3 (3.) | - | ∞ | 7 | ∞ | ∞ |
| Phase 3 | ∞ | - | 6 (4.) | - | - | ∞ | 6 | ∞ | ∞ |
| Phase 4 | ∞ | - | - | - | - | 11 | 6 (5.) | ∞ | ∞ |
| Phase 5 | ∞ | - | - | - | - | 11 (6.) | - | ∞ | 15 |
| Phase 6 | ∞ | - | - | - | - | | - | 14 (7.) | 15 |
| Phase 7 | ∞ | - | - | - | - | | - | - | 15 (8.) |
| Phase 8 | ∞ (9.) | - | - | - | - | | - | - | |

Vertex $A$ is finalized last with distance infinity: no path leads from $B$ to $A$ [[CSE21 5 Graph Algorithms.pdf#page=107|S107]] [[CSE21 5 Graph Algorithms.pdf#page=77|S77]].

**Running time** depends on the priority queue used for $V^*$ [[CSE21 5 Graph Algorithms.pdf#page=108|S108]]:

| Priority queue | initialize (makequeue) | $n \times$ search and delete the min of $<n$ numbers (deletemin) | $m \times$ relax $(u,v)$ and possibly decrease distance values (decreasekey) | Total time | $m=n$ | $m=n^2$ [[CSE21 5 Graph Algorithms.pdf#page=108\|S108]] |
| --- | --- | --- | --- | --- | --- | --- |
| Array [Dijkstra 1959] | $O(n)$ | $n\,O(n)$ | $m\,O(1)$ | $O(n^2+m)$ | $O(n^2)$ | $O(n^2)$ [[CSE21 5 Graph Algorithms.pdf#page=108\|S108]] |
| Binary Heap [Williams 1964] | $O(n)$ | $n\,O(\log n)$ | $m\,O(\log n)$ | $O((n+m)\log n)$ | $O(n \log n)$ | $O(n^2 \log n)$ [[CSE21 5 Graph Algorithms.pdf#page=108\|S108]] |
| Fibonacci Heap [Fredman/Tarjan 1987] | $O(n)$ | $n\,O(\log n)$ | $m\,O(1)$ | $O(n \log n + m)$ | $O(n \log n)$ | $O(n^2)$ [[CSE21 5 Graph Algorithms.pdf#page=108\|S108]] |

**Correctness.** Loop invariant: after $k$ iterations, the final distance values of all vertices at most $k$ steps from $s$ are computed correctly [[CSE21 5 Graph Algorithms.pdf#page=109|S109]]. Two reasons [[CSE21 5 Graph Algorithms.pdf#page=109|S109]]: (1) among all paths from $s$ to $v$ you always keep only the shortest one found so far; (2) when you select a vertex $v$ with minimal distance from $s$, another path to $v$ might still exist, but never one with a smaller distance, because all edges have non-negative costs.

> [!warning] Common confusion
> Dijkstra's correctness rests on non-negative edge costs [[CSE21 5 Graph Algorithms.pdf#page=109|S109]]. Bellman-Ford is the algorithm for general networks, including negative edges [[CSE21 5 Graph Algorithms.pdf#page=74|S74]] [[CSE21 5 Graph Algorithms.pdf#page=119|S119]].

### Bellman for acyclic networks

Bellman's algorithm first topologically sorts $G$, then processes the vertices in that order [[CSE21 5 Graph Algorithms.pdf#page=111|S111]].

```text
Bellman(G, s)
initialize(G, s);
V* = topSort(G);
while (V* ≠ ∅)
    choose u in V* that is next in topological order and delete u from V*;
    for all (u,v) in E relax(u,v);
```
The algorithm above, as printed on [[CSE21 5 Graph Algorithms.pdf#page=111|S111]].

Running time: topological sort costs $O(n+m)$, and each iteration takes the next vertex in the topological order and relaxes $m$ edges in total, giving $O(n+m)$ [[CSE21 5 Graph Algorithms.pdf#page=116|S116]]. Correctness uses the same loop invariant as Dijkstra [[CSE21 5 Graph Algorithms.pdf#page=117|S117]]. It is optimal to continue at the vertex that comes next in topological order because (1) among all paths from $s$ to $v$ you keep only the shortest one so far, and (2) when you select the next vertex in the topological order, you can be sure there is no other path to it that you have not already considered [[CSE21 5 Graph Algorithms.pdf#page=118|S118]].

**Example 1**, starting from $E$ [[CSE21 5 Graph Algorithms.pdf#page=113|S113]]:

```mermaid
flowchart LR
    E -->|5| B
    E -->|-8| C
    E -->|8| D
    B -->|9| A
    B -->|-3| C
    B -->|-2| D
    D -->|9| A
    D -->|4| F
    D -->|5| G
    F -->|12| G
    G -->|-8| C
    C -->|2| A
```
The example network, as drawn on [[CSE21 5 Graph Algorithms.pdf#page=113|S113]].

The numbers in the solution tree give the order in which vertices are processed; the final distance values are [[CSE21 5 Graph Algorithms.pdf#page=113|S113]]:

| Order | Vertex | Final distance |
| --- | --- | --- |
| 1. | E | 0 |
| 2. | B | 5 |
| 3. | D | 3 |
| 4. | F | 7 |
| 5. | G | 8 |
| 6. | C | -8 |
| | A | -6 |

> [!figure] Photo: handwritten in-degree table for the TopSort of Example 1
> A handwritten table of in-degrees whose columns, left to right, are headed E, B, D, F, G, C, A, with the vertices A to G down the side. [[CSE21 5 Graph Algorithms.pdf#page=113|S113]]

**Example 2**, starting from $A$. The topological order is $A \to \{B,E\} \to \{C,F,I\} \to \{D,G\} \to H$ [[CSE21 5 Graph Algorithms.pdf#page=115|S115]].

```mermaid
flowchart LR
    A -->|1| B
    B -->|1| C
    C -->|1| D
    D -->|1| H
    A -->|8| E
    E -->|2| F
    F -->|4| G
    G -->|1| H
    E -->|3| I
    I -->|5| H
```
The example network, as drawn on [[CSE21 5 Graph Algorithms.pdf#page=115|S115]].

| Order | Vertex | Final distance |
| --- | --- | --- |
| 1. | A | 0 |
| 2. | B | 1 |
| 3. | E | 8 |
| 4. | C | 2 |
| 5. | F | 10 |
| 6. | I | 11 |
| 7. | D | 3 |
| 8. | G | 14 |
| | H | 4 |

The example network, as drawn on [[CSE21 5 Graph Algorithms.pdf#page=115|S115]].

### Which shortest-path algorithm when

The precondition for SSSP (single source) and APSP (all pairs) is no negative cycles on the path from $s$ to $v$. Here $n$ is the number of vertices and $m$ the number of edges [[CSE21 5 Graph Algorithms.pdf#page=119|S119]].

| SSSP | Applies to | Time | $m=\Theta(n)$ | $m=\Theta(n^2)$ [[CSE21 5 Graph Algorithms.pdf#page=119\|S119]] |
| --- | --- | --- | --- | --- |
| BFS | unweighted or $c_{ij}=1$ | $O(n+m)$ | $O(n)$ | $O(n^2)$ [[CSE21 5 Graph Algorithms.pdf#page=119\|S119]] |
| Bellman | acyclic | $O(n+m)$ | $O(n)$ | $O(n^2)$ [[CSE21 5 Graph Algorithms.pdf#page=119\|S119]] |
| Dijkstra | non-negative | $O(n\log n+m)$ | $O(n\log n)$ | $O(n^2)$ [[CSE21 5 Graph Algorithms.pdf#page=119\|S119]] |
| Bellman/Ford | general case | $O(nm)$ | $O(n^2)$ | $O(n^3)$ [[CSE21 5 Graph Algorithms.pdf#page=119\|S119]] |

| APSP | Applies to | Time | $m=\Theta(n)$ | $m=\Theta(n^2)$ [[CSE21 5 Graph Algorithms.pdf#page=119\|S119]] |
| --- | --- | --- | --- | --- |
| BFS | all weights = 1 | $O(n^2+nm)$ | $O(n^2)$ | $O(n^3)$ [[CSE21 5 Graph Algorithms.pdf#page=119\|S119]] |
| Bellman | acyclic | $O(n^2+nm)$ | $O(n^2)$ | $O(n^3)$ [[CSE21 5 Graph Algorithms.pdf#page=119\|S119]] |
| Dijkstra | non-negative | $O(n^2\log n+nm)$ | $O(n^2\log n)$ | $O(n^3)$ [[CSE21 5 Graph Algorithms.pdf#page=119\|S119]] |
| Bellman/Ford | general case | $O(n^2m)$ | $O(n^3)$ | $O(n^4)$ [[CSE21 5 Graph Algorithms.pdf#page=119\|S119]] |
| Floyd/Warshall | | $O(n^3)$ | $O(n^3)$ | $O(n^3)$ [[CSE21 5 Graph Algorithms.pdf#page=119\|S119]] |
| Johnson | | $O(n^2\log n+nm)$ | $O(n^2\log n)$ | $O(n^3)$ [[CSE21 5 Graph Algorithms.pdf#page=119\|S119]] |

Both tables are [[CSE21 5 Graph Algorithms.pdf#page=119|S119]]. Floyd/Warshall and Johnson appear only in this table; how they work is not explained [[CSE21 5 Graph Algorithms.pdf#page=119|S119]].

## The Travelling Salesperson Problem (TSP)

Given a list of cities and the distances between each pair, what is the shortest possible route that visits each city exactly once and returns to the origin city? [[CSE21 5 Graph Algorithms.pdf#page=121|S121]] The problem has many applications: logistics and route optimization (delivery routes, garbage collection, mail), circuit board design, DNA sequencing, network routing, manufacturing and production, chip wire routing, testing and fault diagnosis, and chip-testing equipment [[CSE21 5 Graph Algorithms.pdf#page=122|S122]] [[CSE21 5 Graph Algorithms.pdf#page=123|S123]].

**Metric TSP** (also NP-hard) requires the distances $\delta$ to satisfy [[CSE21 5 Graph Algorithms.pdf#page=124|S124]]:

$$\delta(u,v) \ge 0 \text{ (non-negativity)}, \qquad \delta(u,v) = \delta(v,u) \text{ (symmetry)}, \qquad \delta(u,v) \le \delta(u,x) + \delta(x,v) \text{ (triangle inequality)}$$ [[CSE21 5 Graph Algorithms.pdf#page=124|S124]]

Here $\delta(u,v)$ is the distance between two cities $u$ and $v$ and $x$ is a third city; they are not defined beyond the inequalities [[CSE21 5 Graph Algorithms.pdf#page=124|S124]].

The running example is a graph on $O, A, B, C, D, E, F, G, H$ and its distance matrix [[CSE21 5 Graph Algorithms.pdf#page=125|S125]] (the matrix is symmetric and only the upper half is printed):

| | O | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| O | 0 | 7 | 9 | 10 | 8 | 5 | 6 | 7 | 9 |
| A | | 0 | 4 | 6 | 4 | 3 | 2 | 5 | 5 |
| B | | | 0 | 6 | 5 | 4 | 3 | 6 | 6 |
| C | | | | 0 | 5 | 5 | 4 | 7 | 6 |
| D | | | | | 0 | 3 | 2 | 5 | 1 |
| E | | | | | | 0 | 1 | 2 | 4 |
| F | | | | | | | 0 | 3 | 3 |
| G | | | | | | | | 0 | 5 |
| H | | | | | | | | | 0 |

> [!warning] Slide inconsistency
> The edge between $O$ and $G$ is 7 in the Prim table and graph on S55 ([[CSE21 5 Graph Algorithms.pdf#page=55|S55]]), but S132 draws it as 6 and its table shows $6\ (O)$ ([[CSE21 5 Graph Algorithms.pdf#page=132|S132]]); S133 also draws it as 6 ([[CSE21 5 Graph Algorithms.pdf#page=133|S133]]). The distance matrix and the final Hamilton cycle use 7 [[CSE21 5 Graph Algorithms.pdf#page=125|S125]] [[CSE21 5 Graph Algorithms.pdf#page=136|S136]]. Likewise the edge $E$–$H$ is 4 in the distance matrix but 9 in the drawing on S125 and in the S55 table and graph [[CSE21 5 Graph Algorithms.pdf#page=125|S125]] [[CSE21 5 Graph Algorithms.pdf#page=55|S55]].

### Why enumeration fails

Besides $O$ there are $n=8$ vertices, so there are $8!/2$ possible roundtrips starting and ending at $O$ [[CSE21 5 Graph Algorithms.pdf#page=126|S126]]. The number of roundtrips to check grows quickly with $n$ [[CSE21 5 Graph Algorithms.pdf#page=126|S126]]:

| $n$ | roundtrips [[CSE21 5 Graph Algorithms.pdf#page=126\|S126]] |
| --- | --- |
| 2 | 1 |
| 3 | 3 |
| 4 | 12 |
| 5 | 60 |
| 6 | 360 |
| 7 | 2,520 |
| 8 | 20,160 |
| 9 | 181,440 |
| 10 | 1,814,400 |
| 11 | 19,958,400 |
| 12 | 239,500,800 |

If a computer solved $n=20$ vertices (besides the start and end vertex $O$) by complete enumeration, exploring about $1.2 \cdot 10^{18}$ roundtrips, in only 1 second, slightly larger $n$ would take [[CSE21 5 Graph Algorithms.pdf#page=127|S127]] [[CSE21 5 Graph Algorithms.pdf#page=128|S128]]:

| $n$ | time [[CSE21 5 Graph Algorithms.pdf#page=128\|S128]] |
| --- | --- |
| 21 | 21 seconds |
| 22 | 462 seconds |
| 23 | > 177 minutes |
| 24 | > 70 hours |
| 25 | > 73 days |
| 26 | > 5 years |
| 27 | > 141 years |
| 30 | > 3 million years |
| 31 | > 107 million years |
| 32 | > 3.4 billion ($10^9$) years [[CSE21 5 Graph Algorithms.pdf#page=128\|S128]] |
| 33 | > $113.1 \cdot 10^9$ years (estimated age of the universe: $13.8 \cdot 10^9$ years) [[CSE21 5 Graph Algorithms.pdf#page=128\|S128]] |

Clever algorithms have still solved large instances optimally [[CSE21 5 Graph Algorithms.pdf#page=129|S129]]:

| Year | Authors | Number of cities |
| --- | --- | --- |
| 1954 | Dantzig, Fulkerson, Johnson | 49 |
| 1971 | Held, Karp | 64 |
| 1975 | Camerini, Fratta, Maffioli | 67 |
| 1975 | Miliotis | 80 |
| 1977 | Grötschel | 120 |
| 1980 | Padberg, Crowder | 318 |
| 1987 | Grötschel, Holland | 666 |
| 1987 | Padberg, Rinaldi | 2.392 |
| 1992 | Applegate, Bixby, Chvatal, Cook | 3.038 |
| 1994 | Applegate, Bixby, Chvatal, Cook | 7.397 |
| 1998 | Applegate, Bixby, Chvatal, Cook | 13.509 |
| 2004 | Applegate, Bixby, Chvatal, Cook | 24.978 |
| 2006 | Applegate, Bixby, Chvatal, Cook, Espinoza, Goycoolea, Helsgaun | 85.900 |
| 2017 | Applegate, Bixby, Chvatal, Cook, Espinoza, Goycoolea, Helsgaun | 109.399 |

(Thousands are printed with a dot, for example 2.392 [[CSE21 5 Graph Algorithms.pdf#page=129|S129]].)

### The MST approximation algorithm

Two approximation algorithms are named: the **MST algorithm** with approximation factor 2 (Rosenkrantz, Stearns, Lewis, 1974) and **Christofides' algorithm** with approximation factor 1.5 (1976, officially published 2022) [[CSE21 5 Graph Algorithms.pdf#page=130|S130]]. Only the MST algorithm is worked out.

The question is how to build a roundtrip out of the MST. The answer is to construct an Euler circuit (traverse each edge exactly once) and from it a Hamilton cycle (traverse each vertex exactly once). An Euler circuit is only possible if every node has even degree, so first **double each edge** of the MST [[CSE21 5 Graph Algorithms.pdf#page=133|S133]] [[CSE21 5 Graph Algorithms.pdf#page=134|S134]]. On the example, the MST $T^*$ has length $c(T^*) = 20$, and the MST table is the Prim table run from $O$ [[CSE21 5 Graph Algorithms.pdf#page=132|S132]] [[CSE21 5 Graph Algorithms.pdf#page=133|S133]].

The Euler circuit on the doubled tree, with the cost of each step [[CSE21 5 Graph Algorithms.pdf#page=135|S135]] [[CSE21 5 Graph Algorithms.pdf#page=136|S136]]:

| Step | | | | | | | | | | | | | | | | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cost | 5 | 1 | 2 | 2 | 3 | 3 | 4 | 4 | 2 | 1 | 1 | 2 | 1 | 2 | 2 | 5 |
| Route | O→E | →F | →A | →F | →B | →F | →C | →F | →D | →H | →D | →F | →E | →G | →E | →O |

So $c(\text{Euler-Circuit}) = 40 = 2\,T^*$ [[CSE21 5 Graph Algorithms.pdf#page=135|S135]]. Take shortcuts to skip repeated vertices and get the Hamilton cycle $O \to E \to F \to A \to B \to C \to D \to H \to G \to O$ with step costs 5, 1, 2, 4, 6, 5, 1, 5, 7 and $c(\text{Hamilton-Cycle}) = c(MST) = 36$ [[CSE21 5 Graph Algorithms.pdf#page=136|S136]].

> [!figure] Graph: the doubled MST
> The MST edges on $O, A, B, C, D, E, F, G, H$ are each drawn twice, in red and blue, so every vertex has even degree and an Euler circuit exists. [[CSE21 5 Graph Algorithms.pdf#page=135|S135]]

**Worst-case analysis.** Work on the complete graph and let $c(MST)$ be the length of the roundtrip produced by the MST algorithm, $c(OPT)$ the length of an optimal TSP tour, and $c(T^*)$ the length of the minimum spanning tree [[CSE21 5 Graph Algorithms.pdf#page=137|S137]].

> [!definition] Theorem
> $c(MST) < 2\,c(OPT)$ [[CSE21 5 Graph Algorithms.pdf#page=137|S137]].

Proof in two steps [[CSE21 5 Graph Algorithms.pdf#page=137|S137]]:

1. $c(MST) < 2\,c(T^*)$. This follows from the construction: double each edge, build an Euler circuit, and take shortcuts to make a Hamilton cycle. Converting an Euler circuit to a Hamilton cycle can only decrease the length, never increase it, because of the triangle inequality [[CSE21 5 Graph Algorithms.pdf#page=137|S137]].
2. $c(T^*) < c(OPT)$ without the last edge $< c(OPT)$. An optimal roundtrip touches all vertices and returns to $O$ over the "last edge to $O$". Without that last edge the roundtrip is itself a spanning tree, and its length cannot be smaller than the length of the MST [[CSE21 5 Graph Algorithms.pdf#page=137|S137]].

Chaining the two steps gives the theorem.

**Time analysis.** The matrix of all-pairs shortest-path lengths is assumed to be given as input; otherwise Floyd/Warshall would cost $O(n^3)$. An MST costs $O(n \log n + m)$ with Prim's or $O(m \log m)$ with Kruskal's; Fleury's algorithm can be implemented in $O(m)$; converting an Euler circuit to a Hamilton cycle takes $O(n)$. The overall runtime is $O(m + n \log n)$, which is $O(n^2)$ [[CSE21 5 Graph Algorithms.pdf#page=138|S138]].

## Know for the exam

- [ ] Define directed and undirected graphs, adjacency, incident, loop, in-degree, out-degree, source, sink, degree, simple graph, multigraph [[CSE21 5 Graph Algorithms.pdf#page=8|S8]] [[CSE21 5 Graph Algorithms.pdf#page=9|S9]] [[CSE21 5 Graph Algorithms.pdf#page=10|S10]]
- [ ] Distinguish path, simple path, circuit and cycle [[CSE21 5 Graph Algorithms.pdf#page=11|S11]]
- [ ] Recognize $K_n$, $Q_n$, bipartite and complete bipartite graphs [[CSE21 5 Graph Algorithms.pdf#page=14|S14]] [[CSE21 5 Graph Algorithms.pdf#page=15|S15]] [[CSE21 5 Graph Algorithms.pdf#page=16|S16]]
- [ ] Distinguish connected, strongly connected and weakly connected; define tree, rooted tree, level, height, binary, full, complete and balanced trees, and state the leaf, vertex and $n=2i+1$ facts [[CSE21 5 Graph Algorithms.pdf#page=17|S17]] [[CSE21 5 Graph Algorithms.pdf#page=18|S18]] [[CSE21 5 Graph Algorithms.pdf#page=19|S19]] [[CSE21 5 Graph Algorithms.pdf#page=20|S20]]
- [ ] Write an adjacency matrix and adjacency list for a small graph, and state their space costs $O(n^2)$ and $O(n+m)$ [[CSE21 5 Graph Algorithms.pdf#page=21|S21]] [[CSE21 5 Graph Algorithms.pdf#page=23|S23]]
- [ ] Apply the degree rules for Euler circuits and paths, describe Fleury's algorithm and bridges, and contrast Euler (polynomial) with Hamilton (NP-complete) [[CSE21 5 Graph Algorithms.pdf#page=30|S30]] [[CSE21 5 Graph Algorithms.pdf#page=32|S32]] [[CSE21 5 Graph Algorithms.pdf#page=33|S33]]
- [ ] Run BFS and DFS by hand, state the BFS loop invariant and the $O(n+m)$ runtime, and say what each is and is not good for [[CSE21 5 Graph Algorithms.pdf#page=36|S36]] [[CSE21 5 Graph Algorithms.pdf#page=37|S37]] [[CSE21 5 Graph Algorithms.pdf#page=38|S38]] [[CSE21 5 Graph Algorithms.pdf#page=41|S41]] [[CSE21 5 Graph Algorithms.pdf#page=43|S43]]
- [ ] Run Prim's algorithm with the key table (ties alphabetical, update only on strictly smaller) and give its $O(n \log n + m)$ runtime [[CSE21 5 Graph Algorithms.pdf#page=51|S51]] [[CSE21 5 Graph Algorithms.pdf#page=54|S54]] [[CSE21 5 Graph Algorithms.pdf#page=55|S55]]
- [ ] Explain why Prim is greedy: optimal substructure and the greedy-choice (crossing-edge) property [[CSE21 5 Graph Algorithms.pdf#page=58|S58]] [[CSE21 5 Graph Algorithms.pdf#page=60|S60]] [[CSE21 5 Graph Algorithms.pdf#page=61|S61]]
- [ ] Compare Prim and Kruskal running times and when each wins [[CSE21 5 Graph Algorithms.pdf#page=63|S63]]
- [ ] Define a DAG and topological ordering, run Kahn's algorithm, and detect a cycle [[CSE21 5 Graph Algorithms.pdf#page=65|S65]] [[CSE21 5 Graph Algorithms.pdf#page=66|S66]]
- [ ] Define $\delta(v)$, state when no shortest path exists, and apply `initialize` and `relax` [[CSE21 5 Graph Algorithms.pdf#page=73|S73]] [[CSE21 5 Graph Algorithms.pdf#page=77|S77]] [[CSE21 5 Graph Algorithms.pdf#page=79|S79]]
- [ ] Run Bellman-Ford phase by phase using the previous iteration's values, explain why $n-1$ phases suffice and how phase $n$ detects a negative cycle [[CSE21 5 Graph Algorithms.pdf#page=83|S83]] [[CSE21 5 Graph Algorithms.pdf#page=84|S84]] [[CSE21 5 Graph Algorithms.pdf#page=90|S90]] [[CSE21 5 Graph Algorithms.pdf#page=91|S91]]
- [ ] Run Dijkstra on a non-negative network, state its loop invariant, and compare its runtime across array, binary heap and Fibonacci heap [[CSE21 5 Graph Algorithms.pdf#page=96|S96]] [[CSE21 5 Graph Algorithms.pdf#page=108|S108]] [[CSE21 5 Graph Algorithms.pdf#page=109|S109]]
- [ ] Run Bellman's algorithm on a DAG using a topological order, with $O(n+m)$ time [[CSE21 5 Graph Algorithms.pdf#page=111|S111]] [[CSE21 5 Graph Algorithms.pdf#page=116|S116]]
- [ ] Choose among BFS, Bellman, Dijkstra and Bellman/Ford from the table of SSSP and APSP runtimes [[CSE21 5 Graph Algorithms.pdf#page=119|S119]]
- [ ] State the TSP, why complete enumeration fails, and the metric properties [[CSE21 5 Graph Algorithms.pdf#page=121|S121]] [[CSE21 5 Graph Algorithms.pdf#page=124|S124]] [[CSE21 5 Graph Algorithms.pdf#page=128|S128]]
- [ ] Carry out the MST approximation (double the tree, Euler circuit, shortcut to a Hamilton cycle) and prove $c(MST) < 2\,c(OPT)$ [[CSE21 5 Graph Algorithms.pdf#page=133|S133]] [[CSE21 5 Graph Algorithms.pdf#page=136|S136]] [[CSE21 5 Graph Algorithms.pdf#page=137|S137]]

