# COGS 14A Lecture 20: Quasi-experiments

## What this lecture is about

Within-subjects designs come with order and time confounds, and counterbalancing is the tool for lessening them ([[COGS 14A Lecture 20 Slides.pdf#page=11|S11]]). Sometimes you can't run a true experiment at all, because you can't randomly assign people or can't form proper control groups ([[COGS 14A Lecture 20 Slides.pdf#page=15|S15]]). Pre-experimental designs leave many alternative explanations open ([[COGS 14A Lecture 20 Slides.pdf#page=17|S17]]), and quasi-experimental designs gather important data but give weaker causal explanations than true experiments ([[COGS 14A Lecture 20 Slides.pdf#page=18|S18]]). Both fill that gap. The running example is a state-wide prenatal care program and infant mortality in California ([[COGS 14A Lecture 20 Slides.pdf#page=16|S16]]).

## Problems in within-subjects designs

**Carryover effects** (also called order effects) come from the act of performing the task repeatedly ([[COGS 14A Lecture 20 Slides.pdf#page=4|S4]]).

- **Practice effects:** the more you perform a task, the better you get, so early trials may be worse than later ones, especially on hard tasks. The flanker task gets easier over time ([[COGS 14A Lecture 20 Slides.pdf#page=4|S4]]).
- **Fatigue effects:** on a boring task, participants lose attention and get progressively worse ([[COGS 14A Lecture 20 Slides.pdf#page=4|S4]]).

Practice effects follow different patterns, and each pattern has its own remedy ([[COGS 14A Lecture 20 Slides.pdf#page=5|S5]]):

| Pattern | What happens | Control |
| --- | --- | --- |
| Linear practice effect | Improvement changes gradually over time | Counterbalance your conditions |
| Non-linear practice effect | Improvement changes quickly at the beginning as participants learn the task, but may flatten ([[COGS 14A Lecture 20 Slides.pdf#page=5\|S5]]) | Use practice trials before the main experiment |

The two approaches can be combined ([[COGS 14A Lecture 20 Slides.pdf#page=5|S5]]).

> [!figure] Line graphs: linear and non-linear practice effects
> Two plots of number of correct responses against number of trials. (a) rises gradually and steadily across trials; (b) rises steeply at first, then flattens. ([[COGS 14A Lecture 20 Slides.pdf#page=5|S5]])

**Confounds due to time** are a separate family ([[COGS 14A Lecture 20 Slides.pdf#page=6|S6]]):

- **History effects:** an experiment that lasts several days can be interrupted by outside life events. They are coincidental, but become a real problem if the repeated measures are done in a specific order. Example: a midterm exam and loss of sleep between sessions may cause poor performance in the second meeting ([[COGS 14A Lecture 20 Slides.pdf#page=6|S6]]).
- **Maturation effects:** people change over time because of physical changes such as growth, learning or getting hungry ([[COGS 14A Lecture 20 Slides.pdf#page=6|S6]]).
- **Testing effect:** participants score better because habituation has made them used to the experiment and task, even though they aren't necessarily better at the skill. If they were better at the skill, that would be a practice effect ([[COGS 14A Lecture 20 Slides.pdf#page=6|S6]]).

> [!warning] Common confusion
> Testing effect versus practice effect: a testing effect is familiarity with being tested (habituation), while a practice effect is real improvement at the skill ([[COGS 14A Lecture 20 Slides.pdf#page=6|S6]]).

### Progress checks

**Memory and movies.** Participants watch an uplifting, energizing movie and take a recall test; two weeks later they watch a sad, depressing movie with a similar test. The first session is in week 10 of the quarter and the second in week 1 of the following quarter ([[COGS 14A Lecture 20 Slides.pdf#page=7|S7]]). The answer is history effect: with finals and a break in between, other events may affect your measures during the second session ([[COGS 14A Lecture 20 Slides.pdf#page=8|S8]]).

**Reaction times and keyboard targets.** Participants press different keys for different targets, sometimes with a distracting burst of sound, and are often much faster halfway through than at the start ([[COGS 14A Lecture 20 Slides.pdf#page=9|S9]]). The answer is practice effect: the improvement is related to the specific task, not just to being tested ([[COGS 14A Lecture 20 Slides.pdf#page=10|S10]]).

## Counterbalancing

Counterbalancing means balancing the order in which different conditions (levels of the independent variable) are presented to different participants. It lessens the impact of some carryover effects and time-related confounds ([[COGS 14A Lecture 20 Slides.pdf#page=11|S11]]).

| Kind | Typical use | What participants get |
| --- | --- | --- |
| Complete within-subjects design | 2-3 levels of the independent variable | All possible orders of conditions are presented to participants ([[COGS 14A Lecture 20 Slides.pdf#page=11\|S11]]) |
| Incomplete within-subjects design | More than 3 levels, or studies with lots of possible stimuli | Each participant gets a unique order, but not all possible orders ([[COGS 14A Lecture 20 Slides.pdf#page=11\|S11]]) |

Counterbalancing doesn't eliminate order effects. It evens out their effects over participants so they don't vary with the independent variable and so don't become a confound ([[COGS 14A Lecture 20 Slides.pdf#page=11|S11]]).

Factors to consider when choosing the orders ([[COGS 14A Lecture 20 Slides.pdf#page=12|S12]]):

- **How long is each trial, block or condition?** If each condition takes a long time, you may not be able to present many different orders (fatigue or maturation effects) ([[COGS 14A Lecture 20 Slides.pdf#page=12|S12]]).
- **Does one condition change something about the participant or their performance?** Some experiences have a lasting effect, so you may not be able to present many orders (practice effects) ([[COGS 14A Lecture 20 Slides.pdf#page=12|S12]]).
- **How likely is it that participants will figure out the experiment?** With more information they may work out what is expected and change their behavior (demand characteristics) ([[COGS 14A Lecture 20 Slides.pdf#page=12|S12]]).

### ABBA counterbalancing

ABBA counterbalancing is good for controlling linear practice or fatigue effects, especially with only two conditions. It can be done with a block design or by mixing levels of the independent variable within a block, and it is useful when conditions take a long time to complete ([[COGS 14A Lecture 20 Slides.pdf#page=13|S13]]).

The example asks whether people are faster and more accurate when attending to visual targets (condition A) or audio-visual targets (condition B). Four blocks run in the order A, B, B, A; each block presents 500 visual and audio-visual stimuli. You take the average of the A and B conditions ([[COGS 14A Lecture 20 Slides.pdf#page=13|S13]]).

## Why true experiments are sometimes impossible

Correlational studies are observational or descriptive. They are sometimes the only study possible for subject variables (gender, height, race, IQ, age) and sometimes the only ethical one (tumors, illnesses). They are useful for collecting data and finding relationships, but can't justify causal inferences ([[COGS 14A Lecture 20 Slides.pdf#page=14|S14]]).

Experimental studies can in principle use any participants from the population, randomly assigned. By directly manipulating an independent variable you can infer a causal relationship if the dependent variable changes as a result, but only if the experiment is tightly controlled ([[COGS 14A Lecture 20 Slides.pdf#page=14|S14]]).

A true experiment isn't always possible ([[COGS 14A Lecture 20 Slides.pdf#page=15|S15]]):

- You may be unable to randomly assign participants for moral or practical reasons, which between-groups experiments require (equivalent groups) ([[COGS 14A Lecture 20 Slides.pdf#page=15|S15]]).
- You may be unable to give participants multiple levels of your independent variable (all levels of a drug, or all types of competing treatments), which within-groups experiments require ([[COGS 14A Lecture 20 Slides.pdf#page=15|S15]]).
- You may be unable to form proper control groups or limit confounds, for example when studying societal, economic or cultural events ([[COGS 14A Lecture 20 Slides.pdf#page=15|S15]]).

Two families of alternatives follow: pre-experimental and quasi-experimental designs ([[COGS 14A Lecture 20 Slides.pdf#page=15|S15]]).

## Pre-experimental design

In a pre-experimental design you don't (or can't) randomly assign people to groups, and there may be no control group ([[COGS 14A Lecture 20 Slides.pdf#page=16|S16]]).

> [!example] Worked example
> Evaluate a state-wide prenatal care program (for example, vitamins for expectant mothers) on the infant mortality rate in California. You can't randomly assign people to the program, so you do a simple pretest-posttest comparison of the mortality rate before and after the program was instituted. People self-select and there is no randomized control group. If infant mortality decreased the year after the program began, did it work? ([[COGS 14A Lecture 20 Slides.pdf#page=16|S16]])

You can't tell, because many alternative explanations exist between pretest and posttest ([[COGS 14A Lecture 20 Slides.pdf#page=17|S17]]):

- Better health awareness (stopping smoking or drinking, eating healthier, exercising).
- Many other confounds could be responsible for the observed change.
- **Regression toward the mean:** if the first measure was extreme by chance, the next measure is likely to be less extreme, closer to the mean ([[COGS 14A Lecture 20 Slides.pdf#page=17|S17]]).

## Quasi-experimental designs

Quasi-experimental designs gather important data without the randomization of true experiments. They have a control group or multiple measures (or both). They are stronger than pre-experimental designs but give weaker causal explanations than true experiments ([[COGS 14A Lecture 20 Slides.pdf#page=18|S18]]).

### Nonequivalent control group design

This design compares the result of manipulating the independent variable (the prenatal program) with a different group of people. The control group should be similar, but assignment to treatment and control was not random. For example, compare mortality with a comparable state that does not institute a prenatal program ([[COGS 14A Lecture 20 Slides.pdf#page=19|S19]]). No problems with this comparison are listed.

### Single time-series design

A stronger version of the pretest-posttest comparison is the single time-series design ([[COGS 14A Lecture 20 Slides.pdf#page=20|S20]]):

- Several repeated measures are taken before and after the independent variable is manipulated ([[COGS 14A Lecture 20 Slides.pdf#page=20|S20]]).
- Many factors (but not all) will be the same at each time point ([[COGS 14A Lecture 20 Slides.pdf#page=20|S20]]).
- No control group is present ([[COGS 14A Lecture 20 Slides.pdf#page=20|S20]]).
- The question is whether the slope of the line changes significantly after the program is put in place ([[COGS 14A Lecture 20 Slides.pdf#page=20|S20]]).

> [!figure] Line graphs: infant deaths per 1000 births across six tests
> Two time series with the prenatal care program introduced between Test 3 and Test 4. In (a), infant deaths drop after the program and stay lower, which suggests the program was effective in reducing infant mortality. In (b), the line stays roughly flat across the introduction, which supplies no evidence that the program was effective. ([[COGS 14A Lecture 20 Slides.pdf#page=20|S20]])

A single time series is used in many sociological and economic studies. It may be the only way to examine the effect of a nation-wide policy, where so many extraneous variables make finding a control group nearly impossible ([[COGS 14A Lecture 20 Slides.pdf#page=21|S21]]).

> [!figure] Line graph: birth rate in China, 1978 to 2021
> A single series of births per woman over the years, with the 1982 implementation of the One-Child Policy marked and a point marked for replacement-level fertility (2.1 births per woman). Data from the World Bank. ([[COGS 14A Lecture 20 Slides.pdf#page=21|S21]])

The baseline really matters ([[COGS 14A Lecture 20 Slides.pdf#page=22|S22]]).

> [!figure] Line graph: China's fertility rate, live births per woman, from 1960
> The same policy question shown with a longer series, titled "Disappearing act", with the one-child policy introduction marked by a dashed line near 1980. Seeing the years before the policy changes how the post-policy trend looks. Source: World Bank. ([[COGS 14A Lecture 20 Slides.pdf#page=22|S22]])

### Multiple time-series design

An even stronger quasi-experiment takes several measures before and after the independent variable is manipulated and also presents a similar control group for comparison. This gives more supporting evidence that the treatment (program) had an effect on the infant mortality rate. Because it lacks random assignment, we still can't make a strong causal claim ([[COGS 14A Lecture 20 Slides.pdf#page=23|S23]]).

> [!figure] Line graphs: treatment group and control group across six tests
> Two panels, each plotting a treatment group and a control group with the treatment introduced between Test 3 and Test 4. In (a), the treatment group's dependent variable falls after the treatment while the control group's does not, which suggests the treatment had an effect. In (b), the two groups stay together, which supplies no evidence that the treatment affected the dependent variable. ([[COGS 14A Lecture 20 Slides.pdf#page=23|S23]])

### Summary of the three designs

Table 8.1, A Summary of Three Quasi-Experimental Designs ([[COGS 14A Lecture 20 Slides.pdf#page=28|S28]]):

| Type of quasi-experimental design | Characteristics |
| --- | --- |
| Nonequivalent-control-group design | Compares two comparable but not randomly assigned groups of participants before and after treatment |
| Time-series design | Observes one group several times before and after treatment |
| Multiple time-series design | Observes two nonequivalent groups several times before and several times after treatment |

### Why use a weaker design?

- Single time-series designs help when you don't have a valid nonequivalent control group, or don't have enough data points for a valid multiple time series ([[COGS 14A Lecture 20 Slides.pdf#page=26|S26]]).
- Nonequivalent control group designs help when you have a valid nonequivalent control group but it is impractical (for example expensive) to measure your sample many times, so there is no time series ([[COGS 14A Lecture 20 Slides.pdf#page=27|S27]]).

### Progress checks: name the design

**Measles.** The Center for Disease Control tracks measles outbreaks in US citizens before and after the vaccine's introduction in 1963, and the data suggest incidence decreased as a result ([[COGS 14A Lecture 20 Slides.pdf#page=24|S24]]). The answer is a single time-series design: there is no control group, but there are multiple measures ([[COGS 14A Lecture 20 Slides.pdf#page=25|S25]]).

**Stimulus plan.** Congress measures unemployment the year before and the year after a stimulus ([[COGS 14A Lecture 20 Slides.pdf#page=29|S29]]). The answer is a pre-experiment: one measure before and one after, with no control group and no multiple measures ([[COGS 14A Lecture 20 Slides.pdf#page=30|S30]]).

## Threats to internal validity in quasi-experiments

Each threat comes with the design features that help ([[COGS 14A Lecture 20 Slides.pdf#page=31|S31]], [[COGS 14A Lecture 20 Slides.pdf#page=32|S32]], [[COGS 14A Lecture 20 Slides.pdf#page=33|S33]], [[COGS 14A Lecture 20 Slides.pdf#page=34|S34]]):

- **History effects:** the dependent variable changes for a reason unrelated to the study (for example parenting strategies improve, lowering infant mortality at about the time of the nutrition study). A time-series design, single or multiple, helps control this ([[COGS 14A Lecture 20 Slides.pdf#page=31|S31]]).
- **Maturation effects:** the dependent variable changes for reasons internal to the person. Do school lunch programs make children heavier? Use a similar but nonequivalent control group, or a time-series design, and watch for a change in the series ([[COGS 14A Lecture 20 Slides.pdf#page=31|S31]]).
- **Testing effects:** the process of being tested changes you. Use a similar nonequivalent control group or a time-series design ([[COGS 14A Lecture 20 Slides.pdf#page=32|S32]]).
- **Subject attrition/mortality:** subjects systematically quit because of something in the study (for example they don't like the nutrition program). There is no solution since you aren't assigning people to groups; you simply have to watch for it ([[COGS 14A Lecture 20 Slides.pdf#page=32|S32]]).
- **Selection bias:** participants in comparison groups are assigned non-randomly. Try a time-series design (difficult in natural experiments where the independent variable was a tumor, stroke or other unplanned event), or a matched nonequivalent control group, which still has no random assignment ([[COGS 14A Lecture 20 Slides.pdf#page=33|S33]]).
- **Interaction of selection bias with another confound:** in a nonequivalent control group design, one group may be more affected by a confound than the other (for example better parenting strategies really help the people using the prenatal nutrition program). A multiple time-series design may help ([[COGS 14A Lecture 20 Slides.pdf#page=33|S33]]).
- **Regression toward the mean:** scores that were extreme at first regress toward the mean on the second measurement. A time-series design lets extreme scores average out; a multiple time-series design or a matched nonequivalent control group may also help ([[COGS 14A Lecture 20 Slides.pdf#page=34|S34]]).

Table 8.2 summarizes the threats and the designs that may control them ([[COGS 14A Lecture 20 Slides.pdf#page=35|S35]]):

| Threat to internal validity | Quasi-experimental design that may control it |
| --- | --- |
| History effects | Time-series design, multiple time-series design |
| Maturation effects | Nonequivalent-control-group design, multiple time-series design |
| Testing effects | Nonequivalent-control-group design, multiple time-series design |
| Subject mortality | No control; researcher must watch for this confound |
| Selection bias | Time-series design |
| Interaction of selection with other threats to internal validity | Time-series design |

Table 8.2 and the bulleted advice above list different controls for maturation, testing, selection bias and the interaction threat. No reconciliation is given ([[COGS 14A Lecture 20 Slides.pdf#page=31|S31]], [[COGS 14A Lecture 20 Slides.pdf#page=32|S32]], [[COGS 14A Lecture 20 Slides.pdf#page=33|S33]], [[COGS 14A Lecture 20 Slides.pdf#page=35|S35]]).

## Know for the exam

- [ ] Distinguish practice, fatigue, history, maturation and testing effects, and pick the right one in a scenario ([[COGS 14A Lecture 20 Slides.pdf#page=4|S4]], [[COGS 14A Lecture 20 Slides.pdf#page=6|S6]], [[COGS 14A Lecture 20 Slides.pdf#page=8|S8]], [[COGS 14A Lecture 20 Slides.pdf#page=10|S10]]).
- [ ] Contrast linear and non-linear practice effects and say how each is controlled ([[COGS 14A Lecture 20 Slides.pdf#page=5|S5]]).
- [ ] Define counterbalancing, contrast complete and incomplete designs, and explain what counterbalancing does and does not do ([[COGS 14A Lecture 20 Slides.pdf#page=11|S11]]).
- [ ] Describe ABBA counterbalancing with the visual versus audio-visual example ([[COGS 14A Lecture 20 Slides.pdf#page=13|S13]]).
- [ ] Explain why a pre-experimental pretest-posttest design can't show that a program worked ([[COGS 14A Lecture 20 Slides.pdf#page=17|S17]]).
- [ ] Identify a design as pre-experiment, nonequivalent control group, single time series or multiple time series ([[COGS 14A Lecture 20 Slides.pdf#page=25|S25]], [[COGS 14A Lecture 20 Slides.pdf#page=30|S30]], [[COGS 14A Lecture 20 Slides.pdf#page=28|S28]]).
- [ ] Say when you would choose a weaker quasi-experimental design ([[COGS 14A Lecture 20 Slides.pdf#page=26|S26]], [[COGS 14A Lecture 20 Slides.pdf#page=27|S27]]).
- [ ] List the threats to internal validity in quasi-experiments and the designs that help with each ([[COGS 14A Lecture 20 Slides.pdf#page=35|S35]]).
