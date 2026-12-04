# COGS 108 — Lecture 05: Analytical Approaches & The Data Science Process

> [!abstract] Executive Summary & Scope
> This study guide synthesizes the fundamental methodological frameworks of data science, bridging the gap between broad conceptual inquiry and rigorous empirical execution. It outlines the **Six Core Analytical Approaches** (Descriptive, Exploratory, Inferential, Predictive, Causal, and Mechanistic) and details the **Data Scientific Process** (Ask, Get, Explore, Construct, Communicate). Emphasis is placed on transforming ambiguous, high-level research questions into precise, answerable, data-driven inquiries while recognizing the inherent limitations, uncertainties, and modeling approximations of empirical science.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### The Nature of Data Science & The Data Scientist
- **Epistemic Stance of Data Scientists:** Data scientists are data-driven individuals who recognize that data inherently contains errors and that each analysis represents merely a distinct viewpoint attempting to model a complex, partially unobservable reality `(DS Process, Slides 3–4)`:
  - Operate under the principle that nothing in empirical science is ever definitively 100% true or false.
  - Maintain comfort with uncertainty, making actionable decisions despite imperfect data and incomplete information.
  - Prioritize effective communication of analytical subtleties alongside final empirical outputs.
- **Traits of a Great Data Scientist:** Combine methodological rigor (conscientiousness, adherence to proven methods, and triple-checking of results) with creative flexibility (openness to novel methods) `(DS Process, Slide 4)`. A master practitioner constantly alternates between microscopic focus on methodological details and macroscopic evaluation of the big picture.

### The Data Scientific Process Framework
- **Iterative Pipeline:** The formal data science workflow proceeds through five fundamental stages `(DS Process, Slide 6)`:
  1. **Ask the Right Question:** Establishing clear goals, selecting appropriate evaluation metrics, and determining the necessary analytical or predictive framework `(DS Process, Slide 7)`.
  2. **Get the Data:** Evaluating sampling methodologies, data relevance, privacy considerations, and protocols for handling missing values `(DS Process, Slide 7)`.
  3. **Explore the Data:** Inspecting distributions, bivariate relationships, and underlying data anomalies.
  4. **Construct a Model:** Building statistical, machine learning, or mechanistic models to extract insights or forecast outcomes.
  5. **Communicate the Results:** Translating technical findings and analytical nuances for stakeholders.
- **The Priority of Question Formulation:** Echoing Einstein's maxim, dedicating the vast majority of initial project effort to defining the proper question ensures subsequent problem-solving is targeted and efficient `(DS Process, Slide 8)`. 
- **Criteria for a Valid Data Science Question:** Strong questions must be answerable with accessible data, unambiguous in meaning, explicit regarding required metrics and analytical techniques, and appropriately scoped—large enough to yield interesting insights yet small enough to be accomplishable `(DS Process, Slide 9)`.
- **Project Feasibility & Constraints:** Following question definition, evaluation must encompass available resources, data attainability, certain costs versus benefits, ethical and legal risks, and pre-defined success metrics `(DS Process, Slide 23)`.
- **Handling Unanswerable Questions:** When a well-specified question lacks sufficient data, practitioners face three paths: pivot the project to answerable sub-questions, initiate new data collection (if feasible), or highlight the unanswerable question to shift institutional perspectives (combatting "the streetlight effect") `(DS Process, Slide 24)`.

### The Six Core Analytical Approaches
Data science problems require matching the research objective to one of six primary analytical toolboxes `(Analytical Approaches, Slides 4–6)`:
1. **Descriptive Analysis:**
   - *Objective:* Summarize and characterize the basic features of a dataset without drawing inferences or projecting beyond the immediate data.
   - *Mechanics:* Typically the initial step on new data, utilizing univariate plots, summary statistics, and basic data aggregation. Requires minimal analytical effort `(Analytical Approaches, Slide 6)`.
2. **Exploratory Analysis:**
   - *Objective:* Uncover unexpected patterns, identify latent relationships, and formulate formal hypotheses.
   - *Mechanics:* Utilizes univariate, bivariate, and multivariate visualizations and exploratory plots to guide subsequent modeling choices `(Analytical Approaches, Slide 6)`.
3. **Inferential Analysis:**
   - *Objective:* Test theories and draw probabilistic conclusions about a broader population based on a sample.
   - *Mechanics:* Employs classic parametric and nonparametric statistics, frequentist or Bayesian hypothesis testing, and uncertainty estimation (confidence intervals, p-values) to model the data-generating process `(Analytical Approaches, Slides 5–6)`.
4. **Predictive Analysis:**
   - *Objective:* Forecast future events or classify unknown outcomes using historical knowledge and observed patterns.
   - *Mechanics:* Leverages statistical learning and machine learning algorithms (both supervised and unsupervised paradigms) to optimize out-of-sample prediction accuracy `(Analytical Approaches, Slides 5–6)`.
5. **Causal Analysis:**
   - *Objective:* Determine the average magnitude of change in a target variable ($Y$) resulting from the deliberate manipulation of a predictor variable ($X$).
   - *Mechanics:* Requires rigorous experimental designs (such as randomized controlled trials) or advanced quasi-experimental causal inference methods to control for confounding variables and isolate true intervention effects `(Analytical Approaches, Slides 5–6)`.
6. **Mechanistic Analysis:**
   - *Objective:* Understand the exact, constituent-level physical or mathematical changes one variable induces on another within a complex system.
   - *Mechanics:* Modeled using deterministic equations where specific numerical changes in $X$ result in precise, predictable mathematical changes in $Y$ (e.g., electrical current governed by wire dimensions). Typically demands the highest analytical effort `(Analytical Approaches, Slides 5–6)`.

### Modeling, Abstraction, and Epistemology
- **The Role of Models:** Mathematical and computational models (such as Copernicus's heliocentric model versus the pre-Copernican geocentric Ptolemaic model) serve to help researchers understand, explain, predict, and analyze complex phenomena `(Analytical Approaches, Slides 14–16)`.
- **Epistemic Caution:** Different models can achieve high predictive accuracy while resting on fundamentally different underlying assumptions. The "moral of the story" in data analysis is that achieving good predictive fit does not automatically validate the underlying structural theory, making it easy to misinterpret data models if causal mechanisms are unverified `(Analytical Approaches, Slide 18)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Descriptive Analysis** | Initial analytical phase focused strictly on summarizing dataset features using univariate plots and summary statistics without drawing population inferences. Requires minimal effort. |
| **Exploratory Analysis** | Data-driven examination utilizing multivariate plots and visualization to discover hidden patterns, spot anomalies, formulate hypotheses, and guide subsequent modeling strategies. |
| **Inferential Analysis** | Statistical estimation process using sample data to test theories and quantify uncertainty regarding a broader population data-generating process via parametric/nonparametric methods. |
| **Predictive Analysis** | Machine learning and statistical learning approach (supervised/unsupervised) that applies historical patterns to forecast future events or classify unobserved data points. |
| **Causal Analysis** | Experimental or quasi-experimental research design that measures the average change in outcome variable $Y$ caused by the direct manipulation of intervention variable $X$. |
| **Mechanistic Analysis** | High-effort analytical approach that breaks down complex systems into constituent parts, modeling precise, deterministic functional relationships between variables (e.g., physical laws). |
| **Data Science Question** | A tightly scoped research inquiry that is answerable with accessible data, unambiguous in meaning, explicitly tied to specific metrics/analyses, and balanced in scope. |
| **Streetlight Effect** | The observational bias where researchers only search for answers where the data is easiest to look (under the "streetlight"), ignoring critical unanswerable areas. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["General Vague Question"] -->|"Refine & Specify Metrics"| B["Actionable Data Science Question"]
    B --> C["Get Data & Assess Feasibility"]
    C --> D["Explore & Describe Data"]
    D --> E["Select Analytical Approach"]
    
    E -->|"Summarize"| F["Descriptive Analysis"]
    E -->|"Discover Patterns"| G["Exploratory Analysis"]
    E -->|"Test Theories"| H["Inferential Analysis"]
    E -->|"Forecast Outcomes"| I["Predictive Analysis"]
    E -->|"Measure Intervention Effects"| J["Causal Analysis"]
    E -->|"Model Constituent Physics"| K["Mechanistic Analysis"]
    
    F --> L["Communicate Results & Refine Model"]
    G --> L
    H --> L
    I --> L
    J --> L
    K --> L
```

---

## 4. Quantitative & Statistical Formalism

*(Note: While Lecture 05 focuses primarily on qualitative research design, problem formulation, and methodological taxonomies rather than raw equations, the structural relationship between causal and mechanistic analysis can be formally abstracted as follows)*:

Let $Y$ represent an outcome variable of interest, $X$ an explanatory intervention variable, and $\epsilon$ unobserved error. 

For a **Causal Model**, the average treatment effect (ATE) is formally estimated as:
$$\text{ATE} = \mathbb{E}[Y \mid do(X = x_1)] - \mathbb{E}[Y \mid do(X = x_0)]$$
*(utilizing Pearl's do-calculus to denote active experimental intervention rather than mere conditional correlation).*

For a **Mechanistic Model**, the relationship is governed by a deterministic function $f$:
$$Y = f(X, \theta)$$
*(where $\theta$ represents known physical or structural parameters governing the system's constituent parts without stochastic error terms).*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Analytical Approach Selection
> A data scientist wants to determine whether implementing a new automated tutoring software causes an increase in final exam scores, controlling for baseline student ability. Which analytical approach is required?
> A) Descriptive Analysis
> B) Predictive Analysis
> C) Causal Analysis
> D) Mechanistic Analysis
>
> > [!faq]- Click to reveal solution
> > **Answer:** C) Causal Analysis
> > **Explanation:** Causal analysis specifically determines the average change in an outcome variable ($Y$) when you alter/manipulate an intervention variable ($X$). Because the goal is to evaluate the direct causal impact of the software (typically requiring randomized controlled trials or quasi-experimental controls), Causal Analysis is the correct framework. Descriptive merely summarizes data; Predictive forecasts outcomes without proving causation; Mechanistic models deterministic physical laws.

---

> [!question] Drill 2: Refining Research Questions
> Which of the following represents the most rigorous, exam-ready Data Science question based on the criteria outlined in lecture?
> A) What can my data tell me about traffic patterns in San Diego?
> B) Why are people so unhappy with public transportation?
> C) How many Model 3s will Tesla sell in San Diego during the third quarter?
> D) How can the city improve overall urban mobility?
>
> > [!faq]- Click to reveal solution
> > **Answer:** C) How many Model 3s will Tesla sell in San Diego during the third quarter?
> > **Explanation:** Options A, B, and D are poor, vague questions that leave wiggle room for ambiguous, unactionable answers. Option C is specific, names exact entities (Tesla Model 3s), a precise geographic boundary (San Diego), a defined metric (sales count), and a specific temporal window (third quarter), perfectly satisfying the criteria that a data science question must be unambiguous, answerable with data, and explicitly specified.

---

> [!question] Drill 3: Epistemology of Models
> In the context of historical planetary models (such as Copernicus's heliocentric model versus pre-Copernican geocentric models), what is the key lesson regarding data analysis?
> A) Simpler models always have lower predictive accuracy.
> B) Both models can predict apparent planetary motion well, demonstrating that a good data fit does not automatically guarantee underlying structural truth.
> C) Predictive models are entirely useless without mechanistic equations.
> D) Complex datasets eliminate the need for exploratory analysis.
>
> > [!faq]- Click to reveal solution
> > **Answer:** B) Both models can predict apparent planetary motion well, demonstrating that a good data fit does not automatically guarantee underlying structural truth.
> > **Explanation:** Lecture slides emphasize that multiple competing models can predict apparent motion effectively. The moral of the story is that it is easy to misinterpret data analysis if one assumes high predictive performance equates to absolute structural or causal reality.