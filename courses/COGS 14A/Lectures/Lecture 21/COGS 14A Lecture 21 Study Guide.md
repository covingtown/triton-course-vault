# COGS 14A Lecture 21: Finishing Quasi-experiments; Factorial designs

## What this lecture is about

Quasi-experiments gather useful data without random assignment, so each one is open to specific threats to internal validity, and each threat is best handled by a particular design ([[COGS 14A Lecture 21 Slides.pdf#page=5|S5]]). The second half moves from one independent variable to several. A factorial design manipulates two or more independent variables at once, and it lets you ask about main effects of each variable and about their interaction ([[COGS 14A Lecture 21 Slides.pdf#page=19|S19]], [[COGS 14A Lecture 21 Slides.pdf#page=25|S25]]). A running example crosses caffeine with sleep deprivation and measures reaction time in a visual search task ([[COGS 14A Lecture 21 Slides.pdf#page=22|S22]]).

## Quasi-experiments: why use a weaker design

Quasi-experimental designs have a control group or multiple measures (or both). They are stronger than pre-experimental designs but give weaker causal explanations than true experiments, because participants are not randomly assigned ([[COGS 14A Lecture 21 Slides.pdf#page=5|S5]]).

You choose a non-equivalent control group design when you have a valid non-equivalent control group but it is impractical (for example, expensive) to measure your sample many times, so a time series is out ([[COGS 14A Lecture 21 Slides.pdf#page=6|S6]]).

The three quasi-experimental designs:

| Type of quasi-experimental design | Characteristics |
| --- | --- |
| Nonequivalent-control-group design | Compares two comparable but not randomly assigned groups of participants before and after treatment |
| Time-series design | Observes one group several times before and several times after treatment |
| Multiple time-series design | Observes two nonequivalent groups several times before and several times after treatment |

([[COGS 14A Lecture 21 Slides.pdf#page=7|S7]])

> [!warning] Common confusion
> Measuring once before and once after, with no control group, is not a quasi-experiment. That is a pre-experiment: there is no control group and no multiple measures. The unemployment-before-and-after-a-stimulus example is a pre-experimental design ([[COGS 14A Lecture 21 Slides.pdf#page=9|S9]]).

## Threats to internal validity and what controls them

Each threat comes with the design choices that help.

**History effects.** The dependent variable changes for a reason unrelated to the study. In the nutrition-study example, parenting strategies improve and infant mortality falls at roughly the same time. A time-series design, single or multiple, helps control for this ([[COGS 14A Lecture 21 Slides.pdf#page=10|S10]]).

**Maturation effects.** The dependent variable changes for reasons internal to the person (do school lunch programs make children heavier?). Use a similar but non-equivalent control group (non-equivalent because it is not randomized), or a time-series design, and watch for a change in the series ([[COGS 14A Lecture 21 Slides.pdf#page=10|S10]]).

**Testing effects.** The process of being tested changes you. The same remedies apply: a similar non-equivalent control group or a time-series design ([[COGS 14A Lecture 21 Slides.pdf#page=11|S11]]).

**Subject attrition (mortality).** Subjects systematically quit because of something in the study, for example not liking the nutrition program. There is no solution, since you are not assigning people to groups; you have to watch for it ([[COGS 14A Lecture 21 Slides.pdf#page=11|S11]]).

**Selection bias.** Participants in the comparison groups are assigned in a non-random fashion. Try a time-series design, which is difficult in "natural experiments" where the independent variable was a tumor, stroke or other unplanned event. Or try a matched, non-equivalent control group (still no random assignment) ([[COGS 14A Lecture 21 Slides.pdf#page=12|S12]]).

**Interaction of selection bias with other confounds.** In a non-equivalent control group design, one group may be more affected by a confound than the other (for example, better parenting strategies really help the people using the pre-natal nutrition program). A multiple time-series design may help ([[COGS 14A Lecture 21 Slides.pdf#page=12|S12]]).

**Regression toward the mean.** Participant scores may be extreme at first and regress toward the mean on a second measurement. Use a time-series design so extreme scores average out, a multiple time-series design, or a matched non-equivalent control group ([[COGS 14A Lecture 21 Slides.pdf#page=13|S13]]).

In the summary table, maturation and testing list the nonequivalent-control-group design or multiple time-series design, and the interaction of selection with other threats lists the time-series design ([[COGS 14A Lecture 21 Slides.pdf#page=14|S14]]).

| Threat to internal validity | Quasi-experimental design that may control it |
| --- | --- |
| History effects | Time-series design, multiple time-series design |
| Maturation effects | Nonequivalent-control-group design, multiple time-series design |
| Testing effects | Nonequivalent-control-group design, multiple time-series design |
| Subject mortality | No control; researcher must watch for this confound |
| Selection bias | Time-series design |
| Interaction of selection with other threats to internal validity | Time-series design |

([[COGS 14A Lecture 21 Slides.pdf#page=14|S14]])

## From two groups to many: the ANOVA

Comparing groups asks whether the variability between groups is larger than the variability within groups. Sampling error ensures the groups will (almost) always be different. For two samples (a two-tailed test) the hypotheses are $H_0: \mu_1 = \mu_2$ and $H_1: \mu_1 \neq \mu_2$, where $\mu_1$ and $\mu_2$ are the two population means ([[COGS 14A Lecture 21 Slides.pdf#page=17|S17]]; [[COGS 14A Lecture 21 Slides.pdf#page=15|S15]]).

Student's t-test asks whether the means of two samples are significantly different. Fisher's F test, also called an ANOVA, compares more than two samples, for example three levels of a single drug: 0 mg, 25 mg and 50 mg. It can also examine the effects of multiple independent variables on a single dependent variable ([[COGS 14A Lecture 21 Slides.pdf#page=16|S16]]).

A single independent variable is also called a factor. With several levels of one factor, you look for a difference in at least one of the means. The null is $H_0: \mu_1 = \mu_2 = \mu_3 = \mu_n$ and the alternative is $H_1$: the null is false. If between-group variability exceeds within-group variability, $H_0$ is suspect. One independent variable means a one-factor ANOVA ([[COGS 14A Lecture 21 Slides.pdf#page=17|S17]]).

A one-factor (one-way) ANOVA examines many levels of one independent variable within one experiment. It can be between-subjects or within-subjects, and is commonly within. The flanker-style example has $H_0: \mu_{neutral} = \mu_{positive} = \mu_{negative}$ ([[COGS 14A Lecture 21 Slides.pdf#page=18|S18]]).

## Factorial designs

> [!definition]
> A **factorial design** simultaneously examines the effects of 2 or more independent variables (factors) on a dependent variable (for example, reaction time) ([[COGS 14A Lecture 21 Slides.pdf#page=19|S19]]).

The notation tells you how many independent variables there are and how many levels each has (the values). An A x B design has two independent variables, and an A x B x C design has three ([[COGS 14A Lecture 21 Slides.pdf#page=19|S19]]).

- A 2 x 2 design: 2 sexes (M, F) x 2 drug conditions (placebo, 25 mg).
- A 2 x 3 design: 2 sexes (M, F) x 3 drug conditions (placebo, 25 mg, 50 mg).

([[COGS 14A Lecture 21 Slides.pdf#page=20|S20]])

The flanker task manipulated two independent variables, congruency (color same or not) and affect (neutral or positive). That is a 2 x 2 design. Adding a "negative" condition makes it 2 x 3: it adds a level, not a new independent variable ([[COGS 14A Lecture 21 Slides.pdf#page=21|S21]]).

> [!figure] Grid of word-stimulus screens: congruency by affect
> Rows are congruent and incongruent; columns are neutral (PHASE), positive (FREEDOM) and negative (DISEASE). Each cell shows three words stacked, in congruent rows all in one color and in incongruent rows with the middle word in a different color. The negative column is the added level. ([[COGS 14A Lecture 21 Slides.pdf#page=21|S21]])

## The 2 x 2 example: caffeine and sleep deprivation

The example asks what effect a stimulant (caffeine vs. no caffeine) has on visual feature search speed in sleep-deprived and non-sleep-deprived conditions ([[COGS 14A Lecture 21 Slides.pdf#page=22|S22]]). The dependent variable is reaction time. Sleep and caffeine levels are the independent variables ([[COGS 14A Lecture 21 Slides.pdf#page=24|S24]]).

> [!warning] Common confusion
> The amounts of sleep and caffeine are what you manipulate, so they are independent variables. The time to find the target is what you measure, so it is the dependent variable ([[COGS 14A Lecture 21 Slides.pdf#page=24|S24]]).

### Possible results

Four outcomes are possible:

1. A significant difference between caffeine and no caffeine times.
2. A significant difference between sleep-deprived and not sleep-deprived times.
3. Caffeine affects search times differently in one sleep condition than the other.
4. No differences between any conditions (a null result).

Outcomes 1 and 2 are **main effects** of the independent variables. Outcome 3 is an **interaction effect** between caffeine and sleep ([[COGS 14A Lecture 21 Slides.pdf#page=25|S25]]).

### Hypotheses

In terms of reaction times, rows are caffeine and columns are sleep deprivation:

1. $H_0: \mu_1 = \mu_2$ (no main effect due to caffeine: rows). ([[COGS 14A Lecture 21 Slides.pdf#page=26|S26]])
2. $H_0: \mu_1 = \mu_2$ (no main effect due to sleep deprivation: columns). ([[COGS 14A Lecture 21 Slides.pdf#page=26|S26]])
3. $H_0$: There is no interaction (of caffeine and sleep deprivation). ([[COGS 14A Lecture 21 Slides.pdf#page=26|S26]])
4. $H_1$: The null is false. (This applies to all null hypotheses.) ([[COGS 14A Lecture 21 Slides.pdf#page=26|S26]])

Here $\mu_1$ and $\mu_2$ are the population means ([[COGS 14A Lecture 21 Slides.pdf#page=17|S17]]).

### Reading a table of cell patterns

Look down the rows and across the columns. In this pattern, the caffeine row and the no-caffeine row are the same in each column, and the sleep-deprived column is slower than the no-sleep-deprivation column:

| | Sleep deprived | No sleep deprivation |
| --- | --- | --- |
| Caffeine | slower | faster |
| No caffeine | slower | faster |

This is a main effect of sleep deprivation only ([[COGS 14A Lecture 21 Slides.pdf#page=28|S28]], [[COGS 14A Lecture 21 Slides.pdf#page=29|S29]]).

Two more patterns:

| | Sleep deprived | No sleep deprivation |
| --- | --- | --- |
| Caffeine | faster | faster |
| No caffeine | slower | slower |

A main effect of caffeine ([[COGS 14A Lecture 21 Slides.pdf#page=30|S30]]).

| | Sleep deprived | No sleep deprivation |
| --- | --- | --- |
| Caffeine | faster | slower |
| No caffeine | faster | slower |

A main effect of sleep deprivation, just not the expected direction ([[COGS 14A Lecture 21 Slides.pdf#page=31|S31]]).

### Cells and marginal means

Reaction times (in milliseconds) in the feature search task. Each cell holds a value of the dependent variable that may be affected by both independent variables. The mean of the cells in each row or column summarizes the effect at one level of one independent variable, averaged over the two levels of the other ([[COGS 14A Lecture 21 Slides.pdf#page=32|S32]]).

| | Sleep deprived | No sleep deprivation | Marginal Means |
| --- | --- | --- | --- |
| Caffeine | 1001 | 921 | 961 |
| No caffeine | 1017 | 1005 | 1011 |
| Marginal Means | 1009 | 963 | |

([[COGS 14A Lecture 21 Slides.pdf#page=33|S33]])

To find effects, compare the column marginal means (main effect of sleep), the row marginal means (main effect of caffeine), and the treatment combination means (interactions) ([[COGS 14A Lecture 21 Slides.pdf#page=33|S33]]).

### Graphing cell means

1. The dependent variable always goes on the y-axis.
2. The independent variable with the most levels goes on the x-axis.
3. Cell means for the second independent variable are plotted and connected with lines (for continuous data).

Parallel lines indicate no interaction. To find main effects, average the two levels (for example caffeine and no caffeine) and see whether they differ, that is, compare marginal means ([[COGS 14A Lecture 21 Slides.pdf#page=34|S34]]).

> [!figure] Line graph: reaction time by sleep condition for caffeine and no caffeine
> The x-axis has sleep deprived and no sleep deprivation; the y-axis is unlabeled and does not start at zero (a note on the graph says so). The caffeine line falls steeply from sleep deprived to no sleep deprivation, while the no-caffeine line falls only slightly, so the lines are not parallel. ([[COGS 14A Lecture 21 Slides.pdf#page=34|S34]])

### Interpreting graphs

Three practice graphs show how the picture maps onto effects.

- Both lines run in parallel with the lines almost on top of each other: no interaction, with differences by group but not by level. This is one main effect ([[COGS 14A Lecture 21 Slides.pdf#page=36|S36]]).
- Both lines run in parallel but at different heights: two main effects, with no interaction. One independent variable is not influencing the other ([[COGS 14A Lecture 21 Slides.pdf#page=38|S38]]).
- The lines diverge, with one nearly flat and the other rising: two main effects and one interaction. The interaction may be driving the main effects here ([[COGS 14A Lecture 21 Slides.pdf#page=40|S40]]).

> [!figure] Line graphs: three practice patterns for a 2 x 2 design
> Each graph has group 1 and group 2 on the x-axis and level one and level two as two lines, with a y-axis from 0 to 80. In the first, the lines nearly overlap and rise together. In the second, the lines are parallel and separated. In the third, one line stays nearly flat while the other rises. ([[COGS 14A Lecture 21 Slides.pdf#page=35|S35]], [[COGS 14A Lecture 21 Slides.pdf#page=37|S37]], [[COGS 14A Lecture 21 Slides.pdf#page=39|S39]])

## The 2 x 3 design

More levels of an independent variable allow more comparisons. Here there are two independent variables, one with three levels. These can be between- or within-subjects designs ([[COGS 14A Lecture 21 Slides.pdf#page=41|S41]]).

| | Heavy sleep deprivation | Mild sleep deprivation | No sleep deprivation |
| --- | --- | --- | --- |
| Caffeine | 1221 | 1001 | 921 |
| No caffeine | 1535 | 1017 | 1005 |

([[COGS 14A Lecture 21 Slides.pdf#page=41|S41]])

The statistical hypotheses, in terms of reaction times:

- $H_0: \mu_1 = \mu_2 = \mu_3$ (no main effect due to columns: sleep deprivation). ([[COGS 14A Lecture 21 Slides.pdf#page=42|S42]])
- $H_0: \mu_1 = \mu_2$ (no main effect due to rows: caffeine). ([[COGS 14A Lecture 21 Slides.pdf#page=42|S42]])
- $H_0$: There is no interaction. ([[COGS 14A Lecture 21 Slides.pdf#page=42|S42]])
- $H_1$: The null is false. (This applies to all null hypotheses.) ([[COGS 14A Lecture 21 Slides.pdf#page=42|S42]])

The F ratios, each over the same denominator:

$$F_{column} = \frac{\text{Between columns}}{\text{Within cells}} \qquad F_{row} = \frac{\text{Between rows}}{\text{Within cells}} \qquad F_{interaction} = \frac{\text{Interaction}}{\text{Within cells}}$$
([[COGS 14A Lecture 21 Slides.pdf#page=42|S42]])

The three ratios share the same denominator, within cells ([[COGS 14A Lecture 21 Slides.pdf#page=42|S42]]).

A single two-way ANOVA gives 3 F tests. The equivalent number of 2-group experiments would use 9 t-tests. The question "Why not run multiple t-tests?" is posed with no answer given ([[COGS 14A Lecture 21 Slides.pdf#page=42|S42]]).

The design examines 6 experimental groups at once, replacing 9 individual 2-group experiments. However, an ANOVA by itself does not uncover specific effects; other statistical tests are needed for that ([[COGS 14A Lecture 21 Slides.pdf#page=43|S43]]).

## Three-factor designs

A three-factor design has three independent variables, each with two or more levels. It lets you look for main effects and interactions, may be between- or within-subjects, and is analyzed with a three-factor (three-way) ANOVA. The example is a 2 x 2 x 3 factorial design ([[COGS 14A Lecture 21 Slides.pdf#page=44|S44]]).

> [!definition]
> A **mixed design** has some independent variables within-group and others between-group. In the example, sleep deprivation is within-group, and caffeine and sex are between-group. It requires a three-way ANOVA ([[COGS 14A Lecture 21 Slides.pdf#page=45|S45]]).

| | | Heavy sleep deprivation | Mild sleep deprivation | No sleep deprivation |
| --- | --- | --- | --- | --- |
| Men | Caffeine | 1221 | 1001 | 921 |
| Men | No Caffeine | 1535 | 1017 | 1005 |
| Women | Caffeine | 1147 | 942 | 950 |
| Women | No Caffeine | 1529 | 1045 | 988 |

([[COGS 14A Lecture 21 Slides.pdf#page=45|S45]])

## Know for the exam

- [ ] Say why you would choose a non-equivalent control group design over a time-series design ([[COGS 14A Lecture 21 Slides.pdf#page=6|S6]]).
- [ ] Classify a design as a nonequivalent-control-group, time-series or multiple time-series design, and recognize a pre-experiment ([[COGS 14A Lecture 21 Slides.pdf#page=7|S7]], [[COGS 14A Lecture 21 Slides.pdf#page=9|S9]]).
- [ ] Name each threat to internal validity (history, maturation, testing, attrition, selection bias, selection interaction, regression toward the mean) and the designs that help control it ([[COGS 14A Lecture 21 Slides.pdf#page=14|S14]]).
- [ ] State the null hypotheses for a one-factor ANOVA ([[COGS 14A Lecture 21 Slides.pdf#page=17|S17]]).
- [ ] Read A x B and A x B x C notation as numbers of independent variables and levels ([[COGS 14A Lecture 21 Slides.pdf#page=19|S19]], [[COGS 14A Lecture 21 Slides.pdf#page=20|S20]]).
- [ ] Identify the dependent and independent variables in a factorial example ([[COGS 14A Lecture 21 Slides.pdf#page=24|S24]]).
- [ ] Distinguish main effects from interactions, and state the null hypotheses for each ([[COGS 14A Lecture 21 Slides.pdf#page=25|S25]], [[COGS 14A Lecture 21 Slides.pdf#page=26|S26]]).
- [ ] Compute and compare marginal means from a table of cell means ([[COGS 14A Lecture 21 Slides.pdf#page=33|S33]]).
- [ ] Read an interaction graph: parallel lines mean no interaction ([[COGS 14A Lecture 21 Slides.pdf#page=34|S34]]).
- [ ] Give the F ratio for each effect in a 2 x 3 design and explain how many F tests a two-way ANOVA gives ([[COGS 14A Lecture 21 Slides.pdf#page=42|S42]]).
- [ ] Define a mixed design and say which ANOVA a three-factor design needs ([[COGS 14A Lecture 21 Slides.pdf#page=45|S45]]).
