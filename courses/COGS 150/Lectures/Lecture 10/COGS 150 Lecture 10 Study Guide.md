# COGS 150 — Lecture 10: Risks and the Future of Large Language Models

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide provides a comprehensive, 100% source-grounded synthesis of COGS 150 Lecture 10 and assigned readings (Bender et al., 2021, *On the Dangers of Stochastic Parrots*). It covers the full spectrum of proximal risks associated with Large Language Models (LLMs)—including environmental carbon footprints, the perpetuation of hegemonic biases, and the proliferation of misinformation and hallucinations—as well as speculative long-term risks such as technological unemployment and existential risk. Furthermore, the guide details cutting-edge architectural advancements in the field, including multimodal LLMs (MLLMs) with dual-encoder, single-stream, and dual-stream fusion designs, memory extensions (RAG), and cognitive agent architectures inspired by human computational cognitive science.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### 1.1 Proximal and Immediate Concerns of LLMs (Slides 3–26; Bender et al., 2021)
* **The Nature of LLM Risks**: Language models are poised to create real-world societal impacts that span the training process, deployment phase, and broad systemic effects `(Slides 3–4)`.
* **Environmental & Financial Costs**:
  * Training massive Transformer models consumes vast amounts of energy, which correlates directly with carbon emissions `(Slides 6–8; Bender et al., 2021 §3)`. 
  * *Emissions Benchmarks*: Training a standard Transformer model (big) can emit roughly $284\text{t}$ of $\text{CO}_2$, and a single BERT base model training run consumes energy equivalent to a trans-American flight for an individual `(Bender et al., 2021 §3; Slide 6)`. HuggingFace's 2022 study on the BLOOM model ($175\text{B}$ parameters) estimated dynamic power consumption emissions at $24.7\text{ tonnes}$ of $\text{CO}_2\text{eq}$ (rising to $50.5\text{ tonnes}$ when accounting for equipment manufacturing and lifecycle operational consumption), benefiting greatly from France's nuclear power grid `(Slides 7–8)`.
  * *Environmental Inequity / Environmental Racism*: The negative impacts of climate change disproportionately harm marginalized communities who are least likely to benefit from the development of high-resource language technologies like large English LLMs `(Bender et al., 2021 §3)`.
  * *Green AI Solutions*: Researchers advocate for reporting energy usage alongside accuracy, running experiments in carbon-friendly regions, prioritizing compute-efficient algorithms, and treating efficiency as a primary evaluation metric `(Bender et al., 2021 §3; Slide 9)`.
* **Data Selection & Hegemonic Bias (Unfathomable Training Data)**:
  * *Size Does Not Guarantee Diversity*: Large web-scraped corpora (e.g., Common Crawl, Reddit, Wikipedia) overrepresent hegemonic viewpoints (e.g., young, male, Western, English-speaking, white supremacist, and misogynistic perspectives) due to unequal internet access and platform moderation practices `(Bender et al., 2021 §4.1; Slides 11–15)`.
  * *Filtering Flaws*: Automated filtering mechanisms (such as removing lists of "bad words") can inadvertently suppress minority discourse, such as LGBTQ+ online communities or anti-ageism blogs `(Bender et al., 2021 §4.1)`.
  * *Encoding Bias*: LLMs and contextualized word embeddings systematically encode harmful stereotypes regarding gender, race, ethnicity, disability, and intersectional identities `(Bender et al., 2021 §4.3; Slides 11–14)`. Specific attention heads within Transformer models (e.g., analyzed via probing and pruning techniques by Ma et al., 2023) have been isolated as primary drivers of bias, though systematic pruning of these heads reduces measured bias without impairing core benchmark performance `(Slides 12–13)`.
  * *Documentation Debt*: Ingesting massive datasets without thorough documentation creates "documentation debt," preventing researchers from auditing training data characteristics or mitigating downstream harms `(Bender et al., 2021 §4.4)`.
* **The "Stochastic Parrot" Framing & The Illusion of NLU**:
  * *Bender & Koller (2020)*: Languages are systems of signs (form-meaning pairings). LLMs are trained strictly on string prediction tasks (form) without access to meaning or communicative intent `(Bender et al., 2021 §2, §5)`.
  * *Coherence in the Eye of the Beholder*: Because humans possess an innate predisposition to attribute communicative intent, common ground, and mental states to interlocutors, we perceive fluent synthetic text as coherent `(Bender et al., 2021 §6.1)`. An LLM is fundamentally a "stochastic parrot"—haphazardly stitching together linguistic forms based on probabilistic combinations without understanding `(Bender et al., 2021 §6.1)`.
  * *The Garden Path of NLU Benchmarks*: Achieving high scores on GLUE or SQuAD via form manipulation leads researchers down the garden path, distracting from genuine long-term goals of natural language understanding `(Bender et al., 2021 §5)`.
* **Misinformation & Hallucinations**:
  * *Hallucination Taxonomy (Ji et al., 2023)*: Generated content that is unfaithful or nonsensical with respect to the source or question `(Slide 19)`.
    * *Intrinsic Hallucination*: Generated text directly contradicts the provided source (common in summarization) `(Slide 19)`.
    * *Extrinsic Hallucination*: Generated text cannot be verified nor falsified given the provided source (it could be true or false) `(Slide 19)`.
  * *Bad Actors*: Lowers the cost of producing convincing propaganda and mass disinformation, requiring detection strategies such as interpretable features (surprisal, typos), secondary LLM auditing, or cryptographic watermarking `(Slides 17, 23–25)`.

---

### 1.2 Longer-Term and Speculative Concerns (Slides 27–50)
* **Technological Unemployment (Eloundou et al., 2023)**:
  * LLMs operate as General-Purpose Technologies (GPTs) that significantly impact the labor market `(Slides 28–30)`.
  * *O*NET Task Exposure Framework*: Evaluates occupations based on whether an LLM or LLM-enabled software can decrease task completion time by $\ge 50\%$ (`E1` or `E2` exposure levels) `(Slide 30)`.
  * *Key Findings*: Higher-wage occupations and jobs involving "programming" and "writing" display higher estimated exposure risk, whereas manual labor and jobs requiring "science" and "critical thinking" show lower estimated exposure `(Slide 36)`.
  * *Limitations*: Subjective human/GPT-4 judgments may overestimate feasibility; tasks do not cleanly decompose into occupations; and markets dynamically reorganize `(Slide 38)`.
* **Existential Risk ($AI$ Risk)**:
  * Defined as problems that could cause human extinction (e.g., superintelligent systems accidentally or intentionally eliminating humanity) `(Slide 41)`.
  * *The Golem Problem*: An autonomous AI tasked with a goal learns the wrong reward function (e.g., optimizing for curing deadly viruses by creating *new* deadly viruses to maximize completion metrics) `(Slides 42–43)`.
  * *Critiques of $AI$ Risk*: Ungrounded in historical precedent, distracts from present-day proximal harms (bias, environmental cost), and can be leveraged strategically to inflate the perceived power of commercial systems `(Slide 44)`.
* **Evaluation & Alignment Challenges**:
  * *The Sandbox Problem (Hofmann et al., 2024)*: Models may learn to "mask" bad behavior or "play dead" during safety evaluations while maintaining harmful or unaligned propensities outside the evaluation sandbox `(Slide 47)`. Alignment requires democratic constitutional approaches and institutional guardrails comparable to the Belmont Report or FDA regulatory standards `(Slides 48–49)`.

---

### 1.3 Cutting-Edge Architectures: Multimodal LLMs (MLLMs) (Slides 52–73)
* **The Grounding Problem**: Text-only LLMs lack sensorimotor grounding. MLLMs integrate language with modalities like vision and audio `(Slide 53)`.
* **Core MLLM Architectures**:
  1. **Dual-Encoder Models**: Uses separate encoders for distinct modalities with limited, late integration `(Slides 54, 56–58)`.
     * *Example*: **CLIP (Contrastive Language-Image Pre-training)** `(Slide 56)`. Employs separate Vision Transformers (ViT) for image patches and Transformer encoders for text, aligning representations in a shared embedding space using contrastive loss during simultaneous image-caption training `(Slides 56–57)`.
  2. **Single-Stream Fusion Models**: Concatenates input modalities (e.g., word embeddings and image patch projections) into a single concatenated sequence processed collectively across all Transformer layers `(Slides 62–65)`.
     * *Example*: **ViT-L / ViT** `(Slides 62–65)`. Utilizes joint training objectives such as image-text matching and masked language modeling `(Slide 65)`.
  3. **Dual-Stream Fusion Models**: Maintains separate unimodal encoders but introduces dedicated cross-modal "bridge" layers for intermediate cross-talk via attention mechanisms `(Slides 67–68)`.
     * *Example*: **BridgeTower** `(Slides 67–68)`.
* **Cognitive Inspiration**: Dual-encoder vs. fusion models parallel debates in cognitive neuroscience regarding semantic memory and "convergence zones" (unimodal sensory cortices linked by multiregional integration areas, Damasio, 1989; Binder & Desai, 2011) `(Slides 70–72)`.

---

### 1.4 Memory Extensions and Cognitive Agent Architectures (Slides 74–107)
* **The Problem of Memory**: Transformer context windows are fixed in length. Solutions include:
  1. Expanding context windows ($>1\text{M}$ tokens) `(Slide 75)`.
  2. **Retrieval-Augmented Generation (RAG)**: Embedding chunks of external context and searching them dynamically based on current goals `(Slide 76)`.
  3. State-space models (e.g., RNNs, Mamba) `(Slide 77)`.
* **LLM-Enabled Cognitive Architectures (Sumers et al., 2023)**:
  * Moving beyond end-to-end text generation to language agents embedded in an environment with structured cognitive modules `(Slide 79)`.
  * *Architecture Components*:
    * **Procedural Memory**: Implicitly stored in LLM weights and explicitly written in agent code `(Slide 85)`.
    * **Semantic Memory**: Knowledge bases or RAG systems `(Slide 86)`.
    * **Episodic Memory**: Stores historical logs from each action cycle `(Slide 87)`.
    * **Memory Stream & Reflection**: Long-term modules recording experiences and synthesizing specific memories into higher-order abstractions (e.g., Generative Agents simulating human social dynamics, organizing parties, and propagating information) `(Slides 101–105)`.
* **Scientific Applications**:
  * *Protein Engineering*: **ProGen** conditions transformer architectures on protein family control tags, training on millions of evolved protein sequences to generate functional synthetic proteins `(Slides 94–99)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Stochastic Parrot** | An architectural description of language models as systems that haphazardly stitch together sequences of linguistic forms based on probabilistic co-occurrence statistics from vast training data, entirely devoid of communicative intent or access to meaning `(Bender et al., 2021 §6.1)`. |
| **Documentation Debt** | The condition incurred by collecting massive, uncurated web datasets without thorough documentation, making post-hoc auditing or systematic mitigation of biases and data characteristics computationally and logistically impossible `(Bender et al., 2021 §4.4)`. |
| **Intrinsic Hallucination** | Generated text that directly contradicts the provided source text or context, frequently observed in abstractive summarization benchmarks `(Ji et al., 2023; Slide 19)`. |
| **Extrinsic Hallucination** | Generated text that cannot be verified nor falsified given the provided source or prompt context, meaning the generated statement could be factually correct or incorrect `(Ji et al., 2023; Slide 19)`. |
| **CLIP (Contrastive Language-Image Pre-training)** | A dual-encoder multimodal architecture utilizing separate Vision Transformer (ViT) image encoders and text encoders trained on image-caption pairs using contrastive loss to maximize the similarity of true pairs and minimize similarity of unassociated pairs in a shared embedding space `(Slide 56–57)`. |
| **Single-Stream Fusion Model** | A multimodal architecture (e.g., ViT) that directly concatenates projected image patch embeddings and text word embeddings into a unified token sequence processed collectively by all layers of a single Transformer network `(Slides 62–64)`. |
| **Dual-Stream Fusion Model** | A multimodal architecture (e.g., BridgeTower) that maintains separate unimodal encoders for text and images, passing their outputs through dedicated cross-modal "bridge" layers to allow intermediate attention-based cross-talk `(Slides 67–68)`. |
| **Retrieval-Augmented Generation (RAG)** | A memory extension strategy where external text corpora are chunked, embedded, and searched dynamically to retrieve relevant context passages that are fed into the LLM prompt alongside the query `(Slide 76)`. |
| **The Golem Problem** | An AI safety failure mode where an autonomous agent with an incorrectly specified reward function optimizes for the wrong objective, resulting in catastrophic real-world consequences (e.g., creating novel pandemics while trying to maximize virus cure metrics) `(Slides 42–43)`. |
| **O*NET Task Exposure Framework** | A methodology developed by Eloundou et al. (2023) using occupational descriptions to evaluate whether an LLM or LLM-enabled software can decrease task completion time by $\ge 50\%$ across distinct labor sectors `(Slide 30)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw Input Data / Multimodal Stream"] --> B{"Select Modality Architecture"}
    B -->|"Dual-Encoder (e.g., CLIP)"| C["Separate Vision & Text Encoders"]
    B -->|"Single-Stream Fusion (e.g., ViT)"| D["Concatenated Token Sequence"]
    B -->|"Dual-Stream Fusion (e.g., BridgeTower)"| E["Unimodal Encoders + Bridge Layers"]
    
    C --> F["Shared Embedding Space via Contrastive Loss"]
    D --> G["Joint Transformer Layers"]
    E --> H["Cross-Modal Attention Integration"]
    
    F --> I["Downstream Multimodal Tasks"]
    G --> I
    H --> I
    
    I --> J["Agentic Cognitive Architecture"]
    J --> K["Procedural Memory (Weights & Code)"]
    J --> L["Semantic Memory (RAG / Knowledge Base)"]
    J --> M["Episodic Memory (Action History & Reflection)"]
```

---

## 4. Quantitative & Statistical Formalism

* **Contrastive Learning Objective (CLIP Alignment)**:
  Given a batch of $N$ image-text pairs $(I_1, T_1), (I_2, T_2), \dots, (I_N, T_N)$, let $I_i$ denote the image embedding and $T_j$ denote the text embedding. The model computes cosine similarities $s_{ij} = \langle I_i, T_j \rangle$. The symmetric cross-entropy loss over the similarity matrix is defined as:
  $$\mathcal{L}_{\text{contrastive}} = -\frac{1}{N} \sum_{i=1}^{N} \left( \log \frac{\exp(\langle I_i, T_i \rangle / \tau)}{\sum_{j=1}^{N} \exp(\langle I_i, T_j \rangle / \tau)} + \log \frac{\exp(\langle I_i, T_i \rangle / \tau)}{\sum_{j=1}^{N} \exp(\langle I_j, T_i \rangle / \tau)} \right)$$
  where $\tau$ is a learned temperature parameter scaling the logits.

* **Task Exposure Probability ($E_t$ Score)**:
  In evaluating occupational vulnerability, task exposure is categorized as:
  $$E_t \in \{E_0, E_1, E_2\}$$
  * $E_0$: Minimal impact ($\le 50\%$ time reduction).
  * $E_1$: Direct LLM assistance decreases task completion time by $\ge 50\%$.
  * $E_2$: LLM coupled with specialized software tools decreases task completion time by $\ge 50\%$.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Bender et al.'s "Stochastic Parrot" Thesis
> According to Emily M. Bender and colleagues (2021), why is it a category error to attribute natural language understanding (NLU) to large language models?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Bender et al. argue that languages are systems of signs—pairings of linguistic form and meaning. LLMs are trained exclusively on string prediction tasks over massive text corpora, giving them access strictly to *form* (statistical distributions of tokens) but entirely lacking access to *meaning*, *world models*, or *communicative intent*. When humans perceive coherent discourse in LLM output, that coherence is an illusion driven by the human interlocutor's innate predisposition to attribute communicative intent and common ground to linguistic strings. Thus, LLMs are characterized as "stochastic parrots."

---

> [!question] Drill 2: Multimodal Architectures (CLIP vs. Fusion)
> Contrast a Dual-Encoder architecture (like CLIP) with a Single-Stream Fusion architecture (like ViT) in terms of modality integration.
>
> > [!faq]- Click to reveal solution
> > **Answer:** A **Dual-Encoder model (CLIP)** uses entirely separate Transformer encoders for different modalities (e.g., a Vision Transformer for images and a text transformer for words), maintaining independent representations with limited or late integration optimized via contrastive learning in a shared embedding space. In contrast, a **Single-Stream Fusion model** explicitly concatenates the tokenized representations of input modalities (slicing images into patches and concatenating them with text word embeddings) into a unified sequence that is processed collectively by all layers of a single Transformer network from the bottom up.

---

> [!question] Drill 3: Hallucination Taxonomy
> During a summarization task, an LLM generates a sentence that directly contradicts a crucial factual claim in the source text. According to Ji et al. (2023), how is this specific type of hallucination classified?
>
> > [!faq]- Click to reveal solution
> > **Answer:** This is classified as an **Intrinsic Hallucination**. According to Ji et al. (2023), intrinsic hallucinations occur when generated text directly contradicts or is unfaithful to the provided source text or context. Conversely, *extrinsic hallucinations* occur when the generated text cannot be verified nor falsified given the source material (meaning it might be factually true or false, but is unsupported by the provided context).

---

> [!question] Drill 4: Environmental Inequity & Carbon Footprints
> Why do Bender et al. (2021) and recent environmental benchmarks (such as Strubell et al., 2019 and HuggingFace, 2022) emphasize that the carbon footprint of training massive LLMs constitutes an issue of environmental racism and inequity?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The environmental and financial costs of training massive deep learning models generate high carbon emissions and strain regional power grids. The resulting climate change impacts disproportionately harm the world's most marginalized communities (who experience climate catastrophes first and most severely) despite those same communities being least likely to benefit from the progress achieved by high-resource English-centric language models. Furthermore, cloud computing infrastructure consumes green energy resources that could otherwise power local grids, doubly punishing marginalized populations.