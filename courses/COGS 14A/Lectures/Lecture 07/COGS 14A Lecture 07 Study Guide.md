# COGS 14A Lecture 07: Hypothesis testing & the research process

## What this lecture is about

Measurement standards are finished with sensitivity, and a research hypothesis becomes a pair of competing statistical hypotheses, the null and the alternate ([[COGS 14A Lecture 07 Slides.pdf#page=4|S4]]). The null is the hypothesis tested, and the reasons are on [[COGS 14A Lecture 07 Slides.pdf#page=17|S17]]. Likely and unlikely measurements are separated by a critical value ([[COGS 14A Lecture 07 Slides.pdf#page=15|S15]]). A decision about the null can go wrong in two ways, Type I and Type II errors ([[COGS 14A Lecture 07 Slides.pdf#page=22|S22]]).

## Measurement standards, finished: sensitivity

Good measurement of the dependent variable meets four standards: objectivity, reliability, validity and sensitivity. No measurement is perfect, so there are always trade-offs ([[COGS 14A Lecture 07 Slides.pdf#page=5|S5]]).

> [!definition] Sensitivity
> An instrument or procedure must be sensitive enough to make the distinctions relevant to the research question ([[COGS 14A Lecture 07 Slides.pdf#page=6|S6]]).

Different hypotheses need different levels of sensitivity ([[COGS 14A Lecture 07 Slides.pdf#page=6|S6]]). Three examples:

- Working memory occurs on a scale of seconds, while reaction times take a few hundred milliseconds ([[COGS 14A Lecture 07 Slides.pdf#page=6|S6]]).
- fMRI gives good spatial resolution in the brain but takes seconds to detect an effect. EEG gives millisecond time resolution but has poor spatial resolution ([[COGS 14A Lecture 07 Slides.pdf#page=6|S6]]).
- So the choice between them depends on a question: are you more interested in timing or in brain localization? ([[COGS 14A Lecture 07 Slides.pdf#page=6|S6]])

### Why we measure: comparing samples

Good measurements exist to compare experimental conditions, which are different levels of the independent variable ([[COGS 14A Lecture 07 Slides.pdf#page=9|S9]]). Each comparison sets two samples (collections of observations) that received different treatments against each other. That comparison is the basis for evaluating the prediction ([[COGS 14A Lecture 07 Slides.pdf#page=9|S9]]). Examples:

- reaction times of conjunction search (color+shape) versus single-feature (shape) searches;
- anxiety reduction with a new SSRI drug versus a placebo group;
- money spent by visitors of website design A versus design B ([[COGS 14A Lecture 07 Slides.pdf#page=9|S9]]).

> [!example] Worked example: which standard is violated?
> Two unmarked sodas are always presented in the same order (Coke first, Pepsi second). Which standard of measurement does this violate? The answer is internal validity: any preference may be due to the order of presentation, which is a problem in the internal design of the experiment, called an order effect ([[COGS 14A Lecture 07 Slides.pdf#page=7|S7]], [[COGS 14A Lecture 07 Slides.pdf#page=8|S8]]).

## From topic to hypothesis

A broad research topic is narrowed into a research question and then operationalized into a research hypothesis ([[COGS 14A Lecture 07 Slides.pdf#page=10|S10]]).

```mermaid
flowchart TD
    A["Research topic (broad): How does complexity affect visual search?"]
    B["Research question (narrowed): Do simple feature conjunctions of color and shape increase manual response time in a visual search task in healthy adults?"]
    C["Research hypothesis (operationalized): During a visual search task, reaction time to the detection of feature conjunctions of color and shape will take longer than detecting a single feature alone in healthy adults"]
    A ~~~ B ~~~ C
```
([[COGS 14A Lecture 07 Slides.pdf#page=10|S10]])

## Two forms of a hypothesis

A hypothesis is a prediction that can be expressed in two forms ([[COGS 14A Lecture 07 Slides.pdf#page=11|S11]]).

1. **Research hypothesis** (sometimes posed as a question): suggests a specific relationship between two variables. Example: "Does caffeine improve declarative memory?" becomes "Consuming caffeine will increase the number of items recalled from a list" ([[COGS 14A Lecture 07 Slides.pdf#page=11|S11]]).
2. **Statistical hypotheses**: propose two (or more) competing statistical values (measurements), only one of which can accurately express the relationship between the two variables ([[COGS 14A Lecture 07 Slides.pdf#page=11|S11]]). For caffeine:
   - (1) After drinking 100 mg of caffeine, the avg. number of words recalled > avg. number of words recalled without caffeine.
   - Versus (2) After drinking 100 mg of caffeine, the avg. number of words recalled ≤ avg. number of words recalled without caffeine ([[COGS 14A Lecture 07 Slides.pdf#page=11|S11]]).

## The null and alternate hypotheses

Take the research question "Does studying more increase GPA?" Statistical hypotheses begin by assuming that no special relationship (no effect) exists between your variables ([[COGS 14A Lecture 07 Slides.pdf#page=12|S12]]).

> [!definition] Null hypothesis (H₀)
> A statistical hypothesis asserting that our stated research effect will not be found: nothing special is happening. Example: GPA of 'more study' sample ≤ GPA of 'less study' sample ([[COGS 14A Lecture 07 Slides.pdf#page=12|S12]]).

> [!definition] Alternate hypothesis (H₁)
> A statistical hypothesis asserting the opposite of the null: something special is happening. It agrees with your research hypothesis. Example: GPA of 'more study' sample > GPA of 'less study' sample ([[COGS 14A Lecture 07 Slides.pdf#page=12|S12]]).

| | H₀ (null) | H₁ (alternate) |
| --- | --- | --- |
| Says | Nothing special is happening | Something special is happening |
| Study example | GPA of 'more study' sample ≤ GPA of 'less study' sample | GPA of 'more study' sample > GPA of 'less study' sample |
| Relation to research hypothesis | Says the research effect will not be found | Agrees with your research hypothesis |

([[COGS 14A Lecture 07 Slides.pdf#page=12|S12]])

The null is the hypothesis being tested. If the experiment demonstrates your predicted relationship, you **reject** the null. If not, you **fail to reject** (or **retain**) it. The result is never proven ([[COGS 14A Lecture 07 Slides.pdf#page=12|S12]]).

### The two hypotheses must be mutually exclusive and together exhaustive

- **Mutually exclusive**: your results must be consistent with either the null or the alternate, and can't support or falsify both. Studying more can't both increase and decrease GPA ([[COGS 14A Lecture 07 Slides.pdf#page=13|S13]]).
- **Together exhaustive**: all results must fit into one of your hypotheses. The null and alternate(s) cover 100% of all possible measured values of the dependent variable ([[COGS 14A Lecture 07 Slides.pdf#page=13|S13]]).

That is why the caffeine pair uses > against ≤ ([[COGS 14A Lecture 07 Slides.pdf#page=11|S11]]): the null and alternate must cover 100% of all possible measured values ([[COGS 14A Lecture 07 Slides.pdf#page=13|S13]]).

> [!example] Worked example: spot the flaw
> A drug study on Alzheimer's patients states H₀ as: memory scores on the new drug < memory scores on a placebo. H₁ states: memory scores on the new drug > memory scores on a placebo ([[COGS 14A Lecture 07 Slides.pdf#page=20|S20]]).
>
> - What is 'memory' here? A theoretical construct. It can't be measured directly, so it must be operationalized as something everyone can observe, here the standardized memory score ([[COGS 14A Lecture 07 Slides.pdf#page=18|S18]], [[COGS 14A Lecture 07 Slides.pdf#page=19|S19]]).
> - What is wrong with the hypotheses? They are not together exhaustive. What if the scores are equal? ([[COGS 14A Lecture 07 Slides.pdf#page=20|S20]], [[COGS 14A Lecture 07 Slides.pdf#page=21|S21]])

> [!warning] Common confusion: failing to reject is not proving
> Failing to reject H₀ does not prove the null is true ([[COGS 14A Lecture 07 Slides.pdf#page=14|S14]]). A single study only concludes that the null was likely or unlikely to explain the (possibly extreme) measurements taken. The null can never be proven, because a new observation could cause us to reject it, and there are infinite ways to reject the null ([[COGS 14A Lecture 07 Slides.pdf#page=14|S14]]).

## Why test the null instead of the research hypothesis?

- The research hypothesis lacks the necessary precision. The null specifies the value of a single number under consideration, for instance a critical value alpha of student GPA a specified distance from the typical average. We don't know in advance what the alternate average should be, so we can't calculate what would be an extreme difference ([[COGS 14A Lecture 07 Slides.pdf#page=17|S17]]).
- Rejecting the null is a stronger decision than failing to reject. Retaining the null is weak, because you merely lack the evidence to reject it. Rejecting is supported by an unlikely (rare) result ([[COGS 14A Lecture 07 Slides.pdf#page=17|S17]]).

## Likely and unlikely measurements

The experimenter manipulates the independent variable to try to change the dependent variable. Whether the result counts as evidence depends on whether the measurements are typical (near the average) or non-typical (far from the average) ([[COGS 14A Lecture 07 Slides.pdf#page=15|S15]]).

**One-tailed test.** If you increase study time but GPA stays the same or decreases (typical values, near the average or lower), studying did not improve GPA. If GPA greatly increases (non-typical values, far from the average), studying does seem to improve GPA ([[COGS 14A Lecture 07 Slides.pdf#page=15|S15]]).

> [!figure] Distribution curve: GPA under a one-tailed test
> A bell-shaped curve over a GPA axis (labels 1.0 to 4.0) with the .95 middle region shaded as likely measurements (GPA for less study time) and the small right tail marked as unlikely measurements (GPA with more study time). A critical value α (alpha) separates the two, and the rare outcomes sit beyond it. ([[COGS 14A Lecture 07 Slides.pdf#page=15|S15]])

**Two-tailed test.** When you are looking for a difference in either direction, such as whether ginseng affects academic performance (GPA), GPA staying the same (typical values) means no effect. GPA that greatly increases or decreases (non-typical values) means an effect ([[COGS 14A Lecture 07 Slides.pdf#page=16|S16]]).

> [!figure] Distribution curve: GPA under a two-tailed test
> A bell-shaped curve with the middle labeled likely measurements (no difference in GPA) and both tails shaded as unlikely measurements (GPA changes with ginseng). Each tail begins at a critical value α/2, and the rare outcomes sit beyond them. ([[COGS 14A Lecture 07 Slides.pdf#page=16|S16]])

| | One-tailed | Two-tailed |
| --- | --- | --- |
| Example | Does studying more increase GPA? | Does ginseng affect GPA? |
| Unlikely region | One tail | Both tails |
| Critical value | α | α/2 in each tail |

([[COGS 14A Lecture 07 Slides.pdf#page=15|S15]], [[COGS 14A Lecture 07 Slides.pdf#page=16|S16]])

## Decisions and decision errors

In any experiment there are two possible states of the world (H₀ is true, or H₁ is true) and two possible decisions ([[COGS 14A Lecture 07 Slides.pdf#page=22|S22]]):

1. Retain H₀: the sample value is not extreme, so there is probably no effect.
2. Reject H₀: the sample value is extreme, so it is probably due to an effect.

The decisions are based on the probability of our measurements (and other factors), so errors are always possible. The two states are mutually exclusive and together exhaustive, with probabilities summing to 1 ([[COGS 14A Lecture 07 Slides.pdf#page=22|S22]]).

| Decision \ Truth | There is no effect (H₀ is true) | There is an effect (H₁ is true) |
| --- | --- | --- |
| Retain H₀ (probably no effect) | Correct! | Incorrect. Type II Error, p = β |
| Reject H₀ (probably some effect) | Incorrect. Type I Error, p = α | Correct! |

([[COGS 14A Lecture 07 Slides.pdf#page=24|S24]])

The correct decision when there is an effect (reject H₀ when H₁ is true) is the primary objective in most experiments ([[COGS 14A Lecture 07 Slides.pdf#page=29|S29]]).

> [!definition] Type I Error (false alarm, false positive)
> The error of deciding to reject the null hypothesis when it actually is true in the population: no effect is present, yet the decision says a real effect exists. Its probability is p = α, the false alarm rate, which the experimenter chooses ([[COGS 14A Lecture 07 Slides.pdf#page=25|S25]]). The experimenter decides how rare a measurement must be: 5% of the time? 1%? If the null is true, we will be wrong p = α by chance alone ([[COGS 14A Lecture 07 Slides.pdf#page=25|S25]]).

> [!definition] Type II Error (miss, false negative)
> The error of deciding to retain the null hypothesis when it is false in the population (the alternate is true): an effect is present, yet the decision doesn't detect it. Its probability is p = β ([[COGS 14A Lecture 07 Slides.pdf#page=26|S26]]).

> [!example] Worked example: which error could you have made?
> You retained the null (decided there is no effect). Which errors are possible? Only a Type II error. If there truly is no effect, you are correct. If there is one, you missed a real effect ([[COGS 14A Lecture 07 Slides.pdf#page=27|S27]], [[COGS 14A Lecture 07 Slides.pdf#page=28|S28]]).

### Why the errors matter

- The goal is to find a real effect from your manipulation. Missing a real effect (Type II) is a bad outcome from an individual experimenter's point of view, though someone else might find it ([[COGS 14A Lecture 07 Slides.pdf#page=30|S30]]).
- A false alarm (Type I) will likely be discovered during replication or in other studies of the same relationships. But false alarms are bad for science as a whole because they lead us in the wrong direction. Rejecting the null is the stronger decision, and these results are much more likely to be published ([[COGS 14A Lecture 07 Slides.pdf#page=30|S30]]).

## Know for the exam

- [ ] Name the four standards of scientific measurement and explain sensitivity with the timing-versus-localization example (fMRI vs. EEG) ([[COGS 14A Lecture 07 Slides.pdf#page=5|S5]], [[COGS 14A Lecture 07 Slides.pdf#page=6|S6]]).
- [ ] Identify which standard an experimental flaw violates, such as an order effect and internal validity ([[COGS 14A Lecture 07 Slides.pdf#page=8|S8]]).
- [ ] Distinguish a research hypothesis from statistical hypotheses ([[COGS 14A Lecture 07 Slides.pdf#page=11|S11]]).
- [ ] State H₀ and H₁ for a research question, and say why they must be mutually exclusive and together exhaustive ([[COGS 14A Lecture 07 Slides.pdf#page=12|S12]], [[COGS 14A Lecture 07 Slides.pdf#page=13|S13]]).
- [ ] Explain why the null can never be proven and why the null is tested rather than the research hypothesis ([[COGS 14A Lecture 07 Slides.pdf#page=14|S14]], [[COGS 14A Lecture 07 Slides.pdf#page=17|S17]]).
- [ ] Tell a one-tailed test from a two-tailed test and say where the critical value falls in each ([[COGS 14A Lecture 07 Slides.pdf#page=15|S15]], [[COGS 14A Lecture 07 Slides.pdf#page=16|S16]]).
- [ ] Fill in the decision table, and define Type I (p = α) and Type II (p = β) errors ([[COGS 14A Lecture 07 Slides.pdf#page=24|S24]], [[COGS 14A Lecture 07 Slides.pdf#page=25|S25]], [[COGS 14A Lecture 07 Slides.pdf#page=26|S26]]).
- [ ] Say which error is possible after retaining, and which after rejecting, the null ([[COGS 14A Lecture 07 Slides.pdf#page=28|S28]]).
- [ ] Explain why each error matters for an individual experimenter and for science as a whole ([[COGS 14A Lecture 07 Slides.pdf#page=30|S30]]).
- [ ] Exam format: a mix of multiple choice, fill-in and short-answer questions, closed note ([[COGS 14A Lecture 07 Slides.pdf#page=3|S3]]).
