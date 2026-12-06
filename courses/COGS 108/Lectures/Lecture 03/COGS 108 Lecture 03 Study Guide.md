# COGS 108 Lecture 03: Data Intuition

## What this lecture is about

Data intuition is part judgement about the domain and part the habit of asking the right questions of the data ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=2|S2]]). Histograms show why that feel matters, a worked paint-coverage example teaches Fermi estimation, and the closing sections cover a workflow for using intuition, the wisdom of the crowd, and how to research a question ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=19|S19]], [[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=23|S23]], [[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=24|S24]]).

## What data intuition is

Intuition combines a generic toolbox with domain-specific knowledge ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=2|S2]]):

- Always looking for outliers in a column and examining them is the toolbox. Knowing that a blood glucose of 5774 mg/dl is impossible for a living human is intuition. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=2|S2]])
- Intuition means being able to ask the right questions of the data: after calculating a mean or variance, ask whether the data should be broken into subgroups (stratified) by some category in the data. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=2|S2]])
- Intuition means being able to pick a reasonable hypothesis: did the subgroup variable cause the measured differences, or is something else going on? ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=2|S2]])

The toolbox tells you to inspect outliers. Only domain knowledge tells you the glucose value cannot be real. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=2|S2]])

## Why you need it: reading histograms

Three histograms show how a distribution's shape gives you something to question.

> [!figure] Hand-drawn histogram: heights in inches
> A sketch with counts on the vertical axis and height in inches on the horizontal axis (ticks 50, 75, 100, 125, 150, 175). A large bump sits between about 50 and 100 and a much smaller bump sits near 175. The smaller bump is a second cluster far from the main one. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=3|S3]])

A second cluster far from the main one, around 175 inches, stands out. The cause is not given. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=3|S3]])

> [!figure] Histograms: heights of NHL and NBA players
> Left: one histogram of heights from 65 to 90 inches (axis also labelled 165 cm to 230 cm), with a tall peak between roughly 72 and 75 inches and a lower, flatter second shoulder from about 77 to 84 inches. Right: the same range split by league, NHL in blue and NBA in green. The NHL bars cluster at the lower heights and the NBA bars at the greater heights,. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=4|S4]])

A histogram with two humps invites the question of whether some category in the data splits it, and here the category is the league ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=2|S2]], [[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=4|S4]]). Calculating one overall mean and variance would hide that structure.

> [!figure] Histogram: number of plays at each yard line
> Horizontal axis: yards from own endzone (0 to 100). Vertical axis: number of plays at yard (up to 20000). The counts rise and fall smoothly except for one very tall spike at the 20-yard mark, far above its neighbours, and a smaller jump at 100. Smaller bumps appear at multiples of 5 such as 10, 25, 35 and 40. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=5|S5]])

A single spike like this stands out from its neighbours. The cause is not explained. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=5|S5]])

## Fermi estimation

Fermi estimation is a way of guessing an answer. All that matters is getting in the right ballpark, meaning about the right number of digits, so you may round all your answers to the nearest order of magnitude ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=11|S11]]). A cartoon of a stick figure listing its "facts" (age 10, height 10 feet, 1 arm, 1 leg, 10 limbs, 100 mph driving speed) shows rounding to powers of ten. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=11|S11]])

A poll question about Chicago piano tuners ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=6|S6]]). No working is given, only a form link.

### Worked example: has humanity produced enough paint to cover all the land on Earth?

The question comes from a reader (Josh, Bolton, MA) to xkcd's What If ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=8|S8]]). A first poll, "Paint the town red" is a poll with a form link ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=9|S9]]). There are two routes to an answer.

**Route 1: look up the paint industry and extrapolate backward.** Find the size of the world's paint industry, extrapolate backward to get the total paint ever produced, and make assumptions about how the ground is painted ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=10|S10]]). It is carried out at the end of the example (below).

**Route 2: Fermi guesses first.** Before looking anything up, make rough guesses and tally whether each says "not enough", "exactly enough" or "more than enough". The tally after each guess:

| Step | Guess | Not enough | Exactly enough | More than enough |
| --- | --- | --- | --- | --- |
| Rooms ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=12\|S12]]) | Two painted rooms per person | 1 | 0 | 0 |
| Painters ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=13\|S13]]) | One in a thousand people spends a working life painting | 1 | 1 | 0 |
| Real estate ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=15\|S15]]) | US home cost, paint coverage and world real estate value | 2 | 1 | 0 |

1. **Rooms.** Suppose everyone is responsible for two painted rooms. A living room has about 50 square meters of paintable area, so two rooms is 100 square meters. 7.15 billion people times 100 square meters is a little under a trillion square meters, an area smaller than Egypt. Verdict: not enough. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=12|S12]])
2. **Painters.** Guess that one person in every thousand spends a working life painting. If painting a room takes three hours, 100 billion people have ever lived, and each spent 30 years painting for 8 hours a day, the result is 150 trillion square meters, about exactly the land area of the Earth. Verdict: exactly enough. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=13|S13]])
3. **House.** To see how much paint a house takes, use another Fermi guess. Based on impressions from walking down the aisles, home improvement stores stock about as many light bulbs as cans of paint, and a normal house might have about 20 light bulbs, so assume a house needs about 20 gallons of paint. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=14|S14]])
4. **Real estate.** The average US home costs about $200,000. With each gallon covering about 300 square feet, that is a square meter of paint per $300 of real estate. World real estate is worth something like $100 trillion, which gives about 300 billion square meters of paint on the world's real estate, about one New Mexico. Verdict: not enough. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=15|S15]])

Both building-related guesses could be overestimates (lots of buildings are not painted) or underestimates (lots of things that are not buildings are painted). From the Fermi estimates the guess is that there probably is not enough paint. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=16|S16]])


### How Fermi did: checking against the data

The world produced 34 billion liters of paints and coatings in 2012, according to the report *The State of the Global Coatings Industry* ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=17|S17]]).

> [!definition] Total-so-far trick for a growing quantity
> If a quantity has been growing for a while at an annual rate of n, the most recent year's share of the whole total so far is
> $$1 - \frac{1}{1+n}$$
> and the whole total so far is the most recent year's amount times
> $$1 + \frac{1}{n}$$
> Here n is the annual growth rate, for example 3% (0.03) for the world economy. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=17|S17]])

Applying it, with paint production assumed to grow about 3% per year like the economy ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=18|S18]]):

1. The total paint ever produced is the current yearly production times 34. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=18|S18]])
2. That comes out to a little over a trillion liters. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=18|S18]])
3. At 30 square meters per gallon, that is enough to cover 9 trillion square meters, about the area of the United States. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=18|S18]])

So the answer is no: there is not enough paint to cover the Earth's land, and at this rate there probably will not be enough until the year 2100. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=18|S18]])

> [!warning] Common confusion
> A Fermi estimate only needs the right ballpark, about the right number of digits. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=11|S11]])

## A workflow for using intuition

Five steps ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=19|S19]]):

1. Think about your question and your expectations.
2. Do some Fermi calculations (back-of-the-envelope calculations).
3. Write code and look at the outputs, and think about those outputs.
4. Use your gut instinct and background knowledge to guide you.
5. Review code and fix bugs.

A 4 min think, 3 min pair, 3 min share activity follows, with a form link ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=20|S20]]). No question text is given.

## Other kinds of guessing: the wisdom of the crowd

At a 1906 country fair in Plymouth, 800 people entered a contest to estimate the weight of a slaughtered and dressed ox. The statistician Francis Galton observed that the median guess, 1207 pounds, was accurate within 1% of the true weight of 1198 pounds (Galton, *Nature*, 1907). ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=22|S22]])

Crowds are not automatically wise. The criteria for validity are ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=23|S23]]):

| Criterion | Meaning |
| --- | --- |
| Diversity of opinion | Each person should have private information, even if it is just an eccentric interpretation of the known facts |
| Independence | People's opinions are not determined by the opinions of those around them |
| Decentralization | People can specialize and draw on local knowledge |
| Aggregation | Some mechanism exists for turning private judgements into a collective decision |

Notice that the Galton example aggregates by taking the median of the guesses ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=22|S22]]). Crowd guesses that copy each other fail the independence criterion ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=23|S23]]).

## Research when you don't know

1. Look the topic up in the scientific literature.
2. If nobody has asked your exact question, read about the nearest thing to it.
3. If there is no existing useful knowledge, lay out a what-if with one of the "reasoning" LLMs or with your teammates.
4. Do not just ask an LLM for the answer. Ask it to generate a few different possibilities and to explain why each might be true. Converse and criticize. ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=24|S24]])

## Know for the exam

- [ ] Explain what data intuition is and give the examples of knowledge, judgement and the right questions to ask ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=2|S2]]).
- [ ] Explain stratifying by a category and why the NHL and NBA example needs it ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=2|S2]], [[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=4|S4]]).
- [ ] Explain why a distant second cluster or a single spike in a histogram calls for investigation ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=3|S3]], [[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=5|S5]]).
- [ ] Define Fermi estimation: round to the nearest order of magnitude and get the right ballpark ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=11|S11]]).
- [ ] Walk through the paint example: the rooms, painters and real-estate estimates and the final answer of no ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=12|S12]], [[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=13|S13]], [[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=15|S15]], [[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=18|S18]]).
- [ ] Use the growth trick: total so far equals the most recent year's amount times $1 + \frac{1}{n}$ ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=17|S17]]).
- [ ] List the five steps of the data intuition workflow ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=19|S19]]).
- [ ] State the four criteria for wise crowds and the Galton ox example ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=22|S22]], [[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=23|S23]]).
- [ ] Describe how to research a question, including how to use an LLM ([[COGS 108 Lecture 03 Slides - Data Intuition.pdf#page=24|S24]]).
