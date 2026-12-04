# COGS 14A — Lecture 26: Wrap-up & Review

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture provides a comprehensive synthesis and methodological review of the empirical research designs, statistical frameworks, and observational protocols covered across weeks 7 through 10 of COGS 14A (Slides 1–53). The curriculum emphasizes the historical transition toward probabilistic, systematic, controlled, and transparent nomothetic research pioneered by Gosset, Fisher, and Pearson `(Slides 3–4)`. Key methodological categories include controlled between-groups, within-subjects, mixed, factorial, quasi-experimental, cross-sectional, longitudinal, naturalistic/participant observational, and single-subject designs `(Slide 5)`. The guide establishes rigorous criteria for evaluating causal inference, managing experimental confounds (e.g., sampling bias, selection bias, history, maturation, regression toward the mean, and order effects), interpreting multi-factor ANOVA interactions, and understanding the epistemological boundaries between laboratory control and ecological validity.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Historical Foundations & Research Frameworks `(Slides 3–5)`
* **Transformation of Scientific Practice**: Early 20th-century research shifted from certainty-based inquiry to probabilistic methods, establishing systematic, controlled, and transparent experimental protocols `(Slide 4)`.
* **Key Historical Figures**: Contributions from Gosset, Fisher, and Pearson laid the mathematical and statistical groundwork primarily utilized in **nomothetic research** (aimed at establishing general laws and behavioral principles) `(Slide 4)` vs. **idiographic research** (focused on single individuals) `(Slide 44)`.
* **Core Methodological Menu**: The course examines a spectrum of designs—correlational data, between-group, within-subjects, mixed designs, pre-experiments, quasi-experiments, factorial designs, cross-sectional/longitudinal studies, naturalistic/participant observations, field experiments, and case studies/single-subject designs `(Slide 5)`. Each design requires strict adherence to ethical, measurement, and validity controls `(Slide 5)`.

### Controlled Between-Groups Experiments `(Slides 6–8)`
* **Two Basic Requirements for Causal Inference**:
  1. *Equivalence*: The groups (e.g., control vs. experimental) must be equivalent before independent variable manipulation `(Slide 6)`.
  2. *Confraund-Free*: The experimental design must be free of extraneous confounds that influence the dependent variable and distort interpretation `(Slide 6)`.
* **Critical Vocabulary Distinctions**:
  * **Sampling Error**: The mismatch between sample statistics and population parameters due to inherent population variability, ensuring sample statistics never match exactly except by chance `(Slide 7)`.
  * **Sampling Bias**: Recruitment practices that cause a sample to be unrepresentative of the target population `(Slide 7)`.
  * **Selection Bias**: Errors during participant assignment to experimental conditions where the experimenter or participant creates a confound `(Slide 7)`.
  * **Nuisance Variables**: Extraneous variables that increase within-group variability, elevating the probability of **Type II errors** `(Slide 7)`.
  * **Confounds**: Extraneous variables providing alternative explanations for observed effects, primarily associated with **Type I errors** `(Slide 7)`.
* **Trade-Offs**: Between-groups designs expose participants to only one independent variable level (simplifying causal comparisons and reducing attrition), but require larger participant pools, risk differential demand characteristics and differential treatment, and introduce subject variable error variance `(Slide 8)`.

### Within-Subjects & Mixed Designs `(Slides 9–15)`
* **Within-Subjects (Repeated Measures)**: All participants experience all levels of the independent variable, making each participant their own control `(Slide 9)`. This eliminates inherent subject variable differences, drastically reduces error variability, and requires fewer participants `(Slide 9)`.
* **Mixed Designs**: Combines within-subject comparisons (for repeated manipulations) with between-group comparisons (for subject variables such as sex or age) `(Slides 9, 11)`.
* **Carryover & Order Effects**:
  * **Practice Effects**: Performance improves with task repetition; early trials may show worse performance than later trials, especially on difficult tasks `(Slide 12)`. Controlled via counterbalancing and practice trials `(Slide 12)`.
  * **Fatigue Effects**: Loss of attention and progressive performance decrements on boring tasks `(Slide 12)`.
* **Confounds Due to Time**:
  * **History Effects**: Life events outside the experiment occurring between testing sessions (e.g., midterms, sleep loss) `(Slide 13)`.
  * **Maturation Effects**: Behavioral changes over time due to physical growth, learning, or hunger `(Slide 13)`.
  * **Testing Effects**: Performance score changes resulting from habituation and familiarity with the testing task rather than true skill enhancement `(Slide 13)`.

### Quasi-Experimental & Factorial Designs `(Slides 16–31)`
* **Quasi-Experiments**: Gather important data without full randomization (though possessing control groups or multiple measures); yield weaker causal explanations than true experiments `(Slide 16)`. Vulnerable to **regression toward the mean** when extreme initial scores naturally pull subsequent measures toward the population average `(Slides 19–20)`.
* **Factorial Designs**: Simultaneously examine the effects of two or more independent variables (factors) on a dependent variable `(Slide 23)`. Denoted as $A \times B$ or $A \times B \times C$, where the numerical values indicate the number of levels per factor `(Slide 23)`.
  * *Statistical Analysis*: Evaluated via multi-way ANOVAs (e.g., Two-Way ANOVA for a $2 \times 3$ design) examining row marginal means (Main Effect A), column marginal means (Main Effect B), and cell interactions `(Slides 21, 25, 28)`.

### Developmental, Observational, & Single-Subject Methodologies `(Slides 32–47)`
* **Cross-Sectional vs. Longitudinal Studies**:
  * *Cross-Sectional*: Collects data at one point in time across different age groups (between-group design); cost-efficient, but confounded by **cohort effects** (differences due to separate generational development rather than aging) `(Slide 32)`.
  * *Longitudinal*: Collects data at multiple points in time to observe developmental change (within-group design, e.g., trend studies vs. cohort studies); superior for causal processes, but resource-intensive and vulnerable to attrition `(Slides 33–34)`.
* **Research Settings & Observational Methods**:
  * *Laboratory*: High precision and experimental control, but low ecological validity `(Slide 36)`.
  * *Natural Settings*: High ecological validity, utilizing naturalistic observation (covert/overt via desensitization and habituation) or participant observation (undisguised/disguised ethnographies, e.g., Ed Hutchins' Trobriand Island study) `(Slides 36–39)`.
  * *Data Collection Tools*: Narrative records, static/action checklists, and technology-mediated devices, employing event, time, or situation sampling `(Slides 40, 43)`.
* **Single-Subject Designs**: Idiographic research focusing on specific individuals via qualitative case studies (e.g., Phineas Gage) or systematic experimental single-subject designs (withdrawal $ABAB$, placebo $ABCb$, reversal, alternating-treatments, and multiple-baselines) `(Slides 44–45)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Sampling Error** | The statistical mismatch between sample statistics and population parameters caused by inherent population variability, guaranteeing that sample statistics will diverge by chance. |
| **Sampling Bias** | Systematic distortion in participant recruitment that yields an unrepresentative sample relative to the target population of interest. |
| **Selection Bias** | Methodological flaw occurring during participant assignment to experimental conditions where experimenters or participants selectively determine their condition, creating a confound. |
| **Nuisance Variables** | Extraneous variables that inflate within-group error variability, directly increasing the probability of committing a Type II error. |
| **Confounds** | Extraneous variables that offer plausible alternative explanations for an observed experimental effect, primarily driving Type I errors. |
| **Practice Effects** | A within-subjects carryover effect where task performance improves across successive trials due to skill acquisition rather than the independent variable. |
| **History Effects** | Time-based confounding events occurring outside the laboratory between repeated testing sessions (e.g., acute stress, sleep deprivation) that distort dependent variable scores. |
| **Regression Toward the Mean** | Statistical phenomenon where extreme initial measurement scores naturally drift closer to the population mean upon subsequent testing, often mistaken for experimental treatment effects. |
| **Factorial Design** | An experimental design that simultaneously manipulates two or more independent variables (factors) to evaluate main effects and interaction effects on a dependent variable. |
| **Cohort Effects** | Confounding variance in cross-sectional developmental studies caused by unique historical, social, or cultural experiences shared by an age cohort rather than true biological aging. |
| **Alternating-Treatments Design** | A single-subject experimental design that rapidly alternates between two or more distinct treatment conditions to compare their relative effects on the same dependent variable. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Research Question / Hypothesis"] --> B{"Research Approach"}
    
    B -->|"Nomothetic (Group-Level)"| C{"Experimental Control Level"}
    B -->|"Idiographic (Single-Subject)"| D["Single-Subject Designs"]
    
    C -->|"True Experiment"| E["Randomized Between-Groups or Within-Subjects"]
    C -->|"Quasi-Experiment"| F["Non-Randomized Control / Time-Series"]
    C -->|"Observational / Descriptive"| G["Naturalistic or Field Settings"]
    
    D --> D1["Case Studies (Qualitative)"]
    D --> D2["Single-Subject Experiments (ABAB, Alternating Treatments)"]
    
    E --> E1["Factorial Designs (Multi-Factor ANOVAs)"]
    F --> F1["Threats: History, Maturation, Regression to Mean"]
    G --> G1["Naturalistic (Covert/Overt) & Participant Observations"]
```

---

## 4. Quantitative & Statistical Formalism

*(Note: While Lecture 26 serves as a qualitative review and wrap-up referencing overarching ANOVA hypothesis structures `(Slides 21, 27)` and sampling parameters `(Slide 7)`, core statistical mechanics rely on partitioning variance between groups versus within groups:)*

$$\text{Total Variance} = \text{Variance}_{\text{Between Groups}} + \text{Variance}_{\text{Within Groups}}$$

For a single-factor ANOVA testing multiple dosage levels `(Slide 21)`:
$$H_0: \mu_1 = \mu_2 = \mu_3 = \mu_4$$
$$H_1: \text{The null hypothesis is false (at least one population mean differs)}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Research Design Identification
> UCSD introduces a campus-wide wellness program. Students complete a 20-question well-being survey at the beginning of the academic year (pretest), in the middle, and at the end of the year (posttests). In a follow-up analysis, researchers compare program effectiveness across male and female student cohorts. How should this final study design be classified?
> A. Between-group design
> B. Within-subjects pretest/posttest design
> C. Within-subjects repeated measures design
> D. Mixed factorial design
>
> > [!faq]- Click to reveal solution
> > **Answer:** D. Mixed factorial design
> > **Explanation:** The study employs a within-subjects structure for tracking the same students across multiple time points (pretest, middle, end) relative to the wellness program, but incorporates a between-groups subject variable (sex: male vs. female) in the follow-up analysis. This combination of within-subject and between-group comparisons defines a mixed design `(Slides 10–11)`.

---

> [!question] Drill 2: Time-Based Confounds
> A university wellness program tracked student survey scores across the academic year and observed significant improvements in reported health and well-being. Which of the following represents a plausible history effect confound?
> A. Students became habituated to taking the survey and learned how they wanted to respond.
> B. Major campus-wide events or localized stress factors occurring between testing intervals influenced student responses.
> C. Natural physical maturation and aging occurred over the twelve-month period.
> D. Extreme initial survey scores naturally pulled subsequent measurements toward the population average.
>
> > [!faq]- Click to reveal solution
> > **Answer:** B. Major campus-wide events or localized stress factors occurring between testing intervals influenced student responses.
> > **Explanation:** History effects refer to coincidental life events or external occurrences outside the experiment (such as campus events or midterms) that happen over time and influence repeated measures. Option A describes testing effects, Option C describes maturation, and Option D describes regression toward the mean `(Slides 13, 15)`.

---

> [!question] Drill 3: Factorial Design Interpretation
> A researcher tests the effect of two study methods (flash cards vs. quizzes) across two distinct academic disciplines (math vs. neuroscience) on midterm exam scores. The data reveals no overall difference between math and neuroscience test scores, but flash cards yield significantly higher scores than quizzes, specifically driving a massive performance spike in neuroscience classes. What type of effects are present in this scenario?
> A. Two main effects
> B. One main effect (study practice) and one interaction effect
> C. Two main effects and two interaction effects
> D. Only an interaction effect with zero main effects
>
> > [!faq]- Click to reveal solution
> > **Answer:** B. One main effect (study practice) and one interaction effect
> > **Explanation:** There is a main effect of study practice because flash cards overall outperform quizzes across the board (marginal means: 88 vs. 80). However, there is no main effect of course type because overall math and neuroscience marginal means are identical (84 vs. 84). The differential impact of flash cards specifically in neuroscience compared to math demonstrates an interaction effect `(Slides 28, 31)`.

---

> [!question] Drill 4: Observational Methodology
> A market researcher wants to study supermarket purchasing behaviors (specifically why certain items like frozen pizza and beer are purchased together) without altering shopper behavior or interfering in any way. What observational methodology is optimal?
> A. Naturalistic, covert observation
> B. Naturalistic, overt observation with desensitization
> C. Undisguised participant observation
> D. Field experiment with active manipulation
>
> > [!faq]- Click to reveal solution
> > **Answer:** A. Naturalistic, covert observation
> > **Explanation:** Covert naturalistic observation minimizes interference and ensures shoppers do not alter their buying habits in response to being watched. Overt observation or participant observation risks introducing demand characteristics and altering natural behavior `(Slides 37–38, 41)`.

---

> [!question] Drill 5: Single-Subject Methodology
> A researcher wishes to compare the relative efficacy of two different methods for inducing sleep at night (meditation versus listening to the COGS 14A lecture podcast) on a single participant across several weeks. Which single-subject design is best suited for comparing these two treatments?
> A. ABAB withdrawal design
> B. ABCB placebo design
> C. Reversal design
> D. Alternating-treatments design
>
> > [!faq]- Click to reveal solution
> > **Answer:** D. Alternating-treatments design
> > **Explanation:** An alternating-treatments single-subject design rapidly alternates between two or more distinct treatment conditions (meditation vs. podcast) with the same dependent variable, allowing direct comparative evaluation within a single participant `(Slides 45–47)`.