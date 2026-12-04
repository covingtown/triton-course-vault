# COGS 14A — Lecture 21: Finishing Quasi-experiments; Factorial Designs

> [!abstract] Executive Summary & Scope
> This study guide finalizes methodological frameworks for quasi-experimental designs and expands into multifactorial experimental designs (Factorial Designs). Quasi-experiments allow empirical inquiry without random assignment, though they face substantial internal validity threats (history, maturation, testing, attrition, selection bias, and regression toward the mean) which are mitigated via time-series and non-equivalent control group structures. To evaluate multiple independent variables simultaneously, researchers utilize factorial designs ($A \times B$, $A \times B \times C$) and Analysis of Variance (ANOVA). Factorial designs isolate main effects (the independent effect of a single factor) and interaction effects (where the effect of one factor depends on the level of another), providing massive statistical efficiency and deeper cognitive insights compared to running isolated pairwise t-tests.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Quasi-Experimental Designs & Internal Validity Threats (Slides 5–14)
*   **Definition & Purpose:** Quasi-experimental designs allow researchers to gather empirical data without the strict random assignment required in true experimental studies (Slides 5–6). 
    *   They incorporate control groups or multiple measures (or both).
    *   They are stronger than pre-experimental designs (e.g., simple one-group pretest-posttest designs like measuring unemployment once before and once after an economic stimulus without a control group, Slides 8–9), but retain weaker causal explanations than true experiments.
*   **Non-Equivalent Control Group Designs:** Helpful when a valid comparison group exists, but measuring the sample multiple times is impractical or expensive (e.g., prohibitive costs preventing a time-series design) (Slide 6).
*   **Threats to Internal Validity & Methodological Solutions (Slides 10–13):**
    *   *History Effects:* The dependent variable changes due to external, unmeasured historical events unrelated to the study (e.g., general parenting strategies improving infant mortality at the exact time of a nutrition study). *Solution:* Single or multiple time-series designs.
    *   *Maturation Effects:* The dependent variable changes due to internal developmental or biological processes within the participant (e.g., children growing heavier naturally over a school year, raising questions about school lunch programs). *Solution:* Use a matched, non-equivalent control group or a time-series design to watch for abrupt structural changes in the series.
    *   *Testing Effects:* The act of being tested alters participant behavior in subsequent measurements. *Solution:* Use a similar non-equivalent control group or time-series designs.
    *   *Subject Attrition / Mortality:* Participants systematically drop out of specific conditions (e.g., disliking a nutrition program). *Solution:* No direct procedural solution exists since groups are unassigned; researchers must continuously monitor and document attrition patterns.
    *   *Selection Bias:* Comparison groups are assigned via non-random mechanisms (particularly severe in "natural experiments" driven by organic pathologies like strokes or tumors). *Solution:* Attempt time-series designs or matched non-equivalent control groups.
    *   *Interaction of Selection Bias with Confounds:* One comparison group is disproportionately affected by a secondary confound (e.g., better outside parenting strategies selectively boosting the pre-natal nutrition group). *Solution:* Multiple time-series designs.
    *   *Regression Toward the Mean:* Extreme initial scores naturally drift back toward population averages upon re-testing. *Solution:* Time-series designs to average out extreme scores, or matched non-equivalent control groups.

### Comparing Groups, Variances, and One-Factor ANOVAs (Slides 15–18)
*   **The General Comparative Ratio:** Statistical hypothesis testing evaluates whether the variability *between* groups exceeds the variability *within* groups, recognizing that sampling error guarantees groups will almost never yield identical means (Slide 15):
    $$\frac{\text{Difference between groups}}{\text{Difference within groups}} = \frac{\text{Effect of independent variable} + \text{Error}}{\text{Error}}$$
*   **Test Statistics Evolution (Slide 16):**
    *   *Student's t-test:* Compares means of exactly two samples ($H_0: \mu_1 = \mu_2$, two-tailed).
    *   *Fisher's F-test (ANOVA):* Compares more than two samples (e.g., testing drug levels at 0mg, 25mg, and 50mg) and examines multiple independent variables simultaneously.
*   **One-Factor (One-Way) ANOVA (Slides 17–18):**
    *   Examines multiple levels of a single independent variable (factor) simultaneously.
    *   *Treatment Effect:* The existence of at least one significant difference among the population means ($H_0: \mu_1 = \mu_2 = \mu_3 = \dots = \mu_n$; $H_1$: The null is false).
    *   Can be structured as between-subjects or within-subjects (though frequently within-subjects in cognitive paradigms, such as comparing neutral, positive, and negative affective primes: $H_0: \mu_{\text{neutral}} = \mu_{\text{positive}} = \mu_{\text{negative}}$) (Slide 18).

### Factorial Designs: Architecture and Mechanics (Slides 19–21)
*   **Definition:** A factorial design is an experimental setup that simultaneously examines the effects of two or more independent variables (factors) on a single dependent variable (e.g., reaction time in a visual feature search or flanker task) (Slides 19–21).
*   **Nomenclature:** Factorial designs are denoted by their factor dimensions (e.g., $2 \times 2$, $2 \times 3$, $2 \times 2 \times 3$). The digits represent the number of *levels* associated with each independent variable (Slide 19).
    *   *2 x 2 Factorial Design:* Two independent variables, each with two levels (e.g., 2 Sexes [Male, Female] $\times$ 2 Drug Conditions [Placebo, 25mg]) (Slide 20).
    *   *2 x 3 Factorial Design:* Two independent variables, one with two levels and one with three levels (e.g., 2 Sexes $\times$ 3 Drug Conditions [Placebo, 25mg, 50mg]) (Slide 20). Adding a "negative" affective condition to a neutral/positive flanker task converts a $2 \times 2$ design into a $2 \times 3$ design by adding a level, not a brand-new independent variable (Slide 21).

### Interpreting Effects in $2 \times 2$ Factorial Designs (Slides 22–34)
*   **Possible Experimental Outcomes (Slide 25):**
    1.  Significant difference across levels of Factor A (Main effect of Factor A, e.g., caffeine vs. no caffeine).
    2.  Significant difference across levels of Factor B (Main effect of Factor B, e.g., sleep-deprived vs. non-sleep-deprived).
    3.  Interaction effect (Factor A affects the dependent variable differently depending on the specific level of Factor B).
    4.  Null result across all conditions.
*   **Statistical Hypotheses for a $2 \times 2$ Design (Slide 26):**
    *   $H_0: \mu_1 = \mu_2$ (No main effect due to row factor / caffeine).
    *   $H_0: \mu_1 = \mu_2$ (No main effect due to column factor / sleep deprivation).
    *   $H_0$: There is no interaction between caffeine and sleep deprivation.
    *   $H_1$: The null is false (applies to all null hypotheses).
*   **Cell Means and Marginal Means (Slides 32–33):**
    *   *Cells:* Individual treatment combinations containing a value of the dependent variable influenced by both independent variables.
    *   *Marginal Means:* The row and column averages calculated by collapsing across the levels of the other independent variable. Used to evaluate main effects.
*   **Graphical Construction & Interpretation Rules (Slide 34):**
    1.  The dependent variable is *always* placed on the y-axis.
    2.  The independent variable with the *most levels* is placed on the x-axis.
    3.  Cell means for the second independent variable are plotted as points and connected with lines (for continuous data).
    4.  *Evaluating Interactions:* **Parallel lines** indicate the absence of an interaction effect. Non-parallel lines (converging, diverging, crossing) indicate an interaction.
    5.  *Evaluating Main Effects:* Average the values of the marginal means to see if significant differences exist between levels.

### Higher-Order Factorial Designs ($2 \times 3$ and $2 \times 2 \times 3$) (Slides 41–45)
*   **$2 \times 3$ Factorial Design Example:** Examines caffeine (2 levels: caffeine vs. no caffeine) across three levels of sleep deprivation (Heavy, Mild, None), creating 6 distinct experimental groups within a single study (replacing 9 separate pairwise t-tests) (Slides 41–43).
    *   Utilizes a single two-way ANOVA yielding three distinct $F$-tests ($F_{\text{columns}}$, $F_{\text{rows}}$, $F_{\text{interaction}}$) (Slide 42).
*   **Three-Factor ($2 \times 2 \times 3$) Designs (Slides 44–45):**
    *   Simultaneously manipulates three independent variables with varying levels.
    *   Can incorporate **mixed designs** combining within-subject and between-subject factors. For example, a three-factor mixed design evaluating Sleep Deprivation (Within-group factor, 3 levels) crossed with Caffeine (Between-group factor, 2 levels) and Sex (Between-group factor, 2 levels) requires a three-way ANOVA (Slide 45).

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Quasi-Experimental Design** | An empirical research design that incorporates comparison groups or multiple measures without utilizing random assignment, providing stronger control than pre-experimental designs but yielding weaker causal inferences than true experiments. |
| **History Effect** | An internal validity threat where the dependent variable changes due to unmeasured external events occurring concurrently with the experimental manipulation, controlled via single or multiple time-series designs. |
| **Maturation Effect** | An internal validity threat driven by organic, developmental, or internal psychological changes within participants over time, mitigated by using matched non-equivalent control groups or time-series structures. |
| **Selection Bias** | A confounding threat caused by assigning participants to comparison groups via non-random, self-selecting, or naturally occurring pathological mechanisms (e.g., stroke or tumor groups). |
| **Regression Toward the Mean** | A statistical phenomenon where participants who yield extreme scores on initial testing naturally drift closer to the population mean upon subsequent measurement, countered via time-series averaging. |
| **One-Factor ANOVA** | An omnibus statistical test comparing the variability *between* multiple sample groups against the variability *within* groups to evaluate whether at least one population mean differs across levels of a single independent variable. |
| **Factorial Design** | An experimental architecture that simultaneously manipulates two or more independent variables (factors) to evaluate individual main effects and joint interaction effects on a dependent variable. |
| **Main Effect** | The independent, overall statistical effect of a single factor averaged across all levels of any other concurrent independent variables in a factorial design. |
| **Interaction Effect** | A combined effect occurring when the effect of one independent variable on the dependent variable changes depending on the specific level of a second independent variable. |
| **Marginal Mean** | The arithmetic mean calculated by averaging cell means across the rows or columns of a factorial design matrix, representing the main effect of a single factor isolated from the other factor. |
| **Mixed Factorial Design** | A complex experimental design containing a combination of both *within-subjects* independent variables and *between-subjects* independent variables, analyzed via multi-way ANOVAs. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Experimental Design Selection"] --> B["True Experiment (Random Assignment)"]
    A --> C["Quasi-Experiment (No Random Assignment)"]
    A --> D["Pre-Experiment (Weakest Control)"]
    
    C --> C1["Non-Equivalent Control Group Design"]
    C --> C2["Single Time-Series Design"]
    C --> C3["Multiple Time-Series Design"]
    
    A --> E["Multifactorial Experimental Designs"]
    E --> E1["One-Factor ANOVA (1 IV, Multiple Levels)"]
    E --> E2["Factorial Design (2+ IVs)"]
    
    E2 --> F2["2 x 2 Factorial Design"]
    E2 --> F3["2 x 3 Factorial Design"]
    E2 --> F4["2 x 2 x 3 Mixed Factorial Design"]
    
    F2 --> G1["Main Effect Factor A"]
    F2 --> G2["Main Effect Factor B"]
    F2 --> G3["Interaction Effect (Parallel vs Non-Parallel Lines)"]
```

---

## 4. Quantitative & Statistical Formalism

### Comparative Group Variance Ratio
$$\frac{\text{Difference between groups}}{\text{Difference within groups}} = \frac{\text{Effect of independent variable} + \text{Error}}{\text{Error}}$$

### $2 \times 3$ Factorial Design ANOVA F-Ratios
$$F_{\text{columns}} = \frac{\text{Between columns variability}}{\text{Within cells variability}}$$

$$F_{\text{rows}} = \frac{\text{Between rows variability}}{\text{Within cells variability}}$$

$$F_{\text{interaction}} = \frac{\text{Interaction variability}}{\text{Within cells variability}}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Internal Validity Threats in Quasi-Experiments
> A developmental psychology research team measures children's aggressive behavior in a public school system before and after introducing a mandatory anti-bullying seminar. Without a control group, the researchers observe a significant decrease in aggression scores over the academic year. However, a critic argues that children naturally mature, learn emotional regulation, and change socially over a full school year independently of the seminar. What specific internal validity threat is the critic describing, and what design modification would best control for it?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The critic is describing a **maturation effect**, where the dependent variable changes due to internal, developmental processes internal to the participant rather than the experimental intervention. To control for this threat, the researchers should incorporate a **matched, non-equivalent control group** (a group of children of the same age from a different school who do not receive the seminar) or transition to a **time-series design** to detect sharp, discontinuous changes in the trend line at the exact moment of intervention rather than gradual developmental shifts.

---

> [!question] Drill 2: Interpreting Factorial Interactions from Graphs
> In a $2 \times 2$ factorial design examining visual feature search times, researchers plot reaction time on the y-axis and sleep condition (Sleep Deprived vs. Non-Sleep Deprived) on the x-axis, with separate connected lines representing Caffeine (Caffeine vs. No Caffeine). When analyzing the graph, a student observes that the line for "Caffeine" and the line for "No Caffeine" run completely parallel to one another across both sleep conditions. What does this geometric parallelism indicate regarding statistical effects?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Perfectly parallel lines indicate the **complete absence of an interaction effect** between caffeine and sleep deprivation. This means that the effect of caffeine on visual search reaction time is constant and does not depend on whether the participant is sleep-deprived or well-rested (i.e., one independent variable is not influencing the operation of the other independent variable). Main effects may still be present, but the joint combination produces no interaction.