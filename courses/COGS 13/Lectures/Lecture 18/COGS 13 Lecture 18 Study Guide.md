# COGS 13 — Lecture 18: Field Methods, Interviews, Surveys, and Conversation Analysis

> [!abstract] Executive Summary & Scope (High-yield empirical summary)
> This lecture synthesizes core methodologies for studying cognition "in the wild," focusing on three primary qualitative and quantitative data collection paradigms: **Qualitative Interviews**, **Probability Sample Surveys**, and **Conversation Analysis (CA)**. 
> - **Qualitative Interviews** emphasize low structure, open-ended elicitation, and emic perspectives, moving beyond static memory recall to behavioral reconstruction. 
> - **Probability Sample Surveys** formalize population generalization while systematically addressing the "Total Survey Error" framework across four pillars: coverage, sampling, nonresponse, and measurement error, while balancing cognitive biases like acquiescence, primacy/recency, and anchoring. 
> - **Conversation Analysis (CA)** treats human interaction as systematically ordered at all points, analyzing micro-temporal structures (e.g., preferred response latencies of $\sim 0.2$ seconds and pursuit intervals of $\sim 1$ second) and turn-taking typologies across naturalistic settings.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Part 1: Qualitative Research Interviews
- **Epistemological Foundation & Methodological Utility:** Interviews are the most common qualitative data gathering method `(Part 1, Slide 1)`. They serve as exceptional tools for exploratory investigation, driving theory/hypothesis formation, functioning within mixed-methods designs, and validating other data sources `(Part 1, Slide 4)`. A classic empirical example includes Chris Bird’s Microsoft Research investigation into code review latency, where interviews revealed that lightning-fast reviews occurred because developers huddled in-person around screens before creating system requests—an artifact unrecoverable via database logs `(Part 1, Slide 5)`.
- **Qualitative vs. Quantitative Interviewing:** Quantitative research treats the interviewee as a *research subject* (passively responding to pre-set questions), whereas qualitative research treats the interviewee as a *research participant* who actively shapes the course of the interview `(Part 1, Slides 7–8)`.
- **Core Goals & Characteristics:** 
  - Goal: See the research topic from the interviewee's perspective and understand the "how" and "why" behind it `(Part 1, Slide 8)`.
  - Characteristics: Low interviewer structure, preponderance of open-ended questions, and strict focus on specific situations and action sequences in the interviewee's lived world rather than abstract opinions `(Part 1, Slide 8)`.
- **The 5-Step Interview Protocol:**
  1. *Defining the Research Question:* Focus on how participants describe/make sense of their lives without quantifying experience or imposing researcher biases `(Part 1, Slide 11)`.
  2. *Creating the Interview Guide:* Not a rigid word-for-word script, but a dynamic list of target topics and follow-up probes that evolves as interviews progress `(Part 1, Slide 14)`. Guides start broad, narrow to specific experiences, and end broad ("Anything to add?") `(Part 1, Slide 15)`. Concrete examples are heavily favored over abstract generalities `(Part 1, Slide 16)`.
  3. *Recruiting Participants:* Evaluated on sufficiency (capturing the population range) and information saturation (redundancy in data) `(Part 1, Slide 20)`. Employs purposeful sampling techniques (typical, extreme/deviant, critical, sensitive, convenience, and maximum variation) `(Part 1, Slide 19)`. Gatekeeper access via peers is preferable to vertical hierarchies; "easy-access" subjects should be avoided to maintain analytical distance `(Part 1, Slide 21)`.
  4. *Conducting the Interviews:* Governed by eight core processes: *Motivating, Recording, Asking, Reinforcing, Listening, Maintaining control, Understanding, and Probing* `(Part 1, Slides 23–24)`.
     - *Motivating:* Align interview purpose with respondent goals; state expectations and confidentiality `(Part 1, Slides 25–27)`.
     - *Asking:* Avoid multiple questions at once, leading questions, assumed obvious answers, and imposing perceptions. Ask open-ended "grand tour" or subjective experience questions. Ask participants to *reconstruct* ("What happened?") rather than *remember* ("Do you remember?") `(Part 1, Slides 29–34)`.
     - *Listening & Understanding:* Attend to verbal/non-verbal cues, facts and feelings, and internalize substance vs. process (`"inner voice" vs. "outer voice"`) while remaining non-evaluative `(Part 1, Slides 36–38)`.
     - *Probing:* Divided into directive (open-ended, specific, bi-polar, elaboration) and non-directive (reflecting feelings, indirect follow-ups, strategic pauses) `(Part 1, Slides 40–42)`.
     - *Managing Difficult Dynamics:* Address uncommunicative participants via silence and open phrasing; interrupt over-communicative participants politely by redirecting to earlier points; maintain respectful confidence with high-status interviewees; allow time for emotionally charged topics `(Part 1, Slides 45–46)`.
     - *Feedback & Contradictions:* Provide continuous positive reinforcement without validating specific content (`"We are making good progress"`) `(Part 1, Slide 48)`. Postpone probing apparent contradictions until a natural break, then feed them back neutrally (`"Help me understand the relationship between X and Y"`) `(Part 1, Slide 49)`.
  5. *Analyzing the Data:* Systematic thematic coding and transcript review `(Part 1, Slide 11)`.

---

### Part 2: Survey Design & Psychometrics
- **Survey Utility & Probability Sampling:** Surveys are optimized for measuring prevalence, variable relations, and subpopulation differences `(Part 2, Slide 2)`. Probability sample surveys allow data collection from a small sample to generalize to an entire population `(Part 2, Slide 3)`.
- **The Total Survey Error Framework:** Survey design aims to minimize four primary errors `(Part 2, Slides 4–5)`:
  1. *Coverage Error:* Discrepancy between the target population and the sampling frame (e.g., landline-only telephone surveys missing mobile-only populations) `(Part 2, Slide 6)`.
  2. *Sampling Error:* Imprecision due to surveying a subset instead of the full population. Governed by sample size calculators utilizing confidence levels (e.g., 95%) and confidence intervals/margins of error (e.g., $\pm 2\%$) `(Part 2, Slides 7–8)`.
  3. *Nonresponse Error:* Systematic differences between respondents and non-respondents. Mitigated via social exchange theory: increasing perceived rewards and trust while reducing response costs `(Part 2, Slides 9, 14–17)`. Small monetary pre-pay incentives significantly boost response rates (e.g., Avdeyeva & Matland, 2013: 10% baseline vs. 37% pre-paid rubles) `(Part 2, Slide 13)`.
  4. *Measurement Error:* Construct validity failures where questions fail to accurately measure the underlying concept `(Part 2, Slide 10)`.
- **Cognitive Biases in Survey Responding:**
  - *Social Desirability Bias:* Tendency to underreport socially stigmatized behaviors (e.g., web surveys showing higher rates of admitting D/F grades than reality; face-to-face vs. self-administered reporting of drinking and driving) `(Part 2, Slides 20–21)`.
  - *Acquiescence Bias:* Tendency to agree with statements regardless of content (e.g., Schuman & Presser showing high agreement with mutually exclusive policy propositions) `(Part 2, Slide 22)`.
  - *Primacy & Recency Effects:* Tendency to select items presented at the beginning or end of lists `(Part 2, Slide 23)`.
  - *Anchoring:* Early response options forming a standard of comparison for later options (e.g., ordering "potatoes" vs. "rice" altering perceived typicality) `(Part 2, Slide 24)`.
- **Likert Scale Architecture & Psychometric Evaluation:**
  - Likert scales combine multiple Likert items (scored 1 to 5 or 1 to 7) to measure latent constructs `(Part 2, Slides 40–41)`.
  - *Reliability:* Evaluated via internal consistency (Cronbach’s $\alpha$, representing average split-half correlations) and test-retest temporal stability `(Part 2, Slide 42)`.
  - *Validity:* Assessed via convergent validity across differing response formats and correlations with external reference criteria `(Part 2, Slide 43)`.
  - *Midpoint Debate:* Including a neutral midpoint ("Neither agree nor disagree") risks conflating genuine neutrality with ambivalence or lack of opinion, but forcing a 4-point scale introduces artificial randomness for truly neutral respondents `(Part 2, Slides 44–47)`.

---

### Part 3: Conversation Analysis (CA) & Field Methods
- **The Problem of Natural Interaction:** Standard psychological studies investigate interactions between strangers performing artificial matching/tangram tasks, which rely heavily on priming and artificial repetition rather than naturalistic conversation `(Part 3, Slides 10–11)`.
- **Conversation Analysis (CA) Epistemology:** Originating in the 1960s, CA posits that human behavior in interaction is not erratic and messy, but possesses strict, observable order at all points (`"Order at all points!"`) `(Part 3, Slide 13)`. It utilizes an *inductive process* focusing on talk-in-interaction from an *emic perspective* (how participants make sense of each other) `(Part 3, Slide 13)`.
- **Temporal Micro-Structure of Turn-Taking:**
  - Preferred conversational responses are produced with extreme speed: **$\sim 0.2$ seconds** `(Part 3, Slide 6)`.
  - Pursuits of trouble or missing responses occur around **$\sim 1$ second** after the initial action `(Part 3, Slide 6)`.
  - Participants continuously monitor talk to determine transition relevance places (TRPs) where turn completion and next-speaker selection occur `(Part 3, Slide 14)`.
- **Turn-Taking Typologies (Rossano, 2018):** `(Part 3, Slide 8)`
  1. *Mimetic:* Same signal produced by different speakers.
  2. *Alternating:* Different signals produced by alternating speakers.
  3. *Simple Interpretative:* A signal makes a specific responsive signal conditionally relevant. If omitted, a pursuit is triggered.
  4. *Complex Interpretative:* Extended question-answer sequences or multi-speaker storytelling sequences.
- **Formal vs. Informal Speech Exchange Systems:**
  - *Formal Systems:* Turn length, order, and content are fixed in advance (e.g., courtroom trials, debates) `(Part 3, Slide 18)`.
  - *Informal Systems:* Turn length and order are *not* fixed in advance and are negotiated locally turn-by-turn (e.g., everyday conversation) `(Part 3, Slide 18)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Emic Perspective** | An analytical stance focused on understanding how participants interpret and make sense of events from within their own cultural and interactional frame of reference, foundational to qualitative interviews and Conversation Analysis `(Part 1, Slide 8; Part 3, Slide 13)`. |
| **Purposive Sampling** | Non-probability sampling techniques (typical, deviant, critical, sensitive, convenience, maximum variation) designed to capture specific population ranges and maximize readers' ability to connect with qualitative data `(Part 1, Slide 19)`. |
| **Information Saturation** | The empirical threshold in qualitative sampling where conducting additional interviews yields no new thematic insights, signaling sufficient sample size `(Part 1, Slide 20)`. |
| **Reconstruction vs. Memory** | The methodological directive in qualitative interviewing to ask participants to recount concrete action sequences (`"What happened?"`) rather than static factual recall (`"Do you remember?"`) to reduce cognitive retrieval errors `(Part 1, Slide 34)`. |
| **Total Survey Error (TSE)** | The comprehensive framework encompassing coverage error, sampling error, nonresponse error, and measurement error that must be systematically minimized to align survey estimates with true population parameters `(Part 2, Slides 4–5)`. |
| **Social Desirability Bias** | The systematic distortion in survey or interview responses where participants underreport socially stigmatized behaviors or overreport normative virtues to project a positive self-image `(Part 2, Slides 20–21)`. |
| **Anchoring Effect** | A cognitive bias where early response options in a survey question establish a comparative standard that distorts the selection of subsequent options `(Part 2, Slide 24)`. |
| **Cronbach’s Alpha ($\alpha$)** | A standard statistical metric of internal consistency reliability, calculated effectively as the average of all possible split-half correlation coefficients across scale items `(Part 2, Slide 42)`. |
| **Transition Relevance Place (TRP)** | The structural juncture in a conversation where a speaker's turn is syntactically, intonationally, and pragmatically complete, permitting speaker transition `(Part 3, Slide 14)`. |
| **Mimetic Turn-Taking** | A conversational typology defined by the same signal being produced by different speakers/signalers `(Part 3, Slide 8)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Field & Qualitative Research Paradigms"] --> B["Qualitative Interviews"]
    A --> C["Probability Sample Surveys"]
    A --> D["Conversation Analysis (CA)"]

    B --> B1["Exploratory Investigation & Theory Building"]
    B --> B2["Semi-Structured & Open-Ended Protocols"]
    B --> B3["Behavioral Reconstruction over Static Recall"]

    C --> C1["Total Survey Error Reduction"]
    C --> C2["Coverage, Sampling, Nonresponse, Measurement"]
    C --> C3["Mitigating Cognitive Biases (Acquiescence, Anchoring)"]

    D --> D1["Talk-in-Interaction & Emic Perspective"]
    D --> D2["Micro-Temporal Structure (0.2s Response / 1.0s Pursuit)"]
    D --> D3["Formal vs Informal Speech Exchange Systems"]
```

---

## 4. Quantitative & Statistical Formalism

*(Note: While lecture slide decks focus heavily on qualitative protocols, survey methodology incorporates Cronbach's Alpha and sample size confidence interval estimations as core quantitative formalisms.)*

- **Confidence Interval (Margin of Error) Formula Calculation:**
  $$\text{Interval} = z \times \sqrt{\frac{p(1-p)}{n}}$$
  Where $z$ corresponds to the desired confidence level (e.g., $1.96$ for $95\%$ confidence), $p$ is the estimated sample proportion, and $n$ is the sample size `(Part 2, Slides 7–8)`.

- **Cronbach’s Alpha ($\alpha$) Internal Reliability:**
  $$\alpha = \frac{K \bar{c}}{\bar{v} + (K-1)\bar{c}}$$
  Where $K$ represents the number of scale items, $\bar{v}$ equals the average variance of each item, and $\bar{c}$ represents the average inter-item covariance among the items `(Part 2, Slide 42)`.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Interview Protocol Design
> A researcher is studying software debugging practices. Instead of asking developers, *"Do you remember how you fixed the memory leak last Tuesday?"*, the researcher asks, *"Take me through what happened from the moment the segmentation fault appeared on your screen."* Identify the specific methodological technique being employed and explain why it is preferred over direct memory retrieval.
> 
> > [!faq]- Click to reveal solution
> > **Answer:** The researcher is employing **behavioral reconstruction** rather than static memory recall `(Part 1, Slide 34)`. This is preferred because asking participants to reconstruct concrete action sequences step-by-step grounds the interview in observable details and mitigates the reconstruction biases, omissions, and confabulations inherent in direct autobiographical memory questions.

---

> [!question] Drill 2: Survey Error Mitigation
> A researcher conducts an online survey regarding political corruption among a university undergraduate student body. The survey yields a 92% response rate due to mandatory course participation, but 18% of respondents actively deny ever engaging in academic dishonesty, despite institutional records proving otherwise. Which specific pillars of the Total Survey Error framework are implicated here, and what psychological phenomenon explains the discrepancy?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. **Measurement Error (Construct Validity):** The survey questions fail to accurately capture the true behavioral construct due to systematic distortion `(Part 2, Slide 10)`.
> > 2. **Social Desirability Bias:** Despite a high response rate eliminating nonresponse error, participants distort their answers to present themselves in a socially favorable light and avoid admitting stigmatized behaviors `(Part 2, Slides 20–21)`.

---

> [!question] Drill 3: Conversation Analysis Micro-Temporal Metrics
> During a naturalistic conversation recording analyzed via Conversation Analysis (CA), Speaker A finishes a proposition. Speaker B responds after exactly $0.19$ seconds. When Speaker B asks a clarifying question that is subsequently ignored by Speaker A, Speaker B initiates a "pursuit" of the response at $1.02$ seconds. Are these temporal findings consistent with established CA empirical baselines?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** Yes, these findings align precisely with empirical baselines established in CA literature: preferred conversational responses are routinely produced rapidly around **$\sim 0.2$ seconds** `(Part 3, Slide 6)`, and response pursuits typically occur around **$\sim 1$ second** after the initial unresponded action `(Part 3, Slide 6)`.