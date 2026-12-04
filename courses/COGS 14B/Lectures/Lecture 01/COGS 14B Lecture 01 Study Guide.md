# COGS 14B — Lecture 01: Research Methods

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the foundational empirical research methodologies utilized in cognitive science and psychology: the **Correlational Method** and the **Experimental Method** `(Slides 2–3)`. The correlational method observes two or more variables to determine if a relationship exists, though it is fundamentally limited by spurious correlations, confounding variables, and the logical fallacy *“cum hoc ergo propter hoc”* (correlation does not imply causation) `(Slides 4, 8, 18)`. Conversely, a **True Experiment** establishes causal inference through three core characteristics: **Manipulation** of an independent variable, **Control** of extraneous/confounding variables, and **Random Assignment** of subjects to treatment levels via chance alone `(Slides 21–36)`. The lecture concludes by contrasting population parameters with sample statistics and evaluating sampling error `(Slides 33–34)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Empirical Research Methodologies Overview
- **Core Dichotomy**: Empirical research in cognitive science bifurcates into two primary methodological approaches: the correlational method and the experimental method `(Slides 2–3)`.
- **The Correlational Method**: Involves observing two or more variables simultaneously to determine whether a statistical relationship exists between them (e.g., examining ice cream sales versus murder rates) `(Slides 4, 7)`.
- **The Experimental Method**: Involves active intervention by the researcher to isolate causal mechanisms by manipulating variables and controlling extraneous factors `(Slides 21–36)`.

### Limitations of the Correlational Method: Causality and Spuriousness
- **Spurious Correlations**: An observed mathematical relationship between two variables that is actually driven by an unseen, unmeasured, or unknown third variable (frequently termed a confound) `(Slide 8)`.
- **The Causality Fallacy**: Correlational designs cannot establish the direction of effect or rule out third-party drivers. This is summarized by the Latin maxim: *“Cum hoc ergo propter hoc”* — meaning "with this, therefore because of this" — which underscores the absolute rule that **correlation does not imply causation** `(Slides 18)`.

### Characteristics of a True Experiment
To establish definitive evidence of causality, a research design must satisfy the three core characteristics of a true experiment `(Slides 21, 37)`:
1. **Manipulation**: The experimenter actively alters or manipulates an independent variable to observe its direct causal effect on a dependent variable `(Slide 22)`.
   - **Independent Variable (IV)**: The variable manipulated or changed by the experimenter `(Slide 23)`.
   - **Levels of the IV**: The distinct treatments, conditions, or categorical dosages administered to subjects (e.g., administering caffeine vs. no caffeine before an exam) `(Slide 23)`.
   - **Dependent Variable (DV)**: The outcome variable that is measured by the experimenter to assess the impact of the IV `(Slide 24)`.
2. **Control**: Extraneous variables are held constant across all levels of the independent variable to prevent alternative explanations `(Slide 26)`.
   - **Confounding Variables**: Uncontrolled variables not initially targeted by the study that relate to both the IV and DV, creating a false or misleading association `(Slide 27)`.
   - **Methodological Control Example**: When investigating the effect of word pronunciation ease on word recall, word length acts as a potential confound (e.g., comparing the short, easy word "dog" against a complex word, or comparing "Niche" vs. "Beach"). Researchers must manipulate ease of pronunciation while rigorously controlling for word length `(Slides 28–29)`.
3. **Random Assignment**: Chance alone dictates which treatment level or condition each individual subject receives `(Slide 31)`.
   - **Empirical Function**: Ensures there are no systematic baseline differences across groups prior to treatment; any initial group differences are attributable purely to chance `(Slide 32)`.

### Populations, Samples, and Sampling Error
- **Population vs. Sample**: A population represents the entire target group of interest (e.g., 149 COGS 14B students), whereas a sample represents a subset drawn from that population (e.g., Sample 1: Mike, Tom, Jennifer, Andy, Lucy; Sample 2: Jake, Laura, Tiffany, Sarah, Ann) `(Slide 33)`.
- **Parameters vs. Statistics**: 
  - *Population Parameters*: Numerical values describing characteristics of the entire population (e.g., Average Age = 19.8, Average IQ = 110.5, 55% Female, 45% Male) `(Slide 33)`.
  - *Sample Statistics*: Numerical values calculated from a specific sample (e.g., Sample 1: Avg Age = 21.8, Avg IQ = 106.2, 40% Female; Sample 2: Avg Age = 19.2, Avg IQ = 112.2, 80% Female) `(Slide 33)`.
- **Sampling Error**: The inherent discrepancy or amount of error that exists between a sample statistic and its corresponding population parameter due to random sampling variability `(Slide 34)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Correlational Method** | Research design observing two or more variables simultaneously to determine if a mathematical relationship exists between them, without researcher manipulation `(Slide 4)`. |
| **Spurious Correlation** | An observed statistical relationship between two variables driven by an unseen, unmeasured, or unknown third variable (confound), falsely implying a direct link `(Slide 8)`. |
| **"Cum Hoc Ergo Propter Hoc"** | The logical fallacy assuming that correlation equals causation; encapsulates the principle that correlation does not imply causation `(Slide 18)`. |
| **Independent Variable (IV)** | The experimental factor manipulated or changed by the researcher to create distinct treatment conditions or levels `(Slide 23)`. |
| **Levels of the IV** | The specific experimental conditions or treatment dosages administered to subjects within an independent variable (e.g., caffeine vs. no caffeine) `(Slide 23)`. |
| **Dependent Variable (DV)** | The measured outcome variable in an experiment used to evaluate the effect of manipulating the independent variable `(Slide 24)`. |
| **Confounding Variable** | An extraneous, uncontrolled variable related to both the IV and DV that compromises interpretation by introducing a false association `(Slides 27–29)`. |
| **Random Assignment** | The procedural method where chance alone determines the specific treatment level or experimental condition assigned to each subject, eliminating pre-existing systematic group differences `(Slide 32)`. |
| **Population Parameter** | The true numerical summary value describing a characteristic of an entire target population (e.g., population mean age or IQ) `(Slide 33)`. |
| **Sample Statistic** | A numerical value calculated from a subset of the population used to estimate a population parameter `(Slide 33)`. |
| **Sampling Error** | The natural statistical discrepancy or error existing between a sample statistic and its corresponding population parameter `(Slide 34)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Empirical Research Design"] --> B["Correlational Method"]
    A --> C["Experimental Method ('True Experiment')"]
    
    B --> D["Measure Variable X & Variable Y"]
    D --> E["Assess Statistical Association"]
    E --> F["Vulnerable to Spurious Correlations & Confounders"]
    F --> G["Cannot Infer Causality ('Cum Hoc Ergo Propter Hoc')"]
    
    C --> H["Requirement 1: Manipulation of IV"]
    C --> I["Requirement 2: Control of Extraneous Variables"]
    C --> J["Requirement 3: Random Assignment"]
    
    H --> K["Define Levels of IV & Measure DV"]
    I --> L["Eliminate Confounding Variables"]
    J --> M["Ensure Chance Alone Assigns Treatments"]
    
    K & L & M --> N["Valid Causal Inference Established"]
```

---

## 4. Quantitative & Statistical Formalism
*(Note: While Lecture 01 focuses on qualitative methodological definitions and conceptual foundations rather than explicit mathematical derivations, sample-to-population discrepancies are formally framed via sampling error `(Slide 34)`)*:

$$\text{Sampling Error} = \text{Sample Statistic} - \text{Population Parameter}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Correlational Limitations and Confounders
> A researcher finds a strong positive mathematical relationship between ice cream sales and annual shark attacks at beach resorts. Which of the following best explains this relationship?
> A. Eating ice cream directly increases an individual's physiological attraction to sharks.
> B. Shark attacks cause beachgoers to purchase more ice cream to cope with stress.
> C. A spurious correlation driven by an unmeasured third variable (e.g., ambient summer temperature and beach attendance).
> D. A true experiment confirming the causal impact of dairy consumption on marine predators.
>
> > [!faq]- Click to reveal solution
> > **Answer:** C
> > **Explanation:** This scenario exemplifies a **spurious correlation** driven by an unmeasured third variable (ambient temperature/seasonality). Option C is correct because correlational designs cannot establish causation (*"cum hoc ergo propter hoc"*, `Slide 18`), and the relationship is a product of an unseen confound (`Slide 8`), not direct causation (eliminating A and B). Option D is incorrect because no random assignment or manipulation was performed.

---

> [!question] Drill 2: Identifying Experimental Components
> Researchers investigate whether listening to classical music improves cognitive ability. One group of students listens to classical music while studying, and another group studies in silence. Both groups take the same memory test. What is the **independent variable** in this study?
> A. Scores on the memory test
> B. General cognitive ability construct
> C. Listening to classical music versus studying in silence
> D. Ambient room temperature during the study session
>
> > [!faq]- Click to reveal solution
> > **Answer:** C
> > **Explanation:** The independent variable (IV) is the factor that is manipulated or changed by the experimenter to create different treatment conditions or levels (`Slide 23`). Listening to classical music versus studying in silence represents the specific levels of the IV (`Slide 41`). Option A represents the dependent variable (what is measured, `Slide 24`), and Option B represents a broad conceptual construct.

---

> [!question] Drill 3: Mechanics of Random Assignment
> Why is random assignment a mandatory characteristic of a true experiment?
> A. It guarantees that the sample size will match the exact size of the target population.
> B. It ensures that chance alone dictates treatment allocation, preventing systematic baseline differences across experimental groups (`Slide 32`).
> C. It eliminates sampling error entirely from sample statistics (`Slide 34`).
> D. It transforms a correlational design into an observational survey.
>
> > [!faq]- Click to reveal solution
> > **Answer:** B
> > **Explanation:** **Random assignment** is the process of assigning treatment levels to subjects so that only chance is responsible, ensuring no systematic differences exist across groups prior to the treatment intervention (`Slide 32`). Random assignment does not eliminate sampling error or alter sample size to match populations.