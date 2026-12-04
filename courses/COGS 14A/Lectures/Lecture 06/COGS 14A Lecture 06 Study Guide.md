# COGS 14A — Lecture 06: Measurement Requirements & Hypotheses

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the fundamental empirical standards required for scientific measurement in cognitive science and psychology: **Objectivity**, **Reliability**, **Validity** (Internal, External, and Ecological), and **Sensitivity**. It examines how methodological flaws—such as confounding variables, demand characteristics, observer-expectancy effects, and sampling biases (specifically WEIRD populations)—undermine experimental conclusions. Finally, it bridges measurement with statistical inference by demonstrating how research questions translate into testable research and statistical hypotheses (null and alternate) `(Slides 1–25)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Standards of Scientific Measurement (Slides 4–22)
*   **Overview of Measurement Standards**: Measurements of the dependent variable form the empirical foundation for evaluating hypotheses. Because no measurement is perfect, experimental design always involves trade-offs among four core standards: Objectivity, Reliability, Validity, and Sensitivity `(Slides 3–4)`.
*   **Objectivity**: 
    *   Objective measurements minimize the influence of bias and individual interpretation, aiming to be free from subjective preferences or attitudes `(Slide 5)`.
    *   *The Theory-Laden Observation*: All observations occur within a theoretical architecture. Some degree of inference or bias is always present because observations are influenced by terminology, measurement tools, and theoretical contexts `(Slide 5)`.
    *   Techniques relying heavily on human skill and clinical judgment (e.g., clinical exams, field studies, interviews) are acutely susceptible to observer bias `(Slide 5)`.
*   **Reliability**:
    *   Reliable measurements yield consistent results across repeated administrations and across different experimenters, applying to both instruments and procedural protocols `(Slide 6)`.
    *   *Methodological Vulnerabilities*: Complex techniques (e.g., fMRI) depend heavily on scanning methods, software versions, and analytical pipelines. Different research groups do not always produce identical results `(Slide 6)`.
    *   *Historical Caution*: Bennett et al. (2009) demonstrated significant BOLD fMRI neural activity in a dead Atlantic salmon, exposing severe statistical false-positive flaws in early uncorrected analyses `(Slide 6)`.
*   **Validity (Internal & External)**:
    *   Validity evaluates the extent to which a technique or experiment accurately measures the phenomenon it intends to capture `(Slides 7, 13)`.
    *   **Internal Validity**: Ensures that the independent variable—rather than an uncontrolled confound—is exclusively responsible for observed changes in the dependent variable `(Slide 7)`.
        *   *Task Demand Characteristics*: Cues within the task instructions or testing environment that inadvertently signal the expected participant behavior, causing participants to alter responses to comply with perceived demands `(Slide 7)`.
        *   *Experimenter Effects (Observer-Expectancy)*: Experimenter expectations can unintentionally bias instruction delivery, result recording, participant interactions, or stimulus presentation `(Slide 8)`. 
        *   *Mitigation Strategies*: Automated procedures standardize experimental protocols, while blinded designs conceal experimental conditions from experimenters and/or participants `(Slide 8)`.
        *   *Order Effects*: Presenting stimuli in a fixed, invariant sequence (e.g., always presenting Coke before Pepsi) introduces a confounding order effect that violates internal validity `(Slides 20–21)`.
    *   **External Validity**: Evaluates how well empirical results generalize beyond the specific confines of a single experiment `(Slide 13)`.
        *   *Sampling Bias*: Demographics or characteristics of the experimental sample may differ systematically from the broader target population `(Slide 13)`.
        *   *Extraneous Variables*: Environmental or procedural factors (e.g., time of day) that do not confound the current study but may alter outcomes in future replications `(Slide 13)`.
        *   *Distinction from Ecological Validity*: Ecological validity specifically queries whether an observed effect replicates in messy, real-world environments rather than strictly controlled laboratory settings `(Slide 13)`.
    *   **Populations, Samples, and WEIRD Demographics**:
        *   *Population*: The complete collection of all observations or potential observational units of interest, defined explicitly by the researcher `(Slide 14)`.
        *   *Sample*: A subset of observations drawn from the population. While ideally representative and randomly selected, researchers frequently rely on convenience or accidental samples (e.g., university SONA pools) `(Slide 14)`.
        *   *WEIRD Biases*: Undergraduates at Western, Educated, Industrialized, Rich, and Democratic (WEIRD) universities frequently yield biased measures for universal cognitive constructs `(Slide 15)`. Examples include intelligence heritability measurements across diverse educational/economic backgrounds and basic sensory anomalies like cultural divergence in susceptibility to the Müller-Lyer optical illusion `(Slides 15–16)`.
*   **Sensitivity**:
    *   Instruments and procedures must possess sufficient resolution to detect relevant distinctions mandated by the research question `(Slide 19)`.
    *   *Temporal vs. Spatial Trade-offs*: Working memory operates on a scale of seconds, whereas manual reaction times occur within milliseconds. In neuroimaging, functional MRI (fMRI) provides high spatial localization but slow temporal resolution (seconds), whereas Electroencephalography (EEG) provides millisecond temporal resolution with poor spatial localization `(Slide 19)`.

### Building Scientific & Statistical Hypotheses (Slides 22–24)
*   **Comparative Measurement Logic**: The ultimate goal of scientific measurement is establishing valid comparisons between experimental conditions (e.g., conjunction searches vs. single-feature visual searches, SSRI drug efficacy vs. placebo controls, website design A vs. design B) `(Slide 22)`.
*   **Hypothesis Formulation Pipeline**:
    *   *Research Topic*: Broad exploratory inquiry (e.g., "How does complexity affect visual search?") `(Slide 23)`
    *   *Research Question*: Specific operational focus (e.g., "Do simple feature conjunctions of color and shape increase manual response time in a visual search task in healthy adults?") `(Slide 23)`
    *   *Research Hypothesis*: Directional prediction asserting a specific relationship between variables (e.g., "During a visual search task, reaction time to feature conjunctions of color and shape will take longer than detecting a single feature alone in healthy adults") `(Slide 23)`
*   **Dual Hypothesis Framework**:
    1.  *Research Hypothesis*: Posed as a declarative statement or question predicting a specific variable relationship (e.g., Consuming 100 mg of caffeine increases declarative memory recall) `(Slide 24)`.
    2.  *Statistical Hypotheses*: Competing mathematical propositions evaluating population parameters, where only one accurately reflects the true relationship:
        *   *Alternate Hypothesis ($H_1$ or $H_a$)*: Proposes an effect or directional difference (e.g., $\mu_{\text{caffeine}} > \mu_{\text{control}}$) `(Slide 24)`.
        *   *Null Hypothesis ($H_0$)*: Proposes no effect or an opposing constraint (e.g., $\mu_{\text{caffeine}} \le \mu_{\text{control}}$) `(Slide 24)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Objectivity** | The property of measurements minimizing subjective bias, investigator preferences, and individual interpretation. Constrained empirically by the theory-laden nature of all observations `(Slides 5, 18)`. |
| **Reliability** | The consistency of measurement results across repeated administrations and independent experimenters, applying to both hardware instruments and procedural protocols `(Slide 6)`. |
| **Internal Validity** | The methodological rigor of an experimental design ensuring that the manipulated independent variable—and no confounding variable—is exclusively responsible for changes in the dependent variable `(Slide 7)`. |
| **External Validity** | The degree to which empirical findings generalize beyond the specific experimental sample to broader populations and varied settings `(Slide 13)`. |
| **Ecological Validity** | The extent to which experimental effects generalize to messy, naturalistic, real-world environments rather than artificial laboratory setups `(Slide 13)`. |
| **Task Demand Characteristics** | Environmental cues or instructional phrasings that inadvertently signal expected participant behaviors, leading participants to alter performance to comply with perceived hypotheses `(Slide 7)`. |
| **Experimenter Effects** | Unintentional biases introduced by researchers during instruction delivery, data recording, or participant interaction that compromise internal validity (Observer-Expectancy Effect) `(Slide 8)`. |
| **WEIRD Sample** | Participant cohorts drawn from Western, Educated, Industrialized, Rich, and Democratic societies, which frequently limit the external validity and cross-cultural generalizability of cognitive science findings `(Slide 15)`. |
| **Sensitivity** | The resolution threshold of an instrument or experimental procedure required to detect subtle, relevant distinctions mandated by a research question (e.g., spatial vs. temporal neuroimaging trade-offs) `(Slide 19)`. |
| **Population** | The complete collection of all observational units or potential data points of interest, explicitly defined by the investigator `(Slide 14)`. |
| **Sample** | A partial, typically smaller subset of observations drawn from a target population, ideally representative but frequently implemented as a convenience sample `(Slide 14)`. |
| **Null Hypothesis ($H_0$)** | A statistical proposition stating that no true relationship, difference, or effect exists in the population (or stating an inequality opposing the experimental prediction) `(Slide 24)`. |
| **Alternate Hypothesis ($H_1$ / $H_a$)** | A statistical proposition proposing that a specific directional relationship, difference, or effect exists between variables in the population `(Slide 24)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Scientific Research Inquiry"] --> B["Operationalize Research Question"]
    B --> C["Design Experimental Methodology"]
    
    C --> D["Evaluate Measurement Standards"]
    D --> E["Objectivity (Minimize Bias & Theory-Laden Inference)"]
    D --> F["Reliability (Cross-Instance & Cross-Experimenter Consistency)"]
    D --> G["Sensitivity (Temporal & Spatial Resolution Match)"]
    D --> H["Validity Assessment"]

    H --> I["Internal Validity (Control Confounds & Experimenter Effects)"]
    H --> J["External Validity (Generalizability & WEIRD Population Limits)"]
    H --> K["Ecological Validity (Real-World Generalization)"]

    C --> L["Formulate Hypotheses"]
    L --> M["Research Hypothesis (Directional Prediction)"]
    L --> N["Statistical Hypotheses"]
    
    N --> O["Null Hypothesis (H0: Parameter Equality or Inverse Constraint)"]
    N --> P["Alternate Hypothesis (H1: Target Parameter Difference)"]
```

---

## 4. Quantitative & Statistical Formalism

*(Note: While Lecture 06 focuses primarily on conceptual measurement standards and hypothesis formulation rather than complex parametric derivations, statistical hypotheses operate on underlying population parameters as formalized below `(Slide 24)`)*

*   **General Statistical Hypothesis Framework**:
    $$\begin{aligned}
    H_0 &: \mu_{\text{treatment}} \le \mu_{\text{control}} \\
    H_1 &: \mu_{\text{treatment}} > \mu_{\text{control}}
    \end{aligned}$$
    *Where $\mu$ represents the true population mean for a cognitive metric (e.g., word recall count or response time).*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Internal Validity & Confounds
> In an experiment investigating sentence comprehension under varying levels of stress, one research assistant always reads the instructions to the low-stress group, while a second research assistant reads instructions to the high-stress group. Does this experimental setup threaten internal validity, and why?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** Yes, this **violates internal validity**. 
> > **Explanation:** The research assistants act as an unconstrained **confounding variable**. Because different individuals read the instructions, variations in tone, pacing, emphasis, or subtle nonverbal cues between the two assistants could drive differences in sentence comprehension rather than the intended independent variable (stress level).

> [!question] Drill 2: Objectivity and Theory-Laden Observations
> A student researcher claims that their observational data on infant attachment styles is completely objective because they recorded purely physical behaviors without consulting psychological literature during data collection. How would a cognitive science researcher evaluate this claim based on lecture principles?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** The student's claim is false. 
> > **Explanation:** As discussed in lecture, **all observations are theory-laden**. Even when attempting to maintain strict objectivity, observations are inextricably linked to the theoretical architecture, definitions of terms, and measurement tools utilized by the researcher. Some degree of inference and conceptual framing is always present.

> [!question] Drill 3: External Validity and WEIRD Demographics
> Researchers conduct a novel behavioral economics experiment using undergraduate psychology students at a major American university, concluding that human decision-making operates via universally rational economic maximization. What specific measurement standard is most severely compromised by this sampling strategy?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** **External validity** (specifically impacted by sampling bias and **WEIRD populations**).
> > **Explanation:** Undergraduate samples from Western, Educated, Industrialized, Rich, and Democratic (WEIRD) societies often fail to represent the broader human population. Basic sensory processes, reasoning strategies, and fairness judgments (such as behavior in the Ultimatum game) vary widely across diverse cultures, rendering broad generalizations invalid.

> [!question] Drill 4: Sensitivity in Neuroimaging
> A cognitive neuroscientist wishes to investigate the rapid, millisecond-by-millisecond temporal unfolding of lexical access during spoken word recognition. Based on measurement sensitivity principles, should the researcher select functional Magnetic Resonance Imaging (fMRI) or Electroencephalography (EEG), and why?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** The researcher should select **EEG**.
> > **Explanation:** **Sensitivity** requirements dictate matching instrument resolution to the research question. While fMRI provides exceptional spatial localization, its hemodynamic response takes seconds to develop, making it insufficiently sensitive for millisecond-scale cognitive timing. EEG provides millisecond temporal resolution necessary to track rapid electrophysiological changes during language processing.

> [!question] Drill 5: Identifying Experimental Flaws in Soda Preferences
> In an experiment testing consumer preferences between two unmarked brands of soda, every single participant receives the sodas in an identical presentation order: Coke always served first, followed immediately by Pepsi second. Which measurement standard does this experimental design violate?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** It violates **internal validity** due to an **order effect**.
> > **Explanation:** Because presentation order is held constant across all participants, any observed preference for the second soda could be an artifact of tasting order (e.g., fatigue, contrast effects, or lingering taste of the first brand) rather than an intrinsic preference for the brand itself.