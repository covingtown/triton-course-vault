# COGS 14A — Lecture 22: Factorial Designs; Studying Change and Difference Due to Time

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture explores the methodological architecture of factorial designs, extending from $2 \times 2$ frameworks to higher-order $2 \times 3$ and $2 \times 2 \times 3$ mixed designs. It details how multi-factor matrices allow researchers to simultaneously evaluate main effects and interaction terms while controlling Type I error rates compared to running isolated $t$-tests. Furthermore, the lecture transitions from controlled experimental manipulation to developmental and chronological research methodologies—contrasting cross-sectional designs (identifying age-related *differences* via between-group comparisons) with longitudinal designs (tracking age-related *changes* within subjects over time). Key longitudinal subtypes (trend and cohort studies) and directional frameworks (prospective vs. retrospective research) are analyzed, anchored by major empirical paradigms such as the Seattle Longitudinal Study (SLS), the PING study, and the ABCD study.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Factorial Designs & Multi-Factorial Experimentation (Slides 4–18)
- **$2 \times 2$ Factorial Architecture:**
  - In a $2 \times 2$ design, each cell in the matrix represents a specific treatment combination of two independent variables (e.g., Sleep Deprivation $\times$ Caffeine), with each cell containing a value of the dependent variable (e.g., reaction times in milliseconds during a feature search task) `(Slides 4–5)`.
  - **Marginal Means:** Row and column marginal means summarize the average effect of one independent variable collapsed across the levels of the other independent variable. Column marginal means reveal the main effect of sleep deprivation; row marginal means reveal the main effect of caffeine `(Slides 4–5)`.
- **Graphical Construction & Interpretation:**
  - *Axes Conventions:* The dependent variable is always plotted on the $y$-axis. The independent variable with the most levels is placed on the $x$-axis. Cell means for the second independent variable are plotted and connected with lines (for continuous data) `(Slide 6)`.
  - *Evaluating Effects:* Parallel lines indicate the absence of an interaction. Non-parallel (converging, diverging, or crossing) lines indicate an interaction. Main effects are evaluated by comparing the marginal means (averaging across levels) `(Slide 6)`.
- **$2 \times 3$ Factorial Architecture & Statistical Mechanics:**
  - Expanding to a $2 \times 3$ design incorporates an independent variable with three levels (e.g., Heavy Sleep Deprivation vs. Mild Sleep Deprivation vs. No Sleep Deprivation) crossed with a two-level variable (Caffeine vs. No Caffeine) `(Slide 13)`.
  - **Hypothesis Testing via ANOVA:** A single two-way ANOVA tests three separate null hypotheses simultaneously:
    1. $H_0: \mu_1 = \mu_2 = \mu_3$ (No main effect across columns/sleep deprivation levels) `(Slide 14)`.
    2. $H_0: \mu_1 = \mu_2$ (No main effect across rows/caffeine levels) `(Slide 14)`.
    3. $H_0$: There is no interaction between the independent variables `(Slide 14)`.
  - **Statistical Efficiency & Type I Error Control:** A two-way ANOVA uses a single omnibus test structure ($F_{\text{column}}$, $F_{\text{row}}$, $F_{\text{interaction}}$), whereas evaluating an equivalent 6-group or 9-group matrix via individual experiments would require up to 9 separate $t$-tests `(Slide 14)`. Running multiple $t$-tests exponentially inflates the cumulative risk of a false alarm (Type I error) `(Slide 15)`. Note that an omnibus ANOVA only confirms the presence of effects; follow-up post-hoc tests are required to uncover specific cell contrasts `(Slide 15)`.
- **Three-Factor Designs ($2 \times 2 \times 3$ Mixed Designs):**
  - Incorporates three independent variables, which can be configured as entirely between-subjects, entirely within-subjects, or mixed designs (e.g., one within-group variable like sleep deprivation, and two between-group variables like caffeine and sex) `(Slides 16–17)`.
  - **Subject Variables & Scientific Representation:** Utilizing sex as a between-group factor addresses historical methodological biases (such as the heavy reliance on male rodents in neuroscience and pharmacological research), preventing missed clinical and physiological discoveries—such as sex-specific pain inhibition circuits in regulatory T cells `(Slide 18)` (Midavaine et al., 2025; Beery, 2018; Puri et al., 2023).

### Studying Change and Difference Over Time (Slides 19–25)
- **The Challenge of Natural Systems:** Observing long-term changes in climatology, economics, social trends, and human development introduces massive numbers of uncontrolled variables and complex interactions, making controlled laboratory experiments impractical or ethically impossible `(Slide 19)`.
- **Methodological Progression:** 
  1. *Descriptive / Observational Studies:* Categorize nature with high ecological validity but no causal control, generating foundational hypotheses `(Slide 20)`.
  2. *Quasi-Experiments:* Time-series studies that establish correlational relationships and specific hypotheses `(Slide 21)`.
  3. *True Experiments & Interventions:* Lead to actionable interventions to improve human development and health `(Slide 21)`.
- **Taxonomy of Temporal Research Designs:**
  - **Cross-Sectional Studies:** Collect data at a single point in time across multiple age groups (between-group design) `(Slide 22)`. Highly cost-efficient with minimal logistical friction, but restricted to identifying *differences* rather than causal developmental *changes*, and highly vulnerable to *cohort effects* (differences arising from separate generational upbringings rather than aging) `(Slide 22)`.
  - **Longitudinal Studies:** Collect data at multiple points in time from the same individuals (within-subjects design) `(Slide 23)`. Superior for tracking developmental *changes* and establishing causal processes, but highly resource-intensive, logistically complex, and vulnerable to participant attrition `(Slide 23)`.
  - **Longitudinal Subtypes:**
    - *Trend Studies:* Examine changes within the general population over time using different samples at each time point (e.g., censuses and polls) `(Slide 24)`.
    - *Cohort Studies:* Track a specific, bounded population (e.g., individuals born in the year 2000 tested every 7 years) as a within-subjects design `(Slide 24)`.
  - **Temporal Directionality:**
    - *Prospective Research:* Begin with a sample and follow them forward in time `(Slide 25)`.
    - *Retrospective Research:* Reconstruct past activities using archival records (military, religious, social security) or participant recall (subject to subjective memory errors) `(Slide 25)`.

### Empirical Paradigms & Large-Scale Developmental Studies (Slides 28–39)
- **The Seattle Longitudinal Study (SLS):**
  - Initiated in 1956 by K. Warner Schaie as a cross-sectional study and expanded into a longitudinal design with successive cohort additions to track age-related cognitive trajectories and identify antecedents of cognitive decline and dementia `(Slides 28–29)`.
  - *Dependent Measures (Repeated Measures):* Verbal comprehension (passive vocabulary), spatial orientation, inductive reasoning, numeric ability, perceptual speed, and verbal memory `(Slide 30)`.
  - *Cross-Sectional vs. Longitudinal Divergence:* Cross-sectional data shows a premature, steep decline in cognitive factors starting around age 25 (except numeric and verbal abilities peaking in mid-life) `(Slide 31)`, whereas longitudinal tracking of the same individuals reveals vastly different stability patterns `(Slide 32)`. The mismatch proves the presence of strong *cohort effects* (generational differences in education, nutrition, and historical context) `(Slide 33)`.
- **Modern Neurodevelopmental Imaging Consortia:**
  - *PING (Pediatric Imaging, Neurocognition, and Genetics) Study:* Multi-site project coordinated via UCSD (Dr. Terry Jernigan) tracking neurodevelopmental histories, brain imaging, and genotypes of over 1,000 children (ages 3–20), alongside longitudinal tracking (PLING) of specific environmental interventions like music and martial arts training `(Slide 37)`.
  - *ABCD (Adolescent Brain Cognitive Development) Study:* The largest long-term study of child health and brain development in the U.S., enrolling 11,800 children (ages 9–10) across 21 sites, tracking behavioral tests annually and high-resolution neuroimaging every two years over a 10-year span `(Slide 38)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Factorial Design** | An experimental architecture combining two or more independent variables (factors) to evaluate individual main effects and interactive treatment combinations simultaneously within a single study. |
| **Cell Mean** | The arithmetic mean of the dependent variable for a specific experimental condition representing the unique intersection of specific levels of all independent variables in a factorial matrix. |
| **Marginal Mean** | The mean of the dependent variable for one level of an independent variable, averaged (collapsed) across all levels of the other independent variable(s), used to evaluate main effects. |
| **Main Effect** | The independent, overall effect of a single independent variable on the dependent variable, ignoring the levels of any other independent variables. |
| **Interaction Effect** | A condition in a factorial design where the effect of one independent variable on the dependent variable differs depending on the specific level of another independent variable. |
| **Cross-Sectional Study** | A research design measuring data from multiple age groups (cohorts) at a single point in time to identify age-related *differences* using a between-groups framework. |
| **Longitudinal Study** | A research design tracking the exact same individuals at multiple points in time to evaluate age-related *changes* using a within-subjects framework. |
| **Cohort Effect** | Differences observed between age groups that are caused by distinct generational experiences (e.g., historical events, education quality, nutrition) rather than biological aging processes. |
| **Trend Study** | A longitudinal research design that examines changes in the general population over time by sampling different individuals at each successive time point. |
| **Prospective Research** | A temporal research strategy where a sample is established in the present and tracked forward over time to record emerging data and events. |
| **Retrospective Research** | A temporal research strategy where researchers reconstruct past behaviors or medical trajectories using historical archival records or participant recall. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Research Domain: Studying Change & Time"] --> B["Experimental Manipulation"]
    A --> C["Observational / Developmental Tracking"]
    
    B --> D["Factorial Designs"]
    D --> E["2 x 2 Factorial Matrix"]
    D --> F["2 x 3 Factorial Matrix"]
    D --> G["2 x 2 x 3 Mixed Factorial Design"]
    
    C --> H["Cross-Sectional Approach"]
    C --> I["Longitudinal Approach"]
    
    H --> J["Between-Groups Design"]
    H --> K["Identifies Age-Related Differences"]
    H --> L["Vulnerable to Cohort Effects"]
    
    I --> M["Within-Subjects Design"]
    I --> N["Identifies Age-Related Changes"]
    I --> O["Subtypes: Trend & Cohort Studies"]
    
    O --> P["Prospective Tracking"]
    O --> Q["Retrospective Reconstruction"]
```

---

## 4. Quantitative & Statistical Formalism

The omnibus evaluation of main effects and interaction terms in factorial designs (such as the $2 \times 3$ ANOVA) relies on variance-ratio $F$-statistics, contrasting systematic between-condition variance against unsystematic within-cell error variance:

$$F_{\text{column}} = \frac{\text{Between Columns Variance}}{\text{Within Cells Variance}}$$

$$F_{\text{row}} = \frac{\text{Between Rows Variance}}{\text{Within Cells Variance}}$$

$$F_{\text{interaction}} = \frac{\text{Interaction Variance}}{\text{Within Cells Variance}}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Factorial Graph Interpretation
> > [!abstract] Scenario
> > A researcher plots the cell means of a $2 \times 2$ factorial experiment on a line graph, placing Independent Variable 1 on the $x$-axis and plotting Independent Variable 2 as two separate lines. Upon inspection, the two lines representing Independent Variable 2 are perfectly parallel across both levels of Independent Variable 1. What does this indicate regarding statistical effects?
> > 
> > A. The graph shows a significant interaction effect and no main effects.
> > B. The graph shows no interaction effect, though main effects may still be present.
> > C. The graph indicates that the dependent variable was measured incorrectly.
> > D. The graph proves the presence of two interactions and one main effect.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B. The graph shows no interaction effect, though main effects may still be present.**
> > **Explanation:** In factorial graphs, parallel lines indicate that the effect of one independent variable does not depend on the level of the other independent variable; hence, there is no interaction. However, main effects can still be evaluated independently by looking at whether the marginal means differ (i.e., whether the overall height of the lines or their averaged values differ across rows and columns).

---

> [!question] Drill 2: Cross-Sectional vs. Longitudinal Methodologies
> > [!abstract] Scenario
> > A developmental cognitive psychologist wishes to determine whether fluid intelligence declines with age. They recruit 100 participants from each of the following age brackets—20, 40, 60, and 80 years old—and administer a battery of cognitive tests on a single afternoon. What primary methodological limitation threatens the internal validity of this specific research design?
> > 
> > A. High participant attrition due to the multi-decade duration of the study.
> > B. Severe practice effects caused by repeatedly taking the same cognitive test.
> > C. Cohort effects, where generational differences in education and upbringing masquerade as age-related decline.
> > D. Type II statistical errors resulting from an insufficient number of omnibus $F$-tests.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C. Cohort effects, where generational differences in education and upbringing masquerade as age-related decline.**
> > **Explanation:** The scenario describes a cross-sectional study (collecting data from multiple age groups at a single point in time). While cost-efficient, cross-sectional designs cannot isolate true developmental changes within individuals over time; instead, differences between age groups frequently reflect generational (cohort) differences in schooling, nutrition, and environment rather than aging itself. Attrition and practice effects (options A and B) are specific vulnerabilities of longitudinal designs.