# CSE 21 Lecture 02: Recursive Algorithms

## What this lecture is about

A recursive problem is defined in terms of smaller instances of itself, so a recursive algorithm is easy to write down and easy to prove correct by induction ([[CSE21 2 Recursive Algorithms.pdf#page=2|S2]]). Two jobs follow from that idea. First, it shows how to turn a recursive algorithm (or a counting problem) into a recurrence and solve it for a closed form, using guess-and-check and unraveling ([[CSE21 2 Recursive Algorithms.pdf#page=5|S5]]). Second, it applies correctness proofs and running-time analysis to exponentiation ([[CSE21 2 Recursive Algorithms.pdf#page=30|S30]]), merging ([[CSE21 2 Recursive Algorithms.pdf#page=37|S37]]), Mergesort and integer multiplication, ending with the Master Theorem and Karatsuba's faster multiplication ([[CSE21 2 Recursive Algorithms.pdf#page=51|S51]], [[CSE21 2 Recursive Algorithms.pdf#page=60|S60]]).

## Recursion and induction go together

Induction proves a statement by showing a base case and then showing how to prove the statement for n assuming it holds for n-1. Recursion defines a problem by stating a base case and how to solve size n assuming you can solve some smaller size ([[CSE21 2 Recursive Algorithms.pdf#page=3|S3]]).

Which kind of induction you need depends on what the algorithm calls:

| | Weak induction | Strong induction |
| --- | --- | --- |
| Use when | the algorithm turns size n into size n-1 | the algorithm turns size n into some other smaller size than just n-1 |
| Base case | k=0 (or k=1) is true | cases k=1,...,n-1 are true |
| Inductive step | if the hypothesis is true for k=n-1, it is true for k=n | if the hypothesis is true for k=1,...,n-1, it is true for k=n |

Source of the table: ([[CSE21 2 Recursive Algorithms.pdf#page=4|S4]]).

Because strong induction lets you (but does not force you to) use all n-1 earlier statements, it is the more flexible technique ([[CSE21 2 Recursive Algorithms.pdf#page=4|S4]]).

## Three ways to solve a recurrence

Finding a closed form for a recurrence has three standard routes ([[CSE21 2 Recursive Algorithms.pdf#page=5|S5]]):

- **Guess-and-check:** compute small values of n, look for a pattern, then confirm the guess by induction.
- **Unravel:** start with the general recurrence and keep replacing n with smaller input values until you reach the base case.
- **Characteristic polynomial:** if the recursion has a certain form, guess that the closed form is $Cw^n$ and solve for $w$ by finding a root of a polynomial. ([[CSE21 2 Recursive Algorithms.pdf#page=5|S5]])

The next four recurrences each get at least one of these treatments.

## Recurrence 1: maximum number of edges

**Question.** What is the maximum number of edges in a simple undirected graph with n vertices? ([[CSE21 2 Recursive Algorithms.pdf#page=7|S7]])

> [!figure] Graph drawings: complete graphs on n = 1, 2, 3, 4 vertices
> Four small drawings, one per n, in which every pair of vertices is joined by an edge: a single vertex, two vertices joined by one edge, a triangle, and four vertices with all connections including both diagonals. They are the data from which the pattern is guessed. ([[CSE21 2 Recursive Algorithms.pdf#page=7|S7]])

The recurrence and the guessed closed form are ([[CSE21 2 Recursive Algorithms.pdf#page=8|S8]])

$$E(n) = E(n-1) + (n-1), \qquad E(n) = \frac{n(n-1)}{2}$$
([[CSE21 2 Recursive Algorithms.pdf#page=8|S8]])

where $E(n)$ is the maximum number of edges on n vertices and $E(1)=0$ ([[CSE21 2 Recursive Algorithms.pdf#page=11|S11]]).

**Guess-and-check, then induction.** Base case n=1: $E(1)=0$. Inductive hypothesis: $E(n-1)=\frac{(n-1)(n-2)}{2}$. Inductive step ([[CSE21 2 Recursive Algorithms.pdf#page=10|S10]]):

$$\begin{aligned}E(n) &= E(n-1)+(n-1)\\ &= \frac{(n-1)(n-2)}{2}+(n-1)\\ &= \frac{(n^2-3n+2)+(2n-2)}{2}\\ &= \frac{n^2-n}{2}\\ &= \frac{n(n-1)}{2}\end{aligned}$$
([[CSE21 2 Recursive Algorithms.pdf#page=10|S10]])

**Unraveling.** Substitute the recurrence into itself, using $E(n-1)=E(n-2)+(n-2)$, $E(n-2)=E(n-3)+(n-3)$ and so on, until you reach $E(1)$ ([[CSE21 2 Recursive Algorithms.pdf#page=12|S12]]):

$$E(n) = (E(n-k)+(n-k)) + (n-(k-1)) + \dots + (n-2) + (n-1) = E(1) + \sum_{i=1}^{n-1} i = \frac{n(n-1)}{2}$$
([[CSE21 2 Recursive Algorithms.pdf#page=12|S12]])

## Recurrence 2: f(n) = 3 f(n-1) + 2

The recurrence is $f(1)=0$, $f(n)=3\cdot f(n-1)+2$ for $n \ge 2$ ([[CSE21 2 Recursive Algorithms.pdf#page=14|S14]]).

**Guess-and-check.** Tabulate small values, then spot the pattern:

| n | f(n) |
| --- | --- |
| 1 | 0 |
| 2 | 3·0+2 = 2 |
| 3 | 3·2+2 = 8 |
| 4 | 3·8+2 = 26 |
| 5 | 3·26+2 = 80 |
| n | $3^{n-1}-1$ ([[CSE21 2 Recursive Algorithms.pdf#page=14\|S14]]) |

Source of the table: ([[CSE21 2 Recursive Algorithms.pdf#page=14|S14]]).

Prove $f(n)=3^{n-1}-1$ by induction: base case $3^0-1=0=f(1)$; hypothesis $f(n-1)=3^{n-2}-1$; step $f(n)=3\cdot(3^{n-2}-1)+2=3^{n-1}-1$ ([[CSE21 2 Recursive Algorithms.pdf#page=14|S14]]).

**Unravel.** Each substitution pulls out another factor of 3 and adds another term of the form $2\cdot 3^i$ ([[CSE21 2 Recursive Algorithms.pdf#page=15|S15]]):

$$f(n)=3^k\cdot f(n-k)+2\cdot\sum_{i=0}^{k-1}3^i$$
([[CSE21 2 Recursive Algorithms.pdf#page=15|S15]])

Setting $n-k=1$ (so $k=n-1$) reaches the base case and leaves $2\cdot\sum_{i=0}^{n-2}3^i$. To sum the geometric series, call it $S=3^0+3^1+\dots+3^{n-2}$ and multiply by 3. Subtracting gives $2S=3^{n-1}-1$, so $S=\frac{3^{n-1}-1}{2}$ and $f(n)=3^{n-1}-1$ ([[CSE21 2 Recursive Algorithms.pdf#page=15|S15]]).

## Recurrence 3: Towers of Hanoi

The puzzle: three needles and 64 discs of different sizes, all starting in a pile on the first needle, largest at the bottom. The discs move one at a time to another needle, and no disc may ever rest on a smaller disc ([[CSE21 2 Recursive Algorithms.pdf#page=17|S17]]).

Counting moves for small cases shows the recursive structure:

| Discs | Moves |
| --- | --- |
| 1 | 1 ([[CSE21 2 Recursive Algorithms.pdf#page=23\|S23]]) |
| 2 | 1+1+1 = 3 |
| 3 | 3+1+3 = 7 |
| 4 | 7+1+7 = 15 |

Source: ([[CSE21 2 Recursive Algorithms.pdf#page=19|S19]], [[CSE21 2 Recursive Algorithms.pdf#page=20|S20]], [[CSE21 2 Recursive Algorithms.pdf#page=21|S21]]).

> [!figure] Diagram: three needles with discs, 3-disc solution
> A start position with discs 1, 2, 3 stacked on the first needle, and then the key positions of the solution. After the first block of moves, disc 3 sits alone on the first needle and discs 1 and 2 are stacked on the second. Then disc 3 moves to the third needle. After the last block of moves, all three discs are stacked on the third needle. ([[CSE21 2 Recursive Algorithms.pdf#page=20|S20]])

The pattern is the recurrence. To solve the puzzle with n discs, with $T(n)$ the number of moves ([[CSE21 2 Recursive Algorithms.pdf#page=22|S22]]):

```mermaid
flowchart TD
    A["1. Move the stack of the smallest n-1 disks to an empty pole: T(n-1) moves"]
    B["2. Move the largest disk to an empty pole: 1 move"]
    C["3. Move the stack of the smallest n-1 disks to the pole with the largest disk: T(n-1) moves"]
    A --> B --> C
```

([[CSE21 2 Recursive Algorithms.pdf#page=22|S22]])

Therefore $T(n)=2T(n-1)+1$ ([[CSE21 2 Recursive Algorithms.pdf#page=22|S22]]).

**Guess-and-check.** The values $T(1)$ through $T(5)$ are 1, 3, 7, 15, 31, which suggests $2^n-1$ ([[CSE21 2 Recursive Algorithms.pdf#page=23|S23]], [[CSE21 2 Recursive Algorithms.pdf#page=24|S24]]):

| n | T(n) |
| --- | --- |
| 1 | 1 |
| 2 | 3 |
| 3 | 7 |
| 4 | 15 |
| 5 | 31 |
| n | $2^n-1$ ([[CSE21 2 Recursive Algorithms.pdf#page=24\|S24]]) |

Induction on n: base case $T(1)=1$. Inductive hypothesis $T(n-1)=2^{n-1}-1$. Step: $T(n)=2\,T(n-1)+1=2(2^{n-1}-1)+1=2^n-1$ ([[CSE21 2 Recursive Algorithms.pdf#page=24|S24]]).

**Unraveling.**

$$T(n)=2\cdot T(n-1)+1=2\cdot(2\cdot T(n-2)+1)+1=\dots=2^k\cdot T(n-k)+\left(1+2+4+\dots+2^{k-1}\right)$$
([[CSE21 2 Recursive Algorithms.pdf#page=25|S25]])

Setting $n-k=1$ gives $k=n-1$ and $2^{n-1}T(1)+(2^{n-1}-1)=2^n-1$ ([[CSE21 2 Recursive Algorithms.pdf#page=25|S25]]).

**Why it matters.** With 64 discs the table below starts from the row "2^64 seconds". The conversion chain printed alongside is ([[CSE21 2 Recursive Algorithms.pdf#page=25|S25]]):

| Quantity | Unit |
| --- | --- |
| 2^64 | seconds |
| 1,84467E+19 | seconds |
| 3,07446E+17 | minutes |
| 5,1241E+15 | hours |
| 2,13504E+14 | days |
| 5,84942E+11 | years |
| 5849424174 | centuries |
| > 5 billion | centuries |

## Recurrence 4: ternary strings

Let $T(n)$ be the number of ternary strings of length n with the property that there is never a 0 appearing anywhere after a 1 or a 2. Write a recurrence for $T(n)$ ([[CSE21 2 Recursive Algorithms.pdf#page=27|S27]]).

Listing the strings gives the data:

| n | T(n) |
| --- | --- |
| 0 | 1 (the empty string, epsilon) |
| 1 | 3 (0, 1, 2) |
| 2 | 7 |
| 3 | 15 |

Source: ([[CSE21 2 Recursive Algorithms.pdf#page=28|S28]]).

The same set of strings can be organized in two ways, and each gives its own count ([[CSE21 2 Recursive Algorithms.pdf#page=28|S28]]):

- One grouping gives $T(n)=2\,T(n-1)+1$ ([[CSE21 2 Recursive Algorithms.pdf#page=28|S28]]).
- The other grouping gives $T(n)=T(n-1)+2^n$ ([[CSE21 2 Recursive Algorithms.pdf#page=28|S28]]).

Both count the same set, so they are equal. Setting them equal and solving:

$$2T(n-1)+1 = T(n-1)+2^n \;\Rightarrow\; T(n-1)=2^n-1 \;\Rightarrow\; T(n)=2^{n+1}-1$$
([[CSE21 2 Recursive Algorithms.pdf#page=28|S28]])

([[CSE21 2 Recursive Algorithms.pdf#page=28|S28]])

> [!figure] Tables of strings: two ways of listing the length-n strings
> Two side-by-side tables list every valid string for n = 0 to 3, grouped differently. In the left table, strings that break the rule are crossed out and the row totals are labeled $2\,T(n-1)+1$. In the right table, some strings are crossed out and the digits that are new in each group are colored red, with row totals labeled $T(n-1)+2^n$. ([[CSE21 2 Recursive Algorithms.pdf#page=28|S28]])

The takeaway is a technique: building a bijection between two descriptions of the same set lets you solve the recurrence ([[CSE21 2 Recursive Algorithms.pdf#page=28|S28]]). How each grouping is built is shown only in the string tables, not explained in words.

## Example 1: exponentiation

```
int ExpBase2(int n)
  if(n==1) then return(2);
  return(ExpBase2(n-1) * 2);
```

Given a positive integer n, this algorithm computes $2^n$ ([[CSE21 2 Recursive Algorithms.pdf#page=30|S30]]).

**Correctness (weak induction on n):** ExpBase2(n) returns $2^n$. ([[CSE21 2 Recursive Algorithms.pdf#page=31|S31]])

1. Base case (n=1): the algorithm returns $2=2^1$ ([[CSE21 2 Recursive Algorithms.pdf#page=31|S31]]).
2. Induction hypothesis: assume ExpBase2(n-1) returns $2^{n-1}$ for $n>1$ ([[CSE21 2 Recursive Algorithms.pdf#page=31|S31]]).
3. Induction step: ExpBase2(n) returns $\text{ExpBase2}(n-1)\cdot 2 = 2^{n-1}\cdot 2 = 2^n$ ([[CSE21 2 Recursive Algorithms.pdf#page=31|S31]]).

([[CSE21 2 Recursive Algorithms.pdf#page=31|S31]]) Weak induction is right here because the call is on n-1 ([[CSE21 2 Recursive Algorithms.pdf#page=4|S4]]).

**Time analysis.** Let $M(n)$ be the number of multiplications for $2^n$. Strategy 1 is guess-and-check then induction, strategy 2 is unraveling ([[CSE21 2 Recursive Algorithms.pdf#page=32|S32]]).

- Guess: $M(1)=0$, $M(2)=1$, $M(3)=2$, $M(4)=3$, so $M(n)=n-1$ ([[CSE21 2 Recursive Algorithms.pdf#page=33|S33]]).
- Induction: base case n=1 needs 0 multiplications to compute $2^1=2$. Hypothesis: $n-2$ multiplications compute $2^{n-1}$. Step: $2^n=2^{n-1}\cdot 2$ takes $n-2+1=n-1$ multiplications ([[CSE21 2 Recursive Algorithms.pdf#page=34|S34]]).
- Unravel: $M(1)=0$ and $M(n)=M(n-1)+1=M(n-2)+2=\dots=M(1)+n-1=n-1$ ([[CSE21 2 Recursive Algorithms.pdf#page=35|S35]]).

## Example 2: merging sorted arrays

The merge problem: given sorted arrays A[1..k] and B[1..l], produce a sorted array containing the union of both. It is also a key sub-procedure of MergeSort ([[CSE21 2 Recursive Algorithms.pdf#page=37|S37]]). The example arrays are A = [2, 7, 9, 11] and B = [6, 12, 13], producing C = [2, 6, 7, 9, 11, 12, 13] ([[CSE21 2 Recursive Algorithms.pdf#page=37|S37]]).

### Iterative merge

```
Imerge(A[1..k], B[1..l]: sorted arrays)
1 n:=k+l; i:=1; j:=1;
2 for(t:=1..n)
3   if(i > k) then C[t]:=B[j++];
4   if(j > l) then C[t]:=A[i++];
5   if(A[i] <= B[j] )
6     then C[t]:=A[i]; i++;
7     else C[t]:=B[j]; j++;
```

([[CSE21 2 Recursive Algorithms.pdf#page=38|S38]])

Correctness uses a **loop invariant**: after t iterations, C[1..t] contains the t smallest elements from A[1..i-1] and B[1..j-1] in sorted order. Time: the for-loop makes exactly n assignments C[1..n], which gives Φ(n) as printed ([[CSE21 2 Recursive Algorithms.pdf#page=38|S38]]).

### Recursive merge

```
Rmerge(A[1..k], B[1..l]: sorted arrays)
1 if(k == 0) then return(B[1..l]);
2 if(l == 0) then return(A[1..k]);
3 if(A[1] <= B[1] )
4   then return A[1] o Rmerge(A[2..k],B[1..l]);
5   else return B[1] o Rmerge(A[1..k],B[2..l]);
```

The operator "o" attaches an element to the front of the returned array. At each call the smaller of the two front elements goes first and the rest is merged recursively ([[CSE21 2 Recursive Algorithms.pdf#page=39|S39]]). The trace on A = [2,7,9,11], B = [6,12,13]:

```mermaid
flowchart TD
    A["2 o Rmerge([7,9,11], [6,12,13])"]
    B["6 o Rmerge([7,9,11], [12,13])"]
    C["7 o Rmerge([9,11], [12,13])"]
    D["9 o Rmerge([11], [12,13])"]
    E["11 o Rmerge([], [12,13])"]
    F["12, 13"]
    A --> B --> C --> D --> E --> F
```

The result is 2, 6, 7, 9, 11, 12, 13 ([[CSE21 2 Recursive Algorithms.pdf#page=39|S39]]).

**Correctness (induction on n=k+l).** Claim: Rmerge(A[1..k], B[1..l]) returns a sorted array containing all n=k+l elements from either array ([[CSE21 2 Recursive Algorithms.pdf#page=41|S41]]).

- Base cases: if k==0, the n=l elements of B are left and the algorithm returns B[1..l]. If l==0, the n=k elements of A are left and the algorithm returns A[1..k] ([[CSE21 2 Recursive Algorithms.pdf#page=41|S41]]).
- Induction hypothesis: Rmerge(A[2..k], B[1..l]) and Rmerge(A[1..k], B[2..l]) each return a sorted array containing all elements from either array ([[CSE21 2 Recursive Algorithms.pdf#page=41|S41]]).
- Induction step, case 1 (A[1] <= B[1]): A[1] is the smallest element of all, and by the hypothesis Rmerge(A[2..k], B[1..l]) is sorted, so putting A[1] in front gives a correct result. Case 2 (B[1] < A[1]) is symmetric with B[1] ([[CSE21 2 Recursive Algorithms.pdf#page=42|S42]]).

**Time analysis.** Let $T(n)$ be the number of comparisons between an element of A and an element of B. The worst case needs the maximum number of comparisons in line 3, for instance A=[1, 400], B=[2, 3, 4, …, 100], which needs exactly n-1=100 comparisons ([[CSE21 2 Recursive Algorithms.pdf#page=43|S43]]).

- Guess: $T(1)=0$, $T(2)=1$, $T(3)=2$, so $T(n)=n-1$. Induction: the base case (n=1) needs 0 comparisons. The hypothesis is n-2 comparisons for the smaller call, and one more comparison in line 3 finds the smallest element, for n-1 in total ([[CSE21 2 Recursive Algorithms.pdf#page=44|S44]]).
- Unravel: $T(1)=0$, $T(n)=T(n-1)+1=T(n-2)+2=\dots=T(1)+(n-1)=n-1$ ([[CSE21 2 Recursive Algorithms.pdf#page=45|S45]]).

## Divide-and-conquer and Mergesort

Divide-and-conquer creates at least two subproblems, so a divide-and-conquer algorithm makes multiple recursive calls ([[CSE21 2 Recursive Algorithms.pdf#page=47|S47]]).

```
Mergesort(A[1..n])
1 if(n == 1) then return(A[1]);
2 B[1..n/2] := Mergesort(A[1..n/2]);
3 C[1..n/2] := Mergesort(A[n/2+1..n]);
4 return(Merge(B[1..n/2],C[1..n/2]));
```

([[CSE21 2 Recursive Algorithms.pdf#page=48|S48]]) The example sorts 11, 9, 7, 2, 13, 12, 6: divide into halves down to single elements, then combine pairs of sorted lists back up.

```mermaid
flowchart TD
    R["11, 9, 7, 2, 13, 12, 6"]
    R -->|divide| L1["11, 9, 7, 2"]
    R -->|divide| R1["13, 12, 6"]
    L1 -->|divide| L2a["11, 9"]
    L1 -->|divide| L2b["7, 2"]
    R1 -->|divide| R2a["13, 12"]
    R1 -->|divide| R2b["6"]
    L2a -->|divide| a["11"]
    L2a -->|divide| b["9"]
    L2b -->|divide| c["7"]
    L2b -->|divide| d["2"]
    R2a -->|divide| e["13"]
    R2a -->|divide| f["12"]
    R2b -->|divide| g["6"]
    a -->|combine| m1["9, 11"]
    b -->|combine| m1
    c -->|combine| m2["2, 7"]
    d -->|combine| m2
    e -->|combine| m3["12, 13"]
    f -->|combine| m3
    g -->|combine| m4["6"]
    m1 -->|combine| n1["2, 7, 9, 11"]
    m2 -->|combine| n1
    m3 -->|combine| n2["6, 12, 13"]
    m4 -->|combine| n2
    n1 -->|combine| Z["2, 6, 7, 9, 11, 12, 13"]
    n2 -->|combine| Z
```

([[CSE21 2 Recursive Algorithms.pdf#page=48|S48]])

**Correctness (strong induction on n).** The recursive calls are on size n/2, not n-1, so strong induction is needed ([[CSE21 2 Recursive Algorithms.pdf#page=49|S49]]).

1. Base case (n=1): Mergesort returns A[1], which is sorted by itself.
2. Strong induction hypothesis: Mergesort(A[1..n/2]) and Mergesort(A[n/2+1..n]) each return a sorted array.
3. Induction step: the two calls on size n/2 return B, the sorted first half of A, and C, the sorted second half. Because Merge is correct, it outputs the sorted version of the input A.

([[CSE21 2 Recursive Algorithms.pdf#page=49|S49]])

**Time analysis (unraveling).** Let $T(n)$ be the number of comparisons ([[CSE21 2 Recursive Algorithms.pdf#page=50|S50]]).

$$T(1)=0,\quad T(n)=2\cdot T\!\left(\frac n2\right)+n=2^2\cdot T\!\left(\frac{n}{2^2}\right)+2n=\dots=2^k\cdot T\!\left(\frac{n}{2^k}\right)+kn$$
([[CSE21 2 Recursive Algorithms.pdf#page=50|S50]])

The base case is reached when $\frac{n}{2^k}=1$, that is $n=2^k$, so $k=\log_2 n$. Then $T(n)=n\cdot T(1)+\log_2 n\cdot n=\Theta(n\log n)$ ([[CSE21 2 Recursive Algorithms.pdf#page=50|S50]]).

## The Master Theorem

**Theorem** ([[CSE21 2 Recursive Algorithms.pdf#page=51|S51]]). If $T(n)=aT(n/b)+O(n^d)$ for some constants $a>0$, $b>1$, $d\ge 0$, then

$$T(n)\in\begin{cases}O(n^d) & \text{if } a<b^d\\ O(n^d\log n) & \text{if } a=b^d\\ O(n^{\log_b a}) & \text{if } a>b^d\end{cases}$$
([[CSE21 2 Recursive Algorithms.pdf#page=51|S51]])

> [!example] Worked example
> Mergesort: $T(n)=2\,T(n/2)+(n-1)=2\,T(n/2)+O(n^1)$, so $a=2$, $b=2$, $d=1$. Then $a=b^d$, so $T(n)\in O(n^d\log n)=O(n\log n)$ ([[CSE21 2 Recursive Algorithms.pdf#page=51|S51]]).

The Mergesort unraveling above uses "+n" for the merge cost while the Master Theorem example uses "+(n-1)"; both are $O(n)$ extra work and give the same bound ([[CSE21 2 Recursive Algorithms.pdf#page=50|S50]], [[CSE21 2 Recursive Algorithms.pdf#page=51|S51]]).

## Divide-and-conquer 2: multiplying two n-digit numbers

**School multiplication.** Multiplying two 6-digit numbers by the school method uses 6x6=36 multiplications of two digits, plus some additions and shifts, so the time is $n^2$ multiplications ([[CSE21 2 Recursive Algorithms.pdf#page=53|S53]]). The example is 467322 times 319269, which gives 149201427618 ([[CSE21 2 Recursive Algorithms.pdf#page=53|S53]]).

**Divide into four.** Split each 6-digit number into two 3-digit halves, 467 | 322 and 319 | 269 ([[CSE21 2 Recursive Algorithms.pdf#page=55|S55]]):

$$\begin{aligned}&(467\cdot 10^3+322)\cdot(319\cdot 10^3+269)\\ &= (467\cdot 319)\,10^6 + (467\cdot 269)\,10^3 + (322\cdot 319)\,10^3 + (322\cdot 269)\end{aligned}$$
([[CSE21 2 Recursive Algorithms.pdf#page=55|S55]])

That is four multiplications of two 3-digit numbers, plus additions and shifts. Each 3-digit multiplication takes 3x3=9 digit multiplications by the school method, so 4x9=36 multiplications of two digits: no gain ([[CSE21 2 Recursive Algorithms.pdf#page=56|S56]]).

**Solving the recurrence for four subproblems.** Let $T(n)$ be the number of multiplications of two digits to multiply two n-digit numbers. Then $T(1)=1$ and $T(n)=4\cdot T(n/2)$. Unraveling gives $T(n)=4^k\cdot T\!\left(\frac{n}{2^k}\right)$. Setting $\frac{n}{2^k}=1$ gives $n=2^k$, so $k=\log_2 n$, and $4^{\log_2 n}=n^{\log_2 4}=n^2$. So $T(n)=n^2\cdot T(1)=n^2$ ([[CSE21 2 Recursive Algorithms.pdf#page=57|S57]]). The Master Theorem agrees: $a=4$, $b=2$, $d=0$, so $4>2^0$ and the third case gives $O(n^{\log_2 4})=O(n^2)$ ([[CSE21 2 Recursive Algorithms.pdf#page=57|S57]]).

**Karatsuba's idea.** Compute the same product with only three multiplications of two 3-digit numbers ([[CSE21 2 Recursive Algorithms.pdf#page=58|S58]]). Define ([[CSE21 2 Recursive Algorithms.pdf#page=59|S59]])

$$A=467\times 319,\qquad B=322\times 269,\qquad C=(467-322)\times(269-319)+A+B$$
([[CSE21 2 Recursive Algorithms.pdf#page=59|S59]])

Expanding, $C=467\times269+322\times319-467\times319-322\times269+A+B$. The terms $-467\times 319$ and $-322\times 269$ are $-A-B$, and they cancel against $+A+B$, leaving $C=467\times 269+322\times 319$. That is exactly the middle term of the four-multiplication formula, so A, B and C (three multiplications) replace the four ([[CSE21 2 Recursive Algorithms.pdf#page=59|S59]]).

**Solving the recurrence for three subproblems.** With $T(1)=1$ and $T(n)=3\cdot T(n/2)$, unraveling gives $3^k\cdot T\!\left(\frac{n}{2^k}\right)$. With $k=\log_2 n$, $3^{\log_2 n}=n^{\log_2 3}$, so $T(n)=n^{\log_2 3}\cdot T(1)=n^{\log_2 3}=n^{1.58\ldots}$, and the time is $O(n^{1.58})$ ([[CSE21 2 Recursive Algorithms.pdf#page=60|S60]]). Going from 4 subproblems to 3 lowers the exponent from 2 ([[CSE21 2 Recursive Algorithms.pdf#page=57|S57]]) to about 1.58.

**The record keeps falling.** Faster integer-multiplication algorithms followed ([[CSE21 2 Recursive Algorithms.pdf#page=61|S61]]):

| Year | Running time | Authors |
| --- | --- | --- |
| (school multiplication) | $O(n^2)$ ([[CSE21 2 Recursive Algorithms.pdf#page=61\|S61]]) | School multiplication |
| 1962 | $O(n^{\log_2 3})$ ([[CSE21 2 Recursive Algorithms.pdf#page=61\|S61]]) | A. Karatsuba, Y. Ofman |
| 1971 | $O(n\log n\log\log n)$ ([[CSE21 2 Recursive Algorithms.pdf#page=61\|S61]]) | A. Schönhage, V. Strassen |
| 2007 | $O(n\log n\, 2^{O(\log^* n)})$ ([[CSE21 2 Recursive Algorithms.pdf#page=61\|S61]]) | M. Fürer |
| 2016 | $O(n\log n\, 2^{3\log^* n})$ ([[CSE21 2 Recursive Algorithms.pdf#page=61\|S61]]) | D. Harvey, J. van der Hoeven, G. Lecerf |
| 2019 | $O(n\log n)$ ([[CSE21 2 Recursive Algorithms.pdf#page=61\|S61]]) | D. Harvey, J. van der Hoeven |

The last two rows involve the iterated logarithm:

> [!definition]
> The iterated logarithm $\log^* n$ ("log star") is the number of times the logarithm function must be iteratively applied before the result is less than or equal to 1: $\log^* n := 0$ if $n\le 1$, and $1+\log^*(\log n)$ if $n>1$ ([[CSE21 2 Recursive Algorithms.pdf#page=62|S62]]).

It grows extremely slowly. For all n up to $2^{65536}$, far more than the estimated number of atoms in the known universe, its base-2 value is at most 5 ([[CSE21 2 Recursive Algorithms.pdf#page=62|S62]]):

| n | lg* n |
| --- | --- |
| (−∞, 1] | 0 |
| (1, 2] | 1 |
| (2, 4] | 2 |
| (4, 16] | 3 |
| (16, 65536] | 4 |
| (65536, $2^{65536}$] | 5 ([[CSE21 2 Recursive Algorithms.pdf#page=62\|S62]]) |

## Know for the exam

- [ ] Explain why induction and recursion go together, and say which kind of induction (weak or strong) a given recursive algorithm needs ([[CSE21 2 Recursive Algorithms.pdf#page=3|S3]], [[CSE21 2 Recursive Algorithms.pdf#page=4|S4]]).
- [ ] Solve a recurrence by guess-and-check followed by induction, and by unraveling to the base case ([[CSE21 2 Recursive Algorithms.pdf#page=5|S5]]).
- [ ] Reproduce the solutions: $E(n)=\frac{n(n-1)}{2}$, $f(n)=3^{n-1}-1$, and Towers of Hanoi $T(n)=2^n-1$ from $T(n)=2T(n-1)+1$ ([[CSE21 2 Recursive Algorithms.pdf#page=10|S10]], [[CSE21 2 Recursive Algorithms.pdf#page=14|S14]], [[CSE21 2 Recursive Algorithms.pdf#page=24|S24]]).
- [ ] Derive the Hanoi recurrence from the three-step recursive solution ([[CSE21 2 Recursive Algorithms.pdf#page=22|S22]]).
- [ ] Write a recurrence for a counting problem such as the ternary strings, and solve it by comparing two counts of the same set ([[CSE21 2 Recursive Algorithms.pdf#page=28|S28]]).
- [ ] Prove a recursive algorithm correct by induction (ExpBase2, Rmerge, Mergesort) and count its operations by unraveling ([[CSE21 2 Recursive Algorithms.pdf#page=31|S31]], [[CSE21 2 Recursive Algorithms.pdf#page=41|S41]], [[CSE21 2 Recursive Algorithms.pdf#page=49|S49]]).
- [ ] State a loop invariant for iterative merge ([[CSE21 2 Recursive Algorithms.pdf#page=38|S38]]).
- [ ] State the Master Theorem and apply it to Mergesort ($a=2$, $b=2$, $d=1$) and to four-way multiplication ($a=4$, $b=2$, $d=0$) ([[CSE21 2 Recursive Algorithms.pdf#page=51|S51]], [[CSE21 2 Recursive Algorithms.pdf#page=57|S57]]).
- [ ] Explain Karatsuba's idea (three multiplications instead of four) and why it gives $O(n^{1.58})$ ([[CSE21 2 Recursive Algorithms.pdf#page=59|S59]], [[CSE21 2 Recursive Algorithms.pdf#page=60|S60]]).
