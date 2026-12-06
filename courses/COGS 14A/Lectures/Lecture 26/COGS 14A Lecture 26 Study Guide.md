# COGS 14A Lecture 26: Wrap-up & review

## What this lecture is about

This is a course-wide review. Modern research replaced certainty with probability and made methods systematic, controlled and transparent, which lets researchers test hypotheses rigorously ([[COGS 14A Lecture 26 Slides.pdf#page=4|S4]]). This review revisits the research designs from the second half of the course ([[COGS 14A Lecture 26 Slides.pdf#page=5|S5]]): between-groups, within-subjects, quasi-experimental, factorial, cross-sectional and longitudinal, observational and single-subject designs. It closes by placing those designs inside the full research cycle and the broader point of doing research ([[COGS 14A Lecture 26 Slides.pdf#page=49|S49]], [[COGS 14A Lecture 26 Slides.pdf#page=51|S51]]).

## The big picture

Early in the 20th century, new experimental and statistical methods focused on what is probable rather than certain. Science became more systematic, controlled and transparent, so methods and results were available to everyone ([[COGS 14A Lecture 26 Slides.pdf#page=4|S4]]). Gosset, Fisher, Pearson and others helped establish these methods ([[COGS 14A Lecture 26 Slides.pdf#page=4|S4]]). They were built primarily for nomothetic research, and they allow much more complicated questions to be asked and hypotheses to be tested rigorously ([[COGS 14A Lecture 26 Slides.pdf#page=4|S4]]).

The designs covered in the second half of the course are listed here ([[COGS 14A Lecture 26 Slides.pdf#page=5|S5]]):

- Correlational data
- Between-group designs
- Within-subjects designs
- Mixed designs
- Pre-experiments and quasi-experiments
- Factorial designs
- Cross-sectional and longitudinal designs
- Naturalistic and participant observations
- Field experiments
- Case studies and single-subject designs

Each design has its own strengths and weaknesses. The trick is to determine which will work best for your specific research question, and all of them must follow proper ethical, measurement and validity procedures ([[COGS 14A Lecture 26 Slides.pdf#page=5|S5]]).

## Between-groups designs

A controlled between-groups experiment (also called between-subjects or independent-groups) has two basic requirements ([[COGS 14A Lecture 26 Slides.pdf#page=6|S6]]):

1. The groups being compared (for example control vs. experimental) must be equivalent before the independent variable is manipulated. ([[COGS 14A Lecture 26 Slides.pdf#page=6|S6]])
2. The design must be free of confounds, as far as practical, because confounds can influence the dependent variable and muddy the interpretation. ([[COGS 14A Lecture 26 Slides.pdf#page=6|S6]])

If both requirements are not met, you cannot make a valid causal inference between the independent and dependent variables ([[COGS 14A Lecture 26 Slides.pdf#page=6|S6]]).

### Vocabulary for creating equivalent groups

> [!warning] Common confusion
> Keep **nuisance variables** and **confounds** apart ([[COGS 14A Lecture 26 Slides.pdf#page=7|S7]]). A nuisance variable inflates variability within groups; a confound offers a rival explanation for the effect.

| Term | Meaning |
| --- | --- |
| Sampling error | The mismatch between sample statistics and the population parameters they estimate. It comes from inherent variability in the population, and it ensures sample statistics will not match each other exactly except by chance. ([[COGS 14A Lecture 26 Slides.pdf#page=7\|S7]]) |
| Sampling bias | How far your recruitment of participants makes the sample unrepresentative of the population of interest. ([[COGS 14A Lecture 26 Slides.pdf#page=7\|S7]]) |
| Selection bias | Arises when participants are assigned to conditions: the experimenter or the participant selects the condition in a way that creates a confound. ([[COGS 14A Lecture 26 Slides.pdf#page=7\|S7]]) |
| Nuisance variable | Any extraneous variable that increases variability within your groups, raising the chance of type II errors. ([[COGS 14A Lecture 26 Slides.pdf#page=7\|S7]]) |
| Confound | Any extraneous variable that gives an alternative explanation for the observed effect. It is most associated with type I errors. ([[COGS 14A Lecture 26 Slides.pdf#page=7\|S7]]) |

### Advantages and disadvantages

| Advantages | Disadvantages |
| --- | --- |
| Each group is exposed to only one level of the independent variable, so causal effects and comparisons are straightforward. ([[COGS 14A Lecture 26 Slides.pdf#page=8\|S8]]) | Every condition needs an additional group of participants. ([[COGS 14A Lecture 26 Slides.pdf#page=8\|S8]]) |
| Participating in only one condition lessens the chance of attrition. ([[COGS 14A Lecture 26 Slides.pdf#page=8\|S8]]) | Demand characteristics may differ for each group. ([[COGS 14A Lecture 26 Slides.pdf#page=8\|S8]]) |
| May be the only option when running participants in several conditions is impractical (for example taking different drugs for a curable disease, or a training program with lasting effects). ([[COGS 14A Lecture 26 Slides.pdf#page=8\|S8]]) | Keeping the groups independent may lead to different treatment. ([[COGS 14A Lecture 26 Slides.pdf#page=8\|S8]]) |
| | People in the groups may be very different; subject variables such as sex, age and motivation can vary widely, become nuisance variables and add error variance. ([[COGS 14A Lecture 26 Slides.pdf#page=8\|S8]]) |

## Within-groups designs

In a within-groups (within-subjects) design, all participants experience all levels of the independent variable, so each participant is their own control ([[COGS 14A Lecture 26 Slides.pdf#page=9|S9]]). This greatly reduces error variability by eliminating inherent differences in subject variables such as sex, age and background, and it requires fewer participants than a between-subjects design, which matters for patients or expensive studies ([[COGS 14A Lecture 26 Slides.pdf#page=9|S9]]).

A between-groups study compares different people. A mixed design makes comparisons both within subjects and between groups ([[COGS 14A Lecture 26 Slides.pdf#page=9|S9]]).

### Practice: which design?

A campus-wide wellness program is introduced. Students take a 20-question survey at the start of the year before the program begins, and take the same survey in the middle and at the end of the year ([[COGS 14A Lecture 26 Slides.pdf#page=10|S10]]).

- Described by itself, this is a within-subjects repeated-measures design: multiple measures, with each student as their own control ([[COGS 14A Lecture 26 Slides.pdf#page=10|S10]]).
- If a follow-up analysis compares the program's effects on men and women, it becomes a mixed design: each student is their own control for the program, but a subject variable is also compared between groups ([[COGS 14A Lecture 26 Slides.pdf#page=11|S11]]).

### Problems with within-subjects designs

**Carryover (order) effects** ([[COGS 14A Lecture 26 Slides.pdf#page=12|S12]]):

- Practice effects: the more you perform a task, the better you get, so early trials may be worse than later ones, especially on hard tasks. Practice trials and counterbalancing are the controls shown for practice effects, with practice trials paired to a nonlinear practice effect and counterbalancing to a linear one. ([[COGS 14A Lecture 26 Slides.pdf#page=12|S12]])
- Fatigue effects: on a boring task, participants lose attention and get progressively worse. ([[COGS 14A Lecture 26 Slides.pdf#page=12|S12]])

**Confounds due to time** ([[COGS 14A Lecture 26 Slides.pdf#page=13|S13]]):

- History effects: experiments lasting several days can be interrupted by outside life events. These are coincidental but a real problem if the repeated measures come in a specific order. Example: a midterm exam and lost sleep between testing sessions may cause poor performance in the second meeting. ([[COGS 14A Lecture 26 Slides.pdf#page=13|S13]])
- Maturation effects: people change their behavior over time because of physical changes such as growth, learning or getting hungry. ([[COGS 14A Lecture 26 Slides.pdf#page=13|S13]])
- Testing effect: participants score better because habituation has made them used to the experiment and task, even though they are not necessarily better at the skill (which would be a practice effect). ([[COGS 14A Lecture 26 Slides.pdf#page=13|S13]])

> [!warning] Common confusion
> A testing effect is habituation to the experiment and task, not improved skill; improved skill is a practice effect ([[COGS 14A Lecture 26 Slides.pdf#page=13|S13]]).

### Practice: which confound?

In the wellness-program study, people report better health and well-being over the year. The potential confounds are rated like this ([[COGS 14A Lecture 26 Slides.pdf#page=15|S15]]):

| Confound | Rating |
| --- | --- |
| Practice effects | less likely |
| Fatigue effects | less likely |
| History effects | very possible: big events on campus? |
| Maturation effects | very possible: change over a year |
| Testing effects | very possible: used to taking the survey and may have a better idea of how they want to respond ([[COGS 14A Lecture 26 Slides.pdf#page=15\|S15]]) |

Demand characteristics could also play a role if the survey covers something discussed on campus a lot ([[COGS 14A Lecture 26 Slides.pdf#page=15|S15]]).

## Quasi-experimental designs

Quasi-experimental designs let you gather important data without the randomization that true experiments require. They have a control group or multiple measures (or both). They are stronger than pre-experimental designs but give weaker causal explanations than true experiments ([[COGS 14A Lecture 26 Slides.pdf#page=16|S16]]).

Three quasi-experimental designs ([[COGS 14A Lecture 26 Slides.pdf#page=17|S17]]):

| Type of quasi-experimental design | Characteristics |
| --- | --- |
| Nonequivalent-control-group design | Compares two comparable but not randomly assigned groups of participants before and after treatment ([[COGS 14A Lecture 26 Slides.pdf#page=17\|S17]]) |
| Time-series design | Observes one group several times before and several times after treatment ([[COGS 14A Lecture 26 Slides.pdf#page=17\|S17]]) |
| Multiple time-series design | Observes two nonequivalent groups several times before and several times after treatment ([[COGS 14A Lecture 26 Slides.pdf#page=17\|S17]]) |

([[COGS 14A Lecture 26 Slides.pdf#page=17\|S17]], Table 8.1)

Which design can control which threat to internal validity ([[COGS 14A Lecture 26 Slides.pdf#page=19|S19]], Table 8.2):

| Threat to internal validity | Quasi-experimental design that may control it |
| --- | --- |
| History effects | Time-series design, multiple time-series design |
| Maturation effects | Nonequivalent-control-group design, multiple time-series design |
| Testing effects | Nonequivalent-control-group design, multiple time-series design |
| Subject mortality | No control; researcher must watch for this confound |
| Selection bias | Time-series design |
| Interaction of selection with other threats to internal validity | Time-series design ([[COGS 14A Lecture 26 Slides.pdf#page=19\|S19]]) |
| Regression toward the mean | Nonequivalent control group design (weaker), multiple time-series design, single time-series design ([[COGS 14A Lecture 26 Slides.pdf#page=19\|S19]]) |


### Practice: spotting the design and the confound

- Apple surveys users once before and once after an operating-system update. With one measure before, one after, no control group and no multiple measures, this is a pre-experiment ([[COGS 14A Lecture 26 Slides.pdf#page=18|S18]]).
- If ratings were very high right before the release and drop in the survey right after, regression toward the mean is a likely explanation: the first scores were very high, so the next ones are likely to be lower ([[COGS 14A Lecture 26 Slides.pdf#page=20|S20]]).
- A time-series design controls for this, because it shows whether the lower measure was regression toward the mean or the beginning of a new trend ([[COGS 14A Lecture 26 Slides.pdf#page=20|S20]]).

## One independent variable with several levels

When one independent variable (a **factor**) has more than two levels, you compare more than two sample values, typically looking for a difference in at least one of the means ([[COGS 14A Lecture 26 Slides.pdf#page=21|S21]]). The treatment effect is merely the existence of at least one difference between the population means, for example across dosages ([[COGS 14A Lecture 26 Slides.pdf#page=21|S21]]).

For four dosage levels of a drug ([[COGS 14A Lecture 26 Slides.pdf#page=21|S21]]):

$$H_0: \mu_1 = \mu_2 = \mu_3 = \mu_4$$ ([[COGS 14A Lecture 26 Slides.pdf#page=21|S21]])
Here $H_0$ is the null hypothesis and $\mu_1$ to $\mu_4$ are the population means for the four dosage levels ([[COGS 14A Lecture 26 Slides.pdf#page=21|S21]]). The null says no dosage has an effect. $H_1$ is that the null is false: some dosage has an effect ([[COGS 14A Lecture 26 Slides.pdf#page=21|S21]]).

ANOVA (analysis of variance) compares the variability between groups to the variability within groups. If the between-group variability is greater than the within-group variability, $H_0$ is suspect ([[COGS 14A Lecture 26 Slides.pdf#page=21|S21]]). With one independent variable you run a one-factor ANOVA ([[COGS 14A Lecture 26 Slides.pdf#page=21|S21]]).

## Factorial designs

A factorial design simultaneously examines the effects of two or more independent variables (factors) on a dependent variable such as reaction time, and it lets you test multiple hypotheses at the same time ([[COGS 14A Lecture 26 Slides.pdf#page=23|S23]]). An A x B design has two independent variables; an A x B x C design has three. The values of A, B and C give the number of levels of each independent variable ([[COGS 14A Lecture 26 Slides.pdf#page=23|S23]]).

Examples ([[COGS 14A Lecture 26 Slides.pdf#page=24|S24]]):

- 2 x 2: 2 sexes (M, F) x 2 drug conditions (placebo, 25 mg).
- 2 x 3: 2 sexes (M, F) x 3 drug conditions (placebo, 25 mg, 50 mg).

### Practice: naming the design and the test

A recording of neurons presents serotonin at low, medium and high concentrations, with each concentration recorded at both 37 degrees C and 38 degrees C ([[COGS 14A Lecture 26 Slides.pdf#page=22|S22]]).

- Every neuron sees all levels of both independent variables, with 2 levels of temperature and 3 of serotonin, so this is a 2 x 3 within-subjects factorial design ([[COGS 14A Lecture 26 Slides.pdf#page=22|S22]]).
- Two independent variables call for a two-way ANOVA ([[COGS 14A Lecture 26 Slides.pdf#page=25|S25]]).

### The 2 x 2 example: study practice and course type

Test two study practices (flash cards vs. quizzes) on test scores, in two types of course (math and neuroscience). Four kinds of result are possible ([[COGS 14A Lecture 26 Slides.pdf#page=26|S26]]):

1. A significant difference between flash cards and quizzes.
2. A significant difference between math and neuroscience.
3. Study practice affects test scores differently in one class compared to the other. ([[COGS 14A Lecture 26 Slides.pdf#page=26|S26]])
4. No differences between any conditions (a null result).

Results (1) and (2) are **main effects** of the independent variables; (3) is an **interaction effect** between study practice and type of course ([[COGS 14A Lecture 26 Slides.pdf#page=26|S26]]).

The statistical hypotheses, in terms of test scores ([[COGS 14A Lecture 26 Slides.pdf#page=27|S27]]):

1. $H_0: \mu_{math} = \mu_{neuroscience}$ (no main effect of class type: rows). ([[COGS 14A Lecture 26 Slides.pdf#page=27|S27]])
2. $H_0: \mu_{flash\ cards} = \mu_{Quizzes}$ (no main effect of study practice: columns). ([[COGS 14A Lecture 26 Slides.pdf#page=27|S27]])
3. $H_0$: There is no interaction (of class and study practice). ([[COGS 14A Lecture 26 Slides.pdf#page=27|S27]])
4. $H_1$: The null is false (this applies to all null hypotheses). ([[COGS 14A Lecture 26 Slides.pdf#page=27|S27]])

Here $\mu$ is a population mean ([[COGS 14A Lecture 26 Slides.pdf#page=21|S21]]) for the subscripted group ([[COGS 14A Lecture 26 Slides.pdf#page=27|S27]]).

> [!definition]
> To read a 2 x 2 table, look for differences among the column marginal means (main effect of study practice), between the row marginal means (main effect of class type), and in the cell means (interactions) ([[COGS 14A Lecture 26 Slides.pdf#page=28|S28]]).

Test scores on a midterm (out of 100 points) ([[COGS 14A Lecture 26 Slides.pdf#page=28|S28]]):

| | Flash cards | Quizzes | Marginal Means |
| --- | --- | --- | --- |
| Math | 83 | 85 | 84 |
| Neuroscience | 93 | 75 | 84 |
| Marginal Means | 88 | 80 | |

The row marginal means are both 84, and the column marginal means are 88 and 80 ([[COGS 14A Lecture 26 Slides.pdf#page=30|S30]]). Whether study practice has a main effect ([[COGS 14A Lecture 26 Slides.pdf#page=29|S29]]), and how to interpret the table and graph it ([[COGS 14A Lecture 26 Slides.pdf#page=30|S30]]), are left for you to work out from these means.

Plotted with the two study practices on the horizontal axis and one line per course, these results show one main effect (study practice) plus one interaction: no main effect of class type, and flash cards make a big difference in the neuroscience class ([[COGS 14A Lecture 26 Slides.pdf#page=31|S31]]).

> [!figure] Line graph: test scores for math and neuroscience under flash cards and quizzes
> Two lines (math and neuroscience) run across the two study practices on a 0 to 100 axis, and the lines cross. The pattern fits a main effect of study practice plus an interaction, with no main effect of class type. ([[COGS 14A Lecture 26 Slides.pdf#page=31|S31]])

## Cross-sectional and longitudinal studies

| | Cross-sectional ([[COGS 14A Lecture 26 Slides.pdf#page=32\|S32]]) | Longitudinal ([[COGS 14A Lecture 26 Slides.pdf#page=33\|S33]]) |
| --- | --- | --- |
| What it does | Collects data at one point in time, often from many age groups (a between-group design). Age is an independent variable. Studies differences. | Collects data at multiple points in time to observe patterns of change over a long period of development. Time is an independent variable. Studies change. ([[COGS 14A Lecture 26 Slides.pdf#page=32\|S32]]; [[COGS 14A Lecture 26 Slides.pdf#page=33\|S33]]) |
| Best for | Exploratory and descriptive studies | Understanding causal processes and gaining a more in-depth understanding of complex behaviors and processes ([[COGS 14A Lecture 26 Slides.pdf#page=32\|S32]]; [[COGS 14A Lecture 26 Slides.pdf#page=33\|S33]]) |
| Advantages | Very cost-efficient (one sample period gives a lot of data); fewer logistics problems | Better for understanding causal processes; in-depth understanding ([[COGS 14A Lecture 26 Slides.pdf#page=32\|S32]]; [[COGS 14A Lecture 26 Slides.pdf#page=33\|S33]]) |
| Disadvantages | Can only find differences in groups and gives no causal evidence; cohort effects may emerge (differences due to how age groups developed separately, not how they aged) | Resource intensive (very expensive); logistically very difficult; problem of attrition ([[COGS 14A Lecture 26 Slides.pdf#page=32\|S32]]; [[COGS 14A Lecture 26 Slides.pdf#page=33\|S33]]) |

Longitudinal studies can be run in different ways ([[COGS 14A Lecture 26 Slides.pdf#page=34|S34]]):

- **Trend studies** examine changes within the general population over time. Census studies and polls are major examples; different people may be involved at each time point. ([[COGS 14A Lecture 26 Slides.pdf#page=34|S34]])
- **Cohort studies** examine a more specific population as those individuals change over time, for example tracking people born in 1997 and giving them memory tests every 7 years for 28 years. These are within-group designs. ([[COGS 14A Lecture 26 Slides.pdf#page=34|S34]])

A cohort study is a particular kind of longitudinal study used to identify changes in the same people thought to be due to age. Tracking a specific cohort forward over time is prospective research and tracks changes due to time ([[COGS 14A Lecture 26 Slides.pdf#page=35|S35]]).

## Studying behavior in natural settings

| Laboratory settings | Natural settings |
| --- | --- |
| Precise control over variables using the experimental method | Lack of control often requires the descriptive method (field experiments are the exception) ([[COGS 14A Lecture 26 Slides.pdf#page=36\|S36]]) |
| Groups can be compared on the same task | Researchers observe subjects in their natural environment using many methods ([[COGS 14A Lecture 26 Slides.pdf#page=36\|S36]]) |
| Artificial tasks can probe specific causal relationships | Surprising results may help generate new hypotheses ([[COGS 14A Lecture 26 Slides.pdf#page=36\|S36]]) |
| Low ecological validity | Very high ecological validity; can confirm results from the lab ([[COGS 14A Lecture 26 Slides.pdf#page=36\|S36]]) |

([[COGS 14A Lecture 26 Slides.pdf#page=36\|S36]])

Approaches vary with the degree of intervention during observation ([[COGS 14A Lecture 26 Slides.pdf#page=37|S37]]):

1. **Naturalistic observation**: the researcher remains unobtrusive, and can be covert or overt. ([[COGS 14A Lecture 26 Slides.pdf#page=37|S37]])
2. **Participant observation**: the researcher becomes part of the group being observed, and can be disguised or undisguised. ([[COGS 14A Lecture 26 Slides.pdf#page=37|S37]])

### Naturalistic observation

This approach minimizes interference with the group and its behaviors. Covert observation allows the least disruption but may not always be possible or ethical (no prior consent). Overt observation needs great care not to change the monitored behavior ([[COGS 14A Lecture 26 Slides.pdf#page=38|S38]]):

- Desensitization: the researcher gets progressively closer to participants. It is used in animal studies to decrease the fight-or-flight response, so the animals don't run. ([[COGS 14A Lecture 26 Slides.pdf#page=38|S38]])
- Habituation: repeated exposure continues until your presence no longer affects behavior at all, so they ignore you. ([[COGS 14A Lecture 26 Slides.pdf#page=38|S38]])

### Participant observation

The researcher becomes an active participant, interacting with the subjects. In an undisguised participant study, the researcher joins the group but is recognized as an outsider. In 1975, Ed Hutchins did an ethnography of legal dispute resolution in the Trobriand Islands and found that they used abstract reasoning (syllogisms), previously thought to require formal education ([[COGS 14A Lecture 26 Slides.pdf#page=39|S39]]).

### Techniques for data collection

The research question determines what will be observed (the dependent variable) and how it can be recorded ([[COGS 14A Lecture 26 Slides.pdf#page=40|S40]]):

- Narrative records: more qualitative, with a broader scope.
- Checklists: focus on more specific, operationally defined behaviors (static and action).
- Technology-mediated advanced methods: specific devices or techniques developed for the research issue. ([[COGS 14A Lecture 26 Slides.pdf#page=40|S40]])

### Practice: choosing an approach

- To generate hypotheses about why people buy certain items together (frozen pizza and beer) in a supermarket without interfering, the best choice is naturalistic, covert observation, because people might behave differently if they know they are observed. Disguised participant observation is the second-best choice but involves more potential interference ([[COGS 14A Lecture 26 Slides.pdf#page=41|S41]]).
- To watch whether people in a food-court line talk to each other or use their phones, with no budget, use an action checklist: list specific behaviors and count how often they occur. Static items such as time and place may also be added ([[COGS 14A Lecture 26 Slides.pdf#page=42|S42]]).
- To extend the same question to several places, use situation sampling: operationally define the behaviors of interest and observe the situation in a number of places ([[COGS 14A Lecture 26 Slides.pdf#page=43|S43]]).

## Single-subject designs

Sample size can serve particular goals ([[COGS 14A Lecture 26 Slides.pdf#page=44|S44]]):

| Nomothetic research | Idiographic research |
| --- | --- |
| Compares groups of participants | Studies a single individual |
| Used to identify general laws and behavioral principles | Focuses on the behavior and processes of a specific individual ([[COGS 14A Lecture 26 Slides.pdf#page=44\|S44]]) |
| Typically estimates a population parameter; many statistical tests compare groups | Sometimes relies on visual analysis of data and is harder to generalize from one participant to a group ([[COGS 14A Lecture 26 Slides.pdf#page=44\|S44]]) |
| | Sometimes a precursor to nomothetic research |

Single subjects can be studied in two ways ([[COGS 14A Lecture 26 Slides.pdf#page=45|S45]]):

- **Case studies** are qualitative, descriptive accounts of specific individuals that illuminate specific disorders or conditions. They are not as systematic or experimental as single-subject designs, and are great for clinical studies (for example Phineas Gage: brain basis of personality). ([[COGS 14A Lecture 26 Slides.pdf#page=45|S45]])
- **Single-subject research designs** are experimental studies in which an independent variable is manipulated in a specific participant. The basic design is a quasi-experiment, the single time series. Variants include withdrawal (ABAB), placebo (ABCB), reversal, alternating-treatments and multiple-baseline designs. ([[COGS 14A Lecture 26 Slides.pdf#page=45|S45]])

> [!example] Worked example
> To compare two methods for inducing sleep at night (meditation vs. listening to a podcast), an alternating-treatments design is likely best, because it specifically compares two different treatments with the same dependent variable ([[COGS 14A Lecture 26 Slides.pdf#page=47|S47]]).

## The research cycle and why it matters

The first half of the course covered how to understand the scientific method, formulate competing hypotheses, identify confounds and plan to minimize them, compare experimental and observational studies, decide when between- vs. within-subject comparisons suit, and match designs to situations ([[COGS 14A Lecture 26 Slides.pdf#page=48|S48]]).

The research cycle has eight steps ([[COGS 14A Lecture 26 Slides.pdf#page=49|S49]]):

```mermaid
flowchart LR
    A["1. Identify a topic"] --> B["2. Learn about the topic"]
    B --> C["3. Form a hypothesis"]
    C --> D["4. Design the study"]
    D --> E["5. Collect Data"]
    E --> F["6. Analyze Data"]
    F --> G["7. Interpret results"]
    G --> H["8. Communicate results"]
    H --> A
```

([[COGS 14A Lecture 26 Slides.pdf#page=49|S49]]) Steps 3 to 5 (form a hypothesis, design the study, collect data) are circled ([[COGS 14A Lecture 26 Slides.pdf#page=49|S49]]).

The statistics half of the course covered tools that make sense of variability in different types of data, descriptive statistics for summarizing and displaying data, inferential statistics for generalizing from small samples to unknown population parameters, and choosing among analyses such as t-tests and ANOVAs ([[COGS 14A Lecture 26 Slides.pdf#page=50|S50]]). Statistics can't help you if the experiment is poorly designed ([[COGS 14A Lecture 26 Slides.pdf#page=50|S50]]).

Good, reliable research applies in any domain: agriculture, economics, medicine, marketing, product design, sports, politics, cognitive science, life-hacking, the quantified self and more ([[COGS 14A Lecture 26 Slides.pdf#page=51|S51]]). Effective research begins with good observations (field observations and the descriptive method) and clear, testable hypotheses, and continues with controlled experimentation and analysis, reporting both successes and failures ([[COGS 14A Lecture 26 Slides.pdf#page=51|S51]]).

## Know for the exam

- [ ] State the two requirements for a valid between-groups experiment and what happens if either fails ([[COGS 14A Lecture 26 Slides.pdf#page=6|S6]]).
- [ ] Define sampling error, sampling bias, selection bias, nuisance variable and confound, and keep nuisance variables and confounds apart ([[COGS 14A Lecture 26 Slides.pdf#page=7|S7]]).
- [ ] Compare the advantages and disadvantages of between-groups and within-groups designs, and recognize repeated-measures vs. mixed designs ([[COGS 14A Lecture 26 Slides.pdf#page=8|S8]], [[COGS 14A Lecture 26 Slides.pdf#page=9|S9]], [[COGS 14A Lecture 26 Slides.pdf#page=11|S11]]).
- [ ] Distinguish practice, fatigue, history, maturation and testing effects, and say how each might explain a change over time ([[COGS 14A Lecture 26 Slides.pdf#page=12|S12]], [[COGS 14A Lecture 26 Slides.pdf#page=13|S13]], [[COGS 14A Lecture 26 Slides.pdf#page=15|S15]]).
- [ ] Identify the three quasi-experimental designs, tell them from a pre-experiment, and match each threat to the design that may control it, including regression toward the mean ([[COGS 14A Lecture 26 Slides.pdf#page=17|S17]], [[COGS 14A Lecture 26 Slides.pdf#page=18|S18]], [[COGS 14A Lecture 26 Slides.pdf#page=19|S19]], [[COGS 14A Lecture 26 Slides.pdf#page=20|S20]]).
- [ ] Write $H_0$ and $H_1$ for several levels of one factor and explain what a one-factor ANOVA compares ([[COGS 14A Lecture 26 Slides.pdf#page=21|S21]]).
- [ ] Read an A x B factorial notation, and name the matching test (two-way ANOVA for two independent variables) ([[COGS 14A Lecture 26 Slides.pdf#page=22|S22]], [[COGS 14A Lecture 26 Slides.pdf#page=24|S24]], [[COGS 14A Lecture 26 Slides.pdf#page=25|S25]]).
- [ ] Define main effects and interactions, and read them from marginal means, cell means and a line graph in a 2 x 2 design ([[COGS 14A Lecture 26 Slides.pdf#page=26|S26]], [[COGS 14A Lecture 26 Slides.pdf#page=27|S27]], [[COGS 14A Lecture 26 Slides.pdf#page=28|S28]], [[COGS 14A Lecture 26 Slides.pdf#page=31|S31]]).
- [ ] Contrast cross-sectional and longitudinal studies, and trend and cohort studies ([[COGS 14A Lecture 26 Slides.pdf#page=32|S32]], [[COGS 14A Lecture 26 Slides.pdf#page=33|S33]], [[COGS 14A Lecture 26 Slides.pdf#page=34|S34]], [[COGS 14A Lecture 26 Slides.pdf#page=35|S35]]).
- [ ] Contrast laboratory and natural settings; distinguish naturalistic from participant observation, covert from overt, desensitization from habituation; choose a data-collection technique and sampling approach ([[COGS 14A Lecture 26 Slides.pdf#page=36|S36]], [[COGS 14A Lecture 26 Slides.pdf#page=37|S37]], [[COGS 14A Lecture 26 Slides.pdf#page=38|S38]], [[COGS 14A Lecture 26 Slides.pdf#page=40|S40]], [[COGS 14A Lecture 26 Slides.pdf#page=41|S41]], [[COGS 14A Lecture 26 Slides.pdf#page=42|S42]], [[COGS 14A Lecture 26 Slides.pdf#page=43|S43]]).
- [ ] Contrast nomothetic and idiographic research, case studies and single-subject designs, and choose a single-subject design to compare two treatments ([[COGS 14A Lecture 26 Slides.pdf#page=44|S44]], [[COGS 14A Lecture 26 Slides.pdf#page=45|S45]], [[COGS 14A Lecture 26 Slides.pdf#page=47|S47]]).
- [ ] Place the designs in the eight-step research cycle ([[COGS 14A Lecture 26 Slides.pdf#page=49|S49]]).
