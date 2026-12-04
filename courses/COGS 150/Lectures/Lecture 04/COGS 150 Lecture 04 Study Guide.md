# COGS 150 — Lecture 04: Pre- and Post-Training

> [!abstract] Executive Summary & Scope
> This lecture and associated reading explore the complete lifecycle of Large Language Models (LLMs) beyond raw pre-training, focusing on **post-training paradigms** (Instruction Tuning, Preference Alignment, and Test-Time Compute). While base models achieve broad distributional understanding via next-token prediction over massive corpora, they are fundamentally misaligned: they act as "glorified auto-completes," struggle to follow explicit instructions, hallucinate, and generate toxic or unsafe text. To bridge this gap, post-training applies three successive interventions:
> 1. **Instruction Tuning (Supervised Fine-Tuning / SFT):** Retraining base models on diverse natural language instructions and demonstrations to induce meta-learning and general instruction-following.
> 2. **Preference Alignment:** Utilizing Reinforcement Learning from Human Feedback (RLHF), Direct Preference Optimization (DPO), and Reinforcement Learning from AI Feedback (RLAIF / Constitutional AI) to align model outputs with human values (helpfulness, honesty, harmlessness) via the Bradley-Terry preference model and KL-divergence penalties.
> 3. **Test-Time Compute:** Eliciting multi-step reasoning during inference via Chain-of-Thought (CoT) prompting.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### A. Transformer Architecture Review & Positional Mechanisms
- **Core Architecture Components:** Transformers rely on multi-head self-attention, fixed context windows, feed-forward layers, and positional embeddings `(Slides 3–5)`.
- **Multi-Head Attention Mechanics:** Each transformer layer contains multiple attention "heads," each parameterized by independent learnable weight matrices for generating queries ($Q$), keys ($K$), and values ($V$) `(Slide 4)`. Probing and mechanistic interpretability research demonstrates that individual heads specialize in tracking distinct linguistic phenomena (e.g., syntactic dependencies, proper names, or events) `(Slide 4)`.
- **Positional Embeddings:** Because self-attention is permutation-invariant regarding token order, positional embeddings are combined (added) with input word embeddings to encode sequential position `(Slides 6–7)`. These positional vectors begin as random representations for positions $1, 2, 3, \dots$ and are learned during training `(Slides 6–7)`.

### B. Pre-Training Foundations & Limitations
- **Self-Supervised Pre-Training:** Large language models are initially trained on massive, broad corpora using an unsupervised next-token prediction objective (`(Slide 13)`, Jurafsky & Martin Ch 9). Pre-training builds broad-based language understanding without a specific task goal `(Slide 13)`.
- **Tokenization:** Models process subword units derived via algorithms such as **Byte-Pair Encoding (BPE)** `(Slides 15–16)`. BPE iteratively merges the most frequent symbol pairs starting from single characters (augmented with special end-of-word markers like `__`) until a target vocabulary size is reached `(Slide 16)`. Multilingual models require larger shared vocabularies `(Slide 18)`.
- **Scaling Laws:** Model performance (measured by cross-entropy loss) improves predictably as a power-law function of compute, model parameter size, and training dataset scale `(Slide 19)`.
- **Limits of Pre-Training:** Pre-trained base models suffer from severe misalignment:
  - They lack task-specific knowledge (e.g., summarization, dialogue, classification) `(Slide 20)`.
  - They act as advanced auto-completes, failing to recognize user intent (e.g., treating an instruction to translate as a prompt for textual continuation) `(Jurafsky & Martin Ch 9, Slide 1)`.
  - They exhibit safety hazards: generating hallucinations, toxic speech, hate speech, reinforcing demographic stereotypes, and leaking private data `(Slide 20, Jurafsky & Martin Ch 9 Slide 1)`.

### C. Post-Training Phase 1: Instruction Tuning (SFT)
- **Definition & Objective:** Instruction tuning (Supervised Fine-Tuning or SFT) adapts a pre-trained base model by continuing training on a curated dataset of natural language instructions paired with ground-truth responses `(Slides 22–30, Jurafsky & Martin Ch 9.1)`. 
- **Meta-Learning:** Beyond learning specific tasks in the training set, instruction tuning induces *meta-learning*, enhancing the model's generalized capacity to follow unseen instructions `(Jurafsky & Martin Ch 9.1)`.
- **Training Mechanics:** Unlike unsupervised pre-training, SFT uses supervised objectives (cross-entropy loss over target response tokens). While all model weights or specific layer weights (e.g., later layers) can be unfreezed `(Slides 26–27)`, SFT is computationally modest compared to pre-training, requiring only a few epochs over thousands to millions of examples `(Jurafsky & Martin Ch 9.1)`.
- **Dataset Construction Methodologies:**
  1. *Direct Human Authoring:* Volunteers write prompts and responses (e.g., the multilingual Aya dataset containing 503M instructions across 114 languages) `(Jurafsky & Martin Ch 9.1)`.
  2. *Task Repurposing:* Automatically converting existing supervised NLP datasets (e.g., SQuAD Q&A, sentiment analysis) into prompt-response pairs using uniform templates `(Jurafsky & Martin Ch 9.1)`.
  3. *Crowdworker Guideline Repurposing:* Converting human annotation guidelines (step-by-step instructions, constraints, and exemplars) directly into prompts for LLM data generation `(Jurafsky & Martin Ch 9.1)`.
  4. *Synthetic Data Generation & Safety Injection:* Using LLMs to generate paraphrased adversarial prompts and safe refusal responses (e.g., embedding 500 safety instructions to drastically reduce model harmfulness) `(Jurafsky & Martin Ch 9.1)`.
- **Evaluation Protocols:** To assess true generalization to novel tasks, evaluation employs a **leave-one-out approach at the task-cluster level** (e.g., removing all sentiment analysis datasets from training when evaluating on sentiment) to prevent dataset overlap contamination `(Jurafsky & Martin Ch 9.1)`.

### D. Post-Training Phase 2: Preference Alignment
- **Motivation:** Even after instruction tuning, models may remain unhelpful, hallucinatory, or unsafe. Preference alignment aligns models with human values (Helpfulness, Honesty, Harmlessness — the "HH" criteria) using preference judgments rather than direct demonstration `(Slides 41–45, Jurafsky & Martin Ch 9.2)`.
- **Preference Data Formulation:** Training data consists of a prompt $x$ paired with alternative outputs sampled from the model, denoted as $(o_i \succ o_j \mid x)$ indicating output $o_i$ is preferred over $o_j$ `(Jurafsky & Martin Ch 9.2)`. Data sources include direct human annotations (pairwise comparisons or rankings of $N$ outputs yielding $\frac{N(N-1)}{2}$ pairs), implicit web preferences (Reddit upvotes, StackExchange scores), and AI-generated preferences (e.g., GPT-4 ranking outputs in UltraFeedback) `(Jurafsky & Martin Ch 9.2)`.
- **The Bradley-Terry Probabilistic Model:** Preferences are modeled by assuming latent scalar reward scores $z \in \mathbb{R}$ for each output. The probability that output $o_i$ is preferred over $o_j$ given prompt $x$ is defined as the logistic sigmoid of the reward difference `(Jurafsky & Martin Ch 9.2)`:
  $$P(o_i \succ o_j \mid x) = \sigma(z_i - z_j) = \frac{1}{1 + e^{-(z_i - z_j)}}$$
- **Reward Model Training:** A reward model $r(x, o)$ is initialized from a pre-trained LLM by replacing the language modeling head with a single dense linear layer that outputs a scalar score `(Jurafsky & Martin Ch 9.3, Figure 9.7)`. The reward model is trained via gradient descent to minimize binary cross-entropy loss over preferred ($o_w$) and dispreferred ($o_l$) pairs `(Jurafsky & Martin Ch 9.3)`:
  $$\mathcal{L}_{CE} = -\mathbb{E}_{(x, o_w, o_l) \sim \mathcal{D}} [\log \sigma(r(x, o_w) - r(x, o_l))]$$

### E. Optimization Frameworks: PPO vs. DPO
- **Reinforcement Learning Framework for LLMs:** In RL alignment, actions correspond to token generation steps, states correspond to current decoding context histories, policies ($\pi_\theta$) correspond to the LLM, and rewards are computed via the learned reward model `(Jurafsky & Martin Ch 9.3)`.
- **KL Divergence Regularization:** To prevent the model from exploiting the reward model and catastrophic forgetting of pre-trained linguistic competence, a Kullback-Leibler (KL) divergence penalty is added to the objective to penalize divergence from the initial reference policy ($\pi_{\text{ref}}$) `(Jurafsky & Martin Ch 9.3)`:
  $$\pi^* = \arg\max_{\pi_\theta} \mathbb{E}_{x \sim \mathcal{D}, o \sim \pi_\theta(o \mid x)} \left[ r(x, o) - \beta D_{KL}[\pi_\theta(o \mid x) \parallel \pi_{\text{ref}}(o \mid x)] \right]$$
- **Reinforcement Learning from Human Feedback (RLHF / PPO):** Explicitly trains a reward model, samples outputs online during training, and updates policy weights using algorithms like Proximal Policy Optimization (PPO) `(Slides 45, Jurafsky & Martin Ch 9.3)`. Requires maintaining up to 4 models simultaneously (Policy, Reference Policy, Reward Model, Value Function).
- **Direct Preference Optimization (DPO):** Derives an analytical closed-form solution expressing the reward function directly in terms of the policy and reference model, eliminating the need to train an explicit reward model or perform online sampling `(Jurafsky & Martin Ch 9.3)`:
  $$\mathcal{L}_{DPO}(\pi_\theta) = -\mathbb{E}_{(x, o_w, o_l) \sim \mathcal{D}} \left[ \log \sigma \left( \beta \log \frac{\pi_\theta(o_w \mid x)}{\pi_{\text{ref}}(o_w \mid x)} - \beta \log \frac{\pi_\theta(o_l \mid x)}{\pi_{\text{ref}}(o_l \mid x)} \right) \right]$$
  *Advantages of DPO:* No separate reward model training, no online sampling overhead, and only requires maintaining 2 models during training (Policy and Reference) `(Jurafsky & Martin Ch 9.3)`.

### F. Reinforcement Learning from AI Feedback (RLAIF) & Constitutional AI
- **RLAIF Rationale:** Human feedback is expensive, slow, and susceptible to human biases `(Slides 57, 74)`. RLAIF substitutes human annotators with AI feedback systems `(Slide 57)`.
- **Constitutional AI (Anthropic):** A two-stage RLAIF methodology `(Slides 58–68)`:
  1. *Stage 1 (Self-Critique & Supervised Learning):* The model generates responses to adversarial prompts, critiques its own responses against explicit constitutional principles (e.g., harmlessness, helpfulness), revises the response, and undergoes supervised fine-tuning on the revised data `(Slides 60–64)`.
  2. *Stage 2 (Reinforcement Learning from AI Feedback):* The constitutional AI model generates preference pairs on broader prompts, scores them to train a preference reward model, and executes reinforcement learning (RLAIF) using that reward model `(Slides 65–68)`.
- **Reinforcement Learning with Verifiable Rewards (RLVR):** For domains with objective verification (coding, math, logic), automated verification replaces human/AI reward models, enabling scalable reasoning improvements `(Slide 75)`.

### G. Test-Time Compute & Chain-of-Thought Prompting
- **Test-Time Compute:** Computational steps performed during inference after pre-training and post-training are complete `(Jurafsky & Martin Ch 9.4)`.
- **Chain-of-Thought (CoT) Prompting:** Augments few-shot demonstrations with step-by-step intermediate reasoning text (e.g., `"Let's think step by step"`) `(Slide 78, Jurafsky & Martin Ch 9.4)`. This unlocks multi-step reasoning capabilities on complex math word problems and temporal sequencing tasks, yielding double-digit performance gains across major model families `(Jurafsky & Martin Ch 9.4, Figures 9.10–9.11)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Multi-Head Self-Attention** | A transformer architectural mechanism where each layer contains multiple parallel attention "heads," each parameterized by independent learnable weight matrices for queries, keys, and values. Empirically, individual heads specialize in tracking distinct linguistic dependencies such as syntax, proper names, or events `(Slide 4)`. |
| **Positional Embeddings** | Vector representations added to input word embeddings to provide sequential order information to permutation-invariant self-attention mechanisms. They begin as random vectors assigned to sequence positions ($1, 2, 3, \dots$) and are optimized during training `(Slides 6–7)`. |
| **Byte-Pair Encoding (BPE)** | A subword tokenization algorithm that iteratively merges the most frequent symbol pairs starting from single characters (with special end-of-word tokens `__`) until a target vocabulary size is reached, balancing vocabulary size and generalization `(Slide 16)`. |
| **Supervised Fine-Tuning (SFT) / Instruction Tuning** | A post-training phase where a pre-trained base model is trained via cross-entropy loss on a curated dataset of natural language instructions and corresponding supervised responses, inducing meta-learning for general instruction following `(Slides 22–30, Jurafsky & Martin Ch 9.1)`. |
| **Bradley-Terry Model** | A probabilistic model defining the preference probability between two outputs $o_i$ and $o_j$ as the logistic sigmoid of the difference between their latent scalar reward scores: $P(o_i \succ o_j \mid x) = \sigma(z_i - z_j)$ `(Jurafsky & Martin Ch 9.2)`. |
| **Reward Model** | A scalar regression model initialized from a pre-trained LLM by replacing the language modeling head with a dense linear layer, trained via binary cross-entropy loss on preference pairs to score prompt-output pairs `(Jurafsky & Martin Ch 9.3)`. |
| **KL Divergence Regularization ($D_{KL}$)** | A penalty term measuring the distance between probability distributions of the trained policy ($\pi_\theta$) and the reference policy ($\pi_{\text{ref}}$). Added to reward maximization objectives to prevent catastrophic forgetting and deviation from pre-trained competence `(Jurafsky & Martin Ch 9.3)`. |
| **Direct Preference Optimization (DPO)** | An alignment algorithm that optimizes policy LLMs directly on preference data using a binary cross-entropy classification loss derived from a closed-form reparameterization of the Bradley-Terry model, eliminating explicit reward model training and online sampling `(Jurafsky & Martin Ch 9.3)`. |
| **Constitutional AI** | An RLAIF framework where an LLM critiques and revises its own outputs against a human-written "constitution" of behavioral principles (Stage 1), followed by preference model training and RL optimization (Stage 2) to ensure helpfulness and harmlessness `(Slides 58–68)`. |
| **Chain-of-Thought (CoT) Prompting** | A test-time compute prompting technique where few-shot exemplars are augmented with intermediate natural language reasoning steps, eliciting multi-step logical, mathematical, and temporal deduction from language models `(Slide 78, Jurafsky & Martin Ch 9.4)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Pre-Trained Base LLM"] -->|"Massive Unsupervised Corpus & Next-Token Prediction"| B["Base Model (Misaligned / Hallucinations / Auto-Complete)"]
    B -->|"Stage 1: Supervised Fine-Tuning (SFT / Instruction Tuning)"| C["Instruction-Tuned Model"]
    C -->|"Stage 2: Preference Alignment (RLHF / DPO / RLAIF)"| D["Preference-Aligned Assistant"]
    D -->|"Stage 3: Test-Time Compute (Chain-of-Thought Prompting)"| E["Reasoning-Optimized Output"]

    subgraph "Preference Alignment Mechanisms"
        F["Human / AI Preference Data"] --> G["Bradley-Terry Probability Model"]
        G --> H["Reward Model Training (CE Loss)"]
        H --> I["PPO (Online RL + KL Penalty)"]
        G --> J["DPO (Direct Policy Optimization via Reparameterization)"]
    end

    C -.->|"Inputs to Alignment"| F
```

---

## 4. Quantitative & Statistical Formalism

### 1. Bradley-Terry Preference Probability
The probability that output $o_i$ is preferred over $o_j$ given prompt $x$ under latent reward scores $z_i = r(x, o_i)$ and $z_j = r(x, o_j)$:
$$P(o_i \succ o_j \mid x) = \frac{1}{1 + e^{-(z_i - z_j)}} = \sigma(z_i - z_j)$$

### 2. Reward Model Binary Cross-Entropy Loss
The loss function minimized via gradient descent to train a reward model over dataset $\mathcal{D}$ containing preferred winners $o_w$ and dispreferred losers $o_l$:
$$\mathcal{L}_{CE} = -\mathbb{E}_{(x, o_w, o_l) \sim \mathcal{D}} \left[ \log \sigma(r(x, o_w) - r(x, o_l)) \right]$$

### 3. KL-Constrained Reward Maximization Objective
The reinforcement learning optimization target balancing reward maximization with distributional proximity to the reference policy $\pi_{\text{ref}}$ via KL divergence:
$$\pi^* = \arg\max_{\pi_\theta} \mathbb{E}_{x \sim \mathcal{D}, o \sim \pi_\theta(o \mid x)} \left[ r(x, o) - \beta D_{KL}[\pi_\theta(o \mid x) \parallel \pi_{\text{ref}}(o \mid x)] \right]$$
Where KL divergence for LLM policies is defined as:
$$D_{KL}[\pi_\theta(o \mid x) \parallel \pi_{\text{ref}}(o \mid x)] = \log \frac{\pi_\theta(o \mid x)}{\pi_{\text{ref}}(o \mid x)}$$

### 4. Direct Preference Optimization (DPO) Loss Function
The closed-form loss function optimizing policy parameters $\theta$ directly from preference pairs without an explicit reward model:
$$\mathcal{L}_{DPO}(\pi_\theta) = -\mathbb{E}_{(x, o_w, o_l) \sim \mathcal{D}} \left[ \log \sigma \left( \beta \log \frac{\pi_\theta(o_w \mid x)}{\pi_{\text{ref}}(o_w \mid x)} - \beta \log \frac{\pi_\theta(o_l \mid x)}{\pi_{\text{ref}}(o_l \mid x)} \right) \right]$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Instruction Tuning vs. Pre-Training Objectives
> A research team takes a base LLM pre-trained on 10 trillion tokens of web text and continues training it exclusively on a dataset of 50,000 human-written instructions and corresponding answers using cross-entropy loss. What term describes this phase, and what is its primary cognitive/computational benefit over pre-training?
>
> > [!faq]- Click to reveal solution
> > **Answer:** This phase is called **Instruction Tuning** (or Supervised Fine-Tuning / SFT). Its primary benefit is that it bridges the gap between raw next-token prediction ("auto-complete") and user intent, teaching the model to follow natural language instructions. Furthermore, it engages in **meta-learning**, substantially improving the model's generalized capability to successfully execute novel, unseen instructions without explicit few-shot exemplars.

---

> [!question] Drill 2: Mathematical Formulation of Bradley-Terry Preferences
> In preference alignment, suppose a reward model assigns a scalar score of $z_i = 3.5$ to output $o_i$ and $z_j = 1.5$ to output $o_j$ for a given prompt $x$. Calculate the Bradley-Terry probability $P(o_i \succ o_j \mid x)$. Explain how this probability changes if the score difference $(z_i - z_j)$ approaches zero.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. Compute the score difference: $\Delta = z_i - z_j = 3.5 - 1.5 = 2.0$.
> > 2. Apply the logistic sigmoid function:
> >    $$P(o_i \succ o_j \mid x) = \sigma(2.0) = \frac{1}{1 + e^{-2.0}} \approx \frac{1}{1 + 0.1353} \approx 0.8808$$
> > 3. **Behavior near zero:** As the score difference $(z_i - z_j)$ approaches $0$ (indicating the model finds both outputs equally good or bad), the sigmoid argument approaches $0$, yielding $P = \sigma(0) = \frac{1}{1 + 1} = 0.5$. This correctly reflects complete uncertainty or lack of preference between the two items.

---

> [!question] Drill 3: DPO vs. PPO Architectural Trade-offs
> Compare Direct Preference Optimization (DPO) and Reinforcement Learning with Human Feedback (RLHF via PPO) regarding computational overhead and model requirements during training. Why is DPO often preferred in resource-constrained academic settings?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > - **PPO (RLHF):** Requires training and maintaining up to **four models simultaneously** during training: the active policy ($\pi_\theta$), the reference policy ($\pi_{\text{ref}}$), an explicit reward model $r(x,o)$, and a value function. It also requires computationally expensive online generation and sampling from the policy during training updates.
> > - **DPO:** Eliminates explicit reward model training and online sampling entirely. It trains the policy directly via supervised binary cross-entropy loss using static preference data and only requires maintaining **two models** (the updated policy $\pi_\theta$ and the frozen reference model $\pi_{\text{ref}}$). 
> > - **Why DPO is preferred:** It drastically reduces memory overhead, eliminates instability associated with online RL actor-critic training loops, and matches or exceeds PPO performance with standard gradient descent.

---

> [!question] Drill 4: Constitutional AI Stages
> Describe the two distinct stages of Constitutional AI (RLAIF) developed by Anthropic. What specific limitation of traditional RLHF does this two-stage process solve?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > - **Stage 1 (Self-Critique & Supervised Fine-Tuning):** The LLM generates responses to adversarial prompts, critiques its own output against a human-written "constitution" of behavioral rules (e.g., harmlessness, helpfulness), revises the response accordingly, and undergoes supervised fine-tuning on the self-revised safe data.
> > - **Stage 2 (RLAIF):** The constitutional model generates preference pairs, scores them to train an AI preference reward model, and executes reinforcement learning (RLAIF) using that automated reward signal.
> > - **Problem Solved:** Traditional RLHF relies heavily on human annotator judgments, which are expensive, time-consuming, scale poorly, and can inadvertently embed human annotator biases or compromise safety. Constitutional AI replaces human feedback loops with scalable, consistent AI-generated feedback governed by explicit constitutional principles.

---

> [!question] Drill 5: Test-Time Compute & Chain-of-Thought Mechanics
> A language model fails to solve a complex multi-step math word problem when prompted with standard few-shot answering. However, when augmented with Chain-of-Thought (CoT) prompting (`"Let's think step by step"`), its accuracy increases dramatically. Does CoT prompting involve updating the model's underlying parameter weights during inference? Explain the cognitive intuition behind why CoT succeeds.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > - **Weight Updates:** No. CoT prompting is an instance of **test-time compute** / in-context learning. It does **not** involve gradient updates or modifying any underlying model parameter weights. The instructions and reasoning steps are provided entirely within the prompt context window.
> > - **Cognitive Intuition:** Complex multi-step reasoning tasks exceed the capacity of single-step autoregressive generation. By forcing the model to generate intermediate natural language reasoning steps, CoT breaks down the problem into smaller computational sub-tasks. This mimics human problem-solving, leverages intermediate tokens as a working memory scratchpad, and guides the autoregressive generation trajectory toward the correct final answer.