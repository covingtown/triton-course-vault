# COGS 14A Lecture 19: Within-groups designs

## What this lecture is about

A controlled experiment can compare conditions by giving each condition its own group of people (between-groups) or by having every participant experience every condition (within-groups, also called within-subjects or dependent measures). Within-groups designs make each participant their own control, which cuts error variability and the number of participants needed ([[COGS 14A Lecture 19 Slides.pdf#page=8|S8]]). They come in two key forms, pretest-posttest and repeated measures ([[COGS 14A Lecture 19 Slides.pdf#page=11|S11]]), and they bring their own problems: demand characteristics and carryover effects ([[COGS 14A Lecture 19 Slides.pdf#page=21|S21]]).

## Starting point: between-groups designs

A controlled between-groups experiment (also called between-subjects or independent-groups) has two requirements ([[COGS 14A Lecture 19 Slides.pdf#page=5|S5]]):

1. The groups being compared must be equivalent before the independent variable is manipulated ([[COGS 14A Lecture 19 Slides.pdf#page=5|S5]]).
2. The design must be free of confounds, as far as practical, because confounds can influence the dependent variable and interfere with interpreting the result ([[COGS 14A Lecture 19 Slides.pdf#page=5|S5]]).

If either requirement fails, you cannot make a valid causal inference between the independent and dependent variables ([[COGS 14A Lecture 19 Slides.pdf#page=5|S5]]). In the example, two samples of 30 students are drawn from a population of 33,792 UCSD undergraduates; each sample gets different levels of the independent variable and no one gets both ([[COGS 14A Lecture 19 Slides.pdf#page=7|S7]]).

| Advantages | Disadvantages |
| --- | --- |
| Each group is exposed to only one level of the independent variable, so causal effects and comparisons are straightforward ([[COGS 14A Lecture 19 Slides.pdf#page=6\|S6]]). | Each condition needs an additional group of participants ([[COGS 14A Lecture 19 Slides.pdf#page=6\|S6]]). |
| Participating in only one condition lessens the chance of attrition ([[COGS 14A Lecture 19 Slides.pdf#page=6\|S6]]). | Demand characteristics may differ for each group ([[COGS 14A Lecture 19 Slides.pdf#page=6\|S6]]). |
| It may be the only option when running participants in several conditions is impractical, such as taking different drugs for a curable disease or a training program with lasting effects ([[COGS 14A Lecture 19 Slides.pdf#page=6\|S6]]). | Keeping the groups independent may lead to different treatment ([[COGS 14A Lecture 19 Slides.pdf#page=6\|S6]]). |
| | The people in the groups may be very different; subject variables (sex, age, motivation level and so on) can vary widely between groups, become nuisance variables and add error variance ([[COGS 14A Lecture 19 Slides.pdf#page=6\|S6]]). |

## Within-groups designs and error variance

In a within-groups design all participants experience all levels of the independent variable, so each participant is their own control. This greatly reduces error variability by removing inherent differences in subject variables (sex, culture, background, age and so on), and it needs fewer participants than a between-groups design, which matters for work with patients or expensive studies ([[COGS 14A Lecture 19 Slides.pdf#page=8|S8]]).

Why this helps comes from how groups are compared. The general question is whether the variability between the groups is larger than the variability within the groups, and sampling error means the groups will almost always differ ([[COGS 14A Lecture 19 Slides.pdf#page=9|S9]]):

$$\frac{Difference\ between\ groups}{Difference\ within\ groups} = \frac{Effect\ of\ independent\ variable + Error}{Error}$$
([[COGS 14A Lecture 19 Slides.pdf#page=9|S9]])

- *Difference between groups*: the gap between the group means, $\bar{X}_1$ and $\bar{X}_2$ ([[COGS 14A Lecture 19 Slides.pdf#page=9|S9]]).
- *Difference within groups*: the variability inside each group ([[COGS 14A Lecture 19 Slides.pdf#page=9|S9]]).
- *Effect of independent variable*: the part of the between-groups difference caused by the manipulation ([[COGS 14A Lecture 19 Slides.pdf#page=9|S9]]).
- *Error*: the remaining variability, also called error variance ([[COGS 14A Lecture 19 Slides.pdf#page=9|S9]]).

Controlled experiments keep the error term as low as possible ([[COGS 14A Lecture 19 Slides.pdf#page=9|S9]]).

As error variance goes down, your chance of detecting a real effect (if one exists) goes up. In a between-groups study, group variances differ simply because of different individuals (sampling error and subject variables). The statistical tests for within-subjects experiments subtract the common variability, even when the distributions do not look very different. Reducing this variability decreases the chance of a Type II error (a "miss"), while the probability of a Type I error due to chance remains at alpha (5%). This makes within-subjects designs very desirable ([[COGS 14A Lecture 19 Slides.pdf#page=10|S10]]).

> [!warning] Common confusion
> Different designs use different statistical tests ([[COGS 14A Lecture 19 Slides.pdf#page=10|S10]]). Lower error in a within-subjects design reduces Type II errors; the Type I error rate stays at alpha ([[COGS 14A Lecture 19 Slides.pdf#page=10|S10]]).

## Two key types of within-groups design

1. **Pretest-posttest design:** participants are tested once before and once after the independent variable is manipulated (one order, one measure) ([[COGS 14A Lecture 19 Slides.pdf#page=11|S11]]).
2. **Repeated-measures design:** more measures are taken from each participant (perhaps even with different recording methods), in any order ([[COGS 14A Lecture 19 Slides.pdf#page=11|S11]]). Most typically it means collecting a measure many times during a single experimental period. It can also include longitudinal designs, which track and measure participants over months or years ([[COGS 14A Lecture 19 Slides.pdf#page=11|S11]]).

### Simple pretest-posttest designs

The participant performs a task (for example an anxiety test) and the dependent measure is collected. A treatment is then applied, which manipulates the independent variable; it is usually something whose effects are lasting, such as training, drug administration or therapy. The participant performs the task again and the second measure is compared with the first. Usually only two measures are taken ([[COGS 14A Lecture 19 Slides.pdf#page=12|S12]]).

```mermaid
flowchart LR
    P["Population: μ = ?, σ = ?"] --> M1["Measure 1"]
    M1 --> T["Treatment"]
    T --> M2["Measure 2"]
```
([[COGS 14A Lecture 19 Slides.pdf#page=12|S12]])

Sample statistics are listed for each measure ([[COGS 14A Lecture 19 Slides.pdf#page=12|S12]]):

| | Measure 1 | Measure 2 |
| --- | --- | --- |
| X1 | 102 | 92 |
| X2 | 109 | 104 |
| X3 | 118 | 98 |
| Xn | 125 | 103 |


This is a common design for therapeutic studies. Each person can be studied in isolation but analyzed with the group. The example tests a reading program on a specific group of people, measuring reading performance with a test before and after treatment ([[COGS 14A Lecture 19 Slides.pdf#page=13|S13]]).

> [!figure] Line graph: standard test scores before and after a 9-week reading program
> Standard test scores are plotted, with a normal-range-of-performance band near the top. Scores are flat in a "Special Ed" period before a shaded 9-week intensive program, then rise steeply to the pretest-to-posttest comparison points circled in red (Pre-Treatment Test, Post-Treatment Test). The point of the figure is a before/after comparison on the same people. ([[COGS 14A Lecture 19 Slides.pdf#page=13|S13]])

### Repeated measures

Participants undergo all conditions (levels) of the independent variable, and this can be done in any order. This is extremely common in Cognitive Science studies. Different stimuli may have different levels of the independent variable, and you collect a measure (for example reaction time) to each stimulus ([[COGS 14A Lecture 19 Slides.pdf#page=14|S14]]).

```mermaid
flowchart LR
    P["Population: μ = ?, σ = ?"] --> PS["Pre-screen"]
    PS --> B1["Block 1: Stimulus 1, Stimulus 2, Stimulus 3 ... Stimulus n"]
    B1 --> MB1["Measure 1, Measure 2, Measure 3 ... Measure n"]
    MB1 --> B2["Block 2: Stimulus 1, Stimulus 2, Stimulus 3 ... Stimulus n"]
    B2 --> MB2["Measure 1, Measure 2, Measure 3 ... Measure n"]
```
([[COGS 14A Lecture 19 Slides.pdf#page=14|S14]])

**Example: the Stroop experiment (1929).** Potential responses to a task often conflict. When this happens you must inhibit one response, which takes time and cognitive resources ([[COGS 14A Lecture 19 Slides.pdf#page=15|S15]]).

- Independent variable: some displayed colors match the text (the word blue in blue); others do not match ([[COGS 14A Lecture 19 Slides.pdf#page=15|S15]]).
- Dependent variable: the time it takes to state the color of the display, not the word ([[COGS 14A Lecture 19 Slides.pdf#page=15|S15]]).
- Hypothesis: mismatching items take longer than matching items ([[COGS 14A Lecture 19 Slides.pdf#page=15|S15]]).
- Confounds listed: the participant is color-blind, has practiced, or English is not their primary language ([[COGS 14A Lecture 19 Slides.pdf#page=15|S15]]).

**Many measures, many conditions.** You can test different levels of (perhaps several) independent variables in the same individual, and take many measures at each level. This allows many comparisons of stimuli in each condition; for example, you could take hundreds of EEG/ERP recordings from the same people experiencing many different conditions (levels) ([[COGS 14A Lecture 19 Slides.pdf#page=16|S16]], [[COGS 14A Lecture 19 Slides.pdf#page=17|S17]]).

> [!figure] Stimulus grid: congruent and incongruent word displays (Kanske & Kotz, 2011)
> A grid with columns for word type (neutral, then positive) and rows for congruent versus incongruent. Neutral words appear as PHASE and positive words as FREEDOM, each shown as three lines of colored text; in congruent cells the lines share a color and in incongruent cells they differ. ([[COGS 14A Lecture 19 Slides.pdf#page=16|S16]], [[COGS 14A Lecture 19 Slides.pdf#page=17|S17]])

> [!figure] Waveform plot: EEG/ERP responses by condition (Kanske & Kotz, 2011)
> Overlaid ERP waveforms for four conditions (congruent positive, congruent neutral, incongruent positive, incongruent neutral), with a shaded window labeled "conflict N200." ([[COGS 14A Lecture 19 Slides.pdf#page=17|S17]])

### Mixed (cross-over) designs

Repeated measures can be combined with between-groups designs. A cross-over repeated measures design, or **mixed design**, includes a between-groups comparison ([[COGS 14A Lecture 19 Slides.pdf#page=18|S18]]). In the caffeine example, participants are randomly assigned to one of two orders, one group getting decaf (Level 1) then caffeine (Level 2) and the other getting caffeine (Level 2) then decaf (Level 1), with a measure after each level ([[COGS 14A Lecture 19 Slides.pdf#page=18|S18]]).

```mermaid
flowchart LR
    P["Population: μ = ?, σ = ?"] --> R["Random assignment"]
    R --> A1["Level 1 (decaf)"]
    A1 --> AM1["Measure 1"]
    AM1 --> A2["Level 2 (caffeine)"]
    A2 --> AM2["Measure 2"]
    R --> B2["Level 2 (caffeine)"]
    B2 --> BM2["Measure 2"]
    BM2 --> B1["Level 1 (decaf)"]
    B1 --> BM1["Measure 1"]
```
([[COGS 14A Lecture 19 Slides.pdf#page=18|S18]])

Why you might do this is left unanswered; red crossing arrows join the two rows ([[COGS 14A Lecture 19 Slides.pdf#page=18|S18]]).

## Choosing a design: the strep throat check

A pharmaceutical company wants to run clinical trials of a new antibiotic for strep throat, compared with an older drug currently in use. Which design is likely good: between-groups, within-group pretest/posttest, or within-group repeated measures? ([[COGS 14A Lecture 19 Slides.pdf#page=19|S19]])

If the person is cured by the new drug, can you administer the older drug? ([[COGS 14A Lecture 19 Slides.pdf#page=19|S19]]) The answer is A, between-groups: you would probably need different groups that each take only one drug ([[COGS 14A Lecture 19 Slides.pdf#page=20|S20]]). This matches the between-groups advantage that it may be the only option when a treatment cures or has lasting effects ([[COGS 14A Lecture 19 Slides.pdf#page=6|S6]]).

## Problems with within-groups designs

Participants go through all values of the independent variable, so they are exposed to more information over a longer period than in a between-groups design. This can lead to several problems ([[COGS 14A Lecture 19 Slides.pdf#page=21|S21]]).

**Demand characteristics.** Repeated exposure to the stimuli gives participants more opportunities to "figure out" the experiment, which may lead them to change their behavior to please (or thwart) the experimenter. To limit this, use filler trials (or "standards") to distract participants and keep them from working out what is happening, or give a complicated task and measure only the data of interest ([[COGS 14A Lecture 19 Slides.pdf#page=22|S22]]).

**Carryover effects (also called order effects)** ([[COGS 14A Lecture 19 Slides.pdf#page=23|S23]]):

- *Practice effects:* the more you perform a task, the better you get at it, so early trials (or blocks) may be worse than later ones, especially on hard tasks. Example: the flanker task gets easier over time ([[COGS 14A Lecture 19 Slides.pdf#page=23|S23]]).
- *Fatigue effects:* on a boring task, participants may lose attention and get progressively worse ([[COGS 14A Lecture 19 Slides.pdf#page=23|S23]]).

The agenda also lists counterbalancing, pre-experiments and quasi-experiments ([[COGS 14A Lecture 19 Slides.pdf#page=4|S4]]).

## Know for the exam

- [ ] Name the two requirements of a controlled between-groups experiment and say what happens to causal inference if they are not met ([[COGS 14A Lecture 19 Slides.pdf#page=5|S5]]).
- [ ] List the advantages and disadvantages of between-groups designs ([[COGS 14A Lecture 19 Slides.pdf#page=6|S6]]).
- [ ] Define a within-groups design and explain why each participant acts as their own control, why error variability falls and why fewer participants are needed ([[COGS 14A Lecture 19 Slides.pdf#page=8|S8]]).
- [ ] Explain why lower error variance raises the chance of detecting a real effect, lowers Type II errors and leaves Type I at alpha ([[COGS 14A Lecture 19 Slides.pdf#page=10|S10]]).
- [ ] Distinguish pretest-posttest from repeated-measures designs, with an example of each ([[COGS 14A Lecture 19 Slides.pdf#page=11|S11]], [[COGS 14A Lecture 19 Slides.pdf#page=12|S12]], [[COGS 14A Lecture 19 Slides.pdf#page=14|S14]]).
- [ ] Describe a mixed (cross-over) design ([[COGS 14A Lecture 19 Slides.pdf#page=18|S18]]).
- [ ] Pick a design for a scenario such as the strep throat trial and justify it ([[COGS 14A Lecture 19 Slides.pdf#page=20|S20]]).
- [ ] Describe demand characteristics and two ways to limit them ([[COGS 14A Lecture 19 Slides.pdf#page=22|S22]]).
- [ ] Distinguish practice effects from fatigue effects ([[COGS 14A Lecture 19 Slides.pdf#page=23|S23]]).
