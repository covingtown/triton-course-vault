# COGS 150 — Lecture 07: Probing and Interpretability

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide investigates **mechanistic interpretability (MI)**—the emerging scientific discipline dedicated to reverse-engineering the internal components, representations, and circuits of Large Language Models (LLMs) like BERT and GPT-2. Moving beyond pure behavioral "LLM-ology," MI seeks to resolve the "black box" problem: the explanatory gap between knowing all model parameters (weights) and understanding how those parameters give rise to specific linguistic and cognitive behaviors. We examine four core methodological pillars: **Classifier Probes** (decoding information availability across layers via supervised classifiers), **Knockout / Ablation** (testing causal necessity by deleting or nullifying network components), **Activation Patching** (transferring internal activations between clean and corrupted minimal-pair runs to isolate causal circuits), and **Sparse Autoencoders (SAEs)** (resolving polysemanticity by projecting dense, overlapping representations into high-dimensional, sparse, orthogonal spaces). Grounded in Ben Bergen's lecture slides (Slides 1–74) and Sean Trott's (2024) mechanistic interpretability explainer, this guide provides rigorous theoretical breakdowns, comparative taxonomies, and active recall drills.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Part I: The "Black Box" Problem & Motivation for Mechanistic Interpretability
* **Behavioral vs. Internal Analysis:** Early LLM evaluation focused exclusively on behavioral output ("LLM-ology")—testing what models can and cannot do. However, behavior does not reveal *how* computations are executed, whether different layers perform distinct functions, or what specific operations attention heads perform `(Slides 7–10, Slides 1–3 Trott)`.
* **The Explanatory Gap:** Access to the complete set of trained parameters (weights) is necessary but **not sufficient** for understanding. Out of context, raw weight matrices do not reveal how numbers relate to behavior. This parallels cognitive neuroscience: knowing the exact position and connectivity of every neuron in the human brain is helpful, but understanding cognitive function requires probing neural activity during active tasks `(Slide 3 Trott)`.
* **Definition of Mechanistic Understanding:** True understanding requires knowing how a system behaves across different contexts and discovering the precise internal components and circuits that generate those behaviors. This is critical for predicting, aligning, and controlling models to prevent misaligned, deceptive, or biased outputs `(Slide 3 Trott)`.
* **Scientific Consensus vs. Industry Claims:** While some industry stakeholders (e.g., a16z statements to the UK House of Lords) have argued that recent advancements have "resolved" the black box nature of AI, prominent mechanistic interpretability researchers (e.g., Neel Nanda) maintain that this claim is "massively against the scientific consensus" `(Slide 4 Trott)`.

### Part II: The Mechanistic Interpretability Toolbox

#### Technique #1: Classifier Probes
* **Core Premise:** A classifier probe uses supervised machine learning to determine what information is available at specific hidden layers of a neural network `(Slides 14–16, Slide 8 Trott)`. Given input text and a supervised target label (e.g., part-of-speech, semantic role), a classifier (linear classifier, SVM, neural network) is trained on the vector representations extracted from layer $L_N$.
* **Cumulative Scoring & Center of Gravity:** Tenney et al. (2019) analyzed BERT using *cumulative scoring* (training classifiers on each layer plus all previous layers to measure marginal improvement) and *center of gravity* (calculating the average layer attended to or used via learned mixing weights $s^T$) across eight linguistic tasks `(Slides 18–24)`:
  * **Empirical Finding ("BERT Rediscovers the Classical NLP Pipeline"):** More syntactic tasks (e.g., Part-of-Speech [POS] labeling, constituent parsing) derive the largest benefit from early layers. More semantic tasks (e.g., coreference resolution, semantic role labeling) derive the largest benefit from middle and later layers `(Slides 28–32, Slide 10 Trott)`.
* **Fundamental Limitation (Correlation $\neq$ Causation):** Classifier probes establish that information is *extractable* at a given layer, but they do not prove the model *uses* that information causally. As Hewitt & Liang (2019) noted: when a probe achieves high accuracy, has the model encoded linguistic structure, or has the probe simply learned the task itself? This parallels fMRI in cognitive neuroscience, which measures correlations rather than causal roles `(Slide 33, Slide 10 Trott)`.

#### Technique #2: Knockout / Ablation
* **Core Premise:** Knockout (ablation) involves systematically "deleting" or neutralizing parts of a network (layers, neurons, or attention heads) to measure the impact on output performance and predictions `(Slides 35–37)`. This provides causal attribution, acting as the computational analog of surgical lesions, TMS, or optogenetics.
* **Ablation Methodologies & Limitations:**
  * **Zero Ablation:** Setting output or weights to zero. *Limitation:* May induce non-obvious artifacts or starvation in downstream neurons relying on baseline biases `(Slide 36)`.
  * **Mean Ablation:** Replacing activations with the population average across a dataset. *Limitation:* Can disrupt normal distributed representations `(Slide 36)`.
  * **Random Ablation:** Replacing activations with random noise `(Slide 36)`.
  * **Robustness & Redundancy:** Models trained with dropout learn to be robust to ablation. Furthermore, biological-like *redundancy* (e.g., "Backup Name Mover Heads" in GPT-2) can mask the necessity of specific circuits, making causal isolation difficult `(Slides 36, 47)`.
* **Case Study — Indirect Object Identification (IOI) in GPT-2 (Wang et al., 2022):**
  * *Stimulus paradigm:* "When Mary and John went to the store, Mary bought a bottle of milk and gave it to \_\_\_" (Correct prediction: John >99% of the time) `(Slides 38–41)`.
  * *Circuit Discovery:* Using mean ablation and double dissociation logic, researchers identified distinct circuits responsible for sub-tasks: (1) identifying names in the sentence, (2) removing duplicate names, and (3) outputting the remaining name `(Slides 42–46)`.
* **Induction Heads:** A specific two-head circuit mechanism whose function is to scan the preceding token sequence for previous instances of the current token ($A$), identify the subsequent token ($B$), and predict that the sequence completion will recur ($[A][B] \dots [A] \rightarrow [B]$). The first head acts as a "previous token head" copying information, while the second head uses that context to complete recurring patterns `(Slides 49–50)`.

#### Technique #3: Activation Patching
* **Core Premise:** Activation patching replaces internal activations generated by Input A ("clean run") with activations generated by Input B ("corrupted run") to test whether substituting specific components forces the model to adopt Input A's predictions `(Slides 56–60, Slides 11–12 Trott)`.
* **Methodological Protocol:**
  1. **Clean Run:** Execute model on Input A (e.g., "The Louvre is in \_\_\_" $\rightarrow$ Paris) and store all internal activations and output log ratios: $\log\left(\frac{P(\text{Paris})}{P(\text{Rome})}\right)$ `(Slide 59, Slide 12 Trott)`.
  2. **Corrupted Run:** Execute model on Input B (e.g., "The Coliseum is in \_\_\_" $\rightarrow$ Rome) and store baseline corrupted activations and negative log ratios `(Slide 59, Slide 12 Trott)`.
  3. **Corrupted-with-Restoration Run:** Systematically copy activations for a given token, layer, or attention head from the clean run into the corrupted run `(Slide 59, Slide 12 Trott)`.
  4. **Quantification:** Compare the resulting log ratios against the clean baseline (looking for restoration ratios approaching $1.0$) to isolate the precise components driving factual recall `(Slides 60–62, Slides 13–15 Trott)`.
* **Empirical Findings (Meng et al., 2022 — ROME):** Factual knowledge storage is localized. Mid-layer feedforward networks (MLPs) encode subject representations and produce outputs containing memorized relational info (e.g., Eiffel Tower $\rightarrow$ Paris), which is then copied to final-layer attention heads on the final token to generate predictions `(Slide 61)`.

#### Technique #4: Sparse Autoencoders (SAEs)
* **The Polysemanticity Problem:** Individual neurons in LLMs are frequently *polysemantic*—the same unit fires in response to completely unrelated concepts (e.g., cats, linen shirts, and Bayesian inference). This occurs because neural representations are distributed and models must compress more concepts than available neurons `(Slides 64, 16 Trott)`.
* **SAE Architecture & Mechanics:**
  * **Encoder/Decoder Structure:** Maps a dense, polysemantic neural representation into a higher-dimensional, sparse representational space, then decodes it back to ensure original information is preserved `(Slides 65–67, Slides 17–18 Trott)`.
  * **Sparsity Penalty ($L_1$ Regularization):** Enforces a strict activation "budget," ensuring that most neurons in the SAE space remain inactive (set to zero) for any given input, while high dimensionality allows feature vectors to remain orthogonal `(Slides 65–67, Slide 17 Trott)`.
  * **Reconstruction Loss:** Quantifies the error introduced by encoding and decoding, verifying that the SAE space faithfully approximates the original neural network `(Slide 18 Trott)`.
* **Feature Steering:** A gradient-based extension of activation patching where researchers artificially increase or decrease activation patterns corresponding to identified interpretable features (e.g., "Golden Gate Bridge" features in Claude 3 Sonnet), successfully altering model behavior and surfacing safety risks like deception or coding errors `(Slide 69, Slide 20 Trott)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Classifier Probe** | A supervised machine learning classifier trained on internal layer activations to determine if specific linguistic or semantic information is extractable at that layer `(Slides 14–16, Slide 8 Trott)`. |
| **Cumulative Scoring** | An evaluation method where a probe is trained on layer $L_N$ *plus* all preceding layers to quantify the marginal performance improvement contributed by each successive network layer `(Slide 18)`. |
| **Center of Gravity** | A metric utilizing learned mixing weights ($s^T$) to calculate the average layer attended to or utilized by a classifier probe across a given linguistic task `(Slide 24)`. |
| **Knockout (Ablation)** | A causal intervention technique involving the systematic deletion, zeroing, or mean-replacing of network parameters, layers, or attention heads to measure performance degradation `(Slides 35–36, Slide 11 Trott)`. |
| **Induction Head** | A two-head attention circuit that scans preceding token sequences for instances of current token $A$, locates subsequent token $B$, and executes pattern completion ($[A][B] \dots [A] \rightarrow [B]$) `(Slide 50)`. |
| **Activation Patching** | A causal attribution method where internal activations from a "clean run" (Input A) are copied into a "corrupted run" (Input B) to test whether localized components force Input A's predictions `(Slide 56, Slide 11 Trott)`. |
| **Minimal Pair** | Controlled experimental stimulus pairs differing by a single critical semantic or syntactic feature (e.g., "The Louvre is in Paris" vs. "The Coliseum is in Rome") used in activation patching `(Slide 57, Slide 11 Trott)`. |
| **Polysemanticity** | The phenomenon where a single neural unit responds to multiple distinct, unrelated semantic contexts or features due to distributed compression `(Slide 64, Slide 16 Trott)`. |
| **Sparse Autoencoder (SAE)** | An auxiliary neural network that projects dense, polysemantic representations into a high-dimensional, orthogonal space constrained by an $L_1$ sparsity penalty `(Slides 64–67, Slide 17 Trott)`. |
| **Reconstruction Loss** | A mathematical metric measuring the error generated when decoding an SAE's sparse representation back into the original neural network space `(Slide 18 Trott)`. |
| **Feature Steering** | An intervention technique that artificially amplifies or suppresses specific interpretable SAE feature activations to control generative outputs and test alignment risks `(Slide 69, Slide 20 Trott)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Input Text Corpus"] --> B["Transformer Encoder Blocks"]
    B --> C["Layer-by-Layer Residual Stream"]
    
    C --> D["Technique 1: Classifier Probes"]
    C --> E["Technique 2: Knockout / Ablation"]
    C --> F["Technique 3: Activation Patching"]
    C --> G["Technique 4: Sparse Autoencoders"]
    
    D -->|"Measure Information Availability"| D1["Cumulative Scoring & Center of Gravity"]
    E -->|"Test Causal Necessity"| E1["Zero, Mean, & Random Ablation"]
    F -->|"Isolate Causal Circuits"| F1["Clean vs Corrupted Minimal Pairs"]
    G -->|"Resolve Polysemanticity"| G1["L1 Sparsity Penalty & Orthogonal Projection"]
    
    D1 --> H["Mechanistic Interpretability Insights"]
    E1 --> H
    F1 --> H
    G1 --> H
```

---

## 4. Quantitative & Statistical Formalism

* **Log Ratio Metric for Minimal Pairs:**
  $$\text{LogRatio} = \log \left( \frac{P(\text{Target Token}_1)}{P(\text{Target Token}_2)} \right)$$
  *(Used in activation patching to quantify model preference between correct and incorrect completions across clean and corrupted runs `(Slide 11 Trott)`)*.

* **Restoration Ratio (Patching Efficiency):**
  $$\text{Restoration Efficiency} = \frac{\text{LogRatio}_{\text{Corrupted-with-Restoration}}}{\text{LogRatio}_{\text{Clean Run}}}$$
  *(Evaluates patching efficacy by measuring how closely the intervened corrupted run approximates the clean baseline log ratio ($1.0$) `(Slide 13 Trott)`)*.

* **Sparse Autoencoder Reconstruction Loss:**
  $$\mathcal{L}_{\text{reconstruction}} = \| x - \text{Decoder}(\text{SparseEncoder}(x)) \|^2 + \lambda \| \text{SparseEncoder}(x) \|_1$$
  *(Minimizes reconstruction error while penalizing non-zero activations via the $L_1$ regularization term $\lambda$ to enforce sparsity `(Slides 17–18 Trott)`)*.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Probing Limitations & Causal Inference
> A researcher trains a linear classifier probe on Layer 12 of a 24-layer transformer model using part-of-speech (POS) tags as supervision. The probe achieves 98% classification accuracy. The researcher concludes: *"Layer 12 explicitly computes and relies upon part-of-speech categories to generate next-token predictions."* Based on methodological critiques in mechanistic interpretability (e.g., Hewitt & Liang 2019; Bergen 2024), why is this conclusion invalid?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The conclusion is invalid because **correlation does not entail a causal or functional role**. A high probe accuracy only demonstrates that POS information is *extractable* from the vector representations at Layer 12 by an external supervised classifier. It does not prove that the transformer model itself computes, reads, or utilizes that information to perform its predictive task. Probing shares the exact inferential limitation of fMRI in cognitive neuroscience: observing neural activation or decoding information from a region/layer does not establish that the component is necessary for the task, nor does it define its causal mechanism. To establish causality, the researcher must follow up with causal intervention techniques like knockout or activation patching.

---

> [!question] Drill 2: Activation Patching Experimental Logic
> In an activation patching experiment investigating factual knowledge recall (Meng et al., 2022), a researcher runs a clean prompt ("The Louvre is in Paris") and a corrupted prompt ("The Coliseum is in Paris"). They substitute hidden state activations from the clean run into the corrupted run at various layers and token positions. If patching the representation at the preposition token ("in") in Layer 16 restores the model's output probability for "Paris" to match the clean baseline, what does this mechanically indicate?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Mechanically, this indicates that **relational factual knowledge (mapping subjects to locations) is stored and routed through specific mid-layer token representations at the preposition position**. Activation patching works by "tricking" the model: copying the clean activation into the corrupted run forces the network to behave as if it processed the clean prompt. A successful restoration at Layer 16's preposition token proves that this specific layer and token position are causally necessary for transmitting the relational association ("Eiffel Tower / Louvre" $\rightarrow$ "Paris") to the final prediction head.

---

> [!question] Drill 3: Sparse Autoencoders & Polysemanticity
> Why do individual neurons in standard transformer models typically exhibit *polysemanticity* (firing for completely unrelated concepts like cats, linen shirts, and Bayesian inference), and how do Sparse Autoencoders (SAEs) resolve this measurement challenge?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Polysemanticity occurs because transformer representations are highly distributed, and models must compress and represent vastly more concepts and feature combinations than they have available neurons. This makes individual neurons uninterpretable. Sparse Autoencoders (SAEs) resolve this by projecting dense, overlapping neural activations into a **high-dimensional, sparse representational space** constrained by an $L_1$ sparsity penalty. The sparsity penalty forces most units to remain inactive for any given input, while high dimensionality allows feature vectors to become orthogonal. This transforms polysemantic features into *monosemantic* features (where individual units respond to single, interpretable concepts like Hebrew script or the Golden Gate Bridge), verified via low reconstruction loss.