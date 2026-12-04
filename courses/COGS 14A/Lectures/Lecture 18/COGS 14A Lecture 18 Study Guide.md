# COGS 14A — Lecture 18: Between-groups Designs & Experimental Control

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the methodological foundations of **between-groups (between-subjects / independent-groups) experimental designs**. To establish valid causal inferences, researchers must satisfy two core requirements: (1) creating equivalent groups prior to independent variable manipulation, and (2) eliminating extraneous variables and confounds. The guide details probabilistic equivalence techniques (**random selection**, **random assignment**, and **matching assignment**) and contrasts them against fundamental statistical artifacts (**sampling error**, **sampling bias**, and **selection bias**). Furthermore, it deconstructs internal validity threats—specifically **experimenter bias**, **demand characteristics**, **instrumentation effects**, **participant treatment discrepancies**, and **attrition** (distinguishing systematic vs. non-systematic dropout). Finally, it addresses measurement sensitivity parameters, analyzing how **ceiling effects**, **floor effects**, and error variance directly impact Type I and Type II statistical errors `(Slides 1–30)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Between-Groups Experimental Designs `(Slides 1–5)`
* **Definition & Core Paradigm**: A between-groups design (also known as a between-subjects or independent-groups design) requires that distinct, mutually exclusive groups of participants receive different levels or treatments of the independent variable `(Slides 4–5)`. No participant experiences more than one condition.
* **Running Example**: Investigating the effect of caffeine on typing performance. 
  * *Independent Variable (IV)*: Caffeine vs. No Caffeine `(Slide 4)`.
  * *Dependent Variables (DVs)*: Response time in words per minute (wpm) and accuracy measured by number of errors `(Slide 4)`.
  * *Population of Interest*: Young, working-age adults `(Slide 4)`.
* **Two Core Requirements for Causal Inference**:
  1. **Group Equivalence**: The experimental and control groups must be equivalent prior to the manipulation of the independent variable `(Slide 5)`.
  2. **Confound Elimination**: The design must be free of extraneous variables that could systematically influence the dependent variable and mask or distort the true effect `(Slide 5)`.
* **Consequence of Failure**: If either requirement is violated, making a valid causal inference between the IV and DV becomes logically and statistically impossible `(Slide 5)`.

### Creating Equivalent Groups: Sampling vs. Assignment `(Slides 6–17)`
* **Random Selection vs. Random Assignment**:
  * **Random Selection**: Drawing a sample from the target population such that every member has an equal probability of inclusion `(Slide 6)`. Maximizes external validity by ensuring population variability is represented in the sample `(Slide 6)`.
  * **Sampling Bias**: Occurs when recruitment procedures systematically exclude certain segments of the population (e.g., recruiting computer programmers who type faster than the general public), damaging external validity `(Slide 6)`.
  * **Sampling Error**: The inevitable mathematical mismatch between sample statistics and true population parameters due to natural random variability `(Slides 6, 14, 17)`.
* **Prescreening**: Restricting recruitment to individuals meeting specific parametric criteria (e.g., pre-screening undergrads to ensure typing speeds between 25–60 wpm and excluding those on motor-skill-affecting medications) `(Slide 9)`. *Trade-off*: Increases internal uniformity and reduces nuisance variables, but decreases ecological and external validity `(Slide 9)`.
* **Methods of Group Assignment**:
  1. **Random Assignment**: Randomly allocating sampled participants to experimental conditions `(Slides 10–11)`. Ensures population variability is equivalently distributed across groups (barring sampling error) `(Slide 11)`.
  2. **Matching Assignment**: Pre-testing participants on a critical variable (e.g., typing speed) and pairing individuals with identical scores, then assigning paired members to opposite conditions `(Slide 12)`. Crucial for small sample sizes to guarantee baseline equivalence on key covariates `(Slide 12)`.
  3. **Subject Variable Sorting (Observational Studies)**: Dividing groups based on pre-existing subject variables (e.g., sex, age) where random assignment is impossible `(Slide 10)`. These groups are *not* initially equivalent `(Slide 10)`.
* **Selection Bias**: Non-random assignment of participants to conditions by either the researcher or the participant (e.g., allowing individuals to choose whether they receive a drug or placebo), creating systematic pre-existing group differences `(Slides 11, 16, 17)`. Large sample sizes help mitigate the disruptive effects of imperfect random assignment `(Slide 11)`.
* **Nuisance Variables vs. Confounds**:
  * **Nuisance Variables**: Extraneous variables that increase random within-group variability, inflating error variance and increasing the probability of a **Type II error** (false negative) `(Slide 17)`.
  * **Confound**: Extraneous variables that covary with the independent variable, providing an alternative systematic explanation for the observed effect and driving **Type I errors** (false positives) `(Slide 17)`.

### Statistical Comparison Ratio & Internal Validity Threats `(Slides 18–28)`
* **General Variance Formulation**: Group differences are evaluated by comparing between-group variance to within-group variance `(Slide 18)`:
  $$\frac{\text{Difference between groups}}{\text{Difference within groups}} = \frac{\text{Effect of independent variable} + \text{Error}}{\text{Error}}$$
  * *Error term* encompasses sampling error, measurement error, nuisance variables, and environmental fluctuations `(Slide 18)`.
* **Internal Validity**: The degree to which an experiment successfully tests the specific causal hypothesis it claims to test, free from methodological artifacts `(Slide 19)`.
* **Experimenter Bias**: Conscious or unconscious expectations and interests of the researcher that skew the *interpretation* or recording of behavioral responses on the dependent variable (e.g., overlooking errors in the caffeine condition to match expectations) `(Slides 20–21)`. Extreme intentional suppression constitutes scientific misconduct `(Slide 21)`. Differs from *experimenter effects*, which directly alter participant behavior `(Slide 20)`.
* **Demand Characteristics**: Cues embedded within the experimental setting or protocol that allow participants to deduce the hypothesis, prompting them to alter their behavior (acting as "good participants" trying to confirm the hypothesis or "negative participants" trying to sabotage it) `(Slide 22)`.
* **Control of Bias & Demand**: 
  * **Single-Blind Procedure**: Either the participant or the experimenter remains blind to condition assignment, controlling for one source of bias `(Slides 24–25)`.
  * **Double-Blind Procedure**: Both participants and experimenters are blind to condition allocation, providing maximum control against systematic behavioral and observational biases `(Slide 25)`.
* **Procedural Standardization**: All groups must undergo identical experimental protocols `(Slide 26)`. Covarying procedural differences (e.g., placing the caffeine group in a quiet room with superior computer hardware) introduce severe confounds `(Slide 26)`.
* **Instrumentation Effects**: Shifts in the accuracy, calibration, or sensitivity of measurement hardware or software over time (e.g., reaction-time tracking software updates, monitors changing sensitivity as they warm up, or mechanical wear) `(Slide 27)`.
* **Participant Attrition (Dropout)**:
  * **Non-Systematic Attrition**: Participants leave due to external, random life events (illness, scheduling conflicts). Equally distributed across groups `(Slide 28)`.
  * **Systematic Attrition**: Participants drop out due to conditions specific to an experimental arm (e.g., dropping out because the non-caffeine task is too boring, or leaving to use the restroom due to caffeine diuresis). Results in biased, non-equivalent surviving samples `(Slide 28)`.

### Measurement Sensitivity, Ceiling, and Floor Effects `(Slides 29–30)`
* **Sensitivity of the Dependent Measure**: Because error variance is ever-present, DVs must possess sufficient resolution to capture subtle manipulations `(Slide 29)`. Insufficient sensitivity causes **Type II errors** (failing to detect a real treatment effect) `(Slide 29)`.
* **Ceiling Effects**: Occurs when measurement scales lack upward range, causing scores to cluster near the maximum limit (e.g., accuracy tasks where nearly all participants score 100%), masking true performance differences `(Slide 30)`.
* **Floor Effects**: Occurs when measurement scales lack downward range, causing scores to cluster near the minimum limit, making it impossible to detect performance decrements or group divergence `(Slide 30)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Between-Groups Design** | An experimental architecture where distinct, mutually exclusive groups of participants receive separate levels of the independent variable, requiring equivalence checks and confound control to enable valid causal inference `(Slides 4–5)`. |
| **Random Selection** | A recruitment method where every member of the target population possesses an identical mathematical probability of being sampled, maximizing the external validity of the study `(Slide 6)`. |
| **Random Assignment** | The procedural allocation of sampled participants to experimental conditions via chance mechanisms, ensuring population variability is equivalently distributed across groups to prevent selection bias `(Slides 10–11)`. |
| **Matching Assignment** | A control technique where participants are pre-tested on a vital covariate (e.g., typing speed), paired by equivalent scores, and split into opposite conditions to guarantee baseline equivalence, especially vital in small samples `(Slide 12)`. |
| **Sampling Error** | The unavoidable statistical divergence between sample statistics and population parameters driven by natural population variability, ensuring sample statistics rarely match perfectly `(Slides 6, 14, 17)`. |
| **Sampling Bias** | A systematic distortion in participant recruitment that yields an unrepresentative sample relative to the target population, impairing external validity `(Slides 6, 17)`. |
| **Selection Bias** | A methodological artifact occurring during condition assignment when researchers or participants non-randomly select groups, generating systematic pre-manipulation differences and confounds `(Slides 11, 16, 17)`. |
| **Nuisance Variable** | An extraneous factor that inflates within-group random error variance, reducing statistical power and increasing the probability of a Type II error `(Slide 17)`. |
| **Confound** | An extraneous variable that systematically covaries with the independent variable, offering an alternative causal explanation for observed effects and driving Type I errors `(Slide 17)`. |
| **Experimenter Bias** | Distortions in data recording or behavioral interpretation caused by the researcher's conscious or unconscious expectations, distinct from direct behavioral experimenter effects `(Slides 20–21)`. |
| **Demand Characteristics** | Experimental cues that allow participants to infer the research hypothesis, prompting conscious or unconscious alterations in their task performance (`Slide 22)`. |
| **Instrumentation Effect** | Measurement artifacts caused by hardware, software, or sensor degradation, calibration drift, or updates altering recording accuracy over chronological time `(Slide 27)`. |
| **Systematic Attrition** | Participant dropout driven by conditions specific to an experimental arm, violating group equivalence and biasing post-manipulation comparisons `(Slide 28)`. |
| **Ceiling Effect** | A measurement failure where test items are too easy, causing scores to pile up near the maximum scale limit and obscuring true treatment differences `(Slide 30)`. |
| **Floor Effect** | A measurement failure where test items are too difficult, causing scores to cluster near the minimum scale limit and preventing the detection of treatment effects `(Slide 30)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Target Population"] -->|"Random Selection"| B["Sampled Participants"]
    B -->|"Baseline Equivalence Procedure"| C{"Assignment Method"}
    
    C -->|"Random Assignment"| D["Experimental Group A"]
    C -->|"Random Assignment"| E["Control Group B"]
    
    C -->|"Pre-Test & Matching"| F["Matched Pair 1"]
    C -->|"Pre-Test & Matching"| G["Matched Pair 2"]
    F --> D
    G --> E
    
    D -->|"Independent Variable Manipulation"| H["Caffeine Treatment Administered"]
    E -->|"Independent Variable Manipulation"| I["Placebo / No Caffeine Administered"]
    
    H --> J["Dependent Measure Recording (WPM / Accuracy)"]
    I --> J
    
    J --> K{"Internal Validity & Control Audit"}
    
    K -->|"Single / Double Blind"| L["Control: Experimenter Bias & Demand Characteristics"]
    K -->|"Protocol Standardization"| M["Control: Differential Treatment & Confounds"]
    K -->|"Hardware Calibration"| N["Control: Instrumentation Effects"]
    K -->|"Attrition Tracking"| O["Control: Systematic vs Non-Systematic Dropout"]
    
    L --> P["Statistical Evaluation: Between-Group vs Within-Group Variance"]
    M --> P
    N --> P
    O --> P
    
    P --> Q{"Scale Sensitivity Check"}
    Q -->|"Valid Range"| R["Causal Inference Established"]
    Q -->|"Scale Maxed Out"| S["Ceiling Effect (Type II Error Risk)"]
    Q -->|"Scale Bottomed Out"| T["Floor Effect (Type II Error Risk)"]
```

---

## 4. Quantitative & Statistical Formalism

### Between-Groups Variance Ratio Model
The relative magnitude of experimental effects is evaluated via the ratio of between-group differences to within-group differences `(Slide 18)`:

$$\frac{\text{Difference between groups}}{\text{Difference within groups}} = \frac{\text{Effect of independent variable} + \text{Error}}{\text{Error}}$$

* **Numerator Components**: Comprises the true causal impact of the independent variable plus total experimental error.
* **Denominator (Error) Components**: Incorporates sampling error, measurement error, nuisance variables, and random environmental fluctuations `(Slide 18)`. As error variance increases due to unmanaged nuisance variables, the ratio shrinks, elevating the risk of a Type II error `(Slide 17, 29)`.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Experimental Requirements & Causal Inference
> A researcher conducts a study testing whether a new mnemonic training program improves memory recall. The researcher advertises on campus flyers, and the first 40 students who sign up are placed into the training program (Experimental Group). The next 40 students who sign up are placed into the waiting list (Control Group). After 4 weeks, the experimental group demonstrates significantly superior recall. What primary methodological flaw invalidates a causal conclusion?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The study violates the core requirement of **group equivalence** through **selection bias** `(Slides 5, 11, 16)`. Because participants self-selected into recruitment order and were non-randomly assigned based on sign-up timing rather than random assignment or matching, systematic pre-existing differences likely exist between the groups (e.g., highly motivated students signed up first). This acts as a confound, preventing valid causal attribution `(Slide 5)`.

---

> [!question] Drill 2: Error Taxonomies & Statistical Risks
> During a reaction-time experiment, an uncalibrated monitor experiences temporal drift, introducing minor, unsystematic millisecond delays across all trials. Simultaneously, several participants in the treatment condition drop out because the computerized task is excessively tedious. Classify the methodological threats operating in this scenario and state their primary statistical consequences.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. **Instrumentation Effect**: The monitor drift represents an instrumentation artifact `(Slide 27)`, which reduces measurement precision and increases error variance, raising the risk of a **Type II error** `(Slide 29)`.
> > 2. **Systematic Attrition**: Participants quitting specifically because the task is tedious in a particular condition represents systematic attrition `(Slide 28)`. This destroys group equivalence and creates a **confound** (driving **Type I errors**) `(Slide 17)`, because surviving participants in that condition differ systematically from those who dropped out.

---

> [!question] Drill 3: Bias Controls & Measurement Boundaries
> A cognitive psychologist measures visual search efficiency. In Condition A, participants search for a target among 2 distractors (resulting in 98% average accuracy across all participants). In Condition B, participants search among 40 distractors (resulting in 12% average accuracy). Furthermore, the experimenter expects Condition A to be faster and unconsciously records response initiation earlier for Condition A. 
> 
> Identify the measurement failures and the experimental control mechanism required to fix the researcher bias.
>
> > [!faq]- Click to reveal solution
> > **Answer:**
> > 1. **Measurement Failures**: Condition A exhibits a **ceiling effect** (scores cluster near the 100% maximum, masking variance) `(Slide 30)`, while Condition B exhibits a **floor effect** (scores cluster near the bottom limit) `(Slide 30)`. Both limit scale sensitivity and cause **Type II errors** `(Slide 29, 30)`.
> > 2. **Experimenter Bias Control**: To neutralize the experimenter's conscious or unconscious recording expectations, the researcher must implement a **double-blind procedure** (where neither the participant nor the recording experimenter knows the condition allocation), supplemented by automated, computerized response recording to eliminate human observational bias `(Slides 24–25)`.