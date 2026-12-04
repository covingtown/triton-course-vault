# COGS 1 — Lecture 11: Decision Making & Reinforcement Learning

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide synthesizes computational, neurobiological, and behavioral frameworks of decision-making and reinforcement learning (RL) based on lecture slides and assigned readings (Slides 1–31; MSU OpenBooks Chapter 49). The core thesis establishes that adaptive behavior is driven by learning mechanisms that minimize discrepancies between expected and actual outcomes—operationalized as prediction errors. We examine formal computational algorithms including the Rescorla-Wagner rule and Temporal-Difference (TD) learning, trace their physical instantiation in midbrain dopamine pathways (ventral tegmental area, nucleus accumbens, and prefrontal cortex), review classic intracranial self-stimulation (ICSS) paradigms, and analyze how disruptions in these circuits underlie clinical conditions such as Attention-Deficit/Hyperactivity Disorder (ADHD) and substance addiction.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Introduction to Decision Making & Reinforcement Learning (Slides 1–11)
* **Undergraduate Background & Research Framework (Slides 1–3):** 
  * Introduction by Dr. Lucy Lai covering cognitive science foundations, time perception, computational psychiatry (OCD, ADHD), and artificial intelligence in education.
* **Core Takeaways of Learning (Slide 4):**
  * Learning is fundamentally driven by **surprise**.
  * **Positive surprise:** Actual outcome exceeds expectation $\rightarrow$ repeat the behavior.
  * **Negative surprise:** Actual outcome falls below expectation $\rightarrow$ stop the behavior.
  * **Zero surprise:** Actual outcome matches expectation $\rightarrow$ no change in behavior.
  * **Prediction Error Formalism:** $\text{Error} = \text{Actual} - \text{Expected}$. For example, receiving $\$5$ when expecting $\$0$ yields an error of $\$5$ ($\text{Positive prediction error}$).
* **Learning Goals & Optimization Principles (Slides 5–6):**
  * Primary biological goal: Maximize long-term pleasure (reward) and minimize pain (punishment). Examples include animals escaping puzzle boxes, humans learning social norms, and optimal chess play.
* **Reinforcement Learning (RL) Framework (Slides 7–11):**
  * **Definition:** A subfield of machine learning describing how active agents learn optimal behaviors via trial and error.
  * **Policy ($\pi(a | s)$):** A mapping from states ($s$) to the probabilities of selecting each action ($a$).
  * **Trial-and-Error Iteration:** In a multi-day paradigm (Monday through Friday), an agent experiences states (weekdays), selects actions (food choices), and receives scalar rewards (e.g., $+1$ for good food, $0$ for neutral food). Through repeated exploration, the agent updates its policy until it converges on the **optimal policy** that maximizes cumulative long-term reward.

### Computational Learning Algorithms: Rescorla-Wagner & Temporal-Difference (Slides 12–19)
* **Classical Conditioning Foundations (Slide 13):**
  * Pavlovian conditioning demonstrates that unconditioned stimuli (food) elicit unconditioned responses (salivation). Neutral cues (bells) initially evoke no response. Through repeated pairings, the cue becomes a conditioned stimulus predicting the reward, transferring the anticipatory response to the cue itself.
* **The Rescorla-Wagner Rule (Slides 14–17):**
  * **Equation:** $V_{\text{new}} = V_{\text{old}} + \alpha (R - V_{\text{old}})$
  * **Prediction Error ($\delta$):** $\delta = R - V_{\text{old}}$ (Actual reward minus expected value right now).
  * **Learning Rate ($\alpha$):** Parameter $\alpha \in [0,1]$ controlling how fast associations are updated.
  * **Convergence:** As training progresses and the cue reliably predicts the reward, $R - V_{\text{old}} = 0$, eliminating surprise and halting further value updates.
  * **The Temporal Delay Problem:** Rescorla-Wagner evaluates immediate reward versus immediate expectation ($\delta = R - V$). It completely fails to account for time delays (e.g., minutes or seconds) between a cue and a delayed reward, making it incapable of explaining how animals learn to respond to early predictive cues over distant outcomes.
* **Temporal-Difference (TD) Learning (Slide 18):**
  * **Solution:** Links cues and actions to temporally delayed rewards by bootstrapping value estimates across successive time steps.
  * **TD Error Equation:** $\delta_t = r_t + \gamma V_{t+1} - V_t$
  * **Component Breakdown:**
    * $r_t$: Current reward received at time step $t$.
    * $V_t$: Expected future reward value at time $t$.
    * $V_{t+1}$: Expected future reward value one step later at time $t + 1$.
    * $\gamma \in [0,1]$: Temporal discount factor representing how much the agent weights future rewards.
* **Machine Learning Applications (Slide 19):**
  * TD learning serves as the core algorithmic engine powering state-of-the-art AI systems: Deep Q-Networks (Atari, 2015), AlphaGo (Go, 2016), AlphaZero (Chess, 2018), and AlphaStar (StarCraft, 2019).

### Neurobiology of Reward & Dopamine Prediction Errors (Slides 22–25; MSU OpenBooks Chapter 49)
* **Anatomical Substrates of the Reward Pathway (MSU OpenBooks Chapter 49):**
  * **Ventral Tegmental Area (VTA):** Midbrain structure housing dopamine-producing cell bodies (adjacent to the substantia nigra pars compacta).
  * **Mesolimbic Pathway:** Projects dopamine from the VTA to the **nucleus accumbens (NAc)** (ventral striatum). This is the primary circuit mediating reward, pleasure, and incentive salience. Measured via microdialysis during natural rewards (sugar, sex, video games) and drugs of abuse.
  * **Mesocortical Pathway:** Projects dopamine from the VTA to the **prefrontal cortex (PFC)**, governing conscious decision-making, working memory, and behavioral inhibition.
* **Intracranial Self-Stimulation (ICSS) Paradigms (MSU OpenBooks Chapter 49):**
  * **Olds & Milner (1950s) Experiments:** Implanted electrodes into rat brains within operant conditioning chambers (Skinner boxes).
  * **Anatomical Specificity:** Rats placed electrodes in neutral areas (corpus callosum, hippocampus) showed negligible lever-pressing. However, rats with electrodes in the medial forebrain bundle (**VTA-to-NAc pathway**) pressed the lever compulsively (up to 2,000 times per hour, ~1 press every 2 seconds).
  * **Behavioral Extremes:** Rats chose electrical stimulation over vital nutrition, starving themselves to death. Administration of **dopamine receptor antagonists** abolishes this self-stimulation behavior, confirming dopamine is the critical neurotransmitter driving reinforcement. Human clinical validations confirmed identical subjective reward and neglect of physiological needs (e.g., ignoring food trays).
* **Dopamine Coding of Prediction Errors (Slides 24–25):**
  * Midbrain dopamine neurons fire in precise correspondence with TD prediction errors ($\delta_t$):
    1. **Before Learning (No Prediction):** Unpredicted reward delivery yields a phasic burst of dopamine when the reward occurs ($\text{Error} = +$).
    2. **During Learning (Cue Predicts Reward):** A predictive cue is introduced. Dopamine firing transfers backward in time from the moment of reward delivery to the onset of the predictive cue. When the expected reward successfully arrives, dopamine firing returns to baseline ($\text{Error} = 0$).
    3. **Omitted Reward (Negative Surprise):** If a predictive cue is presented but the expected reward fails to materialize, dopamine neurons undergo a phasic dip/pause in firing below baseline at the expected time of reward delivery ($\text{Error} = -$).

### Pathological Disruption: ADHD and Addiction (Slides 26–29; MSU OpenBooks Chapter 49)
* **Dopamine Transfer Deficit Theory of ADHD (Slide 27):**
  * Individuals with ADHD exhibit impaired transfer of dopamine activity from delayed rewards to early predictive cues.
  * Lacking robust cue-reward associations, they struggle to sustain attention on tasks with delayed gratification and are easily distracted.
* **Mechanisms of Substance Addiction (Slides 28–29; MSU OpenBooks Chapter 49):**
  * **Pharmacological Action:** Drugs of abuse artificially elevate synaptic dopamine. Cocaine blocks the dopamine transporter (DAT) on presynaptic terminals, preventing dopamine reuptake and causing an artificial accumulation in the NAc. Nicotine and heroin increase VTA dopamine release.
  * **Hijacked RL Mechanics:** In healthy RL, once a reward is fully predicted, TD error drops to zero and learning stabilizes. Drugs like cocaine produce persistent, unnatural phasic dopamine surges that defy prediction. Because the pharmacological surge always exceeds expected value, TD error ($\delta$) remains persistently positive $\rightarrow$ **learning never stops**, locking drug-seeking habits into inflexible behavioral loops.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Policy ($\pi(a \| s)$)** | A probabilistic behavioral rule mapping every environmental state ($s$) to a specific action selection probability distribution ($a$). |
| **Prediction Error ($\delta$)** | The computational discrepancy signal calculated as $\text{Actual} - \text{Expected}$, driving all reinforcement learning updates. |
| **Rescorla-Wagner Rule** | A classical learning algorithm updating cue values via $V_{\text{new}} = V_{\text{old}} + \alpha(R - V_{\text{old}})$, ignoring temporal delays between cues and rewards. |
| **Learning Rate ($\alpha$)** | A scalar parameter ($\alpha \in [0,1]$) determining the step-size weight assigned to incoming prediction errors during value updates. |
| **Temporal-Difference (TD) Error** | An advanced error formulation ($\delta_t = r_t + \gamma V_{t+1} - V_t$) that enables agents to bridge temporal gaps between predictive cues and delayed rewards. |
| **Discount Factor ($\gamma$)** | A mathematical parameter ($\gamma \in [0,1]$) determining the present subjective devaluation of future rewards in TD learning. |
| **Ventral Tegmental Area (VTA)** | A midbrain cluster of dopaminergic cell bodies serving as the primary origin point for the brain's reward circuitry. |
| **Nucleus Accumbens (NAc)** | The ventral striatum receiving dense VTA dopaminergic innervation via the mesolimbic pathway, acting as the primary mediator of reward and incentive salience. |
| **Mesocortical Pathway** | The dopaminergic neural projection running from the VTA to the prefrontal cortex, supporting executive function, decision-making, and behavioral inhibition. |
| **Intracranial Self-Stimulation (ICSS)** | An operant conditioning paradigm where subjects repeatedly trigger electrical activation of the medial forebrain bundle via lever-pressing, bypassing natural rewards. |
| **Dopamine Transfer Deficit** | A neurodevelopmental hypothesis of ADHD where phasic dopamine firing fails to shift backward from reward delivery to predictive cues, impairing delayed reinforcement. |
| **Dopamine Transporter (DAT)** | A presynaptic membrane protein responsible for clearing dopamine from the synaptic cleft via reuptake; blocked directly by cocaine to induce excessive reward signaling. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Ventral Tegmental Area (VTA)"] -->|"Mesolimbic Pathway"| B["Nucleus Accumbens (NAc / Ventral Striatum)"]
    A -->|"Mesocortical Pathway"| C["Prefrontal Cortex (PFC)"]
    
    B --> D["Incentive Salience & Reinforcement"]
    C --> E["Executive Control & Action Inhibition"]
    
    F["Environmental State (s)"] --> G["Agent Policy π(a | s)"]
    G --> H["Action Selection (a)"]
    H --> I["Outcome / Reward (r_t)"]
    
    I --> J["TD Error Calculation: δ_t = r_t + γV(t+1) - V(t)"]
    J -->|"Positive Error (δ > 0)"| K["Increase Expectation & Repeat Behavior"]
    J -->|"Zero Error (δ = 0)"| L["Expected Outcome Achieved (Stable)"]
    J -->|"Negative Error (δ < 0)"| M["Decrease Expectation & Avoid Behavior"]
    
    J -.->|"Mirrored by Dopamine Firing"| A
    
    N["Cocaine / Abuse Drugs"] -->|"Blocks DAT Reuptake"| B
    N --> O["Persistent Phasic Dopamine Surge"]
    O --> P["Continuous Positive TD Error (Learning Never Stops)"]
```

---

## 4. Quantitative & Statistical Formalism

### 1. Rescorla-Wagner Value Update Equation
$$V_{\text{new}} = V_{\text{old}} + \alpha (R - V_{\text{old}})$$
*Where:*
* $V_{\text{new}}$ = Updated associative strength (value) of the cue.
* $V_{\text{old}}$ = Prior associative strength of the cue.
* $\alpha$ = Learning rate parameter, bounded on the interval $[0, 1]$.
* $(R - V_{\text{old}})$ = Rescorla-Wagner prediction error ($\delta$), representing Actual Reward ($R$) minus Expected Value ($V_{\text{old}}$).

### 2. Temporal-Difference (TD) Error Equation
$$\delta_t = r_t + \gamma V_{t+1} - V_t$$
*Where:*
* $\delta_t$ = TD prediction error at discrete time step $t$.
* $r_t$ = Immediate scalar reward received at time $t$.
* $\gamma$ = Temporal discount factor, bounded on the interval $[0, 1]$.
* $V_{t+1}$ = Expected future value estimated at time step $t + 1$.
* $V_t$ = Expected future value estimated at time step $t$.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Rescorla-Wagner vs. Temporal-Difference Limitations
> A laboratory rat is placed in a Skinner box where a distinct tone (cue) sounds for exactly 5 seconds before a food pellet (reward) is delivered. After 50 training trials, the rat reliably approaches the food tray as soon as the tone starts. Why is the classic Rescorla-Wagner learning rule mathematically inadequate to fully explain how the rat learned to respond to the 5-second delayed tone, and how does Temporal-Difference (TD) learning resolve this issue?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The Rescorla-Wagner rule calculates prediction error using simultaneous, immediate variables ($\delta = R - V$), assuming that cues and rewards occur on the same time scale. It completely ignores temporal intervals between the onset of a cue and a delayed reward. Consequently, it cannot account for how an animal transfers behavioral responses backward in time from the delayed reward to the early predictive cue. 
> > 
> > Temporal-Difference (TD) learning resolves this by bootstrapping value estimates across successive time steps using the TD error equation ($\delta_t = r_t + \gamma V_{t+1} - V_t$). By incorporating the expected value at the next time step ($V_{t+1}$) discounted by $\gamma$, the TD algorithm evaluates ongoing state transitions and allows value signals to propagate backward from the delayed reward to the initial predictive cue.

> [!question] Drill 2: Neurobiological Substrates and Intracranial Self-Stimulation
> In a classic intracranial self-stimulation (ICSS) experiment, researchers implant electrodes into a rat's brain. When placed in a Skinner box, the rat rapidly presses a lever over 2,000 times in an hour, ignoring accessible food even to the point of starvation. Which specific neural pathway is being stimulated, what neurotransmitter mediates this compulsive behavior, and what pharmacological agent could researchers administer to drastically reduce this self-stimulation?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > * **Neural Pathway:** The mesolimbic pathway, specifically projecting from the ventral tegmental area (VTA) to the nucleus accumbens (NAc / ventral striatum) via the medial forebrain bundle.
> > * **Neurotransmitter:** Dopamine (DA).
> > * **Pharmacological Intervention:** Administering a **dopamine receptor antagonist** blocks postsynaptic dopamine receptors in the nucleus accumbens, preventing dopamine from exerting its rewarding effects and leading to a marked cessation of the self-stimulation behavior.

> [!question] Drill 3: Dopamine Coding Under Omitted Rewards
> A monkey has been fully trained to understand that a visual light cue 100% predicts the subsequent delivery of fruit juice. According to temporal-difference reinforcement learning models and neurophysiological recordings of VTA dopamine neurons, what exact pattern of dopamine firing occurs when the light cue is presented, but the expected juice reward is unexpectedly withheld?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. **At Cue Onset:** Dopamine neurons exhibit a phasic burst of firing when the light cue appears (because the cue successfully predicts the reward).
> > 2. **At Expected Reward Time (Omission):** When the juice fails to arrive at the expected moment, dopamine neurons exhibit a distinct **phasic dip or pause in firing below baseline**. 
> > 
> > **Explanation:** This reflects a negative prediction error ($\delta < 0$), where actual reward ($0$) is less than expected reward ($V$), signaling negative surprise that prompts the update and suppression of future expectations.

> [!question] Drill 4: Computational Mechanism of Cocaine Addiction
> Explain how cocaine acts at the synaptic level and how its neurochemical mechanism traps the brain's reinforcement learning system in a perpetual feedback loop where "learning never stops."
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > * **Synaptic Action:** Cocaine binds to and blocks the dopamine transporter (DAT) on presynaptic terminals in the VTA-NAc pathway, preventing the normal reuptake of dopamine from the synaptic cleft. This leads to an artificial, massive overflow of extracellular dopamine in the nucleus accumbens.
> > * **RL Disruption:** In healthy reinforcement learning, once a reward is fully predicted, TD prediction error drops to zero ($\delta = 0$) and learning stabilizes because expectations match reality. Because cocaine artificially forces a massive dopamine surge regardless of predictive cues, the pharmacological reward always exceeds expected value. Consequently, the TD error ($\delta$) remains persistently positive ($\delta > 0$). This continuous positive prediction error signals that the event was better than expected, tricking the RL algorithm into believing the action must be continually repeated and preventing the stabilization of normal habit extinction.