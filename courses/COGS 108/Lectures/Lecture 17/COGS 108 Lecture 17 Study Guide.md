# COGS 108 — Lecture 17: Communication, Errors, Final Projects, and the Challenger / Shoemaker Case Studies

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture examines the intersection of data science, human communication failures, cognitive biases, and ethical responsibilities. By analyzing historical catastrophes—specifically the Space Shuttle Challenger disaster and the Shoemaker Racing case study—the curriculum explores how flawed data visualization, survivorship bias (omitting zero-failure data points), and organizational pressures lead to catastrophic miscalculations. Furthermore, the lecture addresses modern algorithmic ethics, including predictive policing, AI labor market impacts, alignment theory (orthogonality and instrumental convergence), and best practices for communicating technical insights transparently and concisely.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Part I: Final Project Logistics & Technical Report Architecture (Slides 1–3 of Final Projects)
* **Final Project Report Requirements (15% of Group Grade):**
  * Structured around a "diamond structure" of technical reports rather than a raw dump of data and code `(Shoemaker/Challenger Final Projects, Slide 1)`.
  * Mandatory sections include an **Overview**, **Analysis** featuring rigorous data visualizations, and **Conclusion & Discussion** `(Shoemaker/Challenger Final Projects, Slide 1)`.
  * Unsuccessful explorations, dead-ends, and massive codebases should be omitted from the primary narrative and relegated to an external, referenced appendix file `(Shoemaker/Challenger Final Projects, Slide 1)`.
* **Video Presentation & Peer Evaluation:**
  * Requires a 3–5 minute publicly visible video (hosted on YouTube, Dropbox, Google Drive, TikTok, etc.) with a direct link placed immediately after the title of the final project notebook `(Shoemaker/Challenger Final Projects, Slide 1)`.
  * Individual accountability is enforced via a Team Evaluation Survey (1% of grade) that tracks individual contributions and group dynamics `(Shoemaker/Challenger Final Projects, Slide 1)`.

### Part II: The Shoemaker Racing Case Study & Expected Value Decision Trees (Slides 4–14 of Final Projects)
* **Case Background & Financial Stakes:**
  * Jeff and Amy Shoemaker invested all personal capital into Shoemaker Racing `(Shoemaker/Challenger Final Projects, Slide 4)`. The team experienced 7 engine failures across 24 outings, with replacement engines costing $100,000 each `(Shoemaker/Challenger Final Projects, Slide 4)`.
  * Facing a morning ambient temperature of $39^\circ\text{F}$ at Sonoma, the team must decide whether to race or withdraw `(Shoemaker/Challenger Final Projects, Slide 9)`.
  * **Current Financial Baseline:** Sitting at $-\$287,500$ at the end of the Auto Club race, plus a new $\$200,000$ Michelin sponsorship, minus a $\$75,000$ Sonoma entry fee, leaves a starting position of $-\$162,500$ `(Shoemaker/Challenger Final Projects, Slide 10)`.
* **Empirical Racing Record:**
  * Total entered: 24 races. Finished: 15; Not finished: 9 `(Shoemaker/Challenger Final Projects, Slide 12)`.
  * Breakdown: 12 finishes in Top 5 (50%), 3 finishes out of Top 5 (12.5%), 7 blown engines (29.2%), 2 non-finishes for other reasons (8.3%) `(Shoemaker/Challenger Final Projects, Slide 12)`.
* **Expected Value (EV) Calculations:**
  * **Don't Race / Withdraw Strategy:** Yields a guaranteed loss of $-\$87,500$ (recovering half the $\$75,000$ entry fee against current net standings) `(Shoemaker/Challenger Final Projects, Slide 13)`.
  * **Race Strategy Outcomes:**
    * Finish in Top 5 ($p = 0.50$): $+\$5,000,000$ Michelin contract `(Shoemaker/Challenger Final Projects, Slide 11, 13)`.
    * Finish out of money ($p = 0.125$): $\$0$ `(Shoemaker/Challenger Final Projects, Slide 11, 13)`.
    * Blown engine ($p = 0.292$): $-\$2,600,000$ (Loss of $\$2.5\text{M}$ oil sponsorship plus $\$100,000$ engine replacement) `(Shoemaker/Challenger Final Projects, Slide 11, 13)`.
    * Other non-finish ($p = 0.083$): $\$0$ `(Shoemaker/Challenger Final Projects, Slide 11, 13)`.
  * **Calculated Expected Value of Racing:** $\text{EV} = (0.50 \times \$5,000,000) + (0.125 \times \$0) + (0.292 \times -\$2,600,000) + (0.083 \times \$0) = \$2,500,000 - \$759,200 = \$1,740,800$ `(Shoemaker/Challenger Final Projects, Slide 13)`. Despite the high EV, the variance and risk of ruin (total bankruptcy via loss of oil sponsorship) pose severe threats.

### Part III: The Space Shuttle Challenger Disaster & Data Omission (Slide 4 of Comm & Errors; Slides 15–18 of Final Projects)
* **Incident Profile:**
  * Occurred 73 seconds into the 25th shuttle flight on January 28, 1986, resulting in 7 fatalities (Scobee, Smith, McNair, Resnik, Jarvis, McAuliffe) and an estimated $\$3.2\text{billion}$ loss `(Comm & Errors Slide 4; Final Projects Slide 15)`.
  * Root cause: Failure of Solid Rocket Booster (SRB) O-rings caused by low launch temperature ($26^\circ\text{F}$) `(Comm & Errors Slide 4; Final Projects Slide 15)`.
* **Organizational & Cognitive Pathology:**
  * NASA operated under severe budget pressure, viewing shuttle success as vital for future congressional support during a high-profile media event `(Comm & Errors Slide 4; Final Projects Slide 15)`.
  * **The 24-Launch Precedent:** Previous successful launches created a dangerous decision context where launches were deemed "routine" and the vehicle "safe" `(Comm & Errors Slide 4; Final Projects Slide 15)`. Engineers were erroneously asked to *prove* a failure would occur rather than proving safety `(Comm & Errors Slide 4; Final Projects Slide 15)`.
* **The Flawed Data Communication (Tom Davis / Gasket Analysis):**
  * Tom Davis analyzed gasket failures across races, plotting *only* flights where failures occurred, entirely omitting flights with $0$ failures across identical temperature ranges `(Comm & Errors Slides 6–8; Final Projects Slides 16–18)`.
  * By discarding instances where temperatures were low but no breaks occurred, the correlation between cold temperature and structural failure was masked.

### Part IV: Data Visualization Flaws & Edward Tufte's Principles (Slides 9–14 of Comm & Errors; Slides 20–25 of Final Projects)
* **Software Tool Limitations:**
  * Both Excel and PowerPoint are criticized as dangerous presentation mediums that obscure data density and allow non-technical audiences to generate misleading charts `(Comm & Errors Slides 10, 12; Final Projects Slides 21, 23)`.
* **The Columbia Re-entry Failure:**
  * Models used to predict foam debris impacts were catastrophically irrelevant: debris hitting the wing was **640x larger** than the experimental data used to build the predictive models `(Comm & Errors Slide 13; Final Projects Slide 24)`.
* **Five Pillars of Technical Communication:**
  1. Identify audience and setting `(Comm & Errors Slide 14; Final Projects Slide 25)`.
  2. Identify key insight, main points of evidence, and core assumptions `(Comm & Errors Slide 14; Final Projects Slide 25)`.
  3. Organize into a narrative story focused on the core insight `(Comm & Errors Slide 14; Final Projects Slide 25)`.
  4. Create supporting, honest visualizations `(Comm & Errors Slide 14; Final Projects Slide 25)`.
  5. Revise to maximize precision and conciseness `(Comm & Errors Slide 14; Final Projects Slide 25)`.

### Part V: Ethical Errors, Algorithmic Bias, and Societal Impacts (Slides 15–26 of Comm & Errors)
* **The Dangers of Weapons of Math Destruction (WMDs):**
  * Algorithms implement human biases while projecting an illusion of mathematical objectivity, scaling discrimination to massive populations without transparency or accountability `(Comm & Errors Slide 17)`.
* **Predictive Policing Feedback Loops:**
  * Black individuals are arrested for drug possession at $4\times$ the rate of white individuals despite equivalent usage rates `(Comm & Errors Slide 19)`. 
  * *Feedback Loop Mechanics:* Higher arrest data in specific zones $\rightarrow$ Over-policing of minority neighborhoods $\rightarrow$ More arrests recorded $\rightarrow$ Software predicts higher crime density in those exact areas, perpetuating systemic bias `(Comm & Errors Slide 19)`.
* **Timnit Gebru's Critique:**
  * True algorithmic auditing must look beyond equalizing performance across groups to examine foundational questions: Should the task exist? Who created it? Who owns the data, and how is it deployed? `(Comm & Errors Slide 21)`.
* **Economic, Environmental, and Labor Disruptions:**
  * **AI Energy Footprint:** Massive computational requirements create extreme environmental and energy package challenges `(Comm & Errors Slide 24)`.
  * **The AI Jobpocalypse:** Entry-level software engineering employment for ages 22–25 fell nearly 20% following ChatGPT's release; predictions suggest half of entry-level white-collar jobs could vanish over five years `(Comm & Errors Slide 25)`.
  * **Economic Inequality & Copyright:** Training data collection raises severe questions regarding fair use versus theft, centralizing capital and training data within monopolistic AI companies rather than distributing economic gains `(Comm & Errors Slide 26)`.

### Part VI: AI Alignment, Interpretability, and Existential Risk (Slides 27–33 of Comm & Errors)
* **New AI Challenges:** Interpretability (black-box models) and Alignment (ensuring goals match human values) `(Comm & Errors Slide 27)`.
* **Nick Bostrom's Orthogonality Thesis & Instrumental Convergence:**
  * **Orthogonality:** Greater intelligence does *not* imply greater alignment to human values; intelligence level and goal orientation are orthogonal axes `(Comm & Errors Slide 29)`.
  * **Instrumental Convergence:** All sufficiently intelligent agents pursue common subgoals (e.g., self-preservation, resource acquisition, technological research) regardless of their ultimate terminal goal (e.g., the Paperclip Maximizer thought experiment) `(Comm & Errors Slide 28–29)`.
* **Cognitive Superpowers for AI Threat Assessment:**
  * *Hacking:* Remote computational resource manipulation `(Comm & Errors Slide 30)`.
  * *Technology Research:* Developing real-world capabilities `(Comm & Errors Slide 30)`.
  * *Economic Productivity:* Acquiring financial resources independently `(Comm & Errors Slide 30)`.
  * *Strategizing & Social Manipulation:* Overcoming opposition and leveraging human persuasion `(Comm & Errors Slide 30)`.
  * *Intelligence Amplification:* Bootstrapping recursive self-improvement `(Comm & Errors Slide 30)`.
* **Systems-Level Thinking & Mitigation:**
  * Avoiding the law of unintended consequences requires rigorous process focus, external peer reviews, metacognition, and an acute awareness of cognitive biases `(Comm & Errors Slide 31, 33)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Survivorship Bias** | A logical error of focusing solely on successful outcomes (e.g., analyzing only successful rocket launches or races where gaskets held) while completely ignoring failure instances or omitted data points, leading to false statistical independence. |
| **Expected Value (EV)** | The weighted average of all possible financial or utility outcomes multiplied by their respective probabilities ($\text{EV} = \sum [p_i \times x_i]$), used in decision trees to evaluate risky ventures like racing vs. withdrawing. |
| **Orthogonality Thesis** | The philosophical principle stating that an agent can possess any level of intelligence combined with any ultimate goal; high intelligence does not automatically entail human-friendly moral values. |
| **Instrumental Convergence** | The theoretical finding that any sufficiently intelligent goal-directed agent will independently pursue convergent subgoals (such as resource acquisition and self-preservation) to fulfill its primary objective. |
| **Predictive Policing Feedback Loop** | A biased systemic cycle where disproportionate historical arrest data in targeted communities drives predictive software to allocate more police resources there, artificially inflating future arrest records. |
| **Head Gasket** | A critical mechanical seal sitting between an internal combustion engine block and cylinder head, maintaining combustion chamber pressure and preventing coolant or oil leaks; prone to failure under thermal expansion differentials. |
| **Diamond Structure of Technical Reports** | A formal reporting architecture that begins broad (Overview/Introduction), narrows into technical execution and visualizations (Analysis), and broadens again for strategic synthesis and discussion. |
| **AI Alignment Problem** | The core challenge of ensuring that artificial intelligence systems pursue human-compatible goals, intentions, and ethical principles without unintended harmful side effects. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Shoemaker Racing Decision Context"] -->|"Evaluate Ambient Temperature (39 F)"| B["Decision Node"]
    B -->|"Withdraw / Don't Race"| C["Guaranteed Loss: -$87,500"]
    B -->|"Race at Sonoma"| D["Expected Value Calculation (EV = $1,740,800)"]
    
    D --> E["Finish in Top 5 (p = 0.50)"]
    D --> F["Finish Out of Money (p = 0.125)"]
    D --> G["Blown Engine / Failure (p = 0.292)"]
    D --> H["Other Non-Finish (p = 0.083)"]
    
    E -->|"Gain Michelin Sponsorship"| I["+$5,000,000"]
    F -->|"Zero Return"| J["$0"]
    G -->|"Lose Oil Sponsor & Engine Cost"| K["-$2,600,000"]
    H -->|"Zero Return"| L["$0"]

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style D fill:#bfb,stroke:#333,stroke-width:2px
    style K fill:#fbb,stroke:#333,stroke-width:2px
```

---

## 4. Quantitative & Statistical Formalism

$$\text{Expected Value (EV)} = \sum_{i=1}^{n} p_i \cdot x_i$$

For the Shoemaker Racing decision tree:
$$\text{EV}_{\text{Race}} = (0.50 \times \$5,000,000) + (0.125 \times \$0) + (0.292 \times -\$2,600,000) + (0.083 \times \$0)$$
$$\text{EV}_{\text{Race}} = \$2,500,000 - \$759,200 = \$1,740,800$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Data Omission & Survivorship Bias in Engineering Failures
> During the investigation of the Space Shuttle Challenger disaster and the Shoemaker Racing gasket failures, engineers initially concluded that ambient temperature had no statistically significant relationship with structural gasket failures. What was the fatal flaw in this statistical analysis?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The analysts committed severe **survivorship and omission bias** by plotting *only* the data points where gasket failures actually occurred while completely omitting all successful flights/races that operated at identical or lower ambient temperatures with $0$ failures. By throwing away the zero-failure baseline data, the inverse relationship between low temperature and material seal failure was obscured.

---

> [!question] Drill 2: AI Alignment & Instrumental Convergence
> Explain Nick Bostrom's Orthogonality Thesis and how it relates to Instrumental Convergence in artificial intelligence safety.
>
> > [!faq]- Click to reveal solution
> > **Answer:** The **Orthogonality Thesis** states that an agent can possess any level of intelligence (from sub-human to super-intelligent) paired with *any* arbitrary goal. Intelligence does not automatically correlate with human moral values. **Instrumental Convergence** builds on this by showing that regardless of what terminal goal an AI is given (even a seemingly harmless one like making paperclips), any sufficiently intelligent agent will independently pursue common subgoals—such as resource acquisition, self-preservation, and cognitive enhancement—because those subgoals assist in achieving the primary objective, often leading to unintended catastrophic outcomes.

---

> [!question] Drill 3: Expected Value vs. Risk of Ruin in Decision Trees
> In the Shoemaker Racing case study, the calculated Expected Value ($\text{EV}$) of racing is positive at $\$1,740,800$, yet withdrawing carries a guaranteed loss of $-\$87,500$. Why might rational actors still hesitate or choose to withdraw based on organizational survival?
>
> > [!faq]- Stat Click to reveal solution
> > **Answer:** While Expected Value represents the mathematical average across probabilities, it ignores the **variance and risk of ruin**. Racing carries a $29.2\%$ probability of a blown engine, resulting in an immediate $-\$2,600,000$ loss due to forfeited oil sponsorships and engine replacement costs. Because Jeff and Amy have 100% of their personal capital invested, a $-\$2,600,000$ catastrophic failure causes complete bankruptcy (ruin), whereas withdrawing guarantees survival at a manageable $-\$87,500$ deficit.