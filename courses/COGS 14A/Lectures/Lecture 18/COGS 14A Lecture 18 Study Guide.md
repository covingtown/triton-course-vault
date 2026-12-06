# COGS 14A Lecture 18: Between-groups designs

## What this lecture is about

A between-groups experiment puts different people in different conditions, so the comparison is only valid if two things hold: the groups are equivalent before the independent variable is manipulated, and the design is free of confounds ([[COGS 14A Lecture 18 Slides.pdf#page=5|S5]]). The running caffeine and typing example runs through both requirements. First comes how to recruit and assign participants to get equivalent groups. Then come the extraneous variables that can still confound the result: experimenter bias, demand characteristics, unequal treatment, instrumentation effects, attrition and an insensitive dependent measure. If both of these requirements are not met, you cannot make a valid causal inference ([[COGS 14A Lecture 18 Slides.pdf#page=5|S5]]).

## The running example

Participants are split into two groups with different treatments, and no one can be in both. The independent variable is caffeine or no caffeine. The dependent measures are response time (words per minute) and accuracy (number of errors). The population of interest is young, working-age people ([[COGS 14A Lecture 18 Slides.pdf#page=4|S4]]). The first design question is how to recruit participants and form the control and treatment groups ([[COGS 14A Lecture 18 Slides.pdf#page=4|S4]]).

## Creating equivalent groups

Forming equivalent groups takes two steps: sampling people from the population, then assigning them to conditions ([[COGS 14A Lecture 18 Slides.pdf#page=4|S4]], [[COGS 14A Lecture 18 Slides.pdf#page=10|S10]]).

### Step 1: sampling from the population

**Random selection.** Ideally you draw a random sample from the population, so every member is equally likely to end up in each condition or sample and any variability in the population is equally represented in both groups ([[COGS 14A Lecture 18 Slides.pdf#page=6|S6]]).

> [!definition] Sampling bias
> Sampling bias is the degree to which your recruitment of participants causes your sample to be unrepresentative of the population of interest ([[COGS 14A Lecture 18 Slides.pdf#page=17|S17]]). For example, computer programmers may be faster typists, so recruiting them would not represent the population as a whole. This can affect the experiment's external validity ([[COGS 14A Lecture 18 Slides.pdf#page=6|S6]]).

> [!definition] Sampling error
> Sampling error is the mismatch between sample statistics and the population parameters they estimate. It arises from the inherent variability in the population, and it also ensures that sample statistics will not match each other exactly except by chance ([[COGS 14A Lecture 18 Slides.pdf#page=17|S17]]). Sampling error is always present, no matter how random or representative the sampling ([[COGS 14A Lecture 18 Slides.pdf#page=6|S6]], [[COGS 14A Lecture 18 Slides.pdf#page=14|S14]]).

**Pre-screening.** Sometimes participants are screened on an important characteristic. In the example, everyone must type between 25 and 60 wpm, and people on medication that may affect motor skills (epilepsy, ADHD, anxiety or depression medications, etc.) are excluded. The goal is a more uniform sample with fewer extraneous variables. The cost is that you limit ecological validity as you exclude more people or characteristics ([[COGS 14A Lecture 18 Slides.pdf#page=9|S9]]). The example population is 35,442 undergrads at UCSD ([[COGS 14A Lecture 18 Slides.pdf#page=9|S9]]).

### Choosing a measure of center for the typing data

> [!figure] Histogram: distribution of all typing speed scores
> A histogram of typing speed (words per minute in a 5 minute timed writing) against the number of people. Its printed header reads n = 3475, Mean = 40, Median = 38, Mode = 31. A tail of fewer people stretches out to the right. ([[COGS 14A Lecture 18 Slides.pdf#page=7|S7]])

The best measure of central tendency for this distribution is the median. The distribution has a positive skew, so the mean is pulled to the right by extreme values ([[COGS 14A Lecture 18 Slides.pdf#page=8|S8]]). The printed mean (40) sits above the median (38) in the figure ([[COGS 14A Lecture 18 Slides.pdf#page=7|S7]]).

### Step 2: assigning participants to groups

Once participants are sampled, they have to be assigned to the experimental and control groups. There are two main ways, and a third that applies to observational studies ([[COGS 14A Lecture 18 Slides.pdf#page=10|S10]]).

1. **Random assignment.**
2. **Matching on some important characteristic**, for example making sure groups are matched for typing speed and caffeine intake ([[COGS 14A Lecture 18 Slides.pdf#page=10|S10]]).
3. **Sorting by a subject variable.** This is done in an observational study when the subject variable is an additional between-group (predictor) variable that can't be assigned as above. By definition these groups are not equivalent, but they would be similar aside from the subject variable. Examples are dividing groups by sex or age ([[COGS 14A Lecture 18 Slides.pdf#page=10|S10]]).

**Random assignment.** If assignment is random, the population's variability is equivalently represented in all experimental groups, except for variability due to sampling error ([[COGS 14A Lecture 18 Slides.pdf#page=11|S11]]).

> [!definition] Selection bias
> Selection bias occurs during assignment of participants to conditions, when either the experimenter or the participant selects the condition in a way that creates a confound ([[COGS 14A Lecture 18 Slides.pdf#page=17|S17]]). A researcher's non-random assignment can create systematic differences between groups, such as one group being more or less variable than another. It also happens if a participant picks their own group, as in drug vs. placebo. Large sample sizes help smooth out the effects of some non-random assignment ([[COGS 14A Lecture 18 Slides.pdf#page=11|S11]]).

**Matching assignment.** If you need to be certain that two groups are equivalent on some variable (for example wpm), you pre-test participants and then assign matching pairs, such as those with near-equal typing speeds, to different groups. This can ensure that your groups are equivalent on the variable most important to the experiment, and it is especially useful with small samples ([[COGS 14A Lecture 18 Slides.pdf#page=12|S12]]).

> [!warning] Common confusion
> Sampling bias, selection bias and sampling error are three different things. Sampling bias concerns the original sampling from the target population. Selection bias concerns non-random assignment that creates systematic group differences before the manipulation ([[COGS 14A Lecture 18 Slides.pdf#page=16|S16]]). Sampling error is just the natural variability in the population, and it is always present ([[COGS 14A Lecture 18 Slides.pdf#page=14|S14]]). Random assignment is what avoids selection bias ([[COGS 14A Lecture 18 Slides.pdf#page=16|S16]]). Do not confuse sampling bias with selection bias ([[COGS 14A Lecture 18 Slides.pdf#page=17|S17]]).

### Vocabulary for review

| Term | Meaning |
| --- | --- |
| Sampling error | The mismatch between sample statistics and the population parameters they estimate, due to inherent variability in the population ([[COGS 14A Lecture 18 Slides.pdf#page=17\|S17]]). |
| Sampling bias | The degree to which recruitment makes the sample unrepresentative of the population of interest ([[COGS 14A Lecture 18 Slides.pdf#page=17\|S17]]). |
| Selection bias | Arises when assignment to conditions, by the experimenter or the participant, creates a confound ([[COGS 14A Lecture 18 Slides.pdf#page=17\|S17]]). |
| Nuisance variables | Any extraneous variable that increases variability within your groups, increasing the chance of Type II errors ([[COGS 14A Lecture 18 Slides.pdf#page=17\|S17]]). |
| Confound | Any extraneous variable that provides an alternative explanation for the observed effect, most associated with Type I errors ([[COGS 14A Lecture 18 Slides.pdf#page=17\|S17]]). |

## Comparing groups: between versus within variability

The general question is whether the variability between the groups is larger than the variability within the groups. Sampling error ensures the groups will almost always differ ([[COGS 14A Lecture 18 Slides.pdf#page=18|S18]]). The ratio is written as ([[COGS 14A Lecture 18 Slides.pdf#page=18|S18]]):

$$\frac{Difference\ between\ groups}{Difference\ within\ groups} = \frac{Effect\ of\ independent\ variable + Error}{Error}$$ ([[COGS 14A Lecture 18 Slides.pdf#page=18|S18]])

Here the numerator is the difference between groups, which is the effect of the independent variable plus error. The denominator is the difference within groups, which is error alone. Error includes sampling error, measurement error, nuisance variables and other factors ([[COGS 14A Lecture 18 Slides.pdf#page=18|S18]]).

> [!figure] Distribution curves: two groups with wide versus narrow spread
> Two pairs of overlapping bell curves, each marked with the group means $\bar{X}_2$ and $\bar{X}_1$. In the left pair the curves are wide and overlap heavily. In the right pair the curves are narrow and overlap much less, with the means in similar positions. ([[COGS 14A Lecture 18 Slides.pdf#page=18|S18]])

This is why nuisance variables matter: they inflate within-group variability and increase the chance of Type II errors ([[COGS 14A Lecture 18 Slides.pdf#page=17|S17]]).

## Controlling extraneous variables

With roughly equivalent groups in hand, the remaining job is to ensure no other extraneous variable confounds the results. Two questions guide this: is the design internally valid, meaning it tests the hypothesis you think it tests, and is the measurement technique valid, meaning it measures what you think it measures ([[COGS 14A Lecture 18 Slides.pdf#page=19|S19]]).

### Experimenter bias

> [!definition] Experimenter bias
> The researcher's expectations or interests may affect how the experimenter interprets behavior, which influences measurement of the dependent variable ([[COGS 14A Lecture 18 Slides.pdf#page=20|S20]]).

In the caffeine study, the experimenter might unconsciously interpret people in the caffeine condition as more accurate and ignore some types of errors to fit performance expectations. This is slightly different from an experimenter effect, which changes the behavior of the participant ([[COGS 14A Lecture 18 Slides.pdf#page=20|S20]]). In extreme cases it can lead to suppression of data, which is scientific misconduct. That is intentional and not merely a bias ([[COGS 14A Lecture 18 Slides.pdf#page=21|S21]]).

### Demand characteristics

> [!definition] Demand characteristics
> The participant picks up a cue that leads them to perform differently, changing the outcome of the dependent variable ([[COGS 14A Lecture 18 Slides.pdf#page=22|S22]]).

Participants may figure out how they are supposed to behave. The decaffeinated group may move slower if they get a clue about which condition they are in. A participant may choose to be a good-participant or a negative-participant ([[COGS 14A Lecture 18 Slides.pdf#page=22|S22]]).

### Controlling both: blinding

Blinded designs address both problems. A single-blind procedure addresses one of them, and a double-blind procedure helps control both ([[COGS 14A Lecture 18 Slides.pdf#page=24|S24]]).

- **Single-blind:** either the participant or the experimenter does not know which condition they are in ([[COGS 14A Lecture 18 Slides.pdf#page=25|S25]]).
- **Double-blind:** neither the participant nor the experimenter knows the experimental conditions. This limits any systematic bias in behavior or treatment ([[COGS 14A Lecture 18 Slides.pdf#page=25|S25]]).

No control measure is perfect ([[COGS 14A Lecture 18 Slides.pdf#page=25|S25]]).

### Different treatment of groups

The two groups must go through the same experimental procedure (protocol) for a valid comparison. Instructions, setting, task and other factors must match. If some different treatment covaries with the independent variable, it can introduce a confound ([[COGS 14A Lecture 18 Slides.pdf#page=26|S26]]). For example, if the caffeine group goes to a quiet room with better computers, they may get a systematic advantage. Different experimenters working with different groups might also affect performance differentially ([[COGS 14A Lecture 18 Slides.pdf#page=26|S26]]).

### Instrumentation effects

> [!definition] Instrumentation effect
> The instrument used to record the dependent variable changes in accuracy or sensitivity over time ([[COGS 14A Lecture 18 Slides.pdf#page=27|S27]]).

Examples:

- Reaction time software may introduce slight variations in how time is recorded, or an update may change measurements ([[COGS 14A Lecture 18 Slides.pdf#page=27|S27]]).
- Monitor performance may change as it warms up over time or as it ages ([[COGS 14A Lecture 18 Slides.pdf#page=27|S27]]).
- Some instruments need re-calibration or they become inaccurate ([[COGS 14A Lecture 18 Slides.pdf#page=27|S27]]).
- Machines break down ([[COGS 14A Lecture 18 Slides.pdf#page=27|S27]]).

In all cases the dependent variable measurements may be affected ([[COGS 14A Lecture 18 Slides.pdf#page=27|S27]]).

### Participant attrition

People can leave experiments in progress for a variety of reasons ([[COGS 14A Lecture 18 Slides.pdf#page=28|S28]]). The kind of attrition determines whether it matters:

| Type | Why people leave | Example |
| --- | --- | --- |
| Non-systematic | Reasons unrelated to the study (sick, exam, etc.); equally likely in each group | Illness, an exam ([[COGS 14A Lecture 18 Slides.pdf#page=28\|S28]]) |
| Systematic | Reasons related to a specific condition | The task is difficult or boring without caffeine, or people need to leave to use the restroom after caffeine; perhaps only strongly motivated people finish one condition ([[COGS 14A Lecture 18 Slides.pdf#page=28\|S28]]) |

([[COGS 14A Lecture 18 Slides.pdf#page=28|S28]])

### Sensitivity of the dependent variable

Error variance, the sum of all random fluctuations in values, is always present. The dependent variable must therefore be sensitive enough to changes in the independent variable. Wpm may not detect small performance improvements, so keystrokes per second might be better. Less sensitivity leads to Type II errors ([[COGS 14A Lecture 18 Slides.pdf#page=29|S29]]).

> [!definition] Ceiling and floor effects
> If a measure's sensitivity can't capture the range of your values, you may be unable to determine the effect of your independent variable. If all scores are near the top of the measurement scale, it is a **ceiling effect**. For example, accuracy as percentage correct with nearly everyone at 100% hides any difference your manipulation may cause. If all scores are near the bottom of the scale, it is a **floor effect** ([[COGS 14A Lecture 18 Slides.pdf#page=30|S30]]).

## Know for the exam

- [ ] State the two requirements of a controlled between-groups experiment and what happens if they are not met ([[COGS 14A Lecture 18 Slides.pdf#page=5|S5]]).
- [ ] Distinguish sampling error, sampling bias, selection bias, nuisance variables and confounds ([[COGS 14A Lecture 18 Slides.pdf#page=17|S17]]).
- [ ] Explain why random assignment avoids selection bias and why sampling error is always present ([[COGS 14A Lecture 18 Slides.pdf#page=16|S16]], [[COGS 14A Lecture 18 Slides.pdf#page=14|S14]]).
- [ ] Compare random assignment with matching, and say when matching helps most ([[COGS 14A Lecture 18 Slides.pdf#page=12|S12]]).
- [ ] Explain what pre-screening buys and what it costs ([[COGS 14A Lecture 18 Slides.pdf#page=9|S9]]).
- [ ] Choose the median for a positively skewed distribution and say why ([[COGS 14A Lecture 18 Slides.pdf#page=8|S8]]).
- [ ] Describe the between versus within variability ratio and what counts as error ([[COGS 14A Lecture 18 Slides.pdf#page=18|S18]]).
- [ ] Define experimenter bias and demand characteristics, and explain single-blind versus double-blind designs ([[COGS 14A Lecture 18 Slides.pdf#page=25|S25]]).
- [ ] Recognize different treatment of groups, instrumentation effects, and systematic versus non-systematic attrition ([[COGS 14A Lecture 18 Slides.pdf#page=26|S26]], [[COGS 14A Lecture 18 Slides.pdf#page=27|S27]], [[COGS 14A Lecture 18 Slides.pdf#page=28|S28]]).
- [ ] Explain why a measure's sensitivity matters and define ceiling and floor effects ([[COGS 14A Lecture 18 Slides.pdf#page=29|S29]], [[COGS 14A Lecture 18 Slides.pdf#page=30|S30]]).
