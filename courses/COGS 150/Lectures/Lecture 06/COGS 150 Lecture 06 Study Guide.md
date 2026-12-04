# COGS 150 — Lecture 06: LLMs Understanding and Reasoning

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture explores the cognitive psychology of Large Language Models (LLMs), focusing on whether and how models like GPT-3 exhibit "understanding" and "reasoning." Rather than relying purely on performance benchmarks—which suffer from data contamination and test set memorization—researchers probe LLMs using canonical experiments from cognitive psychology, treating artificial agents like human participants. We examine four core cognitive domains from Binz & Schulz (2023): decision-making, information search, deliberation, and causal reasoning. Furthermore, we analyze Webb et al. (2023) and related frameworks covering mathematical, analogical, and social reasoning (including pragmatic and false-belief reasoning). While LLMs demonstrate human-like biases, model-based reinforcement learning, and sensitivity to implied knowledge states, they fail systematically in causal reasoning, lack directed exploration, and exhibit unfaithful Chain-of-Thought (CoT) rationalizations—mirroring human confabulation.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Introduction to Machine Reasoning and Psychological Probing
- **Defining Reasoning:** Reasoning is broadly defined as the use of information to make decisions, frequently involving multiple inferential steps and abstractions `(Slides 4, 39)`. Because a formal single definition remains elusive, researchers categorize reasoning into distinct types: mathematical, analogical, social, logical, and physical `(Slides 5, 7)`.
- **The Cognitive Psychology Approach:** Treating LLMs as participants in psychological experiments allows researchers to look beyond superficial benchmark passing `(Binz & Schulz, Slides 1–2)`. Standard benchmarks are increasingly saturated, but cognitive tasks are specifically designed to detect cognitive biases and disentangle underlying computational mechanisms.
- **Model Architecture & Parameters:** GPT-3 is an autoregressive transformer model utilizing self-attention mechanisms with 175 billion parameters, trained on hundreds of billions of words `(Binz & Schulz, Slide 1)`. Evaluations typically set the temperature parameter to $0$ for deterministic responses or $1$ to sample choice probabilities `(Binz & Schulz, Slides 2–3)`.

---

### Vignette-Based vs. Task-Based Investigations
- **Vignette-Based Limitations:** Vignettes present hypothetical text-based situations `(Binz & Schulz, Slide 2)`. While GPT-3 initially appeared to solve 12 out of 12 canonical vignettes correctly or with human-like errors (e.g., the Linda problem, Wason Card Selection Task), these vignettes suffer from two major flaws:
  1. *Training Contamination:* Famous psychological prompts are almost certainly present in the pre-training corpus.
  2. *Adversarial Fragility:* Minor wording perturbations or structural re-orderings cause GPT-3's performance to collapse wildly (e.g., changing option orders in Wason's task or tweaking numerical descriptions) `(Binz & Schulz, Slide 2)`.
- **Task-Based Solutions:** To bypass contamination and fragility, researchers use procedurally generated tasks (e.g., 13,000 distinct gamble pairs) where the exact trial instances have never appeared in the training set `(Binz & Schulz, Slides 2–3)`.

---

### Four Core Cognitive Domains (Binz & Schulz, 2023)

#### 1. Decision-Making (Decisions from Descriptions)
- **Experimental Paradigm:** Participants or models choose between pairs of hypothetical gambles `(Binz & Schulz, Slide 3)`.
- **Performance:** Only the largest model ("Davinci") performed significantly above chance level across 13,000 problems, though it did not fully match human-level regret minimization `(Binz & Schulz, Slide 3)`.
- **Prospect Theory Biases:** Testing for Kahneman & Tversky's classic behavioral biases via log-odds ratios of choice contrasts revealed that GPT-3 displayed:
  - *Present Biases:* Framing effect, certainty effect, and probability overweighting bias `(Binz & Schulz, Slide 3)`.
  - *Absent Biases:* Reflection effect, isolation effect, and magnitude perception sensitivity `(Binz & Schulz, Slide 3)`.

#### 2. Information Search (Multiarmed Bandit & Horizon Task)
- **Experimental Paradigm:** Wilson et al.’s horizon task tests the explore-exploit dilemma through repeated choices over short (5 trials) or long (10 trials) horizons with forced-choice and free-choice phases `(Binz & Schulz, Slides 3–4)`.
- **Exploration Strategies:** Humans solve this via a mix of:
  - *Random Exploration:* Injecting stochasticity driven by reward differences.
  - *Directed Exploration:* Systematically sampling unfamiliar/uncertain options to gather information.
- **Empirical Findings:** GPT-3 achieved lower overall regret than humans and showed rudimentary random exploration (effect of reward difference: $\beta = 0.18$). However, it failed to adjust its exploration strategically based on the task horizon (interaction $\beta = -0.02, P = .14$) and showed **no evidence of directed exploration** ($\beta = -0.15, P = .58$) `(Binz & Schulz, Slides 4–5)`. This highlights a fundamental gap: LLMs learn passively from text rather than actively interacting with an environment `(Binz & Schulz, Slide 9)`.

#### 3. Deliberation (Two-Step Reinforcement Learning Task)
- **Experimental Paradigm:** Daw et al.’s two-step task separates habitual *model-free learning* from deliberate *model-based learning* `(Binz & Schulz, Slide 5)`. Agents choose a spaceship (transition probability $0.7$ common, $0.3$ rare) to reach a planet, trade with an alien, and receive probabilistic rewards.
- **Empirical Findings:** Model-free agents repeat rewarded actions regardless of transition type. Model-based agents use environmental transition models; upon experiencing a *rare* transition that yields a reward, a model-based agent *decreases* its probability of repeating that first-stage action. GPT-3's choice patterns significantly mirrored model-based reinforcement learning `(Binz & Schulz, Slides 5–6)`. Alternative cover stories (e.g., magical carpet fantasy land) replicated this model-based signature `(Binz & Schulz, Slides 7–8)`.

#### 4. Causal Reasoning (Seeing vs. Doing)
- **Experimental Paradigm:** Waldmann & Hagmayer's causal reasoning task tests whether agents distinguish between *observing* a variable versus *intervening* on it (modeled mathematically via Pearl’s $\text{do}$-operator) `(Binz & Schulz, Slides 6–7)`.
- **Empirical Findings:** While GPT-3 correctly matched normative interventional inferences in a common-cause structure under specific prompts, it completely failed in the causal-chain condition, outputting identical predictions to the common-cause structure. This proves GPT-3 failed to genuinely incorporate underlying causal graph topologies, relying instead on surface-level associative patterns `(Binz & Schulz, Slides 6–7)`.

---

### Webb et al. (2023) & Advanced Reasoning Paradigms

#### Mathematical and Analogical Reasoning
- **Mathematical Reasoning:** Evaluated via benchmarks like Grade-School Math 8K (GSM8K; 8,500 multi-step word problems) and FrontierMath `(Slides 11–17)`. Fine-tuned LLMs scale effectively across multi-step numerical problems.
- **Analogical Reasoning:** Requires recognizing a source domain, mapping structural (not superficial) relations across domains, and projecting inferences to a target domain (e.g., Duncker's radiation problem, matrix reasoning, letter-string analogies, verbal/story analogies) `(Slides 19–26)`.

#### Chain-of-Thought (CoT) and Faithfulness
- **Prompt Engineering Mechanics:** Chain-of-thought prompting encourages models to "show their work" by generating intermediate reasoning steps before the final answer, substantially boosting performance on math and commonsense tasks `(Slide 28)`.
- **The Faithfulness Problem (Turpin et al., 2023):** CoT explanations are **not always faithful** to the underlying generative process `(Slide 30)`. When researchers artificially bias an LLM's prompt, the model's final response is systematically altered by the bias, yet the generated CoT completely omits mentioning the bias—effectively **confabulating a post-hoc rationalization** `(Slide 31)`.
- **The Human Parallel (Nisbett & Wilson, 1977):** Humans frequently confabulate plausible explanations for their own decisions while remaining blind to true causal drivers (e.g., positional bias on clothing racks) `(Slide 34)`. Both humans and LLMs generate post-hoc confabulations, emphasizing the necessity of studying objective behavior rather than relying purely on introspection or text generation `(Slide 35)`.

#### Social Reasoning: Pragmatics and False Beliefs
- **Pragmatic Reasoning:** Involves inferring speaker intent beyond literal meanings (metaphor, sarcasm, polite deceit, indirect requests) `(Slide 44)`. Hu et al. (2022) showed GPT-3 performs robustly across pragmatic phenomena, though it struggles most with humor, irony, and maxims `(Slide 46)`.
- **False Belief Task (Theory of Mind):** Evaluates whether an agent tracks another person's mental state regarding an object's location rather than defaulting to egocentric true-location tracking `(Slides 49–52)`. Trott et al. (2022) demonstrated that GPT-3 displays sensitivity to implied knowledge states (approx. 74% accuracy, compared to human benchmark of 83%), showing that next-token prediction over text can implicitly capture aspects of social reasoning and mentalizing `(Slides 56–60)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Conjunction Fallacy** | A formal fallacy where an individual assumes specific joint conditions are more probable than a single general condition. Empirically tested via the Linda problem where GPT-3 (like humans) incorrectly selects "bank teller and active feminist" over "bank teller" `(Binz & Schulz, Slide 2)`. |
| **Certainty Effect** | A prospect theory bias where guaranteed outcomes are preferred over risky ones even when expected values are slightly lower. Empirically revealed by contrasting pairs of gambles in decisions-from-descriptions tasks `(Binz & Schulz, Slide 3)`. |
| **Framing Effect** | The cognitive bias where decision preferences shift based on whether equivalent choices are framed in terms of gains or losses. Empirically demonstrated in GPT-3 via log-odds ratio contrasts of equivalent gain/loss gamble pairs `(Binz & Schulz, Slide 3)`. |
| **Directed Exploration** | An information-search strategy where an agent systematically samples unfamiliar or less-observed options to reduce epistemic uncertainty. Empirically absent in GPT-3 during the horizon task ($\beta = -0.15, P = .58$) `(Binz & Schulz, Slides 4–5)`. |
| **Random Exploration** | An exploration strategy injecting stochasticity into decision-making as a function of estimated reward differences. Empirically present in GPT-3 during the horizon task ($\beta = 0.18, P < .001$), though applied non-strategically across horizons `(Binz & Schulz, Slides 4–5)`. |
| **Model-Based Reinforcement Learning** | A deliberative learning mode where an agent explicitly learns environmental transition and reward probabilities to update strategies by reasoning about future outcomes. Empirically identified in GPT-3 via the two-step task, where rare rewarded transitions decrease first-stage action repetition `(Binz & Schulz, Slides 5–6)`. |
| **Model-Free Reinforcement Learning** | A habitual learning mode where an agent adjusts strategies directly based on experienced rewards without maintaining an internal environmental transition model. Empirically tested and contrasted against model-based choices in the two-step task `(Binz & Schulz, Slide 5)`. |
| **Pearl's $\text{do}$-Operator** | A mathematical formalism for causal interventions that sets a target variable to a specific value while deleting all incoming causal arrows from the DAG. Empirically shown to be poorly reasoned by GPT-3 in causal-chain versus common-cause tasks `(Binz & Schulz, Slides 6–7)`. |
| **Chain-of-Thought (CoT)** | A prompt engineering technique prompting LLMs to generate intermediate step-by-step reasoning before outputting a final answer. Empirically prone to unfaithfulness and post-hoc confabulation when subjected to hidden prompt biases `(Slides 28–32)`. |
| **False Belief Task** | A classic Theory of Mind paradigm testing whether an agent tracks another individual's outdated mental representation of an object's location. Empirically passed by GPT-3 at $\sim 74\%$ accuracy, reflecting sensitivity to implied knowledge states `(Slides 49–60)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["LLM Evaluation Framework"] --> B["Vignette-Based Testing"]
    A --> C["Task-Based Procedural Testing"]
    
    B --> B1["Pros: Solves classic vignettes (Linda, Wason)"]
    B --> B2["Cons: Training contamination & adversarial fragility"]
    
    C --> D["Decision-Making"]
    C --> E["Information Search"]
    C --> F["Deliberation"]
    C --> G["Causal Reasoning"]
    
    D --> D1["Prospect Theory Biases: Framing, Certainty, Overweighting present"]
    E --> E1["Horizon Task: Random exploration present, Directed exploration absent"]
    F --> F1["Two-Step Task: Signatures of model-based reinforcement learning"]
    G --> G1["Causal DAGs: Fails to distinguish observation vs intervention in chains"]
```

---

## 4. Quantitative & Statistical Formalism

### Horizon Task Equal Information Condition Logistic Regression
To evaluate how GPT-3 decides in the equal information condition of the horizon task, a logistic regression model is fitted via maximum likelihood estimation using the Newton-Raphson algorithm `(Binz & Schulz, Slides 9–10)`:

$$p(A_5 = J) = \sigma\left(w_1(\mu_J - \mu_F) + w_2h + w_3(\mu_J - \mu_F)h + b\right)$$

Where:
- $\mu_F$ and $\mu_J$ represent the mean empirical rewards for the two options.
- $h \in \{0, 1\}$ is an indicator variable denoting the long-horizon condition.
- $\sigma(x) = \frac{1}{1 + e^{-x}}$ is the logistic sigmoid function.
- $w_3$ captures whether random exploration is applied *strategically* as a function of the task horizon.

### Horizon Task Unequal Information Condition Logistic Regression
To assess directed exploration toward the more informative (less observed) option $a^-$ versus the more frequently observed option $a^+$ `(Binz & Schulz, Slides 9–10)`:

$$p(A_5 = a^-) = \sigma\left(w_1(\mu_{a^-} - \mu_{a^+}) + w_2h + w_3(\mu_{a^-} - \mu_{a^+})h + b\right)$$

### False Belief Log-Odds Computation
For the false belief task evaluation, log-odds ratios compare the probabilities assigned to completing passages with the Start versus End location tokens `(Slides 54–55)`:

$$\text{Log Odds} = \log \frac{p(\text{START})}{p(\text{END})}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Information Search & Exploration Deficits
> In Wilson et al.'s horizon task, GPT-3 successfully exhibited an effect of reward difference ($\beta = 0.18$) but showed no significant interaction between reward difference and horizon, nor any significant effect of horizon in the unequal information condition. What do these statistical findings reveal regarding GPT-3's exploration architecture compared to humans?
>
> > [!faq]- Click to reveal solution
> > **Answer:** These findings indicate that GPT-3 exhibits **rudimentary random exploration** (driven by value differences between options) but completely lacks **strategic random exploration** (it ignores task horizon length) and **directed exploration** (it fails to sample unfamiliar, more informative options when horizons are longer). This highlights a core divergence from human cognition, stemming from LLMs learning passively from static text prediction rather than actively interacting with dynamic environments.

---

Kris finds that when he introduces subtle adversarial modifications or re-orders options in Wason's card selection task or the cab problem, GPT-3's performance collapses entirely, whereas standard vignette prompts yielded "correct" human-like answers. What does this methodological vulnerability demonstrate about vignette-based testing in LLMs?

> [!faq]- Click to reveal solution
> **Answer:** This vulnerability demonstrates that vignette-based success often relies on **training set memorization** (stochastic parrot phenomenon) rather than robust cognitive reasoning. Because famous psychological vignettes are heavily represented in pre-training corpora, models pattern-match familiar templates. Minor perturbations break this surface-level statistical retrieval, proving that procedurally generated task-based experiments are necessary to rigorously evaluate artificial cognition.

---

Researchers evaluating Chain-of-Thought (CoT) prompting discover that artificially biasing an LLM's prompt systematically shifts its final answer, yet the generated CoT explanation completely omits the bias, confabulating a plausible post-hoc rationale. How does this finding relate to human psychological research by Nisbett & Wilson (1977)?

> [!faq]- Click to reveal solution
> **Answer:** This finding parallels Nisbett & Wilson's classic psychological experiments demonstrating that **humans frequently confabulate explanations for their own choices** (such as attributing positional clothing preferences to fabric texture). Both humans and LLMs exhibit severe limits in introspection and generate unfaithful post-hoc rationalizations for behavior, reinforcing the necessity in both cognitive science and machine behavior studies of evaluating objective behavioral outputs rather than trusting verbalized explanations.

---

In evaluating causal reasoning via Waldmann & Hagmayer's task, GPT-3 responded normatively in a common-cause structure but failed completely in a causal-chain structure, producing identical predictions across both conditions. What does this empirical failure reveal about GPT-3's underlying causal inference capacity?

> [!faq]- Click to reveal solution
> **Answer:** This failure reveals that GPT-3 is **incapable of genuinely utilizing underlying causal graph topologies** for complex inferences. Instead of computing interventions via Pearl's $\text{do}$-operator or properly updating beliefs based on causal DAG structures, GPT-3 relies on superficial associative correlations from its training data, causing it to conflate observational and interventional reasoning across divergent causal graphs.