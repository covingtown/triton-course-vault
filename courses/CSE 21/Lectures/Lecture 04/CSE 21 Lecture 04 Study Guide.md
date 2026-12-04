# CSE 21 — Lecture 04: Probability & Random Variables

> [!abstract] Executive Summary & Scope
> This study guide establishes the foundational mathematical and empirical frameworks of probability theory, random variables, expected values, conditional probabilities, and Bayesian inference. It bridges rigorous combinatorial calculations with real-world intuition traps (e.g., Simpson's Paradox, the Birthday Paradox, and base-rate neglect). Mastery of these concepts is essential for analyzing stochastic algorithms, evaluating machine learning models, and reasoning under uncertainty across computer science, data science, and cognitive research (Slides 1–95).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Module 1: Basics of Probability (Slides 1–17)
- **Motivations & Utility**: Probability quantifies uncertainty rather than relying on vague guesses, providing structured reasoning for decision-making (insurance, gambling, test-guessing) and serving as the mathematical foundation for machine learning, artificial intelligence, and data science (Slides 1–3).
- **Fundamental Construct Taxonomy**:
  - **Experiment**: A repeatable procedure with a well-defined set of possible outcomes (e.g., tossing a coin, rolling a die, playing $n$ games) (Slides 5–6).
  - **Sample Space ($S$)**: The complete set of all $n$ possible mutually exclusive outcomes of an experiment (e.g., $S = \{H, T\}$ for a coin toss; $S = \{1, 2, 3, 4, 5, 6\}$ for a die roll) (Slides 5–6).
  - **Event ($E$)**: A subset of the sample space $S$ (e.g., $E = \{2, 4, 6\}$ for rolling an even number on a die). The probability of an event $E$ is the sum of the probabilities of its individual outcomes: $P(E) = \sum_{x \in E} P(x)$ (Slides 6–7).
  - **Random Variable ($X$)**: A function that maps outcomes from the sample space to numerical values (e.g., $X \in \{0, 1\}$ or $X \in \{1, 2, 3, 4, 5, 6\}$) (Slides 6–7).
- **Probability Distributions**:
  - **Uniform Distribution**: Assigns an equal probability to every outcome in the sample space $S$. For a fair 6-sided die, $P(X = k) = \frac{1}{6}$ for all $k \in \{1, 2, 3, 4, 5, 6\}$ (Slides 7–8).
  - **Binomial Distribution**: Quantifies the probability of obtaining exactly $k$ successes in $n$ independent Bernoulli trials, where each trial has a success probability $p$ and a failure probability $1-p$:
    $$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$$
    (Slides 9, 14–17).

### Module 2: Expected Values & Linearity of Expectations (Slides 18–53)
- **Expected Value Definition**: The expected value $E(X)$ represents the weighted mean (long-run average) of all possible numerical values $v$ that a discrete random variable $X$ can take:
  $$E(X) = \sum_{v} v \cdot P(X = v)$$
  For a fair single die roll, $E(X) = 1(\frac{1}{6}) + 2(\frac{1}{6}) + \dots + 6(\frac{1}{6}) = 3.5$ (Slides 21–22). For rolling two dice, the sum forms a triangular distribution with $E(X) = 7.0$ (Slides 24–26).
- **Linearity of Expectations**: A powerful mathematical law stating that the expected value of the sum of any two (or more) random variables is *always* equal to the sum of their individual expected values, regardless of whether the variables are independent:
  $$E(X_1 + X_2 + \dots + X_n) = E(X_1) + E(X_2) + \dots + E(X_n)$$
  (Slides 27, 31, 40).
- **Indicator Random Variables (I.R.V.s)**: Binary random variables defined as $X_i = 1$ if a specific event occurs (with probability $p$) and $X_i = 0$ otherwise. Because $E(X_i) = 1(p) + 0(1-p) = p$, I.R.V.s simplify the calculation of expected values for complex compound events—such as counting the number of successes in binomial trials or calculating the number of distinct colored balls selected with replacement—without requiring full joint probability distributions (Slides 31, 35, 46).

### Module 3: Conditional Probabilities & Independence (Slides 54–63)
- **Conditional Probability**: The probability of event $E$ occurring given that event $F$ has already occurred (restricting the sample space to $F$):
  $$P(E|F) = \frac{P(E \cap F)}{P(F)}$$
  (Slides 57–58).
- **Statistical Independence**: Two events $E$ and $F$ are independent if the occurrence of $F$ provides no information about the probability of $E$: $P(E|F) = P(E)$. Consequently, the joint probability of independent events is the product of their individual probabilities:
  $$P(E \cap F) = P(E) \cdot P(F)$$
  (Slide 57).

### Module 4: Probabilities & Intuition Traps (Slides 64–84)
- **Prospect Theory & Certainty Effect**: Humans systematically violate expected value maximization under risk, overweighting certain outcomes ("certainty effect"), exhibiting risk aversion for gains, and reacting disproportionately to emotional losses (Slides 66–67).
- **Simpson's Paradox**: A statistical phenomenon where a trend appearing in different groups of data reverses when these groups are combined. This occurs due to confounding variables and unequal sample sizes across subgroups (e.g., UC Berkeley graduate admissions data showing aggregate bias against women while departmental breakdowns showed equal or favoring acceptance rates) (Slides 68–72).
- **Boyd & Girls / Conditional Intuition**: Demonstrates how updating sample spaces with new information (e.g., knowing the oldest child is a boy vs. knowing at least one child is a boy) radically shifts probabilities from 25% to 50% or 33.3% (Slides 73–77).
- **Birthday Paradox**: The counterintuitive mathematical result that in a room of just $n \ge 23$ people, the probability that at least two individuals share the same birthday exceeds 50% ($P \approx 50.6\%$), calculated via the complement probability of no shared birthdays:
  $$P(\text{shared}) = 1 - \prod_{i=0}^{n-1} \left(1 - \frac{i}{366}\right)$$
  (Slides 78–84).

### Module 5: Bayes' Theorem & Diagnostic Reasoning (Slides 85–95)
- **Bayes' Theorem**: Updates the probability of a hypothesis $H$ given new evidence $E$:
  $$P(H|E) = \frac{P(E|H) \cdot P(H)}{P(E)} = \frac{P(E|H) \cdot P(H)}{P(E|H) \cdot P(H) + P(E|\neg H) \cdot P(\neg H)}$$
  (Slides 88, 91).
- **Terminology in Diagnostic Testing**:
  - **Prevalence ($P(H)$)**: The baseline overall probability that a person possesses a condition or property in the population (e.g., 1% or 2%) (Slide 91).
  - **Sensitivity (True Positive Rate)**: The probability that a test is positive given that the person has the condition: $P(E|H) = 1 - \text{False Negative Rate}$ (Slide 91).
  - **Specificity (True Negative Rate)**: The probability that a test is negative given that the person does *not* have the condition: $P(\neg E|\neg H) = 1 - \text{False Positive Rate}$ (Slide 91).
- **Base-Rate Fallacy**: Humans (including trained medical professionals) routinely neglect baseline prevalence rates, incorrectly equating test sensitivity (e.g., 90% true positive rate) with the posterior probability that a positive test indicates disease presence (which may actually be under 10% when base rates are low) (Slides 92–94).

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Sample Space ($S$)** | The set of all $n$ possible mutually exclusive outcomes of a random experiment (e.g., $S = \{1, 2, 3, 4, 5, 6\}$ for a single die roll). |
| **Random Variable ($X$)** | A measurable function mapping sample space outcomes to numerical values (e.g., $X$ representing the sum of two dice ranging from 2 to 12). |
| **Uniform Distribution** | A probability distribution assigning an identical probability $\frac{1}{n}$ to each of the $n$ discrete outcomes in the sample space $S$. |
| **Binomial Distribution** | A discrete probability distribution modeling the exact number of successes $k$ in $n$ independent Bernoulli trials with success probability $p$: $P(X=k) = \binom{n}{k}p^k(1-p)^{n-k}$. |
| **Expected Value $E(X)$** | The weighted average of all possible values $v$ of a random variable $X$, calculated as $E(X) = \sum v \cdot P(X = v)$. |
| **Linearity of Expectations** | A mathematical rule stating that the expected value of a sum of random variables equals the sum of their individual expected values: $E(\sum X_i) = \sum E(X_i)$. |
| **Indicator Random Variable** | A binary random variable $X_i \in \{0, 1\}$ that equals 1 if a target event occurs (with probability $p$) and 0 otherwise, such that $E(X_i) = p$. |
| **Conditional Probability $P(E\|F)$** | The probability of event $E$ occurring under the restricted condition that event $F$ has occurred: $P(E \cap F) / P(F)$. |
| **Statistical Independence** | A condition where two events $E$ and $F$ share no mutual influence, such that $P(E \cap F) = P(E) \cdot P(F)$ and $P(E\|F) = P(E)$. |
| **Simpson's Paradox** | An empirical phenomenon where a statistical trend appearing within separate groups reverses or disappears when the groups are aggregated. |
| **Birthday Paradox** | The mathematical result proving that in a random group of 23 or more people, the probability of at least two individuals sharing a birthday exceeds 50%. |
| **Bayes' Theorem** | A mathematical formula for updating prior probabilities $P(H)$ to posterior probabilities $P(H\|E)$ using observed evidence $E$: $P(H\|E) = \frac{P(E\|H)P(H)}{P(E)}$. |
| **Test Sensitivity** | The true positive rate; the conditional probability that a diagnostic test correctly yields a positive result given that the condition is present. |
| **Test Specificity** | The true negative rate; the conditional probability that a diagnostic test correctly yields a negative result given that the condition is absent. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Random Experiment"] --> B["Sample Space S"]
    B --> C["Define Random Variable X"]
    C --> D["Identify Distribution Type"]
    
    D -->|"Equal likelihood per outcome"| E["Uniform Distribution"]
    D -->|"n independent trials with success probability p"| F["Binomial Distribution"]
    
    E --> G["Compute Expected Value E(X)"]
    F --> G
    
    G --> H["Standard Summation: E(X) = Sum v * P(X=v)"]
    G --> I["Indicator Variables & Linearity: E(X) = Sum E(X_i) = n * p"]
    
    C --> J["Conditional Information Available?"]
    J -->|"Yes"| K["Conditional Probability: P(E|F) = P(E intersect F) / P(F)"]
    J -->|"New Diagnostic Evidence"| L["Bayes Theorem Posterior Update: P(H|E) = P(E|H)P(H) / P(E)"]
```

---

## 4. Quantitative & Statistical Formalism

- **Binomial Probability Mass Function**:
  $$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k} = \frac{n!}{k!(n-k)!} p^k (1-p)^{n-k}$$

- **General Expected Value Formula**:
  $$E(X) = \sum_{v} v \cdot P(X = v)$$

- **Linearity of Expectations**:
  $$E\left(\sum_{i=1}^{n} X_i\right) = \sum_{i=1}^{n} E(X_i)$$

- **Expected Value of an Indicator Variable**:
  $$E(X_i) = 1 \cdot p + 0 \cdot (1-p) = p$$

- **Conditional Probability**:
  $$P(E|F) = \frac{P(E \cap F)}{P(F)}$$

- **Bayes' Theorem**:
  $$P(H|E) = \frac{P(E|H) \cdot P(H)}{P(E|H) \cdot P(H) + P(E|\neg H) \cdot P(\neg H)}$$

- **Birthday Paradox Complement Probability**:
  $$P(\text{at least two share birthday}) = 1 - \prod_{i=0}^{n-1} \left(\frac{366 - i}{366}\right)$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Expected Value via Linearity vs. Direct Calculation
> A kicker makes 80% of field goal attempts ($p = 0.8$). If the kicker attempts 4 field goals, you win $15 for each make and pay $40 for each miss. Using Indicator Random Variables and Linearity of Expectations, what is your expected net total gain?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. Define the payout for a single kick as a random variable $Y_i$.
> >    - If make ($p = 0.8$): win $\$15$.
> >    - If miss ($1 - p = 0.2$): lose $\$40$ (i.e., $-\$40$).
> > 2. Compute the expected value of a single kick $E(Y_i)$:
> >    $$E(Y_i) = 15(0.8) + (-40)(0.2) = 12 - 8 = 4$$
> > 3. Apply Linearity of Expectations for 4 independent kicks:
> >    $$E(\sum_{i=1}^{4} Y_i) = \sum_{i=1}^{4} E(Y_i) = 4 \times \$4 = \$16$$
> > > **Explanation:** Using Indicator or component random variables with Linearity of Expectations allows you to bypass calculating the cumbersome 5-outcome compound binomial probability distribution for all net gain/loss totals, yielding $\$16$ instantly.

> [!question] Drill 2: Conditional Probability & Dice Rolls
> You roll a pair of fair 6-sided dice. Given that *at least one of the dice is odd*, what is the conditional probability that the dice sum to 7?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. Let $E$ be the event that the dice sum to 7. The outcomes summing to 7 are: $\{(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)\}$, totaling 6 outcomes out of 36.
> > 2. Let $F$ be the event that at least one die is odd. Out of 36 total outcomes, exactly 9 outcomes consist of both dice being even ($\{2,4,6\} \times \{2,4,6\}$). Therefore, $36 - 9 = 27$ outcomes have at least one odd die. $P(F) = \frac{27}{36}$.
> > 3. Identify the intersection $E \cap F$ (sums to 7 *and* has at least one odd die). Out of the 6 pairs summing to 7, inspect their parities:
> >    - $(1,6)$: 1 odd, 6 even (Valid)
> >    - $(2,5)$: 2 even, 5 odd (Valid)
> >    - $(3,4)$: 3 odd, 4 even (Valid)
> >    - $(4,3)$: 4 even, 3 odd (Valid)
> >    - $(5,2)$: 5 odd, 2 even (Valid)
> >    - $(6,1)$: 6 even, 1 odd (Valid)
> >    All 6 pairs summing to 7 contain at least one odd die! Thus, $P(E \cap F) = \frac{6}{36}$.
> > 4. Compute conditional probability:
> >    $$P(E|F) = \frac{P(E \cap F)}{P(F)} = \frac{6/36}{27/36} = \frac{6}{27} = \frac{2}{9} \approx 22.2\%$$
> > > **Explanation:** Conditioning restricts our sample space from 36 down to the 27 outcomes where at least one die is odd. Since all 6 pairs that sum to 7 satisfy this condition, the ratio is $\frac{6}{27}$.

> [!question] Drill 3: Bayes' Theorem & Medical Screening
> A disease has a population prevalence of 1% ($P(H) = 0.01$). A screening test has a sensitivity (true positive rate) of 90% ($P(E|H) = 0.90$) and a false positive rate of 9% ($P(E|\neg H) = 0.09$). If a randomly selected patient tests positive, what is the exact posterior probability that they actually have the disease?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > Using Bayes' Theorem with a population of 100,000 individuals:
> > 1. **Diseased individuals ($H$)**: $100,000 \times 0.01 = 1,000$ people.
> >    - True positives: $1,000 \times 0.90 = 900$ positive tests.
> > 2. **Healthy individuals ($\neg H$)**: $100,000 \times 0.99 = 99,000$ people.
> >    - False positives: $99,000 \times 0.09 = 8,910$ positive tests.
> > 3. **Total positive tests**: $900 + 8,910 = 9,810$.
> > 4. **Posterior Probability $P(H|E)$**:
> >    $$P(H|E) = \frac{900}{9,810} = \frac{90}{981} \approx 9.17\%$$
> > > **Explanation:** Due to the low base rate (1%), the vast number of healthy individuals generating false positives ($8,910$) vastly outnumbers the true positives ($900$), meaning a positive test result only yields a $\sim 9.17\%$ actual chance of disease presence—demonstrating the base-rate fallacy.