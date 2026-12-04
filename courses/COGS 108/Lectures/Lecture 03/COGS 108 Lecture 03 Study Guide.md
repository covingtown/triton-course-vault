# COGS 108 — Lecture 03: Data Intuition

> [!abstract] Executive Summary & Scope
> This lecture explores **Data Intuition**, defining it as the synthesis of domain-specific knowledge, critical reasoning, and judgment applied across the data science lifecycle (Slides 1–2). Rather than relying solely on automated scripts or generic toolboxes, data intuition requires actively questioning outputs, recognizing impossible biological or physical values (e.g., $5774\text{ mg/dl}$ blood glucose), identifying when to stratify aggregate metrics into subgroups, and generating reasonable hypotheses regarding causal versus confounding variables (Slides 2, 19). The lecture integrates Fermi estimation techniques (back-of-the-envelope calculations), the mechanics of collective estimation (Francis Galton's *Vox Populi* and the four criteria for the wisdom of crowds), and structured methodologies for exploring the scientific literature or leveraging Large Language Models (LLMs) critically rather than passively (Slides 6–24).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Data Intuition & The Analytical Toolbox
- **Knowledge and Judgment (Slides 1–2):** 
  - Data science requires a balance between a generic analytical toolbox and domain-specific knowledge.
  - Blind algorithmic execution is insufficient; analysts must constantly interrogate values. For example, mechanically looking for statistical outliers in a data column differs fundamentally from recognizing that a blood glucose reading of $5774\text{ mg/dl}$ is physiologically impossible for a living human (Slide 2).
- **Formulating Questions and Stratification (Slide 2):**
  - Analysts must develop the ability to ask the right questions of their data.
  - After calculating summary statistics such as a mean or variance, data intuition dictates asking whether the dataset should be broken up into different subgroups (**stratified**) based on categorical variables present in the data.
  - Analysts must evaluate whether a subgroup variable genuinely caused measured differences or if an unmeasured confounding variable is driving the effect.

### Fermi Calculations & Estimation Scenarios
- **Fermi Problems and Back-of-the-Envelope Estimation (Slides 6–18):**
  - Estimating real-world quantities without direct lookup requires structured guesswork and proportional reasoning (e.g., estimating the number of Chicago piano tuners or calculating whether humanity has produced enough paint to cover the entire land area of the Earth, drawing from *xkcd* #84 analyses) (Slides 6–18).
  - These exercises train the brain to bound problems, make defensible assumptions, and test whether final computed outputs pass common-sense validity checks.

### The 5-Step Data Intuition Workflow
- **Systematic Data Intuition Process (Slide 19):**
  1. **Think about your question and your expectations:** Formulate a mental model or hypothesis prior to looking at empirical data.
  2. **Do some Fermi calculations:** Perform back-of-the-envelope approximations to establish expected orders of magnitude.
  3. **Write code & look at outputs:** Execute data transformations and actively think about what the resulting numbers actually mean in context.
  4. **Use your gut instinct / background knowledge:** Guide your analysis using domain expertise and intuitive sanity checks.
  5. **Review code & fix bugs:** Ensure technical execution matches analytical intent.

### Vox Populi & The Wisdom of the Crowd
- **Francis Galton's 1906 Plymouth County Fair Experiment (Slide 22):**
  - At a country fair, 800 participants estimated the weight of a slaughtered and dressed ox.
  - Statistician Francis Galton observed that the **median guess of 1207 pounds** was accurate within 1% of the true weight of 1198 pounds (*Galton, Nature, 1907*). This demonstrates that aggregated independent judgments can converge on extreme accuracy.
- **Criteria for Validity in Collective Intelligence (Slide 23):**
  - **Diversity of opinion:** Each person must possess private information, even if it is merely an eccentric interpretation of known facts.
  - **Independence:** Individual opinions must not be determined or unduly influenced by the opinions of those surrounding them.
  - **Decentralization:** Participants must be able to specialize and draw upon localized knowledge.
  - **Aggregation:** A formal mechanism must exist for turning decentralized private judgments into a collective decision.

### Literature Review & Advanced Reasoning Strategies
- **Navigating Existing Knowledge and LLMs (Slide 24):**
  - When investigating a novel question, researchers must first look up the topic in the scientific literature. If no exact match exists, they must read about the nearest adjacent domain.
  - In the absence of existing useful knowledge, researchers can play "what-if" scenarios with reasoning LLMs or human teammates.
  - **Critical LLM Interaction:** Analysts should avoid asking an LLM for a single definitive answer; instead, they must prompt the LLM to generate multiple distinct possibilities, explain the theoretical mechanisms behind each, and engage in iterative conversation and critical evaluation.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Data Intuition** | The synthesis of domain-specific knowledge, critical reasoning, and qualitative judgment used to guide data analysis, spot impossible values, formulate hypotheses, and evaluate outputs (Slides 2, 19). |
| **Stratification** | The analytical process of breaking down an aggregate dataset into distinct subgroups based on categorical variables to test whether aggregate trends hold across subpopulations or if group-specific differences emerge (Slide 2). |
| **Fermi Calculation** | A back-of-the-envelope estimation technique utilizing proportional reasoning, physical constraints, and order-of-magnitude approximations to bound unknown real-world quantities before empirical computation (Slide 19). |
| **Vox Populi (Wisdom of the Crowds)** | The statistical phenomenon where the aggregated median or mean estimate of a diverse, independent group of individuals closely approximates or exceeds the accuracy of single experts (Slide 22). |
| **Diversity of Opinion** | A core validity criterion for crowd wisdom requiring that each individual maintains private information or a unique, eccentric interpretation of known facts (Slide 23). |
| **Independence** | A core validity criterion requiring that an individual's judgment is formed without being overtly determined or biased by the expressed opinions of peers (Slide 23). |
| **Decentralization** | A core validity criterion allowing participants to specialize and draw upon localized, context-specific knowledge rather than relying on centralized directives (Slide 23). |
| **Aggregation Mechanism** | A mathematical or social system (such as taking the median or mean) used to synthesize decentralized private judgments into a single collective decision (Slide 23). |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Data Intuition Workflow"] --> B["1. Question & Expectations"]
    B --> C["2. Fermi Calculations (Back-of-the-Envelope)"]
    C --> D["3. Write Code & Inspect Outputs"]
    D --> E["4. Apply Gut Instinct & Domain Knowledge"]
    E --> F["5. Review Code & Debug"]
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style F fill:#bbf,stroke:#333,stroke-width:2px
```

```mermaid
graph TD
    A["Crowd Wisdom Validity (Galton Vox Populi)"] --> B["Diversity of Opinion"]
    A --> C["Independence"]
    A --> D["Decentralization"]
    A --> E["Aggregation"]
    
    B -->|"Maintains private info or eccentric interpretations"| F["Accurate Collective Estimation"]
    C -->|"Opinions uncorrupted by peers"| F
    D -->|"Draws on specialized local knowledge"| F
    E -->|"Turns private judgments into collective output"| F
    
    style A fill:#bfb,stroke:#333,stroke-width:2px
    style F fill:#ff9,stroke:#333,stroke-width:2px
```

---

## 4. Quantitative & Statistical Formalism

*(Note: While Lecture 03 focuses primarily on qualitative data intuition, estimation heuristics, and crowd aggregation principles rather than complex parametric formulas, the foundational statistical concept underlying Francis Galton's Vox Populi observation involves central tendency estimation across a distribution of independent errors.)*

Let $x_1, x_2, \dots, x_N$ represent the independent estimates of $N$ participants in a crowd estimation task, where each estimate contains an error component $\epsilon_i$:
$$x_i = \mu + \epsilon_i$$

Assuming individual errors are centered around zero ($\mathbb{E}[\epsilon_i] = 0$) and uncorrelated, the collective median or mean estimate $\tilde{x}$ converges toward the true population parameter $\mu$, minimizing individual bias through aggregation:
$$\tilde{x} = \text{median}(x_1, x_2, \dots, x_N)$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Identifying Impossible Data Points
> An analyst receives a new clinical dataset containing patient blood glucose measurements. During initial exploration, the analyst calculates basic summary statistics (mean and variance) and moves directly to modeling without examining individual column distributions. Why is this methodology flawed according to data intuition principles?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The analyst failed to exercise data intuition by blindly trusting summary statistics. Data intuition requires actively examining columns for impossible values (e.g., a blood glucose level of $5774\text{ mg/dl}$, which is physiologically impossible for a living human) before conducting downstream analyses (Slide 2).

> [!question] Drill 2: Subgroup Stratification
> After calculating the overall mean salary across an entire corporate dataset, an analyst observes a noticeable variance. According to the 5-step data intuition framework and slide guidance, what analytical step should be taken next?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The analyst should ask whether the data should be broken up into different subgroups (**stratified**) by categorical variables present in the dataset (such as department, tenure, or role), and evaluate whether those subgroup variables caused the measured differences or if confounding variables are present (Slide 2).

> [!question] Drill 3: Criteria for Crowd Wisdom
> A company attempts to predict product demand by asking all employees in the same room to shout out their estimates sequentially in an open meeting. According to Francis Galton's *Vox Populi* and validity criteria for crowd wisdom, why is this method likely to fail?
>
> > [!faq]- Click to reveal solution
> > **Answer:** This method violates the **independence** criterion of crowd wisdom. When employees state estimates openly in front of one another, individuals' opinions become determined or biased by the opinions of those around them, destroying the uncorrupted private information necessary for accurate crowd aggregation (Slide 23).

> [!question] Drill 4: Interacting with Large Language Models
> A researcher studying a novel cognitive phenomenon finds no existing literature and decides to query an LLM. Rather than asking the LLM for a single definitive answer, the researcher prompts the LLM to generate multiple distinct possibilities with underlying causal explanations, and then engages in critical conversation. Why is this the recommended approach?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Relying on a single LLM output bypasses critical scientific reasoning. Prompting the LLM to generate diverse possibilities and explain their theoretical mechanisms enables the researcher to converse, criticize, and use the LLM as an active reasoning partner rather than accepting unverified assertions (Slide 24).