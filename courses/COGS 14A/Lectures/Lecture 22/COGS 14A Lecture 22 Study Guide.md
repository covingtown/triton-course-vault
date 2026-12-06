# COGS 14A Lecture 22: Factorial designs; studying change and difference due to time

## What this lecture is about

Factorial designs let one experiment test several independent variables at once, and the cell and marginal means show main effects and interactions ([[COGS 14A Lecture 22 Slides.pdf#page=5|S5]]). Some variables can't be manipulated, so changes over time call for observational designs ([[COGS 14A Lecture 22 Slides.pdf#page=19|S19]]). Cross-sectional studies find differences between groups, and longitudinal studies track changes ([[COGS 14A Lecture 22 Slides.pdf#page=22|S22]], [[COGS 14A Lecture 22 Slides.pdf#page=23|S23]]). The two can disagree because of cohort effects ([[COGS 14A Lecture 22 Slides.pdf#page=33|S33]]).

## Reading a 2 x 2 factorial design

A 2 x 2 design crosses two independent variables with two levels each. The example measures reaction time (ms) in a feature search task, with caffeine (caffeine / no caffeine) crossed with sleep (sleep deprived / no sleep deprivation). Each cell holds a value of the dependent variable that may be affected by both independent variables. ([[COGS 14A Lecture 22 Slides.pdf#page=4|S4]])

| | Sleep deprived | No sleep deprivation |
| --- | --- | --- |
| Caffeine | 1001 | 921 |
| No caffeine | 1017 | 1005 |

([[COGS 14A Lecture 22 Slides.pdf#page=4|S4]])

Averaging across a row or column gives the **marginal means**. The column marginal means test the main effect of sleep, the row marginal means test the main effect of caffeine, and the individual cell (treatment combination) means reveal interactions. ([[COGS 14A Lecture 22 Slides.pdf#page=5|S5]])

| | Sleep deprived | No sleep deprivation | Marginal means |
| --- | --- | --- | --- |
| Caffeine | 1001 | 921 | 961 |
| No caffeine | 1017 | 1005 | 1011 |
| Marginal means | 1009 | 963 | |

([[COGS 14A Lecture 22 Slides.pdf#page=5|S5]])

> [!definition]
> A **main effect** is a difference between the marginal means of one independent variable. An **interaction** shows up in the treatment combination (cell) means. ([[COGS 14A Lecture 22 Slides.pdf#page=5|S5]])

## Graphing cell means

Three rules for building (and reading) the graph of cell means: ([[COGS 14A Lecture 22 Slides.pdf#page=6|S6]])

1. The dependent variable always goes on the y-axis.
2. The independent variable with the most levels goes on the x-axis.
3. The cell means for the second independent variable are plotted and connected with lines (for continuous data).

Parallel lines indicate no interaction. To find main effects, average the two levels (for example caffeine and no caffeine) and see whether they differ, which means comparing marginal means. The graph does not start the y-axis at zero, and it is labeled as such. ([[COGS 14A Lecture 22 Slides.pdf#page=6|S6]])

```mermaid
xychart-beta
    title "Reaction time (ms) by sleep and caffeine"
    x-axis ["Sleep deprived", "No sleep deprivation"]
    y-axis "Reaction time (ms)" 860 --> 1040
    line [1001, 921]
    line [1017, 1005]
```

First line: Caffeine (1001, 921). Second line: No caffeine (1017, 1005). Values are the cell means from the table. ([[COGS 14A Lecture 22 Slides.pdf#page=6|S6]], [[COGS 14A Lecture 22 Slides.pdf#page=4|S4]])

Here the lines are not parallel: with caffeine the means are 1001 and 921, and without caffeine 1017 and 1005. Parallel lines would indicate no interaction. ([[COGS 14A Lecture 22 Slides.pdf#page=6|S6]])

### Practice: what effects does a graph show?

Three progress checks ask what kind of effects a graph likely shows, without knowing the study. Each graph plots two lines (level one, level two) across group 1 and group 2. The options are: A. one main effect, B. two main effects, C. one interaction, D. one main effect and one interaction, E. two main effects and two interactions (the third check replaces E with "two main effects, one interaction"). ([[COGS 14A Lecture 22 Slides.pdf#page=7|S7]], [[COGS 14A Lecture 22 Slides.pdf#page=9|S9]], [[COGS 14A Lecture 22 Slides.pdf#page=11|S11]]; answers on [[COGS 14A Lecture 22 Slides.pdf#page=8|S8]], [[COGS 14A Lecture 22 Slides.pdf#page=10|S10]], [[COGS 14A Lecture 22 Slides.pdf#page=12|S12]])

> [!figure] Line graph: parallel lines that overlap, rising from group 1 to group 2
> Level one and level two nearly coincide, both rising steeply from group 1 to group 2. The answer is A: both lines move in parallel, so there is no interaction, with differences by group but not by level. ([[COGS 14A Lecture 22 Slides.pdf#page=8|S8]])

> [!figure] Line graph: parallel lines separated by a constant gap
> Both lines rise from group 1 to group 2, with level two above level one at both groups. The answer is B: both lines move in parallel, so there is no interaction. One independent variable is not influencing the other. ([[COGS 14A Lecture 22 Slides.pdf#page=10|S10]])

> [!figure] Line graph: one flat line and one steep line starting at the same point
> The level one line stays nearly flat while the level two line rises sharply from about the same starting value at group 1. The answer is E, two main effects and one interaction, and the interaction may be driving the main effects here. ([[COGS 14A Lecture 22 Slides.pdf#page=12|S12]])

Parallel lines mean no interaction ([[COGS 14A Lecture 22 Slides.pdf#page=6|S6]], [[COGS 14A Lecture 22 Slides.pdf#page=8|S8]], [[COGS 14A Lecture 22 Slides.pdf#page=10|S10]]). Where would the marginal means be? ([[COGS 14A Lecture 22 Slides.pdf#page=9|S9]]) In the last graph, the interaction may be driving the main effects ([[COGS 14A Lecture 22 Slides.pdf#page=12|S12]]).

## More levels: the 2 x 3 design

Adding a third level of sleep deprivation (heavy, mild, none) gives a 2 x 3 design with six groups. More levels allow more comparisons, and the design can be between- or within-subjects. ([[COGS 14A Lecture 22 Slides.pdf#page=13|S13]])

| | Heavy sleep deprivation | Mild sleep deprivation | No sleep deprivation |
| --- | --- | --- | --- |
| Caffeine | 1221 | 1001 | 921 |
| No caffeine | 1535 | 1017 | 1005 |

([[COGS 14A Lecture 22 Slides.pdf#page=13|S13]])

The statistical hypotheses, in terms of reaction times: ([[COGS 14A Lecture 22 Slides.pdf#page=14|S14]])

- $H_0$: $\mu_1 = \mu_2 = \mu_3$ (no main effect due to columns: sleep deprivation). ([[COGS 14A Lecture 22 Slides.pdf#page=14|S14]])
- $H_0$: $\mu_1 = \mu_2$ (no main effect due to rows: caffeine). ([[COGS 14A Lecture 22 Slides.pdf#page=14|S14]])
- $H_0$: there is no interaction. ([[COGS 14A Lecture 22 Slides.pdf#page=14|S14]])
- $H_1$: the null is false. This applies to all null hypotheses. ([[COGS 14A Lecture 22 Slides.pdf#page=14|S14]])

One two-way ANOVA produces three F tests: ([[COGS 14A Lecture 22 Slides.pdf#page=14|S14]])

$$F_{column} = \frac{Between\ columns}{Within\ cells} \qquad F_{row} = \frac{Between\ rows}{Within\ cells} \qquad F_{interaction} = \frac{Interaction}{Within\ cells}$$ ([[COGS 14A Lecture 22 Slides.pdf#page=14|S14]])

Each $F$ is a between-source over within-cells ratio: $F_{column}$ tests the sleep-deprivation main effect, $F_{row}$ tests the caffeine main effect, and $F_{interaction}$ tests the interaction. No definition of how each between-source and the within-cells term are computed is given. ([[COGS 14A Lecture 22 Slides.pdf#page=14|S14]])

### Why not run many t-tests?

The same information from separate two-group experiments would take 9 t-tests. The 2 x 3 design examines 6 experimental groups at once and replaces 9 individual two-group experiments. Every extra test risks a false alarm, so more tests means more false alarms. ([[COGS 14A Lecture 22 Slides.pdf#page=14|S14]], [[COGS 14A Lecture 22 Slides.pdf#page=15|S15]])

> [!warning] Common confusion
> An ANOVA by itself does not uncover specific effects. It says that something differs, and other statistical tests are needed to locate which groups differ. ([[COGS 14A Lecture 22 Slides.pdf#page=15|S15]])

## Three-factor designs

A three-factor design has three independent variables, each with two or more levels, so it can test main effects and interactions. It can be between- or within-subjects and is analyzed with a three-factor (three-way) ANOVA. The example is a 2 x 2 x 3 design. ([[COGS 14A Lecture 22 Slides.pdf#page=16|S16]])

In the **mixed** version, sleep deprivation is within-group, while caffeine and sex are between-group. It still requires a three-way ANOVA. ([[COGS 14A Lecture 22 Slides.pdf#page=17|S17]])

| Men | Heavy sleep deprivation | Mild sleep deprivation | No sleep deprivation |
| --- | --- | --- | --- |
| Caffeine | 1221 | 1001 | 921 |
| No Caffeine | 1535 | 1017 | 1005 |

| Women | Heavy sleep deprivation | Mild sleep deprivation | No sleep deprivation |
| --- | --- | --- | --- |
| Caffeine | 1147 | 942 | 950 |
| No Caffeine | 1529 | 1045 | 988 |

([[COGS 14A Lecture 22 Slides.pdf#page=17|S17]])

**Why separate men and women?** Explicit between-group comparisons with a subject variable can find potential differences. Neuroscience and other sciences, including basic pharmacological studies, have been biased toward male rodents, which has led to missed opportunities to find differences that may have important clinical effects. A pain inhibition circuit in regulatory T cells was recently found in female mice. ([[COGS 14A Lecture 22 Slides.pdf#page=18|S18]])

## Why we need designs for studying change

Researchers often want to observe changes in natural systems over time: climate, economics, market and social trends, human development, evolution. Two obstacles arise. ([[COGS 14A Lecture 22 Slides.pdf#page=19|S19]])

- Differences emerging over long periods likely involve a huge number of variables that are hard to understand, as with interactions in high-order factorial designs.
- Some variables can't be manipulated for practical or ethical reasons, making a controlled experiment very difficult.

So the question becomes how to gather data in an ecologically valid way that begins to characterize relationships between events, in a correlational fashion, and starts generating testable hypotheses. ([[COGS 14A Lecture 22 Slides.pdf#page=19|S19]])

The earliest answer is the **descriptive method**: categorizing nature by collecting specimens and directly observing its features. Its advantage is high ecological validity, since phenomena are observed in the real world rather than a laboratory, and it is important for generating ideas. Its disadvantages: no immediate attempt to understand cause and effect (though correlational methods may be used), and not everything can be observed. ([[COGS 14A Lecture 22 Slides.pdf#page=20|S20]])

The working example is how cognitive abilities change with age, starting from assumptions (people may think more slowly or become more forgetful) but no specific hypotheses. The path runs from observational studies, which give descriptive information for later quasi-experiments (such as time-series studies), to quasi-experiments, which give specific relationships to test in controlled, true experiments, and ideally to interventions that improve lives as people age. These elements can be mixed in the same large study. ([[COGS 14A Lecture 22 Slides.pdf#page=21|S21]])

## Cross-sectional vs. longitudinal studies

| | Cross-sectional | Longitudinal |
| --- | --- | --- |
| What it does | Collects data at one point in time, often from many age groups | Collects data at multiple points in time |
| Design | Between-group design (age as a subject variable) | Within-subjects design (time as an independent variable) |
| Finds | Differences in groups | Patterns of change over a long period of development |
| Advantages | Very cost-efficient (one sample period gives a lot of data); fewer logistics problems | Better for understanding causal processes; more in-depth understanding of complex behaviors and processes |
| Disadvantages | Can only find group differences, with no causal explanation; cohort effects may emerge | Very expensive; logistically very difficult; attrition |

([[COGS 14A Lecture 22 Slides.pdf#page=22|S22]], [[COGS 14A Lecture 22 Slides.pdf#page=23|S23]])

> [!definition]
> A **cohort effect** is a difference due to how the age groups developed separately, not to how they aged. ([[COGS 14A Lecture 22 Slides.pdf#page=22|S22]])

Cross-sectional studies are excellent for exploratory and descriptive work. ([[COGS 14A Lecture 22 Slides.pdf#page=22|S22]])

### Ways to run longitudinal studies

- **Trend studies** examine changes within the general population over time. Census studies and polls are major examples. Different people may be involved at each time point. ([[COGS 14A Lecture 22 Slides.pdf#page=24|S24]])
- **Cohort studies** examine a more specific population as those individuals change over time. For example, you could track people born in 2000 and give them memory tests every 7 years for 28 years. These are within-subjects designs. ([[COGS 14A Lecture 22 Slides.pdf#page=24|S24]])

### Direction of time

- **Prospective research** begins with a sample and follows them over time. ([[COGS 14A Lecture 22 Slides.pdf#page=25|S25]])
- **Retrospective research** may go through old records (military, social security, religious groups, and so on) and reconstruct activities of cohorts over time. It could also ask participants to recall their past, which is more susceptible to subjective errors. ([[COGS 14A Lecture 22 Slides.pdf#page=25|S25]])

### Check yourself

A memory check asks: in general, ____ studies use between-groups designs and identify ____ thought to be due to age (options: longitudinal changes, longitudinal differences, cross-sectional changes, cross-sectional differences, none). The answer is D, cross-sectional and differences: cross-sectional designs collect data from many age groups (cohorts) at a single point in time, identifying differences between groups that may be due to age. ([[COGS 14A Lecture 22 Slides.pdf#page=26|S26]], [[COGS 14A Lecture 22 Slides.pdf#page=27|S27]])

A second progress check describes 50-year-olds categorized as high risk for dementia, a similar low-risk comparison group, and health and cognitive information collected every two years for 20 years. Its labeled explanations: ([[COGS 14A Lecture 22 Slides.pdf#page=34|S34]], [[COGS 14A Lecture 22 Slides.pdf#page=35|S35]])

- A quasi-experiment, because participants were not randomly assigned (multiple time series).
- A longitudinal study, because individuals are tracked over time and changes, not just differences, can be noted.
- A cohort study, because it started with a specific age group, so it is not cross-sectional.

## The Seattle Longitudinal Study (SLS)

The SLS began in 1956 as a cross-sectional study and continued as a longitudinal study. Its goal was to study age-related changes in a number of cognitive abilities and identify antecedents (causes?) of those changes. Noting trends might suggest interventions that improve performance or delay the onset of age-related pathologies such as dementia. ([[COGS 14A Lecture 22 Slides.pdf#page=28|S28]])

Multiple cohorts, meaning groups of people within certain age ranges, were added over time. ([[COGS 14A Lecture 22 Slides.pdf#page=29|S29]])

> [!figure] Table: SLS study waves from 1956 to 1998
> Columns are the waves (1956, 1963, 1970, 1977, 1984, 1991, 1998), and each wave lists the samples tested, labeled S for sample and T for time of measurement, with sample sizes. Early samples reappear in later waves, and new samples are added at each wave. ([[COGS 14A Lecture 22 Slides.pdf#page=29|S29]])

The study measured six cognitive abilities, so many dependent measures were tracked over time in a repeated measures design: ([[COGS 14A Lecture 22 Slides.pdf#page=30|S30]])

| Ability | What it covers |
| --- | --- |
| Verbal comprehension | Passive vocabulary |
| Spatial orientation | Visualize and manipulate spatial configurations |
| Inductive reasoning | Understand novel concepts and planning |
| Numeric ability | Work with numerical relationships and numbers |
| Perceptual speed | Visual perception during search tasks |
| Verbal memory | Memory for lists |

### Differences versus changes

> [!figure] Line graph: age-related differences, cross-sectional data
> Mean T-scores for six abilities are plotted against age (25 to 81). Most abilities decline gradually starting at age 25, while numeric and verbal abilities appear to improve until mid-life. ([[COGS 14A Lecture 22 Slides.pdf#page=31|S31]])

> [!figure] Line graph: age-related changes, longitudinal data
> Mean T-scores for the same abilities are plotted against age (25 to 88) for the total sample, tracking the same individuals over time. A different pattern emerges: the pattern differs from the cross-sectional graph, with red arrows marking the end-points at the oldest ages. ([[COGS 14A Lecture 22 Slides.pdf#page=32|S32]])

The mismatch between the two analyses is due to cohort effects: people of different generations have different abilities at the same age. Different experiences by cohort, such as education, nutrition and history effects, lead to differences in ability. ([[COGS 14A Lecture 22 Slides.pdf#page=33|S33]])

> [!warning] Common confusion
> Differences (cross-sectional) are not changes (longitudinal). A cross-sectional group difference can reflect generation rather than aging. ([[COGS 14A Lecture 22 Slides.pdf#page=33|S33]])

## Age-related brain differences and changes

Past research suggests different brain regions show different patterns of gray matter volume loss. This is cross-sectional data, and most studies you will hear about regarding aging are cross-sectional. ([[COGS 14A Lecture 22 Slides.pdf#page=36|S36]])

> [!figure] Scatterplots: adjusted volume against age in three brain regions
> Three panels (lateral prefrontal cortex, primary visual cortex, hippocampus) plot adjusted volume (cm3) against age in years, each with a fitted line. The regions show different patterns of decline with age. ([[COGS 14A Lecture 22 Slides.pdf#page=36|S36]])

Two large longitudinal projects illustrate the approach: ([[COGS 14A Lecture 22 Slides.pdf#page=37|S37]], [[COGS 14A Lecture 22 Slides.pdf#page=38|S38]])

| | PING | ABCD |
| --- | --- | --- |
| Full name | Pediatric Imaging, Neurocognition, and Genetics | Adolescent Brain Cognitive Development |
| Scope | Multi-site; neurodevelopmental histories, mental and emotional health, brain imaging and genotypes for over 1,000 children aged 3 to 20 | Largest long-term study of brain development and child health in the US; 21 sites; 11,800 children aged 9-10 |
| Follow-up | A longitudinal study (PLING) examined how experiences like music training and martial arts training affect brain development over time | Participants followed for 10 years; behavioral testing and interviews semi-annually and annually; high resolution MRI every two years |
| Data | Shared with other researchers to investigate development and treatment of mental disorders, addictions, and academic problems | Shared (minus personally identifying information) with researchers worldwide |

## Know for the exam

- [ ] Compute and compare row and column marginal means in a 2 x 2 table, and say which are main effects ([[COGS 14A Lecture 22 Slides.pdf#page=5|S5]])
- [ ] Build and read a graph of cell means: DV on the y-axis, variable with most levels on the x-axis, parallel lines mean no interaction ([[COGS 14A Lecture 22 Slides.pdf#page=6|S6]])
- [ ] Classify a graph as showing main effects and/or an interaction, remembering that an interaction may drive apparent main effects ([[COGS 14A Lecture 22 Slides.pdf#page=12|S12]])
- [ ] State the three null hypotheses and three F ratios of a two-way ANOVA ([[COGS 14A Lecture 22 Slides.pdf#page=14|S14]])
- [ ] Explain why one factorial design beats many t-tests, and why ANOVA alone doesn't locate specific effects ([[COGS 14A Lecture 22 Slides.pdf#page=15|S15]])
- [ ] Describe three-factor and mixed designs and why sex is included as a subject variable ([[COGS 14A Lecture 22 Slides.pdf#page=17|S17]], [[COGS 14A Lecture 22 Slides.pdf#page=18|S18]])
- [ ] Compare cross-sectional and longitudinal studies: design, what each finds, advantages, disadvantages ([[COGS 14A Lecture 22 Slides.pdf#page=22|S22]], [[COGS 14A Lecture 22 Slides.pdf#page=23|S23]])
- [ ] Distinguish trend from cohort studies and prospective from retrospective research ([[COGS 14A Lecture 22 Slides.pdf#page=24|S24]], [[COGS 14A Lecture 22 Slides.pdf#page=25|S25]])
- [ ] Explain cohort effects and why SLS cross-sectional and longitudinal results differ ([[COGS 14A Lecture 22 Slides.pdf#page=33|S33]])
