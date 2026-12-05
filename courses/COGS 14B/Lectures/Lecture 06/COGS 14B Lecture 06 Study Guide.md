# COGS 14B Lecture 06: Probability

## What this lecture is about

Probability measures how likely an outcome is with a single number, found by counting. For equally likely outcomes it is the number of outcomes you want divided by the number of possible outcomes ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=3|S3]]). The same idea works with areas: in a histogram, a probability is the share of the total area that lies in the region you care about ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=18|S18]]). Marbles, a deck of cards and two histograms build the idea, and it ends by pointing toward the normal distribution ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=26|S26]]).

## Probability of an event

The probability of event A is a ratio of counts ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=3|S3]]):

$$p(A) = \frac{\text{Number of A outcomes}}{\text{Number of possible outcomes}}$$ ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=3|S3]])

Here $p(A)$ is the probability of event A, the numerator counts the outcomes that count as A, and the denominator counts all possible outcomes ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=3|S3]]).

The formula assumes every outcome is equally likely. That is what random selection guarantees: each individual in the population has an equal chance of being selected ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=4|S4]]).

> [!definition] Random selection
> Each individual in the population has an *equal chance* of being selected. ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=4|S4]])

### Worked example: marbles

A jar holds 50 total marbles: 40 white and 10 blue ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=5|S5]]). What is the probability of randomly selecting a blue marble?

1. Count the A outcomes: 10 blue marbles.
2. Count the possible outcomes: 50 marbles in all.
3. Divide: $\frac{10}{50} = 0.20$ ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=6|S6]]).

```mermaid
xychart-beta
    title "Marbles in the jar"
    x-axis ["White", "Blue"]
    y-axis "Marbles" 0 --> 40
    bar [40, 10]
```
([[COGS 14B Lecture 06 Slides - Probability.pdf#page=6|S6]])



### Worked example: a deck of cards

The deck has 52 cards: four suits, each with 2 through 10, J, Q, K and A ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=7|S7]]).

A card question and its answer:

| Event | Count of A outcomes | Possible outcomes | Probability | Source |
| --- | --- | --- | --- | --- |
| p(Card > 5) | 36 | 52 | 0.692 | [[COGS 14B Lecture 06 Slides - Probability.pdf#page=15\|S15]] |

- **Card > 5.** Cards 6 through A are 9 ranks across 4 suits, giving 36 favorable cards out of 52: $\frac{36}{52} = 0.692$ ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=15|S15]]).

> [!figure] Illustration: a full deck laid out by suit and rank
> Four rows of cards, one per suit, each running 2 through 10, J, Q, K, A. This is the full set of 52 possible outcomes. ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=7|S7]])

> [!figure] Illustration: the deck with the cards above 5 set apart
> The cards from 6 up to ace in every suit are pulled out above the full deck; these are the 36 outcomes counted for p(Card > 5). ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=14|S14]])

> [!figure] Bar chart: card ranks, each with a count of 4
> A histogram of the deck with ranks 2 through A on the horizontal axis and Count on the vertical axis. Every rank has a bar of the same height, and the bars for 6 through A are shaded darker to mark "Card > 5". ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=16|S16]])

## The limits of a probability

Probability is a proportion, so it can never be below 0 or above 1 ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=12|S12]]):

$$0 \leq p(A) \leq 1$$ ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=12|S12]])

Here $p(A)$ is the probability of event A ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=12|S12]]).

> [!warning] Common confusion
> Percent is NOT the same as a probability. Write probabilities as fractions or decimals; never use percent on homework. ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=12|S12]])


## Probability is proportion

Probability is the same as proportion ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=17|S17]]). That makes it possible to read a probability off a picture of a distribution by comparing areas instead of counting individual outcomes ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=18|S18]]):

$$p(A) = \frac{\text{Area of A outcomes}}{\text{Total Area of Distribution}}$$ ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=18|S18]])

Here $p(A)$ is the probability of event A, the numerator is the area of the A outcomes, and the denominator is the total area of the distribution ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=18|S18]]).

The marble picture shows both versions at once: the blue block is 10 of the 50 marbles, so its share is 0.20 ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=6|S6]]).

### Worked example: a middle range of cards

p(2 < Card < 5) includes only the cards strictly between 2 and 5, which are the 3s and 4s. That is 8 cards out of 52: $\frac{8}{52} = 0.154$ ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=19|S19]]).

> [!figure] Bar chart: card ranks with the 3s and 4s shaded
> Same card-rank histogram as before, with only the bars for 3 and 4 shaded darker to mark 2 < Card < 5. ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=19|S19]])

> [!warning] Common confusion
> "<" means strictly less than, so the 2s and 5s are left out. That is why the answer counts only 8 cards. ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=19|S19]])

### Worked example: a histogram of scores

A histogram has 35 observations in total, and the question is p(X > 60) ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=20|S20]]). The bars to the right of 60 have counts 5, 11, 7 and 2, so:

$$p(X > 60) = \frac{5 + 11 + 7 + 2}{35} = 0.714$$ ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=20|S20]], [[COGS 14B Lecture 06 Slides - Probability.pdf#page=21|S21]])

Counts printed on the bars, left to right ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=20|S20]]):

| Bar (left to right) | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th | 9th | 10th | 11th |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Count | 1 | 0 | 2 | 0 | 2 | 2 | 3 | 5 | 11 | 7 | 2 |

The last four bars (5, 11, 7, 2) are shaded darker and sit above 60 on the horizontal axis ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=20|S20]]).

> [!figure] Histogram: 35 scores, with the part above 60 shaded
> Counts are printed on each bar and the bars above 60 are shaded darker. The tallest bar has count 11. ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=20|S20]])

### Worked example: a large histogram

A much larger histogram has a roughly bell-shaped outline, and the question is p(X > 110) ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=22|S22]]). The total is 100,000 observations ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=23|S23]]).

1. Add the counts for the bars at and above 110. The whole sum goes over 100,000: 1+1+0+2+1+3+8+21+42+62+96+157+239+385+546+786+1013+1523+1979+2370+3015+3575+4557+4909 ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=23|S23]]).
2. That sum is 25,291, so the probability is $\frac{25{,}291}{100{,}000}$ ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=24|S24]]).
3. The result is $p(X > 110) = .253$ ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=25|S25]]).

> [!figure] Histogram: 100,000 observations, with the part above 110 shaded
> A bell-shaped histogram with a count printed on each bar and the bars above 110 shaded darker. The probability is the shaded share of the total. ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=22|S22]])

The method is the same as for the marbles and cards: the outcomes you want, divided by all outcomes. Only the counting has grown ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=23|S23]]).

## Where this is heading

The 100,000-observation histogram looks like a smooth bell, and the closing slide names that shape as the normal distribution ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=26|S26]]). Nothing about its properties is explained.

> [!figure] Curve: the normal distribution
> A smooth, symmetric bell curve centered on a vertical axis, with tails reaching toward the horizontal axis on both sides. No numbers or labels beyond the title. ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=26|S26]])

## Know for the exam

- [ ] State $p(A) = \frac{\text{Number of A outcomes}}{\text{Number of possible outcomes}}$ and compute it from counts ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=3|S3]]).
- [ ] Define random selection: each individual in the population has an equal chance of being selected ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=4|S4]]).
- [ ] Compute a simple probability such as p(Blue Marble) = 10/50 = 0.20 ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=6|S6]]).
- [ ] Compute card-range probabilities such as p(Card > 5) = 36/52 = 0.692 and p(2 < Card < 5) = 8/52 = 0.154 ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=15|S15]], [[COGS 14B Lecture 06 Slides - Probability.pdf#page=19|S19]]).
- [ ] Know that $0 \leq p(A) \leq 1$ and that percent is not the same as a probability; write probabilities as fractions or decimals, not percents ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=12|S12]]).
- [ ] Explain that probability is the same as proportion, and use $p(A) = \frac{\text{Area of A outcomes}}{\text{Total Area of Distribution}}$ to read a probability from a histogram ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=17|S17]], [[COGS 14B Lecture 06 Slides - Probability.pdf#page=18|S18]]).
- [ ] Compute a probability from histogram counts, as in p(X > 60) = (5 + 11 + 7 + 2)/35 = 0.714 ([[COGS 14B Lecture 06 Slides - Probability.pdf#page=20|S20]], [[COGS 14B Lecture 06 Slides - Probability.pdf#page=21|S21]]).
