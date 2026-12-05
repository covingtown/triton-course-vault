# CSE 21 Lecture 03: Counting

## What this lecture is about

Counting is analytical thinking about patterns and structure, and it feeds probability, statistics, and the design and analysis of algorithms [[CSE21 3 Counting.pdf#page=2|S2]]. The toolbox has these parts: the product and sum rules, six templates for arranging or selecting objects, inclusion-exclusion, counting the complement, generating functions, grid paths, and identities for binomial coefficients [[CSE21 3 Counting.pdf#page=3|S3]] [[CSE21 3 Counting.pdf#page=4|S4]]. Counting asks two questions: how many arrangements of objects exist, and how many of them have a certain property [[CSE21 3 Counting.pdf#page=6|S6]].

## Product rule and sum rule

Everything else rests on two rules.

> [!definition] Product rule
> For any sets $A$ and $B$: $|A \times B| = |A| |B|$. The cardinality of the cross product is the product of the cardinalities [[CSE21 3 Counting.pdf#page=8|S8]].
> To count pairs of objects, count the choices for the first object, count the choices for the second, and multiply [[CSE21 3 Counting.pdf#page=9|S9]].

The rule works only if the number of choices for the second object does not depend on which first object you picked [[CSE21 3 Counting.pdf#page=9|S9]].

> [!definition] Sum rule
> For any disjoint sets $A$ and $B$ (mutually exclusive): $|A \cup B| = |A| + |B|$. The cardinality of the union is the sum of the cardinalities [[CSE21 3 Counting.pdf#page=10|S10]].
> To count objects with a given property, divide them into mutually exclusive (non-overlapping) groups, count each group separately, and add the counts [[CSE21 3 Counting.pdf#page=11|S11]].

Real problems usually need both rules together.

> [!example] Worked example: video-game characters
> A player picks one of 10 preset characters or builds a custom one from 12 hair styles and 8 hair colors. The custom characters are a pair (style, color), so the product rule gives $12 \times 8 = 96$. Preset and custom characters never overlap, so the sum rule gives $10 + (12 \times 8) = 10 + 96 = 106$ characters [[CSE21 3 Counting.pdf#page=7|S7]].

> [!example] Worked example: auditorium chairs
> Each chair is labeled with one of 26 uppercase letters followed by a positive integer not exceeding 100 [[CSE21 3 Counting.pdf#page=12|S12]].
> (a) Letter and number are independent choices, so $26 \times 100 = 2600$ labels [[CSE21 3 Counting.pdf#page=13|S13]].
> (b) If the vowels A, E, I, O, U may only be followed by a number up to 20, split into two disjoint groups: vowels ($5 \times 20$) and the other 21 letters ($21 \times 100$). The sum rule gives $5 \times 20 + 21 \times 100 = 2200$ labels [[CSE21 3 Counting.pdf#page=13|S13]].

## Six templates: permutations, combinations, variations

Three kinds of selection, each with two versions depending on whether objects can repeat or are indistinguishable [[CSE21 3 Counting.pdf#page=15|S15]].

| Kind | Meaning | All objects distinguishable | Some objects not distinguishable |
| --- | --- | --- | --- |
| Permutation | Ordered arrangement of $n$ objects [[CSE21 3 Counting.pdf#page=15\|S15]] | P1 100m-Sprint: $n!$ | P2 Necklace: $\frac{n!}{n_1! \cdot \ldots \cdot n_k!}$ |
| Combination | Unordered *selection* of $k$ objects [[CSE21 3 Counting.pdf#page=15\|S15]] | C1 Lottery: $\binom{n}{k}$ | C2 Stars and Bars: $\binom{*+\vert}{\vert}=\binom{*+\vert}{*}$ |
| Variation | Ordered arrangement of $k$ objects [[CSE21 3 Counting.pdf#page=15\|S15]] | V1 100m-Sprint: $\frac{n!}{(n-k)!}$ | V2 Yes/No: $n^k$ |

Table source: [[CSE21 3 Counting.pdf#page=15\|S15]]. The later slides label the two columns "no repetition of objects" and "with repetition of objects" [[CSE21 3 Counting.pdf#page=16|S16]].

Before using a template, ask two things: does order matter, and can objects repeat (or be indistinguishable)? A permutation uses all $n$ objects, a variation uses $k$ of them in order, and a combination uses $k$ of them with order ignored [[CSE21 3 Counting.pdf#page=15|S15]].

### Permutations (P1 and P2)

**P1, no repetition.** Eight sprinters race with no ties: how many possible rankings? Every ranking is an ordering of all eight, so there are $8! = 40,320$ possibilities [[CSE21 3 Counting.pdf#page=16|S16]] [[CSE21 3 Counting.pdf#page=17|S17]].

**P2, with repetition.** Five beads RRRBB can be strung as a line in $\frac{5!}{3!\,2!} = 10$ linear patterns, all listed [[CSE21 3 Counting.pdf#page=18|S18]] [[CSE21 3 Counting.pdf#page=19|S19]]. Divide $n!$ by the factorial of each repeated count so that swapping identical objects is not counted as a new arrangement [[CSE21 3 Counting.pdf#page=15|S15]].

> [!figure] Figure: all 10 linear patterns of RRRBB
> The ten distinct patterns, written with R for red and B for blue: BBRRR, BRBRR, BRRBR, BRRRB, RBBRR, RBRBR, RBRRB, RRBBR, RRBRB, RRRBB. The count matches $\frac{5!}{3!\,2!} = 10$. ([[CSE21 3 Counting.pdf#page=19|S19]])

> [!example] Worked example: ABC as a block
> How many permutations of ABCDEFGH contain the string ABC? Because ABC must occur as a block, treat the block and the letters D, E, F, G, H as six objects that can occur in any order: $6! = 720$ [[CSE21 3 Counting.pdf#page=31|S31]].

> [!example] Worked example: RUMPELSTILTSKIN
> The word has 15 letters. L, S, T and I are the only letters that repeat, and each repeats twice, so $\frac{15!}{2!\,2!\,2!\,2!} = 81,729,648,000$ [[CSE21 3 Counting.pdf#page=33|S33]].

> [!example] Worked example: red and blue beads
> (a) With 7 red and 5 blue beads: $\frac{12!}{7!\,5!} = 792$ [[CSE21 3 Counting.pdf#page=35|S35]].
> (b) If the chain must have exactly 10 beads, use a case distinction and the sum rule. The cases are (7 red, 3 blue), (6 red, 4 blue) and (5 red, 5 blue): $\frac{10!}{7!\,3!} + \frac{10!}{6!\,4!} + \frac{10!}{5!\,5!} = 582$ [[CSE21 3 Counting.pdf#page=36|S36]].

### Combinations (C1 and C2)

**C1, no repetition (Lottery).** Choosing 4 of 10 jellybean flavors when only the set matters: $C(10,4) = \binom{10}{4} = \frac{10!}{4!\,6!} = \frac{10 \cdot 9 \cdot 8 \cdot 7}{4 \cdot 3 \cdot 2} = 210$ [[CSE21 3 Counting.pdf#page=22|S22]]. The binomial coefficient $\binom{n}{k}$ also counts the binary strings of length $n$ that have $k$ ones [[CSE21 3 Counting.pdf#page=22|S22]].

> [!example] Worked example: C1 problems
> - Committees of 3 students from 4: the students are unique and order does not matter, so $\binom{4}{3} = 4$, namely {123}, {124}, {134}, {234} [[CSE21 3 Counting.pdf#page=42|S42]].
> - Poker hands of 5 cards from 52: $\binom{52}{5} = 2,598,960$ [[CSE21 3 Counting.pdf#page=44|S44]].
> - A department with 10 men and 15 women forms a committee of six with equal numbers of men and women. Choose 3 of 10 men and 3 of 15 women, and multiply by the product rule because every choice of men pairs with every choice of women: $\binom{10}{3} \cdot \binom{15}{3} = \frac{10 \cdot 9 \cdot 8}{3 \cdot 2} \cdot \frac{15 \cdot 14 \cdot 13}{3 \cdot 2} = 120 \cdot 455 = 54,600$ [[CSE21 3 Counting.pdf#page=46|S46]].

**C2, with repetition (Stars and Bars).** Choosing 6 cookies from 4 types, where only the types matter and plenty of each are available, is a stars-and-bars problem. Write each cookie as a star and separate the 4 types with 3 bars. The arrangement `** | | *** | *` means two cookies of type 1, none of type 2, three of type 3 and one of type 4 [[CSE21 3 Counting.pdf#page=24|S24]]. With $n = 6$ stars and $k = 3$ bars, place the bars among the $6 + 3 = 9$ positions: $\binom{9}{6} = \binom{9}{3} = 84$ [[CSE21 3 Counting.pdf#page=24|S24]].

A selection from 4 cookie types uses 3 bars [[CSE21 3 Counting.pdf#page=24|S24]], and from 3 fruit types uses 2 bars [[CSE21 3 Counting.pdf#page=48|S48]]: one bar fewer than the number of types. The same idea solves many different-looking problems.

| Problem | Stars | Bars | Count |
| --- | --- | --- | --- |
| 4 pieces of fruit from apples, oranges, pears [[CSE21 3 Counting.pdf#page=48\|S48]] | 4 | 2 | $\binom{6}{4} = 15$ |
| 5 bills from $1, $2, $5, $10, $20, $50, $100 [[CSE21 3 Counting.pdf#page=50\|S50]] | 5 | 6 | $\binom{11}{5} = \binom{11}{6} = 462$ |
| $x_1 + x_2 + x_3 = 11$, nonnegative integers [[CSE21 3 Counting.pdf#page=54\|S54]] | 11 | 2 | $\binom{13}{11} = \binom{13}{2} = 78$ |
| $x_1 + x_2 + x_3 = 11$ with $x_1 \geq 1$, $x_2 \geq 2$, $x_3 \geq 3$ [[CSE21 3 Counting.pdf#page=56\|S56]] | 5 | 2 | $\binom{7}{5} = \binom{7}{2} = 21$ |
| 200 books stored in 3 warehouses [[CSE21 3 Counting.pdf#page=58\|S58]] | 200 | 2 | $\binom{202}{200} = \binom{202}{2}$ |

For an equation, each variable is a basket and each star is one unit. In $x_1 + x_2 + x_3 = 11$, the arrangement `* | ****** | ****` stands for $1 + 6 + 4 = 11$ [[CSE21 3 Counting.pdf#page=54|S54]]. When lower bounds are imposed ($x_1 \geq 1$, $x_2 \geq 2$, $x_3 \geq 3$), first put the required stars in their baskets, then distribute the stars that remain; here 5 stars remain and the count is $\binom{7}{5} = 21$ [[CSE21 3 Counting.pdf#page=56|S56]].

> [!warning] Common confusion: the bound arithmetic on S56
> S56 prints "1+2+3=5 stars" for the required stars, but $1+2+3$ is 6. The 5 stars it then distributes are the 11 − 6 left over, and its answer 21 uses 5 stars and 2 bars ([[CSE21 3 Counting.pdf#page=56|S56]]). S58's label "place 5 stars" is likewise a typo for 200 stars ([[CSE21 3 Counting.pdf#page=58|S58]]).

**Binary strings with a fixed number of ones.** Stars and bars also counts "fixed-density" binary strings, where density is the number of 1s. Length-4 strings with exactly two 1s: the 0s are stars and the 1s are bars, so $\binom{4}{2} = \frac{4!}{2!\,(4-2)!} = 6$, and all six are listed: 0011, 0101, 0110, 1001, 1010, 1100 [[CSE21 3 Counting.pdf#page=52|S52]].

### Variations (V1 and V2)

**V1, no repetition.** At a 100m final with 8 sprinters, only gold, silver and bronze are recorded and there are no ties. Select 3 of the 8 sprinters, $C(8,3)$, then order those 3 in any order, $3!$: $\binom{8}{3}\,3! = \frac{8!}{5!} = 336$ [[CSE21 3 Counting.pdf#page=26|S26]]. The tail of the ranking does not matter: ABC | DEFGH and ABC | HGFED count only as ABC [[CSE21 3 Counting.pdf#page=26|S26]]. In the same way, 3-digit numbers from the digits 1 to 5 with no digit repeated number $\frac{5!}{2!} = 60$ [[CSE21 3 Counting.pdf#page=38|S38]].

**V2, with repetition.** Alex asks 10 classmates out for a Coke and each answers Yes or No; the order of the responses matters. There are 2 choices at each of 10 positions, so $2^{10}$ possible sequences [[CSE21 3 Counting.pdf#page=28|S28]]. Likewise, strings of length $k$ over the 26 uppercase letters number $26^k$ by the product rule, since each letter can be reused [[CSE21 3 Counting.pdf#page=40|S40]].

```mermaid
flowchart TD
  R["Classmate #1"] --> A1["y"]
  R --> B1["n"]
  A1 --> A2["y"]
  A1 --> B2["n"]
  B1 --> C2["y"]
  B1 --> D2["n"]
  A2 --> A3["y"]
  A2 --> A4["n"]
  B2 --> A5["y"]
  B2 --> A6["n"]
  C2 --> A7["y"]
  C2 --> A8["n"]
  D2 --> A9["y"]
  D2 --> A10["n"]
```

Tree of answers: each classmate adds a y/n branch, so the number of sequences doubles at each level (Classmate #2 and #3 are the next two levels). ([[CSE21 3 Counting.pdf#page=28|S28]])

> [!warning] Common confusion: selecting versus ordering
> V1 can be built as a selection followed by an ordering: select 3 of 8 sprinters, then order them, $\binom{8}{3}\,3! = \frac{8!}{5!} = 336$ [[CSE21 3 Counting.pdf#page=26|S26]]. A pure combination (C1) skips the ordering step [[CSE21 3 Counting.pdf#page=15|S15]].

## Inclusion and exclusion

The sum rule needs disjoint sets. When the sets overlap, adding their sizes counts the overlap twice, so subtract it once [[CSE21 3 Counting.pdf#page=60|S60]].

For any sets $A$ and $B$: $|A \cup B| = |A| + |B| - |A \cap B|$. For example, the number of people who know Java or C equals those who know Java plus those who know C minus those who know both [[CSE21 3 Counting.pdf#page=60|S60]].

For three sets: $|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |B \cap C| - |A \cap C| + |A \cap B \cap C|$ [[CSE21 3 Counting.pdf#page=61|S61]].

For finite sets $A_1, A_2, \ldots, A_n$ [[CSE21 3 Counting.pdf#page=61|S61]]:

$$|A_1 \cup A_2 \cup \cdots A_n| = \sum_{1 \leq i \leq n} |A_i| - \sum_{1 \leq i < j \leq n} |A_i \cap A_j| + \sum_{1 \leq i < j < k \leq n} |A_i \cap A_j \cap A_k| - \cdots + (-1)^{n+1} |A_1 \cap A_2 \cap \cdots \cap A_n|$$
[[CSE21 3 Counting.pdf#page=61|S61]]

Singles are added, pairs subtracted, triples added, and so on with alternating signs [[CSE21 3 Counting.pdf#page=61|S61]]. The symbols $i, j, k$ are indices that run over the sets, and $n$ is the number of sets [[CSE21 3 Counting.pdf#page=61|S61]].

> [!figure] Venn diagrams: two and three overlapping sets
> Two overlapping circles A and B illustrate the two-set formula, and three mutually overlapping circles A, B and C illustrate the three-set formula. The overlaps are the regions that get subtracted and then added back. ([[CSE21 3 Counting.pdf#page=60|S60]], [[CSE21 3 Counting.pdf#page=61|S61]])

> [!example] Worked example: applications
> A company receives 350 applications. 220 majored in mathematics, 147 in business, and 51 in both. How many majored in neither? The applicants in at least one major number $220 + 147 - 51 = 316$, so $350 - (220 + 147 - 51) = 350 - 316 = 34$ [[CSE21 3 Counting.pdf#page=63|S63]].

> [!figure] Venn diagram: applicants by major
> A large circle holds all 350 applications. Inside it, a "Major in Math: 220" circle overlaps a "Major in Business: 147" circle, the overlap is labeled 51, and the region outside both circles is labeled 34. ([[CSE21 3 Counting.pdf#page=63|S63]])

> [!example] Worked example: binary strings that start with 1 or end with 00
> Count length-$n$ binary strings ($n \geq 3$) that start with 1 or end with 00. Small cases: $n = 3$ gives 5 strings and $n = 4$ gives 10 strings [[CSE21 3 Counting.pdf#page=65|S65]]. In general:
> - Strings that start with 1: $2^{n-1}$.
> - Strings that end with 00: $2^{n-2}$.
> - Strings that start with 1 and end with 00: $2^{n-3}$ (the overlap, subtracted).
>
> So the count is $2^{n-1} + 2^{n-2} - 2^{n-3}$ [[CSE21 3 Counting.pdf#page=65|S65]].

## Counting using the complement

When "at least" or "not" makes the direct count messy, count everything and subtract the opposite [[CSE21 3 Counting.pdf#page=80|S80]].

> [!example] Worked example: coin flips
> Flip a coin 8 times and count the sequences with at least 2 heads [[CSE21 3 Counting.pdf#page=68|S68]] (an equivalent question: length-8 binary strings with at least two 1s). Directly: $\binom{8}{2} + \binom{8}{3} + \binom{8}{4} + \binom{8}{5} + \binom{8}{6} + \binom{8}{7} + \binom{8}{8} = 247$ [[CSE21 3 Counting.pdf#page=69|S69]].
> Using the complement: all $2^8$ strings minus those with no 1 and those with exactly one 1: $2^8 - \left(\binom{8}{0} + \binom{8}{1}\right) = 247$ [[CSE21 3 Counting.pdf#page=70|S70]].

> [!warning] Common confusion: inconsistent titles on the coin-flip example
> S68 is titled "at least 2 heads", while S69 and S70 title the same computation "at least 3 heads". The equivalent question and both formulas count strings with at least two 1s, and that is the computation the 247 answers ([[CSE21 3 Counting.pdf#page=70|S70]]).

> [!example] Worked example: passwords
> Passwords are six to eight characters, each an uppercase letter or a digit, and must contain at least one digit [[CSE21 3 Counting.pdf#page=71|S71]].
> First a smaller case: length 2 with letters A, B, C and digits 0, 1. There are $(3+2)^2 = 5^2$ strings of two characters and $3^2$ with no digits, so $25 - 9 = 16$ passwords contain at least one digit [[CSE21 3 Counting.pdf#page=71|S71]].
> Now the real problem. Let $P_6$, $P_7$, $P_8$ be the counts for lengths 6, 7, 8, so $P = P_6 + P_7 + P_8$ (sum rule). Strings of six characters number $(26+10)^6$ and those with no digits number $26^6$, so $P_6 = 36^6 - 26^6 = 1,867,866,560$. Similarly $P_7 = 36^7 - 26^7 = 70,332,353,920$ and $P_8 = 36^8 - 26^8 = 2,612,282,842,880$, so $P = 2,684,483,063,360$ [[CSE21 3 Counting.pdf#page=72|S72]].

Large numbers are written with a period as the thousands separator (for example 2.600 means 2,600); this guide uses commas.

## PIN practice

A PIN is a string of four digits, each from 0 through 9 [[CSE21 3 Counting.pdf#page=74|S74]]. The questions below practice recognizing the right method and, sometimes, comparing two methods.

### No restriction

By the product rule, $10 \cdot 10 \cdot 10 \cdot 10 = 10^4 = 10,000$ [[CSE21 3 Counting.pdf#page=75|S75]]. Splitting by how many digits repeat gives the same total (select a set of digits, then order them):

| Case | Example | Select | Order | Count |
| --- | --- | --- | --- | --- |
| four different | 1479 | $\binom{10}{4}$ | $4!$ | $10 \cdot 9 \cdot 8 \cdot 7 = 5,040$ [[CSE21 3 Counting.pdf#page=76\|S76]] |
| two same - one different one different | 1179 | $\binom{10}{3} \cdot 3$ | $\frac{4!}{2!}$ | $10 \cdot 9 \cdot 8 \cdot 6 = 4,320$ [[CSE21 3 Counting.pdf#page=76\|S76]] |
| two same two same | 1133 | $\binom{10}{2}$ | $\frac{4!}{2! \cdot 2!}$ | $10 \cdot 9 \cdot 3 = 270$ [[CSE21 3 Counting.pdf#page=76\|S76]] |
| three same one different | 1113 | $\binom{10}{2} \cdot 2$ | $4$ | $10 \cdot 9 \cdot 4 = 360$ [[CSE21 3 Counting.pdf#page=76\|S76]] |
| four same | 1111 | $\binom{10}{1}$ | $1$ | $10$ [[CSE21 3 Counting.pdf#page=76\|S76]] |

Table source: [[CSE21 3 Counting.pdf#page=76\|S76]].

### At least one 0

> [!warning] Common confusion: the "4 positions" mistake
> The tempting answer $4 \cdot 10^3$ (4 possible locations for the 0, the rest anything) is wrong, and it is flagged as a very common mistake [[CSE21 3 Counting.pdf#page=78|S78]]. It overcounts: 0890 is counted twice (0 at the first position and 0 at the fourth), and 0000 is counted four times [[CSE21 3 Counting.pdf#page=79|S79]].

**Complement.** Count all PINs and subtract those with no zero: $10^4 - 9^4 = 10,000 - 6,561 = 3,439$ [[CSE21 3 Counting.pdf#page=80|S80]].

**Cases by number of zeros.** Split into exactly 1, 2, 3 or 4 zeros. With exactly $j$ zeros, choose the $\binom{4}{j}$ positions of the zeros, and fill the others with anything but 0. It works because the subcases are distinct [[CSE21 3 Counting.pdf#page=81|S81]].

| Exactly 0 zeros | Exactly 1 zero | Exactly 2 zeros | Exactly 3 zeros | Exactly 4 zeros |
| --- | --- | --- | --- | --- |
| $1 \cdot 9^4$ | $4 \cdot 9^3$ | $6 \cdot 9^2$ | $4 \cdot 9^1$ | $1 \cdot 9^0$ [[CSE21 3 Counting.pdf#page=81\|S81]] |
| 6,561 | 2,916 | 486 | 36 | 1 |

Table source: [[CSE21 3 Counting.pdf#page=81\|S81]]. The last four columns (at least one zero) add to 3,439 [[CSE21 3 Counting.pdf#page=81|S81]].

**Select and order.** The same total from digit patterns:

| Zeros | Pattern | Example | Select | Order | Count |
| --- | --- | --- | --- | --- | --- |
| 1x"0" | three unique | 0123 | C(9,3) | 4! | 2,016 |
| 1x"0" | two same, one unique | 0112 | C(9,2) · 2 | 4! / 2! | 864 |
| 1x"0" | three same | 0111 | C(9,1) | 4! / 3! | 36 |
| 2x"0" | two unique | 0012 | C(9,2) | 4! / 2! | 432 |
| 2x"0" | two same | 0011 | C(9,1) | 4! / (2! 2!) | 54 |
| 3x"0" | one unique | 0001 | C(9,1) | 4! / 3! | 36 |
| 4x"0" |  | 0000 |  |  | 1 |

Table source: [[CSE21 3 Counting.pdf#page=82\|S82]]. The total is 3,439 [[CSE21 3 Counting.pdf#page=82|S82]].

### All digits different and in increasing order

Choose which 4 of the 10 digits appear, $\binom{10}{4} = 210$; there is only 1 way to arrange chosen digits in increasing order [[CSE21 3 Counting.pdf#page=84|S84]].

The same answer comes from fixing the first digit and counting the rest, which is the hockey stick property: $\sum_{i=3}^{9} \binom{i}{3} = \binom{10}{4}$ [[CSE21 3 Counting.pdf#page=86|S86]].

| First digit | Count of ways to finish |
| --- | --- |
| 6 | C(3,3) |
| 5 | C(4,3) |
| 4 | C(5,3) |
| 3 | C(6,3) |
| 2 | C(7,3) |
| 1 | C(8,3) |
| 0 | C(9,3) |

Table source: [[CSE21 3 Counting.pdf#page=86\|S86]].

### Exactly three different digits, or exactly two

Three different digits (1231, 0232, 9649): select 3 of the 10 digits, $\binom{10}{3} = \frac{10 \cdot 9 \cdot 8}{3 \cdot 2}$; the fourth digit must be one of those three, so 3 choices; then order in $\frac{4!}{2!} = 4 \cdot 3 = 12$ ways. Total $\binom{10}{3} \cdot 3 \cdot \frac{4!}{2!} = 4,320$ [[CSE21 3 Counting.pdf#page=88|S88]].

Exactly two different digits (5558, 5588, 5888) splits into two cases [[CSE21 3 Counting.pdf#page=90|S90]]:

- Three same digits and one other (such as 5558): select $\binom{10}{2}$, pick which of the two digits repeats three times (2 choices), and order in $\frac{4!}{3!}$ ways [[CSE21 3 Counting.pdf#page=90|S90]].
- Two same digits and another two same digits (such as 5588): select $\binom{10}{2}$ and order in $\frac{4!}{2!\,2!}$ ways [[CSE21 3 Counting.pdf#page=90|S90]].

The total is $\binom{10}{2} \cdot 2 \cdot \frac{4!}{3!} + \binom{10}{2} \cdot \frac{4!}{2!\,2!} = 360 + 270 = 630$ [[CSE21 3 Counting.pdf#page=90|S90]].

### No two consecutive digits the same

Answer 1 uses the product rule directly: any first digit, then each later digit must differ from the one before it, so $10 \cdot 9 \cdot 9 \cdot 9 = 7,290$ [[CSE21 3 Counting.pdf#page=92|S92]].

Answer 2 uses the complement: all 10,000 PINs minus those where at least two consecutive digits are the same [[CSE21 3 Counting.pdf#page=92|S92]].

| Pattern | Select | Order | Count |
| --- | --- | --- | --- |
| two same - one different, one different | C(10,3) • 3 | 3! | 10 • 9 • 8 • 3 = 2.160 |
| two same - two same | C(10,2) | 4 | 10 • 9 • 2 = 180 |
| three same - one different | C(10,2) • 2 | 4 | 10 • 9 • 4 = 360 |
| four same | C(10,1) | 1 | 10 • 1 = 10 |

Table source: [[CSE21 3 Counting.pdf#page=92\|S92]]. The patterns add to 2.710, and $10,000 - 2,710 = 7,290$, so the two answers agree [[CSE21 3 Counting.pdf#page=92|S92]]. The "two same - two same" order count of 4 covers 8866 6688 / 8668 6886 [[CSE21 3 Counting.pdf#page=92|S92]].

### Exactly two nines

Solution 1: place the two 9s, $\binom{4}{2}$ ways (for example 9 9 _ _), and fill the other positions with anything besides 9, so $\binom{4}{2} \cdot 9 \cdot 9 = 486$ [[CSE21 3 Counting.pdf#page=94|S94]].

Solution 2: split into two cases [[CSE21 3 Counting.pdf#page=95|S95]].

| Case | Example | Select | Order | Count |
| --- | --- | --- | --- | --- |
| 99 different different | 9912 | $\binom{9}{2}$ | $\frac{4!}{2!}$ | $9 \cdot 8 \cdot 6 = 432$ [[CSE21 3 Counting.pdf#page=95\|S95]] |
| 99 two same | 9911 | $\binom{9}{1}$ | $\frac{4!}{2! \cdot 2!}$ | $9 \cdot 6 = 54$ [[CSE21 3 Counting.pdf#page=95\|S95]] |

Table source: [[CSE21 3 Counting.pdf#page=95\|S95]]. The cases add to $432 + 54 = 486$, matching Solution 1 [[CSE21 3 Counting.pdf#page=95|S95]].

### At least one even digit and at least one "1"

Use inclusion-exclusion on the complement: all PINs minus (PINs with no "1" plus PINs with no even digit minus PINs with no "1" and no even digit) [[CSE21 3 Counting.pdf#page=97|S97]]:

$$10^4 - (9^4 + 5^4 - 4^4) = 3,070$$
[[CSE21 3 Counting.pdf#page=97|S97]]

The three terms count PINs with no 1 ($9^4$), no even digit ($5^4$), and neither ($4^4$) [[CSE21 3 Counting.pdf#page=97|S97]].

A second solution works by case distinction on where the first 1 and the first even digit appear. For the format 1 _ even _, the first blank can only be filled with 1 or another non-even digit, and the second blank can be anything from 0 to 9, so $1 \cdot 5 \cdot 5 \cdot 10$ PINs have this format [[CSE21 3 Counting.pdf#page=98|S98]].

> [!figure] Code screenshot: case-distinction check of the PIN count
> A short Python program computes the target total $10^4 - (9^4 + 5^4 - 4^4)$ and then sums 12 case products, one for each order of the first 1 (`o`), the first even digit (`e`) and the other positions (`x`), such as `oexx = 1 * 5 * 10 * 10` and `oxex = 1 * 5 * 5 * 10`; it prints both totals so they can be compared. ([[CSE21 3 Counting.pdf#page=98|S98]])

## Counting with generating functions

A generating function turns how many ways to choose $k$ items into reading a coefficient [[CSE21 3 Counting.pdf#page=104|S104]].

> [!figure] Polynomials: making change for $1 with U.S. coins
> One factor per coin type: for the 1 coin, a long polynomial $1 + x + x^2 + \cdots + x^{100}$; for the 5 coin, powers of $x$ in steps of 5 up to $x^{100}$; for the 10 coin, steps of 10; for the 25 coin, $1 + x^{25} + x^{50} + x^{75} + x^{100}$; for the 50 coin, $1 + x^{50} + x^{100}$; and for the 100 coin, $1 + x^{100}$. The product of the six factors is expanded on the next slide, and the highlighted coefficient of $x^{100}$ is 293, the number of ways to make change for $1. ([[CSE21 3 Counting.pdf#page=100|S100]], [[CSE21 3 Counting.pdf#page=101|S101]])

**Distinct items.** Alex can choose 2 items from a basket with exactly one apple, one banana, one orange and one pear [[CSE21 3 Counting.pdf#page=102|S102]]. With combinations the answer is $\binom{4}{2} = 6$: AB, AO, BO, AP, BP, OP [[CSE21 3 Counting.pdf#page=104|S104]]. With a generating function, each item gets a factor $(x^0 + x^1)$, where the exponent is how many of that item are chosen (none or one):

$$G(x) = (x^0 + x^1)(x^0 + x^1)(x^0 + x^1)(x^0 + x^1) = 1x^0 + 4x^1 + 6x^2 + 4x^3 + 1x^4$$
[[CSE21 3 Counting.pdf#page=104|S104]]

The factors stand for apples, bananas, oranges and pears; the coefficient 6 of $x^2$ answers the question [[CSE21 3 Counting.pdf#page=104|S104]]. The symbol $G(x)$ is the generating function [[CSE21 3 Counting.pdf#page=104|S104]].

**Identical items.** If the basket has two identical apples, one banana, one orange and one pear, the apple factor grows to $(x^0 + x^1 + x^2)$ [[CSE21 3 Counting.pdf#page=106|S106]]:

$$G(x) = (x^0 + x^1 + x^2)(x^0 + x^1)(x^0 + x^1)(x^0 + x^1) = 1x^0 + 4x^1 + 7x^2 + 7x^3 + 4x^4 + 1x^5$$
[[CSE21 3 Counting.pdf#page=106|S106]]

The coefficient of $x^2$ is now 7 [[CSE21 3 Counting.pdf#page=106|S106]]. The listing confirms it: A1 A2, A1 B, A1 O, A1 P, BO, BP, OP, where A2 B, A2 O and A2 P are crossed out because the apples are considered identical [[CSE21 3 Counting.pdf#page=106|S106]].

> [!example] Worked example: 3 apples, 4 bananas, 5 oranges
> How many ways to select 4 items? The factors are $(x^0 + x^1 + x^2 + x^3)$ for apples, $(x^0 + x^1 + x^2 + x^3 + x^4)$ for bananas and $(x^0 + x^1 + x^2 + x^3 + x^4 + x^5)$ for oranges. The product is $1x^0 + 3x^1 + 6x^2 + 10x^3 + 14x^4 + 17x^5 + 18x^6 + 17x^7 + 14x^8 + 10x^9 + 6x^{10} + 3x^{11} + 1x^{12}$, and the coefficient of $x^4$ gives 14 possibilities [[CSE21 3 Counting.pdf#page=108|S108]].

> [!example] Worked example: change for 5 dollars
> Bills: five $1 bills, two $2 bills, one $5 bill. Each denomination's factor lists the totals it can contribute: $(x^0 + x^1 + x^2 + x^3 + x^4 + x^5)(x^0 + x^2 + x^4)(x^0 + x^5)$. The expansion is $x^0 + x^1 + 2x^2 + 2x^3 + 3x^4 + 4x^5 + 3x^6 + 4x^7 + 3x^8 + 4x^9 + 3x^{10} + 2x^{11} + x^{13} + x^{14}$ (as printed; the slide omits an $x^{12}$ term), and the boxed coefficient of $x^5$ is 4. The four ways are 11111, 2111, 221 and 5 [[CSE21 3 Counting.pdf#page=110|S110]].

> [!example] Worked example: change for 20 dollars
> Bills: ten $1 bills, five $5 bills, two $10 bills. The product is $(x^0 + x^1 + x^2 + \ldots + x^{10})(x^0 + x^5 + x^{10} + \ldots + x^{25})(x^0 + x^{10} + x^{20})$, written compactly as $\sum_{i=0}^{10} x^i \cdot \sum_{i=0}^{5} x^{5i} \cdot \sum_{i=0}^{2} x^{10i}$. The boxed coefficient of $x^{20}$ is 7 [[CSE21 3 Counting.pdf#page=112|S112]]. The 7 possibilities are 2x"10"; 1x"10", 2x"5"; 1x"10", 1x"5", 5x"1"; 1x"10", 10x"1"; 4x"5"; 3x"5", 5x"1"; and 2x"5", 10x"1" [[CSE21 3 Counting.pdf#page=112|S112]].

The pattern [[CSE21 3 Counting.pdf#page=110|S110]]: one factor per item or denomination, the exponents list the amounts that factor can contribute, and the coefficient of $x^k$ in the product counts the selections that total $k$.

## Counting paths in grids

How many paths lead from $x$ to $y$ in a grid? Each lattice point gets its path count [[CSE21 3 Counting.pdf#page=115|S115]].

| | | | | | | | |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 1 | 3 | 6 | 10 | 15 | 21 | 28 | 36 |
| 1 | 4 | 10 | 20 | 35 | 56 | 84 | 120 |
| 1 | 5 | 15 | 35 | 70 | 126 | 210 | 330 |
| 1 | 6 | 21 | 46 | 116 | 252 | 462 | 792 |

Table source: [[CSE21 3 Counting.pdf#page=115\|S115]]. Each entry except the two printed typos (46, 116) equals the entry above it plus the entry to its left (for instance 6 = 3 + 3 in the third row).

A path is a sequence of 7 right moves (R) and 5 down moves (D), so choosing which 12 steps are R gives $\binom{12}{7} = \binom{12}{5} = 792$, the bottom-right entry [[CSE21 3 Counting.pdf#page=116|S116]].

> [!warning] Common confusion: two printed entries break the pattern
> In the bottom row, the printed 46 and 116 break the pattern (above plus left); the final entry 792 agrees with $\binom{12}{7}$, so the two entries are typos ([[CSE21 3 Counting.pdf#page=115|S115]], [[CSE21 3 Counting.pdf#page=116|S116]]).

**Blocked region.** A variant shades a blue rectangle in the grid [[CSE21 3 Counting.pdf#page=118|S118]].

| | | | | | | | |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 1 | 3 | 6 |  |  | 6 | 13 | 21 |
| 1 | 4 | 10 |  |  | 6 | 19 | 40 |
| 1 | 5 | 15 | 15 | 15 | 21 | 40 | 80 |
| 1 | 6 | 21 | 36 | 51 | 72 | 112 | 192 |

Table source: [[CSE21 3 Counting.pdf#page=118\|S118]]. The four empty cells are inside the shaded blue rectangle (its edge cells 6, 10, 15, 15, 15 are printed); the bottom-right entry is 192 [[CSE21 3 Counting.pdf#page=118|S118]].

## Binomial coefficients and identities

Let $n$ and $k$ be nonnegative integers with $k \leq n$ [[CSE21 3 Counting.pdf#page=121|S121]].

1. $\binom{n+1}{k} = \binom{n}{k-1} + \binom{n}{k}$ (Pascal's Identity) [[CSE21 3 Counting.pdf#page=121|S121]]
2. $\sum_{k=0}^{n} \binom{n}{k} = 2^n$ (Sum Identity) [[CSE21 3 Counting.pdf#page=121|S121]]
3. $\sum_{i=k}^{n} \binom{i}{k} = \binom{n+1}{k+1}$ (Hockey stick property) [[CSE21 3 Counting.pdf#page=121|S121]]

Formulas copied from [[CSE21 3 Counting.pdf#page=121|S121]].

> [!figure] Diagram: Pascal's triangle
> A triangle of hexagons whose rows begin 1; 1 1; 1 2 1; 1 3 3 1; 1 4 6 4 1; 1 5 10 10 5 1; 1 6 15 20 15 6 1; 1 7 21 35 35 21 7 1. Each interior entry is the sum of the two above it, which is Pascal's identity. ([[CSE21 3 Counting.pdf#page=121|S121]])

Each identity has a combinatorial explanation: both sides count the same set of binary strings [[CSE21 3 Counting.pdf#page=122|S122]] [[CSE21 3 Counting.pdf#page=123|S123]] [[CSE21 3 Counting.pdf#page=124|S124]].

**Pascal's identity.** The left side counts binary strings of length $n+1$ with $k$ ones. The right side counts the same strings using two cases, by the first bit [[CSE21 3 Counting.pdf#page=122|S122]].

```mermaid
flowchart TD
  T["binary strings of length (n+1) with k ones"] --> A["first bit 1: n bits with k-1 ones"]
  T --> B["first bit 0: n bits with k ones"]
```

Case split: a leading 1 leaves $n$ bits with $k-1$ ones, and a leading 0 leaves $n$ bits with $k$ ones. ([[CSE21 3 Counting.pdf#page=122|S122]])

**Sum identity.** The left side $2^n$ counts the binary strings of length $n$. The right side counts the same strings grouped by how many ones they have (any number of ones), from $k = 0$ to $n$ [[CSE21 3 Counting.pdf#page=123|S123]]. For $n = 4$, $2^4 = 16$ and the groups are

```mermaid
xychart-beta
  title "Binary strings of length 4 by number of ones"
  x-axis ["0 ones", "1 one", "2 ones", "3 ones", "4 ones"]
  y-axis "strings" 0 --> 7
  bar [1, 4, 6, 4, 1]
```

Bars use the values $\binom{4}{0}=1$, $\binom{4}{1}=4$, $\binom{4}{2}=6$, $\binom{4}{3}=4$, $\binom{4}{4}=1$, which add to 16 ([[CSE21 3 Counting.pdf#page=123|S123]]).

**Hockey stick property.** The left side counts the binary strings of length $n+1$ with $k+1$ ones. The right side counts the same strings using $n-(k-1)$ cases [[CSE21 3 Counting.pdf#page=124|S124]]. The cases are organized by where the first 1 sits: for example, strings of length 6 with 3 ones are split by a leading 1, a leading 01, a leading 001 and a leading 0001, with the remaining two ones placed in the other positions [[CSE21 3 Counting.pdf#page=125|S125]].

| Pattern | Remaining ones placed in | Count |
| --- | --- | --- |
| 1 _ _ _ _ _ | 5 positions | $\binom{5}{2}$ [[CSE21 3 Counting.pdf#page=125\|S125]] |
| 0 1 _ _ _ _ | 4 positions | $\binom{4}{2}$ [[CSE21 3 Counting.pdf#page=125\|S125]] |
| 0 0 1 _ _ _ | 3 positions | $\binom{3}{2}$ [[CSE21 3 Counting.pdf#page=125\|S125]] |
| 0 0 0 1 _ _ | 2 positions | $\binom{2}{2}$ [[CSE21 3 Counting.pdf#page=125\|S125]] |

Table source: [[CSE21 3 Counting.pdf#page=125\|S125]]. The cases add up to $\binom{6}{3} = 20 = \binom{2}{2} + \binom{3}{2} + \binom{4}{2} + \binom{5}{2}$ [[CSE21 3 Counting.pdf#page=124|S124]].

> [!figure] Diagram: hockey sticks in Pascal's triangle
> Pascal's triangle with colored hockey-stick shapes: a diagonal run of entries ending in the next entry, each picking out one instance of the identity. Labeled examples: $\binom{6}{3} = 20 = \binom{2}{2} + \binom{3}{2} + \binom{4}{2} + \binom{5}{2}$ (orange), $\binom{9}{6} = 84 = \binom{5}{5} + \binom{6}{5} + \binom{7}{5} + \binom{8}{5}$ (red), and $\binom{13}{12} = 13 = \binom{11}{11} + \binom{12}{11}$ (blue). ([[CSE21 3 Counting.pdf#page=124|S124]])

The PIN problem with digits in increasing order used this property: $\sum_{i=3}^{9} \binom{i}{3} = \binom{10}{4}$ [[CSE21 3 Counting.pdf#page=86|S86]].

## Know for the exam

- [ ] State the product rule $|A \times B| = |A||B|$ and its condition (the number of second choices must not depend on the first) [[CSE21 3 Counting.pdf#page=9|S9]].
- [ ] State the sum rule for disjoint sets and split a problem into mutually exclusive groups [[CSE21 3 Counting.pdf#page=11|S11]].
- [ ] Pick the right template (P1, P2, C1, C2, V1, V2) by asking whether order matters and whether objects repeat or are indistinguishable [[CSE21 3 Counting.pdf#page=15|S15]].
- [ ] Count permutations $n!$, with repeated objects $\frac{n!}{n_1! \cdot \ldots \cdot n_k!}$ [[CSE21 3 Counting.pdf#page=15|S15]], and treat a required block as one object [[CSE21 3 Counting.pdf#page=31|S31]].
- [ ] Count combinations $\binom{n}{k}$ and variations $\frac{n!}{(n-k)!}$ and $n^k$ [[CSE21 3 Counting.pdf#page=15|S15]].
- [ ] Set up stars and bars for selections with repetition and for equations $x_1 + x_2 + x_3 = 11$, including lower bounds on the variables [[CSE21 3 Counting.pdf#page=56|S56]].
- [ ] Use inclusion-exclusion for two and three sets and write the general alternating-sign formula [[CSE21 3 Counting.pdf#page=61|S61]].
- [ ] Count using the complement for "at least" problems, and recognize why $4 \cdot 10^3$ overcounts "at least one 0" [[CSE21 3 Counting.pdf#page=79|S79]].
- [ ] Solve a problem two ways (cases versus complement) and check that the answers agree [[CSE21 3 Counting.pdf#page=92|S92]].
- [ ] Build a generating function from per-item factors and read the answer off the right coefficient, with identical or distinct items [[CSE21 3 Counting.pdf#page=106|S106]].
- [ ] Count grid paths as $\binom{12}{7}$-style choices of R and D moves and by filling in a table [[CSE21 3 Counting.pdf#page=116|S116]].
- [ ] State Pascal's identity, the sum identity and the hockey stick property and explain each with binary strings [[CSE21 3 Counting.pdf#page=121|S121]].
