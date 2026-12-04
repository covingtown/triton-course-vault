# COGS 14A — Lecture 19: Within-Groups Designs

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture explores **within-groups (within-subjects / dependent measures) experimental designs**, comparing them against traditional between-groups paradigms. In within-groups designs, every participant experiences all levels of the independent variable, effectively serving as their own control. This architectural choice eliminates subject-variable error variance and boosts statistical power, reducing the risk of Type II errors. However, within-groups designs introduce unique methodological challenges, specifically **demand characteristics** and **carryover (order) effects** (such as practice and fatigue effects). The lecture lays the groundwork for pretest-posttest designs, repeated-measures designs, and mixed designs, while foreshadowing quasi-experimental and pre-experimental methodologies.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Experimental Designs: Between-Groups vs. Within-Groups (Slides 5–8)
- **Between-Groups Requirements**: Controlled between-groups (between-subjects or independent-groups) experiments require two strict conditions (Slides 5, 7):
  1. The groups (e.g., control vs. experimental) must be **equivalent** before manipulating the independent variable.
  2. The experimental design must be **free of confounds** to allow valid causal inferences between the independent and dependent variables.
- **Between-Groups Trade-offs**: While simple and straightforward with no carryover effects, they require separate groups of participants for each level, increase attrition vulnerability, and suffer from **subject variables** (sex, age, motivation) creating nuisance variance and inflating error terms (Slide 6).
- **Within-Groups Architecture**: In within-subjects (dependent measures) designs, **all participants experience all levels of the independent variable**, meaning each participant acts as their own control (Slide 8). This eliminates inherent differences in subject variables, greatly reduces error variability, and requires fewer total participants—making it critical for specialized populations or expensive protocols (Slide 8).

### Statistical Mechanics & Error Variance Reduction (Slides 9–10)
- **General Group Comparison Formula**: The foundational ratio comparing experimental variability to error variability is expressed as (Slide 9):
  $$\frac{\text{Difference between groups}}{\text{Within-group difference}} = \frac{\text{Effect of independent variable} + \text{Error}}{\text{Error}}$$
- **Variance Subtraction**: Statistical tests for within-subjects experiments actively subtract common individual variability (Slide 10). By driving error variance down, the researcher increases the likelihood of detecting a true effect (if one exists), directly **decreasing the probability of a Type II error (a "miss")** while holding Type I error at alpha ($\alpha = 5\%$) (Slide 10).

### Core Taxonomies of Within-Subjects Designs (Slides 11–14)
- **1. Pretest-Posttest Design**: Participants are measured once before the independent variable is manipulated and once after (one order, one measure) (Slide 11). Common in therapeutic, training, and clinical studies where treatments (e.g., drug administration, reading programs) yield lasting effects (Slides 12–13).
- **2. Repeated-Measures Design**: Multiple measures are collected from each participant across various conditions or blocks of stimuli in any order (Slides 11, 14, 15). This is the standard paradigm in cognitive science, allowing thousands of trials (e.g., EEG/ERP recordings, Stroop interference tasks) per subject across multiple independent variable levels (Slides 15–17).
- **3. Mixed Designs (Cross-Over Repeated Measures)**: Combines within-subjects repeated measures with between-groups random assignment (e.g., half the participants experience Level 1 then Level 2 of a drug condition, while the other half experience Level 2 then Level 1) (Slide 18).

### Methodological Vulnerabilities in Within-Subjects Studies (Slides 21–24)
- **Demand Characteristics**: Because participants are repeatedly exposed to experimental stimuli over extended periods, they have increased opportunities to deduce the underlying experimental hypothesis and alter their behavior accordingly (Slide 22). **Mitigation strategies** include utilizing filler trials ("standards") to distract participants or designing complex primary tasks while isolating the core dependent measure of interest (Slide 22).
- **Carryover Effects (Order Effects)** (Slide 23):
  - **Practice Effects**: Participants improve as they gain familiarity with a task. Early blocks/trials may show degraded performance compared to later trials, especially in difficult paradigms like flanker tasks.
  - **Fatigue Effects**: As participants progress through long or monotonous tasks, loss of attention and cognitive exhaustion cause performance to degrade progressively.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Between-Groups Design** | An experimental architecture where separate groups of participants are exposed to only one level of the independent variable each; requires rigorous random assignment to ensure baseline equivalence and control nuisance subject variables. |
| **Within-Groups Design** | An experimental design where every participant experiences all levels of the independent variable, functioning as their own control to eliminate subject-variable error variance and maximize statistical power. |
| **Pretest-Posttest Design** | A within-groups design utilizing a single baseline measure taken before treatment administration, followed by a single post-treatment measure to evaluate lasting intervention effects. |
| **Repeated-Measures Design** | A within-subjects paradigm where multiple measurements are collected from each participant across various conditions, blocks, or stimuli, extensively utilized in cognitive and neuroimaging research. |
| **Mixed Design** | A hybrid experimental matrix combining within-subjects repeated measures with between-groups factors (e.g., cross-over drug administration studies). |
| **Demand Characteristics** | Cues within an experimental setting that allow participants to figure out the hypothesis, risking artificial behavioral modifications; mitigated via filler trials and complex task structures. |
| **Carryover (Order) Effects** | Methodological confounds where participation in an earlier experimental condition alters performance in subsequent conditions, encompassing both practice and fatigue effects. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Experimental Research Design"] --> B["Between-Groups / Independent Measures"]
    A --> C["Within-Groups / Dependent Measures"]
    A --> D["Mixed Designs / Cross-Over"]
    
    C --> E["Pretest-Posttest Design"]
    C --> F["Repeated-Measures Design"]
    
    E --> G["Measure 1 (Baseline)"]
    G --> H["Treatment / Intervention"]
    H --> I["Measure 2 (Post-Treatment)"]
    
    F --> J["Block 1 / Condition A"]
    F --> K["Block 2 / Condition B"]
    
    C --> L["Vulnerabilities & Confounds"]
    L --> M["Demand Characteristics"]
    L --> N["Carryover / Order Effects"]
    N --> O["Practice Effects"]
    N --> P["Fatigue Effects"]
```

---

## 4. Quantitative & Statistical Formalism

- **Group Variance Ratio**:
  $$\frac{\text{Difference between groups}}{\text{Within-group difference}} = \frac{\text{Effect of independent variable} + \text{Error}}{\text{Error}}$$
- **Statistical Error Reduction**:
  $$\text{Var}_{\text{within-subjects}} = \text{Var}_{\text{total}} - \text{Var}_{\text{between-subjects}}$$
  *(Subtracting common individual variability decreases the error term, reducing Type II error probability ($\beta$) while maintaining Type I error at $\alpha = 0.05$)* (Slide 10).

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Statistical Power & Error Variance
> Why does shifting from a between-groups design to a within-groups design reduce the probability of a Type II error (a "miss"), and how does this impact Type I error?
>
> > [!faq]- Click to reveal solution
> > **Answer:** In a within-groups design, each participant experiences all levels of the independent variable, serving as their own control. This eliminates baseline differences caused by subject variables (e.g., age, sex, motivation). Mathematically, statistical tests for within-subjects designs subtract this common individual variability from the error term. Because the error variance ($\text{Error}$) in the denominator of the test statistic is reduced, the sensitivity of the test increases, making it easier to detect a true experimental effect and lowering Type II error ($\beta$). The probability of a Type I error ($\alpha$) remains fixed at the designated alpha level (e.g., 5%) (Slide 10).

---

> [!question] Drill 2: Methodological Choice in Clinical Trials
> A pharmaceutical company is conducting clinical trials to test a new antibiotic for strep throat compared against an older existing drug (Slides 19–20). Explain why a within-groups repeated-measures design is inappropriate for this specific scenario, and identify the correct design.
>
> > [!faq]- Click to reveal solution
> > **Answer:** A repeated-measures within-group design is inappropriate because administering the first drug (either the new or old antibiotic) successfully cures the strep throat infection. Once cured, the participant no longer has the condition, making it impossible to subsequently administer the second drug to the same individual. Therefore, a **between-groups design** must be used, where different groups of participants receive only one drug each (Slide 20).

---

> [!question] Drill 3: Identifying Confounds in Repeated Measures
> A cognitive scientist designs a repeated-measures experiment where participants complete 50 consecutive blocks of a demanding flanker task. By block 45, participants' reaction times are significantly faster, but their error rates spike drastically. What two distinct carryover effects are operating here, and what methodological risks do they pose?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The two operating carryover (order) effects are:
> > 1. **Practice effects**: Participants grew progressively faster as they gained familiarity and motor skill with the flanker task over the blocks.
> > 2. **Fatigue effects**: By block 45, the prolonged, repetitive nature of the task induced cognitive exhaustion and loss of attention, driving up error rates.
> > 
> > These order effects confound the independent variable by making task position (early vs. late blocks) an uncontrolled extraneous variable that systematically alters dependent measures (Slides 23–24).