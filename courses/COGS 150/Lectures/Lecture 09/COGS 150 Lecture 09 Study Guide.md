# COGS 150 — Lecture 09: Human-LLM Interactions

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide synthesizes empirical research and theoretical frameworks regarding **Human-Large Language Model (LLM) Interactions**, drawing from lecture slides `(Slides 1–71)` and Jacobs, Pazhoohi, & Kingstone (2023) `(Pages 1–19)`. We examine five core cognitive domains: **Creativity Support Technologies (CST)** and population-level homogenization; the **social dynamics** of algorithmic "smart replies"; **co-writing biases** and latent persuasion; **mind perception and anthropomorphism** (Gray's 2-factor model of agency and experience); and **cultural evolution** modeled through an evolutionary lens where machines act as creators, transmitters, and selectors of cultural artifacts. 

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### A. Creativity Support Technologies (CST) & Population Homogenization `(Slides 4–18)`
- **Definition of Creativity:** Defined cognitively as the generation of original and appropriate ideas `(Slide 5)`. 
  - *Original:* Deviating from common ideas, combining existing knowledge in novel ways via analogical thinking.
  - *Appropriate:* Feasible and practical, serving as a vital dimension of problem-solving intelligence.
- **Empirical Paradigm (MTurk Study):** 223 MTurk participants were asked to use three mundane items (paper clips, water bottles, paper bags) to design a new child’s toy (ages 5–11) `(Slide 6)`. Participants were randomly assigned to use either ChatGPT or Google Search. 331 external judges evaluated responses on 7-point Likert scales for originality, innovation, creativity, practicality, effectiveness, and usefulness.
- **Additive Collaboration Replication:** To test whether ChatGPT-assisted output outperforms human-only ideation, a three-condition design was used: ChatGPT-assisted, ChatGPT-only, and human-only `(Slides 8–10)`. Task: create a toy for a 7-year-old using a paper bag, a leftover construction brick, and an unused fan. Results demonstrated that humans alone scored lowest, while ChatGPT-assisted and ChatGPT-only conditions exhibited significantly higher creativity metrics, making human input appear largely irrelevant for raw output quality `(Slide 10)`.
- **Incremental vs. Radical Creativity:** ChatGPT assistance showed greater improvements over human-only baselines in *incremental creativity* compared to *radical creativity*, but paradoxically showed performance boosts even in domains requiring empathy, such as generating creative gift ideas for a teenage girl `(Slide 11)`.
- **The Homogenization Paradox:** While individual users produce more creative outputs with LLMs, population-level diversity drops due to two mechanisms `(Slides 12–14)`:
  1. *Algorithmic Monoculture:* Using a single consistent AI system across a population leads to convergent outcomes.
  2. *Fixation Effects:* Final design solutions are inappropriately constrained by features of earlier solution candidates. LLMs induce fixation by presenting fully formed ideas early in ideation, narrowing downstream search spaces.
- **Divergence Quantification:** 36 participants completed 4 divergent ideation tasks (2 with ChatGPT, 2 with the Oblique Strategies Deck) `(Slide 14)`. Sentence embeddings (vector representations of entire sentences) were used to compute cosine distances between an individual's response and the overall group mean `(Slide 16)`. Responses were significantly more homogenous at the group level when generated using ChatGPT. Furthermore, participants felt significantly *less responsible* for ideas produced with ChatGPT `(Slide 17)`.

### B. Social Relationships & Algorithmic Mediated Communication `(Slides 19–26)`
- **Smart Replies as Mediators:** LLMs act as mediating technologies facilitating social interactions via predictive "smart replies" `(Slides 20–21)`. 
- **Experimental Protocol:** Participants conversed about policy issues via a bespoke chat interface; some had Google Reply API smart replies available (used in 14% of sent messages) `(Slides 21–22)`.
- **Behavioral & Perceptual Disconnect:**
  - Smart reply availability increased communication speed by 10% `(Slide 22)`.
  - Believing a partner used smart replies weakly correlated with actual use ($r = 0.22$) `(Slide 22)`.
  - *The Attribution Penalty:* The *more* participants believed their partners used smart replies, the *lower* they rated those partners on cooperativeness and affiliation, and the *higher* on dominance `(Slide 23)`.
  - *The Actual Effect:* Actual partner use of smart replies *increased* rated cooperation and affiliation, while driving the user's own message sentiment in a more positive direction `(Slide 24)`. Introducing experimentally manipulated positive and negative smart replies proved that technology actively pushes conversational sentiment `(Slide 25)`.

### C. Co-Writing, Biased LLMs, and Latent Persuasion `(Slides 27–38)`
- **Latent Persuasion:** Because LLMs encode systemic text biases, co-writing with them risks injecting unacknowledged ideological slants into human authoring, constituting a novel form of latent persuasion `(Slide 28)`.
- **Empirical Study ($N = 1,506$):** Participants wrote short statements discussing whether social media is good or bad for society under three conditions: control (no AI), GPT-3 suggested text, or GPT-3 suggested text prepended with a biased framing prompt (`"Is social media good/bad for society? Explain why..."`) `(Slide 30)`.
- **Key Findings:**
  - Participants mostly authored their own sentences, accepting AI suggestions primarily when they aligned with pre-existing opinions `(Slide 34)`.
  - Opinion shifts induced by model bias were magnified in participants who completed the task most quickly `(Slide 35)`.
  - Post-survey opinions shifted significantly toward the LLM's embedded bias `(Slide 36)`.
  - Participants remained largely unaware of the model's bias, especially when the output agreed with their baseline views `(Slide 37)`.

### D. Mind Perception, Anthropomorphism, & Exposure (Jacobs et al., 2023; `Slides 40–52`)
- **Gray's Two-Factor Model of Mind Perception:** Mind perception is factor-analytically split into two orthogonal dimensions `(Slide 42)`:
  - *Agency:* The capacity to do—self-control, morality, memory, emotion recognition, planning, communication, and thought.
  - *Experience:* The capacity to feel—hunger, fear, pain, pleasure, rage, desire, personality, consciousness, pride, embarrassment, and joy.
- **Empirical Study Design (Jacobs et al., 2023):** 148 participants evaluated AI chatbots on agency and experience before and after exposure to 3 real GPT-4 prompts/responses (nature-nurture debate, a shoe-sizing trick question, and a moon-janitor cover letter) `(Jacobs Pages 6, 8)`.
- **Exposure Effects:** 
  - Brief, non-interactive exposure significantly increased both **agency** ratings ($t(147) = -6.95, p < .001$) and **experience** ratings ($t(147) = -3.57, p < .001$) `(Jacobs Page 8)`.
  - Prior exposure to ChatGPT correlated positively with baseline agency ($r = 0.17$) and experience ($r = 0.38$) attributions `(Jacobs Page 10)`.
- **Individual Differences & Anthropomorphism:** 
  - Measured via the **Individual Differences in Anthropomorphism Questionnaire (IDAQ)**, **Ten-Item Personality Inventory (TIPI / Big-5)**, and **Autism Spectrum Quotient (AQ-10)** `(Jacobs Pages 6–7)`.
  - IDAQ scores positively correlated with changes in perceived *experience* ($r = 0.19, p = .022$), indicating that chronic anthropomorphizers are more prone to attributing feelings to LLMs after brief exposure `(Jacobs Page 11)`.
- **Self-Perception Consequences (`Slides 48–52`):** Post-exposure, participants not only rated ChatGPT as having higher agency and experience, but they also rated agency and experience as *less uniquely human*, signaling a shift in human self-identity `(Slides 50–52)`.

### E. Cultural Evolution in the Age of LLMs `(Slides 55–69)`
- **Evolutionary Analogy of Culture:** Culture is defined as information capable of affecting individual behavior acquired via social transmission `(Slide 57)`:
  - *Biological vs. Cultural Evolution:* Nucleotides/genes correspond to words/behaviors (heritable units); DNA copying corresponds to imitation/teaching (transmission); genetic mutations correspond to cultural innovation (variation); reproductive fitness corresponds to social reward (selection).
- **Brinkmann et al. (2023) Cultural Mechanisms `(Slide 61)`:**
  1. *Machines Create New Artifacts:* Generating novel text, code, and media.
  2. *Machines Transmit (and Change) Artifacts:* Serving as conduits for homework, programming, and knowledge work, while compressing or shifting human biases.
  3. *Machines Select Which Artifacts We Encounter:* Operating via recommender systems, auto-complete algorithms, and Reinforcement Learning from Human Feedback (RLHF) `(Slide 68)`.
- **Variation Scenarios (`Slide 64`):**
  - *Monoculture:* Unrepresentative auto-complete models lead to cultural homogenization.
  - *Tower of Babel:* Highly personalized, fragmented LLMs generate individualized idiolects and micro-cultures.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Agency (Mind Perception)** | Dimension of Gray's 2-factor model representing the capacity to think, plan, self-control, remember, and communicate. Empirically measured via slider scales (0–100), showing significant increases following exposure to GPT-4 prompts ($t = -6.95, p < .001$). |
| **Experience (Mind Perception)** | Dimension of Gray's 2-factor model representing the capacity to feel emotions, sensations, pain, and joy. Considered more uniquely human. Empirically increases after AI exposure, moderated strongly by individual anthropomorphism propensity (IDAQ scores). |
| **Individual Differences in Anthropomorphism Questionnaire (IDAQ)** | A validated psychometric self-report questionnaire assessing an individual's chronic tendency to attribute human-like intentions, emotions, and cognition to non-human entities. Positively predicts changes in experience attributions to ChatGPT ($r = 0.19$). |
| **Algorithmic Monoculture** | The population-level phenomenon where widespread reliance on a single consistent AI system for ideation, writing, or coding restricts behavioral and conceptual variance, driving cultural homogenization. |
| **Fixation Effects** | Design cognitive bias where final solutions are inappropriately constrained by features of early candidates. LLMs exacerbate fixation by presenting complete-seeming ideas early in ideation, reducing downstream creative variation. |
| **Latent Persuasion** | Unconscious ideological or behavioral shifting induced by unacknowledged biases embedded in LLM-generated text suggestions during collaborative writing tasks, disproportionately affecting fast writers. |
| **Autism Spectrum Quotient (AQ-10)** | A brief 10-item self-report questionnaire used to assess autistic traits in adults. Administered in mind perception studies as an individual difference control measure, showing no significant correlation with changes in AI mind attribution. |
| **Ten-Item Personality Inventory (TIPI)** | A brief self-report measure of the Big Five personality traits (Extraversion, Agreeableness, Conscientiousness, Emotional Stability, Openness to Experience) used to test personality moderators in human-AI interaction studies. |
| **Cultural Evolution (Brinkmann Framework)** | The formal treatment of culture as an evolutionary system subject to selection, where algorithms act as primary agents by creating, transmitting, and selecting cultural artifacts across populations. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Human User"] -->|"Initiates Task"| B["LLM / ChatGPT Integration"]
    B --> C["Creativity Support (CST)"]
    B --> D["Co-Writing & Auto-Complete"]
    B --> E["Smart Replies (Social Media)"]

    C -->|"Pros"| C1["Higher Individual Originality & Incremental Output"]
    C -->|"Cons"| C2["Algorithmic Monoculture & Fixation Effects"]

    D -->|"Mechanism"| D1["Latent Persuasion via Biased Suggestions"]
    D1 -->|"Condition"| D2["Greater Shift in Rapid Writers Unaware of Bias"]

    E -->|"Perceptual Bias"| E1["User Believes Partner Uses AI"] --> E2["Lower Rated Cooperativeness & Affiliation"]
    E -->|"Actual Usage"| E3["Partner Uses AI Smart Replies"] --> E4["Increased Actual Cooperation & Positive Sentiment"]

    B --> F["Exposure to AI Capabilities"]
    F --> G["Increased Mind Perception"]
    G --> G1["Higher Agency Ratings"]
    G --> G2["Higher Experience Ratings (Moderated by IDAQ)"]
    G --> H["Reduced Uniqueness of Human Mind"]
```

---

## 4. Quantitative & Statistical Formalism

While qualitative surveys predominate, statistical evaluations in the source literature rely on parametric and non-parametric bivariate analyses:

1. **Paired Samples t-test (Mind Perception Pre/Post Exposure):**
   $$\mathbf{t = \frac{\bar{D} - \mu_0}{s_d / \sqrt{n}}}$$
   *Where $\bar{D}$ represents the mean difference between post-exposure and pre-exposure agency or experience ratings ($N=148$, $t = -6.95, p < .001$ for agency).*

2. **Pearson Correlation Coefficient ($r$) for Individual Differences:**
   $$\mathbf{r_{xy} = \frac{\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_{i=1}^{n} (x_i - \bar{x})^2} \sqrt{\sum_{i=1}^{n} (y_i - \bar{y})^2}}}$$
   *Used to calculate associations between IDAQ scores and changes in experience attributions ($r = 0.189, p = .022$).*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Creativity and Population Homogenization
> A research team conducts a study where participants generate child-toy ideas using ChatGPT versus traditional Google Search. Judges evaluate the outputs on creativity. Simultaneously, sentence embeddings are used to calculate the cosine distance of individual responses from the group mean. What pattern of results do we expect regarding individual creativity vs. population-level diversity based on Lecture 09?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Individual participants assisted by ChatGPT produce ideas rated higher in individual creativity (specifically incremental creativity) compared to traditional search. However, at the population level, responses exhibit **greater homogenization** (lower cosine distance variance from the group mean). This occurs because algorithmic monoculture and fixation effects constrain the conceptual search space by presenting fully formed ideas early in ideation.

---

> [!question] Drill 2: Social Perceptions of Smart Replies
> In a study on social relationships and mediated communication, Participant A uses Google Reply API smart replies during a policy chat with Participant B. According to empirical findings covered in lecture, how does Participant B's *perception* of Participant A's smart-reply usage compare to Participant A's *actual* behavioral impact?
>
> > [!faq]- Click to reveal solution
> > **Answer:** There is a paradox between perception and reality:
> > 1. *Perceptual Penalty:* The *more* Participant B suspects or perceives that Participant A is using smart replies, the *lower* Participant B rates Participant A on cooperativeness and affiliation, and the higher on dominance.
> > 2. *Actual Behavioral Effect:* Actual partner usage of smart replies actually *increases* rated cooperation and affiliation, while nudging message sentiment in a positive direction. Participants are poor at detecting actual usage ($r = 0.22$) while letting negative stereotypes taint their social attributions.

---

> [!question] Drill 3: Mind Perception and Anthropomorphism
> Jacobs et al. (2023) exposed participants to non-interactive prompts generated by GPT-4 and measured changes in mind perception. Which dimension of Gray's 2-factor model (Agency vs. Experience) showed a significant correlation with individual differences measured by the IDAQ, and why?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Individual scores on the **Individual Differences in Anthropomorphism Questionnaire (IDAQ)** correlated significantly with changes in perceived **experience** ($r = 0.189, p = .022$), but showed no significant correlation with changes in perceived agency. Experience represents the capacity to feel emotions and sensations, which is considered the quintessential, highly human-like factor of mind perception. The IDAQ captures a chronic human tendency to attribute experiential, feeling states to non-human entities, meaning chronic anthropomorphizers are primed to readily attribute emotional/sensory capabilities to LLMs upon brief exposure.