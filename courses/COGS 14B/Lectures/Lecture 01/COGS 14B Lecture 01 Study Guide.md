# COGS 14B Lecture 01: Research Methods

## What this lecture is about

Empirical research in cognitive science uses two basic methodologies: the correlational method and the experimental method ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=2|S2]]). The correlational method observes whether variables are related, but a relationship alone does not show that one variable causes the other ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=13|S13]]). A true experiment has manipulation, control and random assignment ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=22|S22]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=26|S26]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=31|S31]]) and can provide evidence of causality ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=37|S37]]). The key vocabulary: independent and dependent variables, confounds, sampling error.

## The two methodologies

| Method | What it does |
| --- | --- |
| Correlational method | Observes two or more variables to determine if there is a relationship between them ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=4\|S4]]) |
| Experimental method | Manipulates a variable and controls others; can provide evidence of causality ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=22\|S22]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=26\|S26]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=37\|S37]]) |

## The correlational method

Two or more variables are observed to determine if there is a *relationship* between them ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=4|S4]]).

Ice cream sales and murders make an example. Both go up together, and plotting sales on the x-axis against murders on the y-axis gives a cloud of points rising from lower left to upper right ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=7|S7]]).

> [!figure] Scatterplot: ice cream sales against murders
> Blue dots are plotted with Ice Cream Sales on the x-axis and Murders on the y-axis. The cloud of points trends upward: more ice cream sales go with more murders. ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=7|S7]])

The relationship is real in the data, but it does not mean ice cream causes murder ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=13|S13]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=18|S18]]). That is the central warning of this method.

### Correlation does not imply causation

The error has the name the Latin phrase "Cum hoc ergo propter hoc", and its English version: "Correlation does not *imply* causation" ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=18|S18]]). A correlation can fail to show causation in three ways.

1. **The cause could go in the other direction** ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=13|S13]]).
2. **A coincidence.** The relationship is a coincidence ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=13|S13]]).
3. **An unseen third variable.** The relationship is due to some unseen, unmeasured or unknown third variable, a "confounding variable" ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=13|S13]]).

> [!definition] Spurious correlation
> An observed mathematical relationship between two variables that is due to some unseen, unmeasured or unknown third variable. It is sometimes referred to as a confounding. ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=8|S8]])

News headlines show how easily correlations get read as causes. Three headlines: one claims that lots of candy could lead to violence, another that drinking more diet soda means gaining more weight, and a third reporting that murder rates affect IQ test scores ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=9|S9]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=10|S10]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=11|S11]]).

Examples of each failure follow.

- **A coincidental temporal relationship.** Signs of autism appear immediately following mandatory vaccinations ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=14|S14]]). The two events occur close in time, which is not evidence that one causes the other.
- **A third variable.** Whether or not someone buys bird seed is one of the strongest predictors of how responsible they will be with money ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=15|S15]]). Buying bird seed does not make someone responsible; the pattern needs some other, third variable behind both. What that variable is stays unexplained.
- **Causation going in the other direction, with a "confounding" mediating variable.** Coffee is pictured with an arrow, miscarriage with an arrow, and a book (*Expecting Better*, Emily Oster) sits between them ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=16|S16]]). The argument is not spelled out.

> [!figure] Diagram: coffee, miscarriage and a mediating variable
> Coffee is pictured with an upward arrow, miscarriage is pictured with an upward arrow, and a book cover (*Expecting Better* by Emily Oster) sits between them. Its title ties it to causation going in the other direction with a mediating variable; no further explanation is given. ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=16|S16]])

- **More spurious correlations.** A chart pairs the number of people who drowned by falling into a pool with the number of films Nicolas Cage appeared in, 1999 to 2009; the two lines rise and fall together ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=17|S17]]).

> [!figure] Line chart: pool drownings and Nicolas Cage films, 1999 to 2009
> Two lines share a time axis and move together: pool drownings and the number of films Nicolas Cage appeared in. No data points are labelled, so none are given here. ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=17|S17]])

> [!warning] Common confusion
> A strong, real relationship between two variables is not evidence that one causes the other. Ask three questions: could the cause run the other way, is it a coincidence, and is an unmeasured third variable behind both? ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=13|S13]])

## The experimental method

A true experiment has three characteristics: manipulation, control, and random assignment ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=22|S22]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=26|S26]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=31|S31]]).

```mermaid
flowchart TD
    A[Characteristics of a True Experiment] --> B[Manipulation]
    A --> C[Control]
    C --> D[Random Assignment]
```
Structure of the characteristics ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=31|S31]]).

### Manipulation: independent and dependent variables

**Manipulation** means the experimenter has manipulated some independent variable to see the effect it has on the dependent variable ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=22|S22]]).

> [!definition] Independent variable (IV)
> In an experiment, what is manipulated or changed by the experimenter. "Levels" of the IV are the different types of treatments or conditions, for example caffeine or no caffeine before an exam. ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=23|S23]])

> [!definition] Dependent variable (DV)
> In an experiment, what is measured. ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=24|S24]])

The IV is what the experimenter changes ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=23|S23]]); the DV is what is measured ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=24|S24]]).

### Control and confounding variables

**Control** means extraneous variables are held constant across the levels of the independent variable ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=26|S26]]).

> [!definition] Confounding variable
> A variable that is not the focus of the study but is related to both the independent variable (IV) and the dependent variable (DV) in a way that it creates a false or misleading association between them. ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=27|S27]])

A confound is also described as an uncontrolled variable that compromises the interpretation of an analysis ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=28|S28]]).

> [!example] Worked example: word pronunciation and recall
> Question: does ease of word pronunciation affect recall? The first design compares "Heteroskedasticity" versus "dog" ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=28|S28]]).
>
> The problem: word length. A difference in recall could be due to the confound of word length rather than pronunciation ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=28|S28]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=29|S29]]).
>
> The fix: manipulate ease of pronunciation while controlling for length. The pair "Niche" versus "Beach" is the contrast shown ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=29|S29]]).

```mermaid
flowchart LR
    A[Ease of word pronunciation] --> B[Recall]
    C[Word length] <--> A
    C -.-> B
```
Ease of word pronunciation is the variable of interest, recall is the outcome, and word length is linked to pronunciation and to recall ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=29|S29]]).

### Random assignment

> [!definition] Random assignment
> The process of assigning treatments (levels of the IV) to subjects so that only chance is responsible for which treatment each subject receives. ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=32|S32]])

It ensures that there are no systematic differences across groups before treatment: groups will only differ due to chance ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=32|S32]]). Random assignment is listed under Control ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=31|S31]]).

Chance still leaves some differences, and these are called sampling error.

> [!definition] Sampling error
> The discrepancy (or amount of error) that exists between a sample statistic and the corresponding population parameter. ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=34|S34]])

The illustration is a population of 149 COGS 14b students and two samples of five students each ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=33|S33]]).

| | Average Age | Average IQ | Gender |
| --- | --- | --- | --- |
| Population Parameters | 19.8 | 110.5 | 55% Female, 45% Male |
| Sample 1 Statistics | 21.8 | 106.2 | 40% Female, 60% Male |
| Sample 2 Statistics | 19.2 | 112.2 | 80% Female, 20% Male |

([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=33\|S33]])

Sample 1 and Sample 2 each differ from the population parameters and from each other; the discrepancy between a sample statistic and its parameter is sampling error ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=33|S33]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=34|S34]]).

### Why experiments can show causality

A true experiment can provide evidence of causality ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=37|S37]]).

### Correlational versus experimental

| | Correlational | Experimental |
| --- | --- | --- |
| What happens | Variables are observed ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=4\|S4]]) | An IV is manipulated and its effect on the DV is measured ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=22\|S22]]) |
| Extraneous variables | Not stated | Held constant across levels of the IV ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=26\|S26]]) |
| Evidence of causality | Does not imply causation ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=13\|S13]]) | Can provide evidence of causality ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=37\|S37]]) |

## Progress checks

**Headspace.** Students either use Headspace, a mindfulness app, all quarter or don't use the app. At the end of the quarter the Headspace group had better test scores ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=38|S38]]). Evaluate this study. Note what the description contains: students either use the app or don't, and nothing says that chance assigned them to groups. Compare this with the definition of random assignment ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=32|S32]]).

**Classical music.** Researchers investigate whether listening to classical music improves cognitive ability. One group listens to classical music while studying, another studies in silence, and both take the same test ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=40|S40]]).

| Question | Options |
| --- | --- |
| What is the construct? ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=40\|S40]]) | A: Cognitive ability; B: Scores on the Memory test; C: Listening to Classical Music v. Silence |
| What is the independent variable? ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=41\|S41]]) | same three options |
| What is the dependent variable? ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=42\|S42]]) | same three options |

The IV is what is manipulated ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=23|S23]]) and the DV is what is measured ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=24|S24]]); the slides mark no answer to these questions. The word "construct" is not defined on any slide.

## Know for the exam

- [ ] Define the correlational method and say what it can and cannot show ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=4|S4]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=13|S13]]).
- [ ] Explain "Correlation does not imply causation" and name the ways a correlation can fail to show causation: reverse direction, coincidence, an unseen third variable ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=13|S13]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=18|S18]]).
- [ ] Define spurious correlation and give an example ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=8|S8]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=17|S17]]).
- [ ] List the characteristics of a true experiment: manipulation, control, random assignment ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=22|S22]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=26|S26]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=31|S31]]).
- [ ] Define independent variable, levels of the IV, and dependent variable, and identify them in a described study ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=23|S23]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=24|S24]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=41|S41]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=42|S42]]).
- [ ] Define a confounding variable and fix it by control, as in the pronunciation and word length example ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=27|S27]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=29|S29]]).
- [ ] Define random assignment and say what it ensures ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=32|S32]]).
- [ ] Define sampling error and read it off population parameters and sample statistics ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=33|S33]], [[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=34|S34]]).
- [ ] Say why a true experiment can provide evidence of causality ([[COGS 14B Lecture 01 Slides - Research Methods.pdf#page=37|S37]]).
