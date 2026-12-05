# CSE 21 Lecture 04: Probability

## What this lecture is about

Probability turns uncertainty into numbers you can reason with ([[CSE21 4 Probability.pdf#page=2|S2]]). The basic vocabulary comes first (experiment, sample space, random variable, event), then works through five tools: the binomial distribution, expected values with linearity of expectation and indicator variables, conditional probability, a set of results that defy intuition (Simpson's paradox, the birthday paradox), and Bayes' theorem ([[CSE21 4 Probability.pdf#page=4|S4]]).

## Basics: experiments, random variables, distributions

An **experiment** has a **sample space** S, the set of possible outcomes. A **random variable** X assigns a number to each outcome, and the **probability distribution** P(X) is the function giving the probability of each value ([[CSE21 4 Probability.pdf#page=7|S7]]). An **event** is a subset of the outcomes: for a die, the die roll is even is E = {2, 4, 6}, and P(E) = 1/6 + 1/6 + 1/6 = 1/2 ([[CSE21 4 Probability.pdf#page=7|S7]]).

| Experiment | Sample space | Random variable | Distribution |
| --- | --- | --- | --- |
| Toss a coin | S={H,T} | X=0,1 | uniform |
| Roll a die | S={1,2,3,4,5,6} | X=1,2,3,4,5,6 | uniform |
| Play 5 games | S={0,1,2,3,4,5} | X=0,1,2,3,4,5 | binomial |

([[CSE21 4 Probability.pdf#page=7|S7]])

A **uniform distribution** gives every element of S the same probability: 1/6 for each face of a die ([[CSE21 4 Probability.pdf#page=8|S8]]).

### The binomial distribution

> [!definition] Bernoulli trial and binomial distribution
> A Bernoulli trial is one performance of an experiment with two possible outcomes (a coin flip, a game won or lost, rain tomorrow yes or no). The binomial distribution is the probability of exactly k successes in n independent Bernoulli trials when the probability of success is $\pi$ ([[CSE21 4 Probability.pdf#page=9|S9]]).

$$P(X = k) = \binom{n}{k}\pi^k(1-\pi)^{n-k}$$ ([[CSE21 4 Probability.pdf#page=9|S9]])

Here n is the number of trials, k the number of successes, and $\pi$ the success probability ([[CSE21 4 Probability.pdf#page=9|S9]]). (Later slides write the success probability as p; it is the same quantity.)

**Why the binomial coefficient?** Take 5 games with $\pi$ = 70%. Winning all five is one sequence, WWWWW, so P(X=5) = 0.7^5 = 16.81% ([[CSE21 4 Probability.pdf#page=11|S11]]). Winning exactly four can happen five ways (the loss can fall on any game), so P(X=4) = 5 · 0.7^4 · 0.3^1 = 36.02% ([[CSE21 4 Probability.pdf#page=11|S11]]). Winning exactly two has ten sequences: P(X=2) = 10 · 0.7^2 · 0.3^3 = 13.23% ([[CSE21 4 Probability.pdf#page=12|S12]]). The coefficient counts the sequences; the powers give each sequence's probability.

| X (wins) | Calculation | P(X) |
| --- | --- | --- |
| 0 | 0.3^5 | 0.24% |
| 1 | 5 · 0.7^1 · 0.3^4 | 2.84% |
| 2 | 10 · 0.7^2 · 0.3^3 | 13.23% |
| 3 | 10 · 0.7^3 · 0.3^2 | 30.87% |
| 4 | 5 · 0.7^4 · 0.3^1 | 36.02% |
| 5 | 0.7^5 | 16.81% |

([[CSE21 4 Probability.pdf#page=11|S11]], [[CSE21 4 Probability.pdf#page=12|S12]])

```mermaid
xychart-beta
    title "Number of wins in 5 games (n = 5, p = 0.7)"
    x-axis "Number of successes (X)" [0, 1, 2, 3, 4, 5]
    y-axis "P(X = v) in %" 0 --> 40
    bar [0.24, 2.84, 13.23, 30.87, 36.02, 16.81]
```

([[CSE21 4 Probability.pdf#page=30|S30]])

**"At least one" events.** The event "at least one win" is {1, 2, 3, 4, 5}. Rather than add five terms, use the complement: P(X ≥ 1) = 1 − P(X=0) = 99.76% ([[CSE21 4 Probability.pdf#page=13|S13]]). The same move for three coin tosses gives 1 − P(X=0) = 7/8 = 87.5% ([[CSE21 4 Probability.pdf#page=15|S15]]).

For a fair coin tossed 3 times, $\pi$ = 50% simplifies the formula to $P(X=k)=\binom{n}{k}/2^n$ ([[CSE21 4 Probability.pdf#page=14|S14]]):

| X (heads) | P(X) | Sequences |
| --- | --- | --- |
| 0 | 1/8 | TTT |
| 1 | 3/8 | HTT, THT, TTH |
| 2 | 3/8 | HHT, HTH, THH |
| 3 | 1/8 | HHH |

([[CSE21 4 Probability.pdf#page=14|S14]])

> [!example] Worked example: notebooks
> 20% of all notebooks must be repaired in the first two years. Out of 5 notebooks, n = 5 and $\pi$ = 20% ([[CSE21 4 Probability.pdf#page=17|S17]]).
> a) P(X = 0) = $\binom{5}{0}$ 0.2^0 0.8^5 = 32.77%.
> b) P(X = 1) = $\binom{5}{1}$ 0.2^1 0.8^4 = 40.96%.
> c) P(X ≥ 1) = 1 − P(X = 0) = 67.23%. ([[CSE21 4 Probability.pdf#page=17|S17]])

## Expected values

The **expected value** is the weighted mean of a random variable: look at every possible outcome v of X and weight it by its probability ([[CSE21 4 Probability.pdf#page=22|S22]]).

$$E(X) = \sum_v v \cdot P(X = v)$$ ([[CSE21 4 Probability.pdf#page=22|S22]])

Here X is the random variable, v ranges over its possible outcomes, and P(X = v) is the probability of outcome v ([[CSE21 4 Probability.pdf#page=22|S22]]).

Expectations are computed for six different distributions ([[CSE21 4 Probability.pdf#page=19|S19]]):

| Experiment | Shape of distribution |
| --- | --- |
| One fair die | uniform (rectangular) |
| Sum of two dice | triangular |
| One bet | two-point |
| 5 coin tosses (p = 0.5) | binomial |
| 5 games (p = 0.7) | binomial |
| 4 field goal bets | binomial |

([[CSE21 4 Probability.pdf#page=19|S19]])

### One die, the direct way

With each face at probability 1/6, E(X) = 1·1/6 + 2·1/6 + 3·1/6 + 4·1/6 + 5·1/6 + 6·1/6 = 3.5 ([[CSE21 4 Probability.pdf#page=22|S22]]).

### Two dice, the direct way

Rolling two dice gives 36 equally likely pairs ([[CSE21 4 Probability.pdf#page=24|S24]]):

| 11 | 21 | 31 | 41 | 51 | 61 |
| --- | --- | --- | --- | --- | --- |
| 12 | 22 | 32 | 42 | 52 | 62 |
| 13 | 23 | 33 | 43 | 53 | 63 |
| 14 | 24 | 34 | 44 | 54 | 64 |
| 15 | 25 | 35 | 45 | 55 | 65 |
| 16 | 26 | 36 | 46 | 56 | 66 |

([[CSE21 4 Probability.pdf#page=24|S24]])

Because many pairs share a sum, the distribution of the sum is triangular ([[CSE21 4 Probability.pdf#page=25|S25]]). Weighting each sum by its probability gives E(X) = 7.0 ([[CSE21 4 Probability.pdf#page=26|S26]]):

| Sum v | P(X = v) |
| --- | --- |
| 2 | 1/36 |
| 3 | 2/36 |
| 4 | 3/36 |
| 5 | 4/36 |
| 6 | 5/36 |
| 7 | 6/36 |
| 8 | 5/36 |
| 9 | 4/36 |
| 10 | 3/36 |
| 11 | 2/36 |
| 12 | 1/36 |

([[CSE21 4 Probability.pdf#page=26|S26]])

### Linearity of expectation

> [!definition] Linearity of expectations
> When you add random variables, the expected value of the sum is the same as adding the expected values of each variable separately: "Expected value of the sum is the sum of the expectations." ([[CSE21 4 Probability.pdf#page=27|S27]])

For two dice, let X1 be the first die and X2 the second, each with E = 3.5. Then E(X = X1 + X2) = E(X1) + E(X2) = 7.0 ([[CSE21 4 Probability.pdf#page=27|S27]]).

### Indicator random variables

Linearity pays off when you split a count into 0/1 pieces. For 5 games with p = 0.7, define Xi = 1 if you win the ith game (probability E(Xi) = p = 0.7) and Xi = 0 otherwise (probability 1−p). Each Xi is an **indicator random variable** ([[CSE21 4 Probability.pdf#page=31|S31]]). Then

$$E(X=X_1+X_2+X_3+X_4+X_5) = E(X_1)+\dots+E(X_5) = n\cdot p = 3.5$$ ([[CSE21 4 Probability.pdf#page=31|S31]])

where X is the number of successes, n the number of trials and p the success probability ([[CSE21 4 Probability.pdf#page=31|S31]]). Indicator random variables are often binomial random variables ([[CSE21 4 Probability.pdf#page=31|S31]]).

The direct way gives the same 3.50: 0·0.24% + 1·2.84% + 2·13.23% + 3·30.87% + 4·36.02% + 5·16.81% ([[CSE21 4 Probability.pdf#page=30|S30]]). For 5 fair coin tosses the shortcut gives n·p = 2.5, and the direct sum of $v\cdot\binom{5}{v}(1/2)^5$ over v = 0..5 also gives 2.50 ([[CSE21 4 Probability.pdf#page=35|S35]], [[CSE21 4 Probability.pdf#page=34|S34]]).

> [!warning] Common confusion
> You do not need the distribution of the total. Rebuilding the whole distribution first (the "complicated way") gives the same answer as summing the expectations of the pieces, with far more work ([[CSE21 4 Probability.pdf#page=42|S42]], [[CSE21 4 Probability.pdf#page=40|S40]]).

### Field goal bet

You and your friends bet during a football game: if the kicker makes a field goal you win $15; if he misses you pay $40. He has made 20 of his last 25 kicks, so P(make) = 4/5 = 80% and P(miss) = 1/5 = 20% ([[CSE21 4 Probability.pdf#page=37|S37]]).

> [!example] Worked example: one bet
> X is the outcome of one bet in dollars, a two-point distribution.
> E(X) = 15 · P(X = 15) + (−40) · P(X = −40) = 15 · 4/5 + (−40) · 1/5 = 12 − 8 = 4.
> In the long run you make $4 per kick on average. ([[CSE21 4 Probability.pdf#page=39|S39]])

For four kicks, linearity gives E(X = X1+X2+X3+X4) = E(X1)+…+E(X4) = 4 · $4 = $16 ([[CSE21 4 Probability.pdf#page=40|S40]]). The long route enumerates the five possible totals:

| Total after 4 kicks (v) | P(X = v) |
| --- | --- |
| −160 | 0.16% |
| −105 | 2.56% |
| −50 | 15.36% |
| 5 | 40.96% |
| 60 | 40.96% |

and E(X) = −160·0.16% − 105·2.56% − 50·15.36% + 5·40.96% + 60·40.96% = 16 ([[CSE21 4 Probability.pdf#page=42|S42]]). Same answer, far more work.

### Distinct colored balls

A box holds a yellow, an orange, a green and a blue ball. Charlie picks 4 balls with replacement. What is the expected number of distinct colors? There are 4 · 4 · 4 · 4 = 256 possible selections ([[CSE21 4 Probability.pdf#page=44|S44]]).

**The complicated way.** Count the selections that show k = 1, 2, 3, 4 distinct colors ([[CSE21 4 Probability.pdf#page=45|S45]]):

| Distinct colors k | How they arise | Count |
| --- | --- | --- |
| 1 | only 1 color = 4 same: select C(4,3)=4, order 1 | 4 |
| 2 | 2 same, 2 same: 36; 3 same, 1 different: 48 | 84 |
| 3 | select C(4,3) = 4, repeat 4x3 = 12, order 4!/2! = 12 | 144 |
| 4 | select C(4,4)=1, order 4! = 24 | 24 |

([[CSE21 4 Probability.pdf#page=45|S45]])

So E(X) = 1·4/256 + 2·84/256 + 3·144/256 + 4·24/256 = 700/256 = 175/64 = 2.73 ([[CSE21 4 Probability.pdf#page=45|S45]]).

**The easy way.** Only whether a color appears matters, not how often. Let Xi = 1 if color i has been selected at least once, Xi = 0 otherwise, so E(X = X1+X2+X3+X4) = E(X1)+…+E(X4) ([[CSE21 4 Probability.pdf#page=46|S46]]). The probability that color i appears at least once is

$$1 - P(\text{color } i \text{ has not been selected at all}) = 1 - \left(\tfrac{3}{4}\right)^4 = \tfrac{175}{256}$$ ([[CSE21 4 Probability.pdf#page=46|S46]])

([[CSE21 4 Probability.pdf#page=46|S46]]). By linearity, E = 4 · 175/256 = 700/256 = 175/64 ≈ 2.73 ([[CSE21 4 Probability.pdf#page=46|S46]]).

> [!figure] Photo: whiteboard sketches of how X splits into X1, X2, X3, X4
> Three whiteboard trees show the same idea: the total (outcome of 4 bets, number of heads in 5 tosses, sum of two dice) sits on top and each branch is one indicator or component, with example 0/1 vectors such as (1,0,0,1) and totals 8, 3 and 7 marked by arrows. ([[CSE21 4 Probability.pdf#page=47|S47]])

> [!figure] Photo: whiteboard sketches for distinct balls and wins in 5 games
> The left tree splits number of distinct colored balls into one indicator per color, each with P(Xi = 1) = 1 − (3/4)^4; the right tree splits number of wins in 5 games the same way. Each example 0/1 vector adds up to the total (2 in both). ([[CSE21 4 Probability.pdf#page=48|S48]])

### Rises in a permutation

A **rise** in a permutation of {1, …, N} occurs when a larger number immediately follows a smaller one. The permutation (1, 3, 2, 4, 5) has three rises ([[CSE21 4 Probability.pdf#page=50|S50]]). What is the expected number of rises in a random permutation of size N?

**The complicated way (N = 5).** X (the number of rises) follows an Eulerian distribution ([[CSE21 4 Probability.pdf#page=52|S52]]). The Eulerian numbers come from the recurrence

$$A(n,k)=(k+1)A(n-1,k)+(n-k)A(n-1,k-1)$$ ([[CSE21 4 Probability.pdf#page=52|S52]])

with A(4,k) = (1,11,11,1) ([[CSE21 4 Probability.pdf#page=52|S52]]). (The symbols n and k are not defined in words. Not explained in lecture.) That yields A(5,0) = 1, A(5,1) = 26, A(5,2) = 66, A(5,3) = 26, A(5,4) = 1 ([[CSE21 4 Probability.pdf#page=52|S52]]). Dividing by 120 permutations gives

E(X) = 0·1/120 + 1·26/120 + 2·66/120 + 3·26/120 + 4·1/120 = 2.0 ([[CSE21 4 Probability.pdf#page=52|S52]]).

**The easy way.** Let Xi = 1 if there is a rise between the ith and (i+1)st permutation values (probability E(Xi) = p = 0.5), and Xi = 0 otherwise. Then E(X) = E(X1) + … + E(X4) = 2.0, and in general it is (N−1)/2 ([[CSE21 4 Probability.pdf#page=53|S53]]). The reason p = 0.5 is not given. Not explained in lecture.

## Conditional probability

Extra information changes probabilities. For a die, P(even) = 50% (outcomes 2, 4, 6) ([[CSE21 4 Probability.pdf#page=55|S55]]). If you learn the outcome is at most 3, the probability of "even" drops to 1/3 ([[CSE21 4 Probability.pdf#page=56|S56]]).

> [!definition] Conditional probability
> $$P(E|F) = \frac{P(E\cap F)}{P(F)}$$ ([[CSE21 4 Probability.pdf#page=57|S57]])
> E and F are events. Conditioning on F answers: what is the probability that E happens when the sample space is restricted to F? ([[CSE21 4 Probability.pdf#page=57|S57]])

If E and F are independent (F does not influence E), then P(E|F) = P(E) and therefore P(E ∩ F) = P(E) · P(F) ([[CSE21 4 Probability.pdf#page=57|S57]]).

> [!example] Worked example: even given at most 3
> S = {1,2,3,4,5,6}, E = {2,4,6}, F = {1,2,3}, P(F) = 3/6. E ∩ F = {2}, P(E ∩ F) = 1/6. So P(E|F) = 1/6 : 3/6 = 1/3. ([[CSE21 4 Probability.pdf#page=58|S58]])

### A pair of dice

Four questions on the 36-outcome grid above ([[CSE21 4 Probability.pdf#page=59|S59]]):

| Question | Counting | Answer |
| --- | --- | --- |
| a) sum is 7 | 6 outcomes: 61, 52, 43, 34, 25, 16 | P(E) = 6/36 = 1/6 |
| b) sum is 7, given at least one die is odd | P(E ∩ F)/P(F) = 6/36 : 27/36 | 6/27 = 2/9 |
| c) sum is ≥ 10 | 6 outcomes: 64, 55, 65, 46, 56, 66 | P(E) = 6/36 = 1/6 |
| d) sum is ≥ 10, given at least one die is odd | P(E ∩ F)/P(F) = 3/36 : 27/36 | 3/27 = 1/9 |

([[CSE21 4 Probability.pdf#page=60|S60]], [[CSE21 4 Probability.pdf#page=61|S61]], [[CSE21 4 Probability.pdf#page=62|S62]], [[CSE21 4 Probability.pdf#page=63|S63]])

Conditioning on "at least one odd" removes the nine all-even outcomes, leaving 27 ([[CSE21 4 Probability.pdf#page=61|S61]]). In (b) every sum-7 outcome survives, so the probability rises from 1/6 to 2/9. In (d) the three sum-≥10 outcomes 46, 64 and 66 are removed, leaving 55, 65 and 56, so it falls from 1/6 to 1/9 ([[CSE21 4 Probability.pdf#page=63|S63]]).

## Probability and intuition

### Expected value versus what people choose

Option A: receive $27 Mio. for sure. Option B: toss a fair coin, heads pays $55 Mio., tails $0 ([[CSE21 4 Probability.pdf#page=66|S66]]). The expected values are E_A = 1.0 × 27 = 27 and E_B = 0.5 × 55 + 0.5 × 0 = 27.5, so B has the higher expected value ([[CSE21 4 Probability.pdf#page=67|S67]]). Yet by Kahneman & Tversky (1979) most people choose A ([[CSE21 4 Probability.pdf#page=67|S67]]). (The Kahneman & Tversky note prints the sure amount as $2.7 Mio., unlike the $27 Mio. above: an inconsistency in the deck.)

**Prospect theory** explains the gap with three ideas ([[CSE21 4 Probability.pdf#page=67|S67]]):

| Effect | Meaning |
| --- | --- |
| Certainty effect | People overweight certain outcomes. |
| Risk aversion for gains | A sure gain feels better than a risky, even if larger, gain. |
| Emotional impact | The possibility of winning nothing feels worse than missing out on $0.5 Mio. in expected value. |

### Simpson's paradox

In 1973, UC Berkeley was sued: 35% of women who applied to graduate school were accepted versus 45% of men, yet in every department the women's acceptance percentage was at least the men's ([[CSE21 4 Probability.pdf#page=69|S69]]). Both can hold at once:

| | Women | Men |
| --- | --- | --- |
| Department 1 | 15/20=75% | 35/60=58% |
| Department 2 | 20/80=25% | 10/40=25% |
| overall | 35/100 | 45/100 |

([[CSE21 4 Probability.pdf#page=70|S70]])

The mechanism: most of the women applied to the department with the low acceptance rate. The extreme case makes it vivid ([[CSE21 4 Probability.pdf#page=70|S70]]):

| | Women | Men |
| --- | --- | --- |
| Department 1 | 1/1=100% | 998/999<100% |
| Department 2 | 1/999>0% | 0/1=0% |
| overall | 2/1000 | 998/1000 |

Almost all the men applied where acceptance was almost 100%; almost all the women applied where it was almost 0% ([[CSE21 4 Probability.pdf#page=70|S70]]).

> [!figure] Scatterplot: hours studied against test score, all students pooled
> The pooled cloud of points slopes downward, so the global pattern is "more studying is negative". ([[CSE21 4 Probability.pdf#page=71|S71]])

> [!figure] Scatterplot: the same data split into graduate and undergraduate students
> Within each group (graduate students in one color, undergraduates in another) the trend slopes upward, so in each group more studying is positively correlated with the test score, even though the pooled trend is negative. ([[CSE21 4 Probability.pdf#page=72|S72]])

The lesson: single patterns can reverse if we group data, and global patterns can reverse if we split data into groups ([[CSE21 4 Probability.pdf#page=72|S72]]).

### Boys and girls

A family has two children. P(both are boys) = 25%, from the four equally likely outcomes bb, bg, gb, gg ([[CSE21 4 Probability.pdf#page=74|S74]]). More information changes this ([[CSE21 4 Probability.pdf#page=77|S77]]):

| Information | F | P(F) | P(E ∩ F) | P(E\|F) |
| --- | --- | --- | --- | --- |
| the oldest is a boy | {bb, bg} | 1/2 | 1/4 | 1/4 : 1/2 = 1/2 |
| at least one is a boy | {bb, bg, gb} | 3/4 | 1/4 | 1/4 : 3/4 = 1/3 |

with E = {bb} and P(E) = 1/4 in both cases ([[CSE21 4 Probability.pdf#page=77|S77]]). Counting makes the same point: 1 of 2 possibilities (bb, bg) gives 50%; 1 of 3 (bb, bg, gb) gives 33% ([[CSE21 4 Probability.pdf#page=76|S76]]).

> [!warning] Common confusion
> "The oldest is a boy" and at least one is a boy sound alike but restrict the sample space differently ({bb, bg} versus {bb, bg, gb}), so they give 1/2 and 1/3 ([[CSE21 4 Probability.pdf#page=77|S77]]).

### Birthday paradox

The birthday paradox applies to the analysis of randomized algorithms, for example the Pollard-Rho algorithm for factoring integers, and to hashing ([[CSE21 4 Probability.pdf#page=79|S79]]). The assumptions throughout: birthdays are independent, each birthday is equally likely, and there are at most 366 days in the year ([[CSE21 4 Probability.pdf#page=80|S80]]).

**Warm-up: a birthday today.** Find the smallest number of students so that the probability at least one has a birthday today exceeds 1/2 ([[CSE21 4 Probability.pdf#page=80|S80]]). With X the number of students (out of n) with a birthday today:

1. P(X ≥ 1) = 1 − P(X = 0).
2. P(X = 0) = (365/366)^n.
3. Require 1 − (365/366)^n ≥ 1/2.
4. Solve ([[CSE21 4 Probability.pdf#page=81|S81]]): $n \ge \frac{\log 1-\log 2}{\log 365-\log 366} = \frac{1}{\log_2 366-\log_2 365} \approx 253.35$, so n ≥ 254.

([[CSE21 4 Probability.pdf#page=81|S81]])

**The paradox: any two share a birthday.** What is the minimum number of students so that the probability that at least two share a birthday is greater than 50%? ([[CSE21 4 Probability.pdf#page=82|S82]]) The complement gives:

$$P(X \ge 1) = 1 - \frac{365}{366}\cdot\frac{364}{366}\cdot\frac{363}{366}\cdots\frac{367-n}{366} \ge \frac12$$ ([[CSE21 4 Probability.pdf#page=83|S83]])

where X is the number of students who share their birthday with at least one other student and n the number of students ([[CSE21 4 Probability.pdf#page=83|S83]]).

> [!figure] Table: probability of a shared birthday for n = 1 to 50 students
> Probability rises from 0.000 at n=1 to 0.475 at n=22 and 0.506 at n=23 (the two highlighted rows crossing 50%), then 0.948 at n=46 and 0.954 at n=47, reaching 0.970 at n=50. ([[CSE21 4 Probability.pdf#page=84|S84]])

With at least ⌈1.177 · √366⌉ = 23 students, the probability that at least two share a birthday is > 50% ([[CSE21 4 Probability.pdf#page=84|S84]]). The rule is $n=\lceil 1.177\cdot\sqrt{m}\,\rceil$ and its inverse $m=\lceil \frac{n}{1.177}\rceil^2$ for lists "1, 2, 3, …, m" such as 366, 1000 and 721851. The symbols n and m are not defined in words. Not explained in lecture. Compare the two warm-ups: 23 people suffice for a shared birthday among themselves, but 254 are needed before one of them has a birthday on a particular day.

## Bayes' theorem

A hunch can mislead. Steve is described as very shy and withdrawn, invariably helpful, with a need for order and structure and a passion for detail. Is Steve more likely a librarian or a farmer? ([[CSE21 4 Probability.pdf#page=86|S86]]) The answer depends on how many of each there are.

### Prior, likelihood, posterior

$$P(H|E) = \frac{P(E|H)\cdot P(H)}{P(E|H)\cdot P(H)+P(E|\neg H)\cdot P(\neg H)}$$ ([[CSE21 4 Probability.pdf#page=88|S88]])

H is the hypothesis (a person is a librarian) and E the evidence (the person is bookish); the denominator is a case distinction over H and not H ([[CSE21 4 Probability.pdf#page=88|S88]], [[CSE21 4 Probability.pdf#page=91|S91]]).

| Name | Symbol | Question it answers |
| --- | --- | --- |
| Prior | P(H) | Among all librarians and farmers, what percentage are librarians? |
| Likelihood | P(E\|H) | Among all librarians, how many are bookish? |
| Likelihood (alternative) | P(E\|not H) | Among all farmers, how many are bookish? |
| Posterior | P(H\|E) | Among all bookish librarians and farmers, how many are librarians? |

([[CSE21 4 Probability.pdf#page=87|S87]])

> [!example] Worked example: librarians and farmers
> Of 100,000 people, 95% are farmers and only 5% librarians (5,000 versus 95,000). 40% of librarians are bookish (2,000 out of 5,000), and 20% of farmers are bookish (19,000 out of 95,000). Prior 5.0%; posterior 2,000 / (2,000 + 19,000) = 9.5% ([[CSE21 4 Probability.pdf#page=87|S87]]).

```mermaid
flowchart TD
    A["100.000 persons"] --> B["5.000 librarians"]
    A --> C["95.000 farmers"]
    B --> D["2.000 (40 %) are bookish etc."]
    C --> E["19.000 (20 %) are bookish etc."]
```

The probability that a person is a librarian rises from 5.000/100.000 = 5.0% to 2.000/(2.000+19.000) = 9.5% once it is known the person is bookish ([[CSE21 4 Probability.pdf#page=88|S88]]).

### Illegal drug use

A company's drug test has a false positive rate of 1% and a false negative rate of 5%; 2% of applicants actually use drugs. If an applicant tests positive, what is the probability they are on drugs? ([[CSE21 4 Probability.pdf#page=89|S89]])

```mermaid
flowchart TD
    A["100.000 persons"] --> B["2.000 on drugs"]
    A --> C["98.000 not on drugs"]
    B --> D["1.900 (95%) are tested positive"]
    C --> E["980 (1%) are tested positive"]
```

The probability rises from 2.000/100.000 = 2% to 1.900/(1.900+980) = 66%. It is definitely not 99% ([[CSE21 4 Probability.pdf#page=90|S90]]). (The deck labels 99% the "correct positive rate", which conflicts with the definitions in the vocabulary box below, where 95% is the correct positive and 99% the specificity.)

> [!warning] Common confusion
> The prevalence of drug use is 2%, and the posterior after a positive test is 66%, not 99% ([[CSE21 4 Probability.pdf#page=90|S90]]).

### Prevalence, specificity, sensitivity

> [!definition] Test vocabulary
> **Prevalence**: the overall probability that a person has a certain property; in epidemiology, the proportion of a population affected by a medical condition at a specific time (e.g. 2%). **Specificity**: the probability that a negative test is true = true negative rate = correct negative = 1 − false positive rate (e.g. 99%). **Sensitivity**: the probability that a positive test is true = true positive rate = correct positive = 1 − false negative rate (e.g. 95%). ([[CSE21 4 Probability.pdf#page=91|S91]])

### Do doctors know Bayes' theorem?

A 50-year-old woman with no symptoms tests positive on routine mammography. Prevalence of breast cancer is 1%; if she has it the test is positive with probability 90%; if she does not, it is positive with probability 9% ("false positive"). How many women who test positive actually have breast cancer: nine in 10, eight in 10, one in 10, or one in 100? ([[CSE21 4 Probability.pdf#page=92|S92]])

```mermaid
flowchart TD
    A["100.000"] --> B["1.000 have cancer"]
    A --> C["99.000 do not"]
    B --> D["900 test positive"]
    C --> E["8.910 test positive"]
```

The answer is 900/(900+8.910) = 90/981 = 9.17%, so one in 10 ([[CSE21 4 Probability.pdf#page=93|S93]]). Nearly 50% of doctors answered nine in 10; only 21% got the right answer (one in 10) ([[CSE21 4 Probability.pdf#page=94|S94]]).

### Ball in a box

A container holds one ball, white or black with equal probability. You add a white ball, mix, and draw one: it is white. How likely was the original ball white? ([[CSE21 4 Probability.pdf#page=95|S95]]) The deck poses this as an exercise in updating probabilities and gives no solution. Not explained in lecture.

## Know for the exam

- [ ] Define experiment, sample space, random variable, probability distribution and event, and recognize uniform and binomial distributions ([[CSE21 4 Probability.pdf#page=7|S7]]).
- [ ] Compute binomial probabilities P(X = k) = C(n,k) π^k (1−π)^(n−k), and "at least one" events with the complement ([[CSE21 4 Probability.pdf#page=9|S9]], [[CSE21 4 Probability.pdf#page=13|S13]]).
- [ ] Compute an expected value as a weighted mean, E(X) = Σ v · P(X = v) ([[CSE21 4 Probability.pdf#page=22|S22]]).
- [ ] State and use linearity of expectations: the expected value of the sum is the sum of the expectations ([[CSE21 4 Probability.pdf#page=27|S27]]).
- [ ] Build indicator random variables to get E(X) = n·p for binomial counts, and apply them to distinct colored balls and rises in a permutation ([[CSE21 4 Probability.pdf#page=31|S31]], [[CSE21 4 Probability.pdf#page=46|S46]], [[CSE21 4 Probability.pdf#page=53|S53]]).
- [ ] Compute expected winnings of a bet, one bet and several ([[CSE21 4 Probability.pdf#page=39|S39]], [[CSE21 4 Probability.pdf#page=40|S40]]).
- [ ] Compute conditional probability P(E|F) = P(E ∩ F)/P(F) on dice and family examples, and state the independence condition ([[CSE21 4 Probability.pdf#page=57|S57]], [[CSE21 4 Probability.pdf#page=63|S63]], [[CSE21 4 Probability.pdf#page=77|S77]]).
- [ ] Explain Simpson's paradox with the Berkeley table ([[CSE21 4 Probability.pdf#page=70|S70]]).
- [ ] Solve the birthday problems with the complement of a product ([[CSE21 4 Probability.pdf#page=81|S81]], [[CSE21 4 Probability.pdf#page=83|S83]]).
- [ ] Apply Bayes' theorem to a screening problem, using prior, likelihood and posterior, and use prevalence, sensitivity and specificity correctly ([[CSE21 4 Probability.pdf#page=87|S87]], [[CSE21 4 Probability.pdf#page=91|S91]]).
