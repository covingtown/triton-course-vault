# COGS 13 — Lecture 18 Part 2: Survey Design, Error Minimization, and Likert Scaling

> [!abstract] Executive Summary & Scope
> This study guide provides a comprehensive, 100% source-grounded breakdown of **COGS 13 Lecture 18 Part 2 (Survey Design & Evaluation)**. It synthesizes the methodological framework for probability sampling, the four-part survey error architecture (coverage, sampling, nonresponse, measurement), Social Exchange Theory for response rate optimization, cognitive response biases (social desirability, acquiescence, primacy/recency, anchoring), structural question anatomy and probing mechanics, and psychometric Likert scale engineering (reliability, validity, and midpoint dynamics).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### 1.1 Foundations & Primary Objectives of Probability Survey Sampling (Slides 1–4)
Surveys serve three primary empirical research functions:
1. **Prevalence Estimation**: Determining the baseline proportion or frequency of attributes, behaviors, or attitudes within a population.
2. **Relational Analysis**: Evaluating associations, correlations, and predictive patterns between multiple variables.
3. **Subpopulation Comparisons**: Identifying statistically significant differences across demographic, environmental, or experimental subgroups.

```
Target Population ──(Sampling Frame)──> Sample ──(Statistical Inference)──> Population Estimates
```

The core advantage of **probability sample surveys** lies in inferential generalizability: data collected from a representative sample can be mathematically generalized to describe the entire population without conducting an exhaustive census. 

The overriding mandate in designing probability sample surveys is the **minimization of Total Survey Error ($\text{TSE}$)**, defined as:
$$\text{Survey Error} = |\text{Sample Estimate} - \text{True Population Parameter}|$$

---

### 1.2 The Four-Taxonomy Survey Error Model (Slides 5–10)

Survey design requires systematically identifying and mitigating four distinct sources of error across the empirical workflow:

```
[ Construct Sampling Frame ] ──> Coverage Error
             │
[ Draw Probability Sample  ] ──> Sampling Error
             │
[ Administer Field Survey  ] ──> Nonresponse Error
             │
[ Measure via Questions    ] ──> Measurement Error
```

#### 1. Coverage Error (Slides 5–6)
* **Definition**: Occurs when the operational **sampling frame** (the list or system used to draw the sample) fails to align perfectly with the target population, systematically excluding specific groups.
* **Empirical Paradigm**: Historical landline **Random Digit Dialing (RDD)** phone surveys. Households possessing dedicated landlines differ systematically from cell-phone-only or unhoused populations in socioeconomic status (SES), age, and geographic stability.
* **Contextual Variance**: Conducting an internet-only survey among Carnegie Mellon University (CMU) students yields minimal coverage error due to universal campus digital infrastructure, whereas conducting the same internet survey across the general U.S. population introduces severe coverage bias against low-SES and elderly demographics.

#### 2. Sampling Error (Slides 7–8)
* **Definition**: The statistical inaccuracy resulting from collecting data from a sample rather than the entire population.
* **Non-Linear Sample Scaling**: A critical, counter-intuitive empirical reality is that required sample sizes do not scale linearly with target population sizes.
  * **CMU Student Population ($N = 14,000$)**:
    * $95\%$ Confidence Level, $\pm 2\%$ Margin of Error $\implies n = 2,050$ students.
  * **U.S. General Population ($N = 328,000,000$)**:
    * $95\%$ Confidence Level, $\pm 2\%$ Margin of Error $\implies n = 2,384$ people.
    * $95\%$ Confidence Level, $\pm 10\%$ Margin of Error $\implies n = 96$ people.
  * *Takeaway*: Surprising how few respondents are required to achieve high precision in massive populations, because sampling variance depends primarily on sample size ($n$), not population size ($N$).

```
           CMU (14,000) ───────────────> n = 2,050  (±2% Error)
  US Pop (328,000,000) ───────────────> n = 2,384  (±2% Error)  [Only +334 people for 23,000x pop!]
  US Pop (328,000,000) ───────────────> n = 96     (±10% Error)
```

#### 3. Formal Definitions of Precision Metrics (Slide 8)
* **Confidence Interval (Margin of Error)**: The plus-or-minus range centered on the sample statistic. Lower values indicate higher precision.
  * *Example*: If $47\%$ of a sample selects Option X with a margin of error of $\pm 4\%$, researchers can be confident that the true population proportion lies between $43\%$ ($47 - 4$) and $51\%$ ($47 + 4$).
* **Confidence Level**: The long-run mathematical probability (typically $95\%$ or $99\%$) that repeated sampling under identical protocols will generate confidence intervals containing the true population parameter.

#### 4. Nonresponse Error (Slide 9)
* **Definition**: Occurs when individuals who choose not to complete the survey differ systematically from respondents on key variables under study.
* **Empirical Insight (Groves & Peytcheva, 2008)**: While higher response rates generally lower the risk of nonresponse error, high response rates **do not guarantee** zero nonresponse bias, nor do low response rates automatically produce biased estimates. Nonresponse error depends entirely on whether the likelihood of responding is correlated with the outcome variable.

#### 5. Measurement Error (Slide 10)
* **Definition**: The discrepancy between the underlying theoretical concept (*latent construct*) and the empirical response elicited by the survey instrument.
* **Construct Validity Failure**: Occurs when a question fails to accurately capture the intended construct.
  * *Example*: Using *annual household income* as a proxy metric for *household wealth*. After retirement, annual income drops drastically while accumulated wealth (real estate, equity investments) remains high, creating structural measurement invalidity.

---

### 1.3 Social Exchange Theory & Response Rate Optimization (Slides 11–18)

To combat nonresponse error, survey design leverages **Social Exchange Theory** (Dillman et al., 2014): individuals are more likely to complete a survey when they perceive that the total rewards of compliance outweigh the cognitive and personal costs, supported by structural trust.

$$\text{Likelihood of Compliance} = f\left( \frac{\text{Perceived Benefits}}{\text{Perceived Costs}} \times \text{Trust} \right)$$

```
                           ┌───────────────────────────┐
                           │   Social Exchange Theory  │
                           └─────────────┬─────────────┘
                                         │
        ┌────────────────────────────────┼────────────────────────────────┐
        ▼                                ▼                                ▼
┌───────────────┐                ┌───────────────┐                ┌───────────────┐
│   BENEFITS    │                │     COSTS     │                │     TRUST     │
├───────────────┤                ├───────────────┤                ├───────────────┤
│• High Utility │                │• Keep Short   │                │• Sponsorship  │
│• Gamification │                │• Simple Task  │                │• Confidential │
│• Prepaid Token│                │• Single Mode  │                │• Contact Info │
└───────────────┘                └───────────────┘                └───────────────┘
```

#### Empirical Evidence on Incentive Economics (Avdeyeva & Matland, 2013) (Slide 13)
In a field study of 600 PhD students at Washington State University (WSU) evaluating dissertation work and graduate training:
* **Control Condition (No Incentive)**: $10\%$ response rate.
* **Post-Paid Promise (300 rubles / ~\$10 upon completion)**: $24\%$ response rate.
* **Pre-Paid Unconditional Token (50 rubles / ~\$1.65 enclosed with request)**: $37\%$ response rate.
* **Combined Condition (50 rubles pre-paid + 300 rubles post-paid)**: $48\%$ response rate.

> [!important] Key Theoretical Insight: Pre-Paid vs. Post-Paid Incentives
> Small, upfront unconditional incentives out-perform significantly larger deferred post-payments because pre-payments act as a social gesture establishing a norm of reciprocity and trust, whereas post-payments frame participation as a transactional wage for labor.

#### Strategies for Optimizing Response Calculus (Slides 15–17)
1. **Increasing Benefits (Slide 15)**:
   * Communicate explicit research importance and real-world impact.
   * Frame prompts as seeking help or advice from an expert respondent.
   * Incorporate interactive elements / gamification.
   * Highlight scarcity ("Only a selected sample received this invite").
   * Utilize social proof ("Your peers have already participated").
   * Provide modest upfront token payments ("Pay it forward").
2. **Decreasing Costs (Slide 16)**:
   * Keep the instrument concise, clear, and easy to navigate.
   * *Counter-intuitive Finding*: Offering respondents a choice of survey completion modes (e.g., paper vs. web) can **reduce** overall response rates by introducing cognitive decision fatigue.
   * Maintain a respectful, polite, and non-subordinate tone.
3. **Establishing Trust (Slide 17)**:
   * Alleviate malware and phishing concerns by providing clear institutional credentials and researcher contact details.
   * Provide official institutional sponsorship (university or government branding).
   * Guarantee strict confidentiality and minimize requests for sensitive Personally Identifiable Information (PII).

---

### 1.4 Cognitive Biases in Survey Response Behavior (Slides 19–24)

Survey responses are susceptible to systemic cognitive distortion resulting from human communication dynamics and decision heuristics:

#### 1. Social Desirability Bias (Slides 20–21)
Respondents systematically alter answers to conform to social norms, project a favorable image, or avoid social stigma.
* **Dillman & Tarnai (1991) — Drinking & Driving Frequency**:
  * *Interviewer-Administered Phone Survey*: $63\%$ claimed "Never".
  * *Self-Administered Paper Survey*: $52\%$ claimed "Never" ($11\%$ drop in self-serving bias).
* **Biemer (1997) & Hochstim (1967) — Self-Reported Health**:
  * Respondents select "Excellent" health significantly less often on self-administered surveys compared to face-to-face or phone interviews due to reduced interpersonal self-presentation pressure.
  * Standard conversational greetings ("How are you?") default to scripted positive responses ("Fine").
* **Kreuter et al. (2008) — Academic Performance Accuracy**:
  * $20\%$ of web survey respondents explicitly denied ever receiving a grade of D or F in college, despite official university transcripts proving they had received failing grades.
* **Catania et al. (1996) — Extramarital Sex Reporting**:
  * Both male and female respondents reported significantly higher rates of extramarital sexual activity when interviewed by a **same-sex interviewer** compared to an opposite-sex interviewer.

#### 2. Acquiescence Bias (Slide 22)
The systemic tendency for respondents to agree with statement stems regardless of underlying content.
* **Schuman & Presser (1981) — Crime Attribution Study**:
  * Statement A: *"Individuals are more to blame than social conditions for crime and lawlessness in this country."* $\implies \mathbf{60\%}$ **Agreed**.
  * Statement B (Reverse wording to control group): *"Social conditions are more to blame than individuals for crime and lawlessness in this country."* $\implies \mathbf{57\%}$ **Agreed**.
  * *Implication*: Majority agreement can be artificially generated for diametrically opposed propositions due to acquiescence.

#### 3. Primacy and Recency Effects (Slide 23)
* **Primacy Effect**: Tendency to disproportionately select options presented at the top/beginning of a list (predominant in visual/written survey formats).
* **Recency Effect**: Tendency to disproportionately select options presented at the end of a list (predominant in auditory/spoken interview formats).

#### 4. Anchoring Effect (Slide 24)
Occurs when an early response option establishes an implicit cognitive reference point that skews subsequent comparative evaluations.
* **Noelle-Neumann (1970) — German Cultural Food Paradigm**:
  * Prompt: *"Which food is more typically German?"*
  * Order [Potatoes, Rice] $\implies \mathbf{30\%}$ selected "Potatoes".
  * Order [Rice, Potatoes] $\implies \mathbf{48\%}$ selected "Potatoes" ($18\%$ shift based solely on presentation sequence).

---

### 1.5 Question Anatomy, Structural Guidelines, and Probing Mechanics (Slides 25–38)

#### Anatomy and Taxonomy of Survey Questions (Slide 26)
Every question consists of a **Question Stem** (with optional verbal, numeric, or symbolic instructions) and an **Answer Space / Response Format**:

| Question Taxonomy | Structural Components | Slide Example |
| :--- | :--- | :--- |
| **Open-Ended (Unconstrained)** | Question stem + open text space | *"What is the most important problem facing Nebraska today?"* |
| **Open-Ended (Constrained)** | Stem + verbal/numeric rule + entry box | *"How many years have you lived in Nebraska? Please report only whole numbers..."* |
| **Closed-Ended Nominal** | Stem + unordered categorical options | *"What is your current marital status? [Married, Living with partner, Divorced, Separated, Widowed, Never married]"* |
| **Partially Closed-Ended** | Stem + categorical list + open field | *"What are your favorite women's sports at UNL? [...] Other: Please specify"* |
| **Closed-Ended Ordinal** | Stem + ordered scalar choices | *"Overall, how satisfied are you with living in Nebraska? [Completely, Very, Somewhat, Not too, Not at all satisfied]"* |

#### 10 Golden Guidelines for Question Formulation (Slide 28)
1. Choose the appropriate question format suited to research goals.
2. Ensure the question applies directly to the target respondent.
3. Ask **one question at a time** (avoid double-barreled items).
4. Ensure absolute technical accuracy of facts and terminology.
5. Use simple, familiar vocabulary.
6. Use specific, concrete words to operationalize abstract constructs clearly (Slide 27).
7. Minimize word count (keep stems concise).
8. Use complete interrogative sentences with simple syntax.
9. Ensure unambiguous polarity ("Yes" means affirmative; "No" means negative).
10. Organize visual layout to facilitate cognitive processing.

#### Open-Ended Optimization & Probing Mechanics (Slides 31–33)
* **Motivational Framing (Slide 31)**: Adding an explicit motivational preamble explaining the research value significantly increases item response quality:
  * *Standard*: *"In your own words, how would you describe your adviser(s)?"*
  * *Motivational*: *"This question is very important to understanding the Washington State University student experience. Please take your time answering it. In your own words, how would you describe your adviser(s)?"*
* **Nondirective Follow-up Probes (Smyth et al., 2007b) (Slide 32)**:
  * Prompt: *"What businesses would you most like to see in the Pullman and Moscow area that are currently not available?"*
  * Control (No probe) $\implies$ Average of **1.8 businesses** listed.
  * Follow-up probe (*"Are there any others?"*) $\implies$ Average of **2.4 businesses** listed.
* **Probe Specificity Impact (Smyth et al., 2006) (Slide 33)**:
  * Prompt: *"In your own words, how would you describe your adviser or advisers?"*
  * *Closed Probe ("Is there anything else?")*: Only **18%** provided additional text; vast majority responded "no".
  * *Elaborative Probe ("Can you tell me more about that?")*: **82%** provided rich additional information, introducing new themes and expanding on prior comments.

---

### 1.6 Psychometric Scaling, Reliability, Validity, and Likert Design (Slides 39–49)

#### Likert Item vs. Likert Scale (Slides 40–41)
* **Likert Item**: An individual statement paired with a symmetric agreement-disagreement rating continuum (e.g., $1 = \text{Strongly Disagree}$ to $5 = \text{Strongly Agree}$).
* **Likert Scale**: A aggregate composite score calculated by summing or averaging values across multiple individual Likert items measuring the same underlying construct.

```
Item 1: "Wikipedia is reliable."      [1 - 2 - 3 - 4 - 5] ┐
Item 2: "Wikipedia is informative."   [1 - 2 - 3 - 4 - 5] ┼──> Composite Likert Scale Score
Item 3: "Wikipedia is user-friendly." [1 - 2 - 3 - 4 - 5] │    (Sum or Mean across items)
Item 4: "Wikipedia is comprehensive." [1 - 2 - 3 - 4 - 5] ┘
```

#### Psychometric Reliability Mechanics (Slide 42)
1. **Internal Consistency (Statistical Reliability)**: The degree to which individual items within a scale measure the same latent construct.
   * **Split-Half Correlation**: Splitting a multi-item scale into two equal subsets and calculating the Pearson correlation between total scores of both halves.
   * **Cronbach’s Alpha ($\alpha$)**: The mathematical mean of all possible split-half correlation combinations for a multi-item scale.
2. **Stability over Time (Test-Retest Reliability)**: The consistency of respondent scores when administered the exact same instrument across distinct time points (essential for stable traits like personality or core values).

#### Psychometric Validity Mechanics (Slide 43)
* **Construct Validity**: Extent to which scale scores correspond to theoretical expectations. Verified by examining whether alternative response formats yield concordant mean estimates and whether items correlate strongly with external gold-standard reference criteria.

#### Midpoint Dynamics & Forced-Choice Tradeoffs (Slides 44–47)
Cairns (2019) evaluates three primary Likert item response formats:
1. **5-Point Scale with Midpoint**: `[Strongly Disagree | Disagree | Neither Agree nor Disagree | Agree | Strongly Agree]`
2. **4-Point Forced-Choice (No Midpoint)**: `[Strongly Disagree | Disagree | Agree | Strongly Agree]`
3. **4-Point Scale + Separate "No Opinion" Option**: `[Strongly Disagree | Disagree | Agree | Strongly Agree | No Opinion]`

```
Format 1 (Midpoint):       [ SD ]  [ D ]  [ Neither ]  [ A ]  [ SA ]
Format 2 (Forced):         [ SD ]  [ D ]               [ A ]  [ SA ]
Format 3 (Explicit NO):    [ SD ]  [ D ]               [ A ]  [ SA ]   [ No Opinion ]
```

* **The Midpoint Ambiguity**: Midpoints confound true attitude neutrality (ambivalence) with complete lack of opinion or knowledge.
* **Acquiescence & Midpoint Shift (Garland, 1991 vs. Nadler et al., 2015)**:
  * *Garland (1991)*: Eliminating the midpoint (4-point vs. 5-point) resulted in systematically lower overall scale scores. Presence of a neutral midpoint allows hesitant respondents to comfortably avoid expressing disagreement.
  * *Nadler et al. (2015)*: Re-examined Garland's paradigm and found **no statistically significant difference** in overall scale distributions between 4-point and 5-point structures.
* **Forced-Choice Randomness (Slide 47)**: Eliminating the midpoint forces respondents who lack a true opinion into an arbitrary directional choice, injecting artificial noise into the dataset.

#### Summary of Likert Design Principles (Slide 48)
* Likert items are highly robust against variations in scale length (5-point vs. 7-point) and labeling conventions (fully-labeled vs. endpoint-only labeled).
* **Core Rule**: Always prioritize multi-item aggregated composite scales over single isolated survey items.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Total Survey Error (TSE)** | The total quantitative divergence between a sample survey estimate and the true population parameter; calculated as $\text{TSE} = |\hat{\theta} - \theta|$. |
| **Coverage Error** | Measurement discrepancy resulting from an incomplete sampling frame that systematically excludes specific population segments (e.g., landline RDD excluding cell-only households). |
| **Sampling Error** | Random statistical variance arising from collecting data from a sample ($n$) rather than a full census ($N$); governed by sample size and confidence parameters. |
| **Nonresponse Error** | Bias occurring when non-respondents differ systematically from respondents on outcome-relevant variables (Groves & Peytcheva, 2008). |
| **Measurement Error** | Systematic or random distortion occurring when a survey question fails to accurately capture the intended latent construct (e.g., income as wealth proxy). |
| **Construct Validity** | The extent to which an operational survey item accurately measures the theoretical concept it claims to evaluate. |
| **Margin of Error (CI)** | The radius of the confidence interval around a sample statistic (e.g., $\pm 4\%$), defining the numerical boundary of population parameter estimation. |
| **Confidence Level** | The long-run mathematical probability ($95\%$ or $99\%$) that repeated sampling will produce confidence intervals containing the true population value. |
| **Social Exchange Theory** | Framework positing that survey response compliance depends on maximizing perceived rewards, minimizing perceived costs, and establishing trust. |
| **Pre-Paid Incentive Effect** | The empirical phenomenon where small upfront unconditional tokens (e.g., \$1.65) yield higher response rates ($37\%$) than larger post-paid promises ($24\%$) by invoking reciprocity. |
| **Post-Paid Incentive Effect** | Promising deferred compensation upon survey completion, which yields lower compliance because it frames participation as a commercial transaction. |
| **Social Desirability Bias** | Systematic distortion where respondents over-report socially approved behaviors and under-report stigmatized behaviors (amplified in face-to-face/phone modes). |
| **Acquiescence Bias** | The systemic cognitive tendency for respondents to agree with statement stems regardless of content (e.g., $60\%$ agree with statement X, $57\%$ agree with reverse statement -X). |
| **Primacy Effect** | Visual order bias where respondents disproportionately select response options presented at the beginning of a written list. |
| **Recency Effect** | Auditory order bias where respondents disproportionately select options presented at the end of a spoken list. |
| **Anchoring Effect** | Cognitive bias where an initial response option establishes a baseline comparison scale, distorting subsequent selections (e.g., Potato/Rice ordering shifts preference by $18\%$). |
| **Question Stem** | The core interrogative sentence or directive statement of a survey question that poses the task to the respondent. |
| **Double-Barreled Question** | A question construction error where two distinct concepts are combined into a single prompt, preventing clear interpretation of responses. |
| **Nondirective Probe** | A neutral follow-up prompt used in open-ended questions to elicit additional detail without biasing content (e.g., *"Can you tell me more about that?"* yielding $82\%$ extra detail). |
| **Likert Item** | A single statement paired with an ordered agreement-disagreement rating continuum (e.g., $1 = \text{Strongly Disagree}$ to $5 = \text{Strongly Agree}$). |
| **Likert Scale** | A psychometric composite score derived by aggregating (summing/averaging) multiple Likert items designed to measure a single latent dimension. |
| **Cronbach’s Alpha ($\alpha$)** | A psychometric metric of internal consistency reliability representing the mathematical mean of all possible split-half correlations across a multi-item scale. |
| **Split-Half Reliability** | Internal consistency coefficient computed by correlating scores from two halved sub-sets of items within a single scale instrument. |
| **Midpoint Ambiguity** | Psychometric distortion where neutral middle options (`Neither Agree nor Disagree`) confound true ambivalence with lack of opinion/knowledge. |
| **Forced-Choice Format** | Rating scale configuration that omits neutral midpoints (e.g., 4-point scale), forcing respondents to express directional agreement or disagreement. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
flowchart TD
    subgraph TSE["Total Survey Error Minimization Framework"]
        A["Target Population"] -->|"1. Operationalize Frame"| B["Sampling Frame"]
        B -->|"Coverage Check"| C{"Frame Matches Target?"}
        C -- No --> CE["Coverage Error<br/>(e.g., Landline RDD omitting mobile-only users)"]
        C -- Yes --> D["Sample Selection"]
        
        D -->|"2. Probability Draw"| E["Selected Sample"]
        E -->|"Variance Assessment"| F{"Sample Size (n) Sufficient?"}
        F -- No --> SE["Sampling Error<br/>(High statistical margin of error)"]
        F -- Yes --> G["Survey Administration"]
        
        G -->|"3. Field Contact"| H["Respondent Pool"]
        H -->|"Nonresponse Analysis"| I{"Non-respondents Differ Systematically?"}
        I -- Yes --> NE["Nonresponse Error<br/>(Groves & Peytcheva 2008)"]
        I -- No --> J["Completed Instruments"]
        
        J -->|"4. Measurement Verification"| K{"Questions Valid & Reliable?"}
        K -- No --> ME["Measurement Error<br/>(Construct invalidity, Social desirability, Acquiescence)"]
        K -- Yes --> L["Accurate Population Estimates"]
    end

    subgraph SET["Social Exchange Compliance Logic"]
        M["Survey Invitation"] --> N["Psychological Cost-Benefit Calculus"]
        N --> O["Benefits: Research Utility, Gamification, Scarcity, Prepaid Token"]
        N --> P["Costs: Instrument Length, Cognitive Load, Mode Choice, Privacy"]
        O & P --> Q{"Perceived Rewards > Costs + Trust?"}
        Q -- Yes --> R["Complete Survey (Response Rate ↑)"]
        Q -- No --> S["Nonresponse / Unit Dropout"]
    end
```

---

## 4. Quantitative & Statistical Formalism

### 4.1 Sample Size Determination & Population Variance

The required sample size ($n_0$) for estimating a population proportion with a specified margin of error ($E$) at a chosen confidence level ($Z$) is derived from the binomial variance equation:

$$n_0 = \frac{Z^2 \cdot p(1 - p)}{E^2}$$

Where:
* $Z$ = Critical value corresponding to the target confidence level ($Z = 1.96$ for $95\%$ confidence; $Z = 2.576$ for $99\%$ confidence).
* $p$ = Estimated population proportion (setting $p = 0.50$ provides the maximum conservative variance $p(1-p) = 0.25$).
* $E$ = Desired margin of error / confidence interval radius (e.g., $0.02$ for $\pm 2\%$).

For finite populations ($N$), the finite population correction (FPC) adjusts the required sample size ($n$):

$$n = \frac{n_0}{1 + \frac{n_0 - 1}{N}}$$

#### Empirical Worked Example (Slide 7):
1. **CMU Campus Population ($N = 14,000$)**:
   $$n_0 = \frac{(1.96)^2 \cdot (0.50)(0.50)}{(0.02)^2} = \frac{3.8416 \cdot 0.25}{0.0004} = 2401$$
   $$n_{\text{CMU}} = \frac{2401}{1 + \frac{2400}{14000}} = \frac{2401}{1.1714} \approx \mathbf{2,050}$$

2. **U.S. General Population ($N = 328,000,000$)**:
   $$n_{\text{US}} = \frac{2401}{1 + \frac{2400}{328,000,000}} \approx \mathbf{2,384}$$

---

### 4.2 Confidence Interval Bounds

Given a sample proportion $\hat{p}$ obtained from sample size $n$, the true population parameter $\theta$ lies within the interval:

$$\text{CI} = \hat{p} \pm Z \cdot \sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}$$

#### Slide Example (Slide 8):
* Sample metric $\hat{p} = 0.47$, calculated margin of error $E = 0.04$.
* Lower Bound: $0.47 - 0.04 = 0.43 \implies \mathbf{43\%}$
* Upper Bound: $0.47 + 0.04 = 0.51 \implies \mathbf{51\%}$
* *Interpretation*: With $95\%$ confidence, the true population proportion lies within $[43\%, 51\%]$.

---

### 4.3 Psychometric Reliability & Cronbach's Alpha ($\alpha$)

Internal consistency reliability of a $k$-item composite scale is mathematically formalized by **Cronbach's Alpha**:

$$\alpha = \frac{k}{k - 1} \left( 1 - \frac{\sum_{i=1}^{k} \sigma_{y_i}^2}{\sigma_X^2} \right)$$

Where:
* $k$ = Total number of items in the composite scale.
* $\sigma_{y_i}^2$ = Variance of responses for individual item $i$.
* $\sigma_X^2$ = Total variance of the aggregated composite scale scores ($X = \sum_{i=1}^k y_i$).

> [!tip] Proof Property: Cronbach's Alpha as Average Split-Half Reliability
> Cronbach's $\alpha$ is mathematically equivalent to taking all possible binary splits of a $k$-item instrument, calculating the Spearman-Brown corrected correlation coefficient for each split-half pair, and computing their overall mean.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Population Scale vs. Sample Size Dynamics (Slide 7)
> **Scenario**: A research assistant claims that because the U.S. population ($N = 328,000,000$) is over 23,000 times larger than CMU's student body ($N = 14,000$), a probability sample must be 23,000 times larger to achieve the same $\pm 2\%$ margin of error at a $95\%$ confidence level. 
> 
> Evaluate this claim using survey error formulas.
>
> > [!faq]- Click to reveal solution
> > **Answer:** The claim is **false**.
> > **Explanation**: Required sample size in probability sampling depends primarily on the absolute sample size ($n$) and desired variance, not proportional population size ($N$). As shown in Slide 7, CMU ($N = 14,000$) requires $n = 2,050$ respondents for a $\pm 2\%$ margin of error, while the entire U.S. population ($N = 328,000,000$) requires only $n = 2,384$ respondents—an increase of just **334 individuals** despite a 23,000-fold population increase.

---

> [!question] Drill 2: Incentive Mechanics & Social Exchange Theory (Slide 13)
> **Scenario**: A graduate administrator wants to maximize survey response rates among PhD students. Option A promises a $\$10$ post-payment paid after questionnaire return. Option B encloses a small, unconditional $\$1.65$ cash token upfront with the survey request. 
> 
> According to Avdeyeva & Matland (2013), which option will yield higher response rates, and what theoretical mechanism explains this outcome?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **Option B (Unconditional $\$1.65$ upfront)** will yield significantly higher response rates.
> > **Empirical Evidence**: Avdeyeva & Matland (2013) demonstrated that a small pre-paid incentive (50 rubles / $\approx \$1.65$) achieved a **37% response rate**, whereas a promised post-payment of 6x that amount (300 rubles / $\approx \$10$) achieved only **24%** (compared to 10% in the control group). Combining pre- and post-payment yielded **48%**.
> > **Theoretical Mechanism**: Under Social Exchange Theory, upfront unconditional tokens act as a social gesture that establishes trust and invokes the psychological **norm of reciprocity**. In contrast, deferred post-payments frame participation as a commercial transactional wage.

---

> [!question] Drill 3: Social Desirability Bias & Mode Effects (Slides 20–21)
> **Scenario**: Compare response patterns across interviewer-administered phone surveys versus self-administered paper/web surveys for sensitive behaviors (e.g., drunk driving, low academic grades).
>
> > [!faq]- Click to reveal solution
> > **Answer:** Interviewer-administered modes amplify **Social Desirability Bias**, causing respondents to under-report negative behaviors and over-report positive attributes compared to self-administered modes.
> > **Empirical Evidence**:
> > 1. *Dillman & Tarnai (1991)*: $63\%$ of phone interviewees claimed "never" driving after drinking, compared to only $52\%$ on self-administered paper surveys.
> > 2. *Kreuter et al. (2008)*: $20\%$ of web respondents denied receiving D/F grades when official transcripts proved they had.
> > 3. *Catania et al. (1996)*: Reporting of sensitive sexual behaviors increased significantly when interviewed by a **same-sex interviewer** rather than an opposite-sex interviewer.

---

> [!question] Drill 4: Diagnosing Acquiescence Bias (Slide 22)
> **Scenario**: In a national opinion survey, $60\%$ of respondents agree with the statement: *"Individuals are more to blame than social conditions for crime."* The researcher concludes that the public definitively blames individuals over social conditions. 
> 
> How does Schuman & Presser (1981) invalidate this conclusion?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The researcher's conclusion is invalidated by **Acquiescence Bias** (the tendency to agree with statement stems regardless of content).
> > **Empirical Evidence**: Schuman & Presser (1981) demonstrated that when a control group was given the exact reverse statement (*"Social conditions are more to blame than individuals for crime"*), **57% also agreed**. This proves that high agreement rates can reflect acquiescence to the prompt structure rather than true population endorsement.

---

> [!question] Drill 5: Open-Ended Probe Engineering (Slides 32–33)
> **Scenario**: An interviewer conducting an open-ended evaluation asks: *"Is there anything else?"* Contrast the expected outcome of this probe with the alternative probe: *"Can you tell me more about that?"* based on Smyth et al. (2006).
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > * **"Is there anything else?"**: Functions as a closed binary check. Smyth et al. (2006) found that only **18%** of respondents provided additional text, with the vast majority simply replying "no".
> > * **"Can you tell me more about that?"**: Functions as an elaborative nondirective probe. Smyth et al. (2006) found that **82%** of respondents provided rich additional information, elaborating on prior themes and introducing entirely new ideas.

---

> [!question] Drill 6: The Midpoint Controversy in Likert Scaling (Slides 44–47)
> **Scenario**: A survey designer removes the neutral midpoint from a 5-point Likert scale, creating a 4-point forced-choice scale. What are the opposing psychometric arguments regarding bias for this modification?
>
> > [!faq]- Click to reveal solution
> > **Answer:**
> > 1. **Argument for Removal (Garland, 1991)**: Neutral midpoints allow acquiescent or hesitant respondents to comfortably avoid expressing true disagreement. Garland (1991) found scale scores were systematically higher on 5-point scales than 4-point scales.
> > 2. **Argument against Removal (Slide 47 / Nadler et al., 2015)**: Forcing respondents who possess no genuine opinion or who are truly ambivalent into a directional choice forces arbitrary responding, introducing random measurement noise. Furthermore, Nadler et al. (2015) demonstrated no statistically significant differences in scale aggregations between 4-point and 5-point items.
