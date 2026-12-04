# COGS 14A — Lecture 20: Quasi-Experiments & Within-Subject Challenges

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture bridges methodological challenges in within-subject designs with the architectural frameworks of pre-experimental and quasi-experimental research. When true experimental control—specifically random assignment and manipulated independent variables—is impossible or unethical, researchers must deploy quasi-experimental structures. This guide examines within-subject confounds (practice, fatigue, history, maturation, and testing effects), counterbalancing protocols (complete vs. incomplete), and the spectrum of designs ranging from flawed pre-experiments (single-group pretest-posttest) to robust quasi-experiments (non-equivalent control group, single time-series, and multiple time-series designs). Internal validity threats and their mitigation strategies are systematically cataloged.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Within-Subject Designs: Carryover and Time-Related Confounds `(Slides 4–10)`
Within-subject designs expose every participant to all levels of the independent variable, maximizing statistical power by holding participant characteristics constant. However, this introduces serious carryover (order) effects and time-related confounds:
*   **Practice Effects:** Improvement on a task due to repeated performance. Early trials or blocks yield worse performance than later trials, particularly on cognitively demanding tasks (e.g., the flanker task becoming easier over time) `(Slide 4)`. Practice effects manifest in two primary ways `(Slide 5)`:
    *   *Linear Practice Effects:* Improvement changes gradually over time. Controlled via systematic counterbalancing across conditions.
    *   *Non-Linear Practice Effects:* Improvement changes rapidly at the beginning as participants learn the task mechanics, then flattens out. Controlled by administering extensive practice trials prior to launching the main experiment.
*   **Fatigue Effects:** Progressive decrements in performance due to boredom, loss of attention, or physical exhaustion over the course of a tedious task `(Slide 4)`.
*   **History Effects:** Coincidental life events occurring outside the laboratory that interrupt or alter measurements during multi-day or longitudinal studies (e.g., a midterm exam and sleep deprivation occurring between testing sessions causing depressed performance in the second meeting) `(Slide 6)`.
*   **Maturation Effects:** Systematic behavioral changes over time driven by internal biological or psychological developments (e.g., normal growth, natural learning, fatigue, or hunger) `(Slide 6)`.
*   **Testing Effects:** Changes in participant scores driven purely by habituation or familiarity with the testing process itself, independent of actual skill acquisition or practice improvements `(Slide 6)`.

### Counterbalancing Architecture `(Slides 11–13)`
Counterbalancing mitigates order and time-related confounds by balancing the presentation order of independent variable levels across participants, ensuring order does not systematically covary with the independent variable `(Slide 11)`:
*   **Complete Within-Subject Designs:** Utilized typically when there are 2 to 3 levels of an independent variable. Every possible condition order is presented to participants `(Slide 11)`.
    *   *ABBA Counterbalancing:* Excellent for controlling linear practice or fatigue effects, especially with two conditions `(Slide 13)`. Can be implemented via block designs (e.g., Block A, Block B, Block B, Block A) or by mixing independent variable levels within a block `(Slide 13)`.
*   **Incomplete Within-Subject Designs:** Utilized when there are more than 3 levels of an independent variable or a vast array of potential stimuli. Each participant receives a unique, balanced order, but not *all* possible permutations `(Slide 11)`.
*   **Design Considerations:** When implementing counterbalancing, researchers must evaluate trial/block duration (long durations risk fatigue/maturation), lasting experiential changes (e.g., strong practice effects restricting order combinations), and participant demand characteristics (participants figuring out experimental expectations) `(Slide 12)`.

### Experimental vs. Non-Experimental Foundations `(Slides 14–15)`
*   **Correlational Studies:** Observational and descriptive; frequently the *only* ethical approach for subject variables (gender, height, race, IQ, age) or clinical pathologies (tumors, rare illnesses). Excellent for establishing relationships, but incapable of supporting causal inferences `(Slide 14)`.
*   **True Experimental Studies:** Require direct manipulation of an independent variable and random assignment of participants to equivalent groups. Permitted causal inferences are valid *only* when experiments are tightly controlled `(Slide 14)`.
*   **Limits of True Experiments:** True experiments are abandoned when random assignment is morally/practically impossible, when participants cannot receive multiple levels of a drug or treatment, or when studying macro-level societal, economic, and cultural events `(Slide 15)`.

### Pre-Experimental Design `(Slides 16–17)`
*   **Definition:** Research designs lacking random assignment and frequently lacking a control group `(Slide 16)`.
*   **Example Mechanics:** Evaluating a state-wide prenatal vitamin program on infant mortality rates in California using a single-group pretest-posttest comparison (mortality rate before vs. after program institution) with self-selected participants and no randomized control group `(Slide 16)`.
*   **Alternative Explanations & Threats:** Pre-experiments are crippled by confounding variables (e.g., concurrent improvements in health awareness such as smoking/drinking cessation) and **Statistical Regression Toward the Mean** (if the initial pretest measurement was extreme by chance, subsequent measurements naturally gravitate closer to the true population mean) `(Slide 17)`.

### Quasi-Experimental Designs `(Slides 18–23, 26–27)`
Quasi-experiments gather critical empirical data without enforcing strict random assignment, relying instead on control groups, multiple pre-treatment/post-treatment measures, or both `(Slide 18)`:
*   **Nonequivalent Control Group Design:** Compares the treated group to a separate, comparable group where assignment was non-random (e.g., comparing California's infant mortality with a neighboring state lacking the program) `(Slide 19)`. Used when a valid comparison group exists, but repeated time-series measurement is impractical or expensive `(Slide 27)`.
*   **Single Time-Series Design:** Takes several repeated measures before and *after* the independent variable is manipulated, using the pre-treatment baseline to evaluate whether the slope or level of the dependent variable changes significantly `(Slide 20)`. Highly valuable in sociological and economic policy evaluations where extraneous variables preclude finding a valid control group `(Slide 21, 22)`. Selected when a valid non-equivalent control group is absent or data points are insufficient for a multiple time-series `(Slide 26)`.
*   **Multiple Time-Series Design:** Combines repeated pre- and post-manipulation measures with a similar (non-equivalent) control group. This provides high evidentiary support for treatment efficacy, though lack of random assignment prevents absolute causal closure `(Slide 23)`.

### Internal Validity Threats in Quasi-Experiments `(Slides 31–34)`
Quasi-experiments face severe threats to internal validity:
1.  **History Effects:** Changes in the dependent variable driven by external, unrelated events (mitigated by time-series designs) `(Slide 31)`.
2.  **Maturation Effects:** Internal biological/psychological changes over time (mitigated by non-equivalent control groups and time-series trend analysis) `(Slide 31)`.
3.  **Testing Effects:** Changes caused by the testing process itself (mitigated by control groups and time-series) `(Slide 32)`.
4.  **Subject Attrition / Mortality:** Systematic dropout of participants due to experimental conditions (e.g., disliking a nutrition program). *No direct methodological solution exists; researchers must monitor attrition rates* `(Slide 32)`.
5.  **Selection Bias:** Non-random assignment of participants to comparison groups (mitigated cautiously via time-series or matched non-equivalent controls; exceptionally difficult in natural experiments like strokes or tumors) `(Slide 33)`.
6.  **Interaction of Selection Bias with Other Confounds:** Differential impact of confounds across non-equivalent groups (mitigated by multiple time-series designs) `(Slide 33)`.
7.  **Regression Toward the Mean:** Extreme baseline scores shifting toward the mean on re-testing (mitigated by time-series averaging and matched non-equivalent controls) `(Slide 34)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Practice Effects** | Systematic performance improvements on a task due to repeated execution, where early trials yield worse performance than later trials. Controlled via counterbalancing or extensive pre-training `(Slides 4, 5)`. |
| **Fatigue Effects** | Progressive performance decrements over the course of a tedious or lengthy task caused by diminished attention, boredom, or physical exhaustion `(Slides 4, 12)`. |
| **History Effects** | Unanticipated, coincidental external life events occurring outside an experiment that interrupt or alter repeated-measures data across sessions `(Slides 6, 31)`. |
| **Maturation Effects** | Internal biological or psychological changes in participants over time (e.g., growth, learning, fatigue, hunger) that independently alter dependent variable scores `(Slides 6, 31)`. |
| **Testing Effects** | Score improvements or behavioral shifts stemming purely from habituation and familiarity with the testing process itself, distinct from underlying skill acquisition `(Slides 6, 32)`. |
| **Complete Counterbalancing** | An experimental control technique used primarily for 2–3 IV levels where *all* possible condition orders are presented across participants `(Slide 11)`. |
| **Incomplete Counterbalancing** | An experimental control technique used for $>3$ IV levels or complex stimulus sets where each participant receives a unique balanced order, omitting full permutation coverage `(Slide 11)`. |
| **ABBA Counterbalancing** | A complete counterbalancing block structure (e.g., A-B-B-A) designed to control for linear practice and fatigue effects across two conditions `(Slide 13)`. |
| **Pre-Experimental Design** | Research designs lacking random assignment and control groups (e.g., single-group pretest-posttest), highly vulnerable to historical and regression artifacts `(Slide 16)`. |
| **Nonequivalent Control Group Design** | A quasi-experimental design comparing a treated group to a similar, non-randomly assigned control group `(Slides 19, 27)`. |
| **Single Time-Series Design** | A quasi-experimental design taking multiple repeated measures before and after an independent variable manipulation, evaluating shifts against a baseline slope `(Slides 20, 21)`. |
| **Multiple Time-Series Design** | A robust quasi-experimental design pairing multiple pre- and post-treatment measures with a similar non-equivalent control group for comparative trend analysis `(Slide 23)`. |
| **Selection Bias** | An internal validity threat where comparison groups are constituted via non-random assignment, creating baseline demographic or psychological disparities `(Slide 33)`. |
| **Regression Toward the Mean** | The statistical tendency for extreme initial measurements to be followed by subsequent measurements that are less extreme and closer to the population mean `(Slides 17, 34)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Experimental Design Selection"] -->|"Random Assignment Possible?"| B{"True Experiment"}
    A -->|"Random Assignment Impossible / Unethical"| C["Quasi- & Pre-Experimental Designs"]
    
    C -->|"No Control Group & Single Pre/Post Measure"| D["Pre-Experimental Design \n(e.g., Single-Group Pretest-Posttest)"]
    C -->|"Control Group or Multiple Measures Present"| E["Quasi-Experimental Designs"]
    
    E -->|"Non-Random Control Group Only \n(Impractical Time Series)"| F["Nonequivalent Control Group Design"]
    E -->|"No Control Group \n(Multiple Pre/Post Measures)"| G["Single Time-Series Design"]
    E -->|"Control Group + Multiple Pre/Post Measures"| H["Multiple Time-Series Design \n(Highest Quasi-Experimental Validity)"]
    
    D -->|"Vulnerable To"| I["History, Maturation, Regression to Mean"]
    F -->|"Mitigates via"| J["Matched Comparison Group"]
    G -->|"Mitigates via"| K["Baseline Trend & Slope Analysis"]
    H -->|"Mitigates via"| L["Simultaneous Trend & Control Comparison"]
```

---

## 4. Quantitative & Statistical Formalism
*(Note: No explicit mathematical formulas or quantitative proofs appear in Lecture 20 slides; empirical evaluations rely on temporal trend slopes, pretest-posttest score differentials, and variance comparisons).*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Within-Subject Time Confounds
> An investigator conducts a within-subject memory study. In week 10 of the quarter, participants view an uplifting movie and take a recall test. Two weeks later (during week 1 of the *following* quarter, following final exams and a academic break), participants return to view a depressing movie and take a second recall test. Which confound is of primary concern here?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C. History effect.**
> > *Explanation:* Because the second testing session occurs across a major academic transition (finals week and a quarter break), unmeasured life events, stress levels, and sleep disruptions occurring between sessions create coincidental environmental differences that confound the repeated measures `(Slides 7, 8)`.

---

> [!question] Drill 2: Identifying Practice vs. Testing Effects
> In a motor reaction time experiment involving keyboard button-matching under visual and auditory distraction, participants take time learning key mappings. Researchers observe that participants are significantly faster halfway through the experiment than at the beginning. What specific confound is introduced?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **A. Practice effect.**
> > *Explanation:* The performance improvement stems from task-specific skill acquisition and motor learning over repeated trials rather than mere habituation to the testing environment (which would characterize a testing effect) `(Slides 9, 10)`.

---

> [!question] Drill 3: Classifying Research Designs
> The Centers for Disease Control (CDC) tracks measles infection outbreaks across U.S. citizens over multiple decades, analyzing incidence rates recorded both before and after the introduction of the measles vaccine in 1963. No separate control group is utilized. Which research design does this represent?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **D. Single time-series design.**
> > *Explanation:* This study employs multiple repeated measurements taken across time before and after an independent variable manipulation (vaccine introduction) without a control group, matching the architectural definition of a single time-series design `(Slides 24, 25)`.

---

> [!question] Drill 4: Economic Policy Evaluation
> Congress evaluates a national economic stimulus plan by measuring nationwide unemployment exactly one year before the stimulus implementation and exactly one year after. Based strictly on this protocol, what design has been deployed?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B. Pre-experiment.**
> > *Explanation:* Measuring a population exactly once before and once after an intervention without a control group or multiple time-series baseline points constitutes a weak pre-experimental design (single-group pretest-posttest), leaving findings highly vulnerable to historical confounds and regression to the mean `(Slides 29, 30)`.