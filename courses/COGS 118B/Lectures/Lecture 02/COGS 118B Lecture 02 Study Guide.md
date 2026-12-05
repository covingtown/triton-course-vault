# COGS 118B Lecture 02: Probability and Stats

## What this lecture is about

A random variable is a quantity you can't pin to one value, so the best answer to the question of X's value is a probability ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=22|S22]]). The habit to build here is of asking what you know about X before you bet on it, then gives two ways to compute probabilities: count outcomes when they are finite, or use a known distribution when they aren't ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=27|S27]], [[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=31|S31]]). It closes with a tour of four named distributions: normal, Poisson, uniform and binomial ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=34|S34]], [[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=36|S36]], [[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=38|S38]], [[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=40|S40]]).

## Random variables and why we bet on them

Almost every real problem involves a random variable: tomorrow's share price of Apple Inc. stock, the number of senate seats a party will hold in 2018, your midterm score or class grade, or the number of marshmallows in a scoop of rocky road ice cream ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=23|S23]]).

You can't answer "what is the value of X?" with one number. The best you can do is say there is some probability p that X takes the value x, or that X lies between a and b ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=22|S22]]). Everything below is about getting to that kind of answer.

### Betting as a test of what you know

A $10 bet motivates this: that X is less than 5, which doubles your money if you win ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=7|S7]]). With no information about X, you can't decide whether to take the bet. The more you know about X, the better the decision. The kinds of facts that help are the range of X (an upper and a lower limit), the mean and standard deviation, and the median. how X is generated, with an expected value of 10 in the example ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=7|S7]]).

The same pattern repeats with progressively better-specified variables:

| Variable X | What the bet tells you |
| --- | --- |
| A single throw of one dice | The bet is "X is less than 5", with a payoff of doubling if X is less than 8; both thresholds are underlined ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=8\|S8]]) |
| The sum of the two numbers shown after throwing a pair of dice | Bet $10 that X is less than 6; the question also covers the probability of the numbers adding up to less than 8 ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=9\|S9]]) |
| The height of someone at UCSD in inches (60 inches = 5 ft) | The question is the probability of X being less than 62 inches ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=10\|S10]]) |

In the height example, the handwritten notes contrast two payoffs for the same event: one payoff that doubles your money if X is under 62 against another that triples it ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=12|S12]]). The point is that the right payoff for a bet depends on how probable the event is.

Another handwritten example asks how many text messages you'll get tomorrow and offers a bet that the count on Facebook and Instagram exceeds 10, with a stake moving from $10 to $20 and an average of 5. Next to average, the notes list how often the speaker uses Facebook and how many friends they have there ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=11|S11]]).

Two more examples show how little a bare question gives you. For the time to walk to class from Price Center, the average is 3 minutes and you have 200 seconds, so the question is the probability you are late by more than one minute ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=21|S21]]). For the number of students attending class next Wednesday, given 39 enrolled students, the question is the probability that X is less than 17 ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=25|S25]]). Neither is answered; they set up the need for a systematic method ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=26|S26]]).

> [!warning] Common confusion
> A guess about a probability isn't a method. Before you can answer anything about X, you need to know a little more about it, because guessing is not enough and a systematic method is needed ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=26|S26]]).

## Two ways to compute a probability

Random variables split into two categories ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=27|S27]]):

```mermaid
flowchart TD
    A["Computing Probabilities"] --> B["1. X has countable and finite number of possible outcomes"]
    A --> C["2. X has infinite or not countable number of outcomes"]
```

[[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=27|S27]]

For the first category you count outcomes. For the second you use the variable's distribution ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=31|S31]]). Both are developed below.

## Way 1: counting outcomes

The roulette example divides favorable outcomes by total outcomes: hitting a "red" has 18 reds out of 38 total numbers, so the probability is 18/38 = 0.474 ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=28|S28]]). 

> [!example] Worked example
> Probability of red on the roulette table.
> 1. Count the favorable outcomes: 18 reds.
> 2. Count all outcomes: 38 numbers.
> 3. Divide: 18/38 = 0.474. ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=28|S28]])

### Combining events

The probability that A or B happens is

$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$ ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=29|S29]])

Here $P(A \cup B)$ is the probability of A or B, $P(A)$ and $P(B)$ are the probabilities of each event, and $P(A \cap B)$ is the probability of both ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=29|S29]]).

If A and B are mutually exclusive, the formula reduces to

$$P(A \cup B) = P(A) + P(B)$$ ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=29|S29]])

> [!warning] Common confusion
> Independent is not the same as mutually exclusive. The survey statement "If event A and event B are independent, the probability of A & B is always 0" is False; the handwritten correction replaces "independent" with "mutually exclusion" ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=6|S6]]).

## Way 2: knowing the distribution

When X can take infinitely many or uncountably many values, you can't count outcomes. The sample space for a person's age is a real number between 0 and infinity, and events include being 2 years 6 months (2.5 years), being greater than 21, or being between 18 and 20 ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=30|S30]]). The second way to compute the probability of a value of X is by knowing its distribution ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=31|S31]]).

### Distributions are not always bell curves

Many "typical" processes follow, approximately, pre-determined distributions ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=15|S15]]). We sometimes feel a variable should follow the bell curve, but in fact it follows a Pareto distribution ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=15|S15]]).

> [!figure] Sketch: two height distributions (Disneyland vs. a bimodal alternative)
> Two hand-drawn density curves share one horizontal axis. A green single-peaked curve and a red two-peaked curve are labelled as height at Disneyland and the pdf of a height distribution; the axis is marked 0, 20 and 40. ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=13|S13]])

The Pareto distribution is the main example of a non-bell shape:

- Income or wealth distribution is drawn as a bell curve versus a Pareto curve, and the Pareto curve is a sharp peak with a long right tail starting around \$100. The sketch is annotated with the 80-20 rule: 20% of the people own 80% of the wealth, or maybe 5% of the people own 95% of the wealth ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=16|S16]]).
- Productivity in a typical company: about 80% of the work is done by about 20% of the people. About 80% of people live in 20% of the land in a country ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=16|S16]]).
- More examples of the same shape: the square root of n people do most of the work; 90% of fiction books sold are written by 10% of the authors; 90% of Spotify downloads are of 10% of the artists; 99% of the mass is in 1% of the space; in Australia, 99% of the people live in 1% of the area. This pattern is labelled "Power law" ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=17|S17]]).

> [!figure] Sketch: normal vs. Pareto curves for income
> Hand-drawn curves labelled normal distribution (bell curve) and Pareto distribution, with a Pareto curve on the right that starts high at about \$100 and decays with a long right tail. ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=16|S16]])
>
> *Schematic sketch, not real data.*

Other non-normal examples:

> [!figure] Sketch: age distribution is not normal
> A hand-drawn curve of age against people with two bumps, an arrow labelled "Boomers" pointing to the second (right-hand) one, and a sideways profile of age with M and F sides. The title marks the age distribution as not a normal distribution. ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=18|S18]])

> [!figure] Sketch: stock price movement with fat tails
> A bell-shaped curve with a small bump far out in the right tail, labelled fat tails and underlined. The title is stocks price movement. ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=19|S19]])

There is also a note that if X ~ N(0, 1), then X² follows a Chi² distribution, drawn as a peak near zero with a long right tail ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=20|S20]]).

## Four named distributions

| Distribution | Describes | Parameters |
| --- | --- | --- |
| Normal | Approximately any variable that tends to cluster around the mean ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=34\|S34]]) | $\mu$: mean; $\sigma^2$: variance ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=35\|S35]]) |
| Poisson | The number of events occurring in a fixed time, assuming independence ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=36\|S36]]) | $\lambda$: mean ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=37\|S37]]) |
| Uniform | Equal probability for anything between a and b ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=38\|S38]]) | a, b: boundaries ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=39\|S39]]) |
| Binomial | The number of successes in n independent yes/no experiments ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=40\|S40]]) | n: number of trials; p: success probability for each trial ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=41\|S41]]) |

### Normal distribution

Use it for variables that cluster around the mean: heights of adult males in the US, velocity of molecules in the ideal gas, most physical measurement errors ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=34|S34]]).

$$f(x) = \frac{1}{\sqrt{2\pi\sigma^2}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}$$ ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=35|S35]])

$\mu$ is the mean and $\sigma^2$ is the variance ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=35|S35]]). $x$ and $f(x)$ are not defined beyond the formula.

> [!figure] Line plot: four normal curves with different means and variances
> The plot shows four bell curves, labelled $\mu=0,\ \sigma^2=0.2$; $\mu=0,\ \sigma^2=1.0$; $\mu=0,\ \sigma^2=5.0$; and $\mu=-2,\ \sigma^2=0.5$. Changing $\sigma^2$ changes the spread at the same center, and changing $\mu$ moves the center. ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=35|S35]])

### Poisson distribution

Use it for counts in a fixed time with independent events: phone calls to a call center per minute, times a web server is accessed per minute, car accidents in a month ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=36|S36]]).

$$f(n) = \frac{\lambda^n e^{-\lambda}}{n!}$$ ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=37|S37]])

$\lambda$ is the mean ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=37|S37]]). $n$ is not defined in words; the plot's horizontal axis is labelled k and its vertical axis P(X=k) ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=37|S37]]).

> [!figure] Dot plot: Poisson probabilities for three values of lambda
> Three dotted curves for $\lambda=1$, $\lambda=4$ and $\lambda=10$ show P(X=k) against k from 0 to 20. A larger $\lambda$ shifts the peak right and spreads it out. ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=37|S37]])

A Poisson variable counts events, so it can't take negative values. The survey question about whether X can have negative values is edited to say Poisson, with the handwritten answer False for Poisson ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=6|S6]]).

### Uniform distribution

Use it when every value between a and b is equally likely: generating random numbers, a lottery drawing, the value of a card picked at random, the time you wait at a bus stop before the next bus ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=38|S38]]).

$$f(c < x < d) = \begin{cases} \dfrac{d - c}{b - a} & \text{for } a \le x \le b \\ 0 & \text{for } x < a \text{ or } x > b \end{cases}$$ ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=39|S39]])

a and b are the boundaries ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=39|S39]]). c and d are not defined; the formula treats them as the ends of the interval whose probability is wanted, and the formula is cut off at the right edge. The plot shows a flat line at height $1/(b-a)$ between a and b, and zero outside ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=39|S39]]).

### Binomial distribution

Use it to count successes in n independent yes/no experiments: flipping a coin n times and counting heads, rolling a die 10 times and counting the number of fours ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=40|S40]]).

$$f(k) = \binom{n}{k} p^k (1-p)^{n-k}$$ ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=41|S41]])

n is the number of trials and p is the success probability for each trial ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=41|S41]]). k is not defined separately.

> [!figure] Dot plot: binomial probabilities for three settings
> Dots for p=0.5 and n=20, p=0.7 and n=20, and p=0.5 and n=40 are plotted over values from 0 to 40. Raising p shifts the bulk to the right, and raising n moves it right and spreads it out. ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=41|S41]])

## Know for the exam

- [ ] Explain why the best answer for a random variable is a probability, a probability that X equals x, or that X falls between a and b ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=22|S22]])
- [ ] Name the information about X that helps you decide a bet: range, mean, standard deviation, median, how X is generated ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=7|S7]])
- [ ] Say when to count outcomes and when to use a distribution ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=27|S27]])
- [ ] Compute a probability by counting favorable over total outcomes, as in 18/38 = 0.474 ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=28|S28]])
- [ ] Use $P(A \cup B) = P(A) + P(B) - P(A \cap B)$, and its reduction for mutually exclusive events ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=29|S29]])
- [ ] Distinguish independent from mutually exclusive ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=6|S6]])
- [ ] Match each of the normal, Poisson, uniform and binomial distributions to its use, formula and parameters ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=35|S35]], [[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=37|S37]], [[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=39|S39]], [[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=41|S41]])
- [ ] Recognize that some real quantities follow Pareto or other non-normal shapes, with the 80-20 rule as the example ([[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=16|S16]], [[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=18|S18]], [[COGS 118B Lecture 02 Slides - Probability and Stats.pdf#page=19|S19]])
