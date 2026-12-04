# COGS 14A — Lecture 25: Single-Subject Designs

> [!abstract] Executive Summary & Scope
> This study guide provides a comprehensive, source-grounded breakdown of single-subject research methodologies as covered in COGS 14A (Slides 1–19). It contrasts nomothetic and idiographic research approaches, details historical case studies (Patient H.M., Phineas Gage, Paul Broca's patient "Tan"), outlines ethical, logistic, and methodological justifications for single-subject frameworks, and analyzes specific experimental single-subject designs including Withdrawal (ABAB), Placebo (ABCB), Reversal, Alternating-Treatments, and Multiple-Baselines designs.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Introduction and Sample Size Philosophy `(Slides 1–4)`
* **Experimental Goals & Sample Size**: The choice of research sample size directly influences what experimental goals can be achieved `(Slide 4)`.
* **Nomothetic Research**: Involves the comparison of groups of participants `(Slide 4)`.
  * *Purpose*: Designed to identify general laws and behavioral principles `(Slide 4)`.
  * *Statistical Mechanics*: Typically involves the calculation of estimated population parameters and utilizes various statistical tests to compare group means and variances `(Slide 4)`.
* **Idiographic Research**: Research focused strictly on a single individual `(Slide 4)`.
  * *Purpose*: Focuses on the unique behavior and cognitive processes of a specific individual `(Slide 4)`.
  * *Data Analysis*: Frequently relies on visual analysis of data rather than complex group-level inferential statistics `(Slide 4)`.
  * *Limitations & Precursors*: Inherently harder to generalize from a single participant to a broader population; however, it frequently serves as a vital conceptual precursor to nomothetic research `(Slide 4)`.

### Case Studies vs. Single-Subject Experimental Designs `(Slides 5–8)`
* **Study Categorization**: Single individuals are typically investigated via two distinct methodologies `(Slide 5)`:
  1. **Case Studies**: Qualitative, descriptive accounts of specific individuals used to illuminate specific clinical disorders or neurological conditions. They are less systematic and non-experimental compared to true single-subject designs `(Slide 5)`.
     * *Historical Examples*: 
       * **Phineas Gage**: Illuminated the brain basis of personality and executive control `(Slide 5)`.
       * **Paul Broca and Leborgne ("Tan")**: Demonstrated the localization of expressive language ability in the inferior frontal gyrus `(Slide 5)`.
       * **Patient H.M. (Henry Molaison)**: Revolutionized the scientific understanding of memory function in the brain (specifically distinguishing declarative from procedural memory) `(Slide 5)`.
  2. **Single-Subject Research Designs**: Rigorous experimental studies in which an independent variable is systematically manipulated within a specific, individual participant `(Slide 5)`.
     * *Historical Examples*: Ivan Pavlov investigated classical conditioning using a single test subject (dog); B.F. Skinner performed operant conditioning experiments on specific animals (rats and pigeons); and experimental interventions were conducted on Patient H.M. `(Slide 5)`.

* **Justifications for Single-Subject Designs**: Three primary classes of rationale govern their use `(Slide 6)`:
  1. **Ethical Considerations**: Investigators often want to start with a single subject (or a very small sample) rather than deploying an untested clinical treatment across an entire clinical cohort. This avoids the ethical dilemma of withholding potentially life-saving treatment from a control group `(Slide 6)`.
  2. **Logistic Issues**: It can be exceedingly difficult or impossible to recruit a large group of individuals suffering from a rare condition, specific syndrome, or unique brain injury. Furthermore, researchers may wish to capture dense, longitudinal data from a single individual undergoing stroke recovery, language development, or self-experimentation `(Slide 6)`.
  3. **Methodological Issues (Destructive Data Transformation)**: Averaging data across many individuals can create a "destructive transformation" that obscures genuine, individualized findings. For example, in fMRI research, group-averaged brain activation patterns may not accurately represent the neural architecture of *any* single individual `(Slide 6)`.

* **Methodological Classification Intuition Check**: Measuring memory scores over time in a patient at high risk for dementia and observing a steep decline starting at age 62 represents a **case study / observational design** rather than a nomothetic, pre-, quasi-, or single-subject *experiment* because there is **no active manipulation of an independent variable** `(Slides 7–8)`.

### Core Methodologies of Single-Subject Designs `(Slides 9–15)`
* **Baseline Establishment**: 
  * In a typical single-subject design, a stable behavioral baseline must be established before any treatment is applied `(Slide 9)`.
  * Researchers take multiple measurements of the dependent variable to ensure baseline stability `(Slide 9)`:
    * A **flat slope** and **low variability** are required; a variable, fluctuating baseline makes subsequent treatment evaluation extremely difficult `(Slide 9)`.

* **1. Withdrawal (ABAB) Design** `(Slides 10–11)`:
  * *Structure*: The initial baseline period ($A_1$) is followed by the introduction of treatment ($B_1$). The treatment is subsequently withdrawn to establish a second baseline ($A_2$), followed by a re-introduction of the treatment ($B_2$) `(Slides 10–11)`.
  * *Purpose*: Directly examines the true **causality** of the treatment by testing whether behavior reverts when the intervention is removed `(Slides 10–11)`.

* **2. Placebo (ABCB) Design** `(Slides 12)`:
  * *Structure*: A variant of the ABAB design where the second baseline condition ($A_2$) is replaced by a placebo treatment ($C$) `(Slide 12)`: Baseline ($A$) $\rightarrow$ Treatment ($B$) $\rightarrow$ Placebo ($C$) $\rightarrow$ Treatment ($B$) `(Slide 12)`.
  * *Empirical Logic*: If the placebo ($C$) induces no active therapeutic effect, behavior should return to levels resembling the earlier baseline ($A$) `(Slide 12)`. If the original treatment ($B$) is genuinely effective, the final treatment phase must produce results distinct from the placebo phase `(Slide 12)`.

* **3. Reversal Design** `(Slides 13–14)`:
  * *Structure*: An active intervention (e.g., a neurotransmitter reuptake inhibitor) is replaced with an opposing intervention that theoretically exerts the exact opposite physiological or psychological effect (e.g., a neurotransmitter reuptake enhancer/activator) `(Slide 13)`.
  * *Empirical Logic*: If the initial intervention was causally effective, applying the reverse intervention should produce a markedly divergent behavioral profile `(Slide 13)`. The original intervention is then reinstated for final comparative verification `(Slide 13)`. Reversal designs provide high causal clarity by actively driving behavior in opposite directions via mechanism manipulation `(Slide 17)`.

* **4. Alternating-Treatments Design** `(Slide 15)`:
  * *Structure*: Following an initial baseline period, two or more distinct treatments are rapidly alternated (also referred to as a between-series design) `(Slide 15)`.
  * *Application*: For example, measuring anxiety as the dependent variable where Treatment 1 ($T_1$) is meditation and Treatment 2 ($T_2$) is drinking water `(Slide 15)`. The relative effectiveness of both treatments is compared simultaneously against each other and the baseline `(Slide 15)`.

### Multiple-Baselines Designs `(Slide 18)`
* **Core Architecture**: Examines more than one distinct behavior (dependent variable), or evaluates the exact same behavior across multiple distinct real-world situations or settings `(Slide 18)`.
* **Methodological Advantage**: Frequently deployed for long-lasting or permanent behavioral interventions because it successfully **avoids the need to withdraw treatment** `(Slide 18)`.
* **Empirical Example**: Examining the efficacy of smoking cessation interventions (such as nicotine gum) across three distinct environmental settings—home, work, and social gatherings—where the intervention is staggered and introduced at different times across settings while tracking the dependent variable (# of cigarettes smoked) `(Slide 18)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Nomothetic Research** | Research methodology involving the quantitative comparison of groups of participants to identify general laws and behavioral principles, typically relying on estimated population parameters and inferential statistical tests. |
| **Idiographic Research** | Research methodology focused intensely on the behavior and cognitive processes of a single individual, frequently relying on visual data analysis rather than group-level statistics. |
| **Case Study** | A qualitative, descriptive account of a specific individual used to illuminate rare clinical disorders or neurological conditions (e.g., Phineas Gage, Patient H.M.), lacking rigorous experimental manipulation. |
| **Single-Subject Research Design** | An experimental study in which an independent variable is systematically manipulated within a specific, individual participant, utilizing repeated measurements and controlled phases. |
| **Baseline** | The initial measurement period in a single-subject design where the dependent variable is recorded multiple times prior to treatment introduction to establish stability (flat slope and low variability). |
| **Withdrawal (ABAB) Design** | A single-subject experimental design consisting of baseline ($A_1$), treatment ($B_1$), withdrawal of treatment ($A_2$), and re-introduction of treatment ($B_2$) to establish causality. |
| **Placebo (ABCB) Design** | A single-subject design variant where the withdrawal/baseline phase is replaced by an inert placebo treatment ($C$) to control for non-specific therapeutic expectations. |
| **Reversal Design** | A single-subject experimental design where an active pharmacological or behavioral intervention is replaced by an opposing intervention designed to theoretically drive behavior in the opposite direction. |
| **Alternating-Treatments Design** | A single-subject design where an initial baseline is followed by the rapid alternation of two or more distinct treatments to compare their relative effectiveness against each other and baseline. |
| **Multiple-Baselines Design** | A single-subject design tracking multiple behaviors or a single behavior across multiple settings where interventions are introduced at staggered intervals, avoiding treatment withdrawal. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Single-Subject Research Framework"] --> B["Observational / Non-Experimental"]
    A --> C["Experimental Designs"]
    
    B --> D["Case Studies e.g., H.M., Gage, Tan"]
    
    C --> E["Establish Stable Baseline (Flat slope, Low variability)"]
    
    E --> F["Withdrawal ABAB Design"]
    E --> G["Placebo ABCB Design"]
    E --> H["Reversal Design (Opposing intervention)"]
    E --> I["Alternating-Treatments Design"]
    E --> J["Multiple-Baselines Design (Staggered across settings/behaviors)"]
```

---

## 4. Quantitative & Statistical Formalism
*(Note: As derived directly from the source slide corpus, single-subject experimental designs prioritize idiographic visual data analysis, repeated longitudinal measurements, and phase-comparison logic rather than complex parametric population parameter estimation or inferential group equations. Therefore, formal mathematical derivations are not present in Lecture 25).*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Research Strategy Classification
> > Suppose a researcher is investigating a rare neurological syndrome affecting language production. Because only one patient in the region presents with this exact syndrome, the researcher documents extensive qualitative accounts, medical history, and behavioral descriptions of the patient without manipulating any independent variables. What specific type of research methodology is this?
> > 
> > A. Nomothetic experiment  
> > B. Quasi-experiment  
> > C. Case study  
> > D. Single-subject reversal design  
> > E. Alternating-treatments design  
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C. Case study**
> > **Explanation:** Case studies are qualitative, descriptive accounts of specific individuals used to illuminate specific disorders or conditions (such as Phineas Gage, Paul Broca's patient "Tan", or Patient H.M.) and are **not** systematic experiments because they lack independent variable manipulation. Nomothetic experiments require groups; quasi-experiments and single-subject experiments require active manipulation of an independent variable.

---

> [!question] Drill 2: Baseline Stability Requirements
> > When establishing a baseline in a single-subject research design, why is high variability or a steep upward/downward slope in the dependent variable problematic prior to applying the treatment?
> > 
> > A. It violates the central limit theorem for population parameter estimation.  
> > B. It makes subsequent evaluation of the treatment's true effect extremely difficult.  
> > C. It guarantees that a placebo design must be used instead of an ABAB design.  
> > D. It indicates that the research design has transitioned from idiographic to nomothetic.  
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B. It makes subsequent evaluation of the treatment's true effect extremely difficult.**
> > **Explanation:** Multiple measurements of the dependent variable are taken specifically to ensure the baseline is stable (characterized by a flat slope and low variability). If a baseline is unstable or naturally trending, researchers cannot reliably attribute subsequent behavioral changes to the introduced treatment.

---

> [!question] Drill 3: Selecting Causal Single-Subject Frameworks
> > Which single-subject experimental design provides the strongest causal understanding by actively replacing an intervention with one that theoretically produces the exact opposite behavioral effect?
> > 
> > A. Multiple-baselines design  
> > B. Alternating-treatments design  
> > C. Case study analysis  
> > D. Reversal design  
>
> > [!faq]- Click to reveal solution
> > **Answer:** **D. Reversal design**
> > **Explanation:** A reversal design replaces an intervention (e.g., a reuptake inhibitor) with an intervention that theoretically produces the opposite effect (e.g., a reuptake enhancer). If the first treatment was causally effective, the reversal should produce a markedly divergent behavioral pattern, yielding robust causal insight into the underlying mechanism.