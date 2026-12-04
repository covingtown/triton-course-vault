# COGS 101B — Lecture 04: Observational Learning, Statistical Learning, and Pattern Recognition

> [!abstract] Executive Summary & Scope
> This lecture bridges the historical chasm between strict 20th-century Behaviorism and the modern Cognitive Revolution, examining how human and animal learning transcends passive stimulus-response (S-R) conditioning. We explore cognitive mechanisms of learning—including the learning-performance distinction, expectancy hypotheses, and rule learning—before analyzing Bandura's Social Cognitive Theory, observational learning, and the unique human phenomenon of over-imitation. The second half of the lecture surveys pattern recognition architecture (contrasting viewpoint-dependent template theories and view-invariant Recognition by Components / geons, modular face perception, and hierarchical feature nets explaining the word-superiority effect) and concludes with domain-general statistical learning paradigms (Saffran et al., 1996) demonstrating how infants compute transitional probabilities to segment continuous speech.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Historical Foundations: Behaviorism vs. The Cognitive Revolution
* **Strict Behaviorist Tenets**: 
  * Rejects the scientific inquiry of internal mental states, asserting that psychology must exclusively study observable Stimulus-Response ($S \to R$) relationships.
  * Postulates that learning occurs automatically via frequency and outcome association, viewing causal learning as the simple storage of event frequencies and historical reinforcement.
* **The Cognitive Counter-Perspective**:
  * Asserts that studying the mind is essential to explain complex behavior; people evaluate hypotheses, maintain internal mental models, and possess expectations.
  * Reinforcement acts as a source of *information* regarding the relational structure between actions and consequences, rather than a mechanical compulsion that forces behavioral output.
  * Internal theories and expectations dominate sensory observations, directly shaping how organisms infer causal relationships.
* **Historical Timeline**:
  * *Early Mind Studies (Late 1800s)*: 1879 (Wundt's first psychology lab), 1885 (Ebbinghaus's forgetting curve), 1890 (James's *Principles of Psychology*).
  * *Behaviorism Era (1913–1950s)*: 1913 (Watson's Behaviorist Manifesto), 1936/1957 (Skinner's operant conditioning and *Verbal Behavior*).
  * *Cognitive Revolution (1950s–Present)*: 1948 (Tolman's cognitive maps), 1953 (Cherry's dichotic listening/attention), 1956 (Dartmouth and MIT foundational conferences), 1957/1959 (Chomsky's devastating critique of Skinner), 1967 (Neisser's first textbook on Cognitive Psychology), 1979 (First CogSci Society Meeting at UCSD).

### Key Phenomena Demonstrating Cognitive Learning
* **Learning-Performance Distinction**:
  * Learning can occur entirely independently of an immediate, observable change in behavioral output.
  * While cognitive researchers infer learning from performance, the absence of overt performance *must not* be taken as evidence that learning has failed to occur (e.g., animals harboring hidden maze maps).
* **Expectancy Hypothesis (Estes, 1969)**:
  * Behavior in a given situation is governed by an individual's internal expectations of outcomes, rather than the historical frequency of reinforcement.
  * *Empirical Proof*: In training tasks where subjects chose between two reward cards with secretly rigged high-reward trials (ensuring high-reward cards were never rewarded), participants subsequently chose high-value cards that had *never* been rewarded over lower-value cards that had historically yielded rewards.
* **Rule Learning (Levine, 1971)**:
  * Humans actively evaluate hypotheses and acquire explicit, abstract rules rather than passively accumulating associative strength between stimuli.
  * *Finding*: Participants frequently succeeded in learning complex rules while failing to master simple rules because they were actively engaged in hypothesis-testing strategies rather than rote S-R association.

### Social Learning Theory & Observational Learning
* **Observational Learning & Animal Models**:
  * Defined as learning by observing events and the environmental consequences that befall models.
  * *Herbert & Harsh (1944)*: Observer cats watching a model cat solve puzzle boxes escaped significantly faster than naive cats; solution speed scaled monotonically with the number of observed training trials.
* **Bandura’s Social Cognitive Theory**:
  * Rejects the strict behaviorist reduction of observational learning to simple "vicarious reinforcement" and "vicarious punishment."
  * Emphasizes internal cognitive mediators: **Attention**, **Memory**, **Mental Representation**, and **Motivation**.
  * *Bobo Doll Experiments (Bandura, 1961)*: Children who observed an adult model display physical and verbal aggression toward an inflatable Bobo doll subsequently imitated those aggressive acts following mild frustration (aggression arousal).
  * *Crucial Media Violence Caveat*: The lecture explicitly underscores that despite children imitating observed models in controlled settings, there is *no strong causal evidence* to date demonstrating that violent play (such as playing violent video games) leads to real-world criminal aggression.
* **Unique Nuances in Human Imitation**:
  * **Over-Imitation**: The robust, uniquely human tendency of children to imitate irrelevant, functionally useless dummy actions performed by an adult model alongside causal actions. Increases with age (from 12 months to 5 years). Serves the evolutionary and cognitive purpose of rapidly acquiring "opaque cultural behaviors" (Flynn & Smith, 2012)—customs and tool uses where the causal link between action and physical outcome is not immediately transparent.
  * **Generalized Imitation (Baer & Sherman, 1964)**: Imitation itself becomes a generalized habit and operant. Children explicitly praised for imitating specific puppet behaviors spontaneously generalized imitation to unrewarded, novel puppet behaviors.

### Theories of Pattern Recognition
* **Abstract Processing Frameworks**: Top-down processing (concept-driven), Unconscious Inference (Helmholtz), and Bayesian Inference (probability-based hypothesis updating).
* **Template Theory**:
  * Objects are recognized by performing a direct sensory match against stored memory templates (analogous to a physical lock and key).
  * *Major Flaw*: Requires an infinite store of templates for every possible font, size, orientation, and viewing angle—exhausting cognitive architecture ("run out of brain"). Mental rotation models (Hayward & Williams, 2000) were proposed to allow minor angle discrepancies to be resolved via mental rotation prior to template matching.
* **Recognition by Components (RBC) (Biederman, 1987)**:
  * Objects are recognized by decomposing visual input into 3D geometric sub-objects called **Geons** (approximately 40 primitive volumetric shapes, such as cylinders, wedges, and blocks).
  * *Non-Accidental Properties*: Geons possess non-accidental properties (e.g., parallel lines, cotermination) that remain visible from almost any perspective.
  * *Viewpoint Invariant*: Recognition speed and accuracy are independent of the viewing angle (Viewpoint-Independent).
* **Specialized Neural Modules (Fodor, 1983)**:
  * The modularity of mind posits that the brain is structured from domain-specific, innate neural architectures dedicated to processing restricted classes of inputs.
  * *Face Perception & FFA*: Human faces are processed primarily within dedicated neural structures (e.g., Fusiform Face Area - FFA). Can be selectively impaired (e.g., **Prosopagnosia**, a selective deficit in face recognition).
  * *Face Inversion Effect*: Face recognition displays extreme vulnerability to inversion compared to general objects, indicating specialized holistic processing.
* **Feature Networks & Word Recognition**:
  * Hierarchical network architecture organized into distinct processing layers: Feature Detectors $\to$ Letter Detectors $\to$ Bigram Detectors $\to$ Word Detectors.
  * *Activation Level*: The current baseline energy state or status of a detector.
  * *Response Threshold*: The critical activation level required for a detector to fire and excitatory signals to propagate to adjacent layers.
  * *Bigram Detectors*: Neural detectors that fire in response to specific ordered letter pairs (e.g., CO, TH), resolving sensory ambiguity via resting activation advantages.
  * *Word-Superiority Effect*: Target letters are identified faster and more accurately when embedded within a valid word (e.g., FORK) than when presented in isolation (K) or within unformatted non-words (RFOK).
  * *Well-Formedness Effect*: Non-words that conform to standard English orthographic spelling rules (e.g., KLANE) produce facilitation compared to illegal letter strings (e.g., JBKRT) because legal bigrams possess higher resting activation.
  * *Frequency & Priming Effects*: High-frequency words (CAKE) and recently primed words require less sensory input to reach response threshold than low-frequency, unprimed words (LADEL).
  * *Distributed Representation*: Concepts are not localized in isolated single nodes; rather, knowledge is encoded via distributed patterns of simultaneous activity across interconnected excitatory and inhibitory nodes where information flows bidirectionally.

### Statistical Learning & Speech Segmentation
* **Statistical Learning**: Domain-general computational mechanisms that enable infants and adults to detect implicit structural regularities, transitional probabilities, and statistical patterns in continuous sensory streams (visual scenes, natural language).
* **Saffran, Aslin, & Newport (1996) Landmark Speech Segmentation Study**:
  * *Core Problem*: How do human infants segment continuous, monotone speech streams into distinct word-like units without possessing prior vocabulary?
  * *Experimental Design*: Infants listened passively for 2 minutes to a continuous, synthesized acoustic stream comprising 4 artificial 3-syllable "words" (e.g., *bidaku, padoti, golabu, tupiro*). The audio was completely monotone, stripped of all acoustic boundary cues, pauses, and lexical stress.
  * *Transitional Probabilities (TP)*: 
    * Within-word transitional probability from syllable $X$ to syllable $Y$: $P(Y \mid X) = \frac{\text{Frequency of } XY}{\text{Frequency of } X} = 1.0$ (e.g., $bi \to da \to ku$).
    * Across-word-boundary transitional probability: $P(\text{boundary}) = 0.33$ (e.g., $ku \to pa$).
  * *Measurement & Results*: Utilizing a preferential looking paradigm (where infants look longer at novel auditory stimuli), infants listened significantly longer to novel "non-words" / part-words (combining syllables with low transitional probabilities across word boundaries) than familiarized words.
  * *Conclusion*: Human infants implicitly compute statistical transitional probabilities in real-time to discover word boundaries in fluent, continuous speech.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Learning-Performance Distinction** | The cognitive principle asserting that internal learning can occur entirely without immediate behavioral expression; the absence of performance does not imply the absence of acquired knowledge. |
| **Expectancy Hypothesis (Estes, 1969)** | The theoretical position that behavioral selection is driven by an individual's internal expectations of environmental outcomes, proven empirically when subjects chose unrewarded high-value cards over rewarded low-value cards. |
| **Rule Learning (Levine, 1971)** | A cognitive learning mechanism where humans actively test hypotheses and acquire explicit abstract rules rather than passively accumulating associative S-R connection strengths. |
| **Over-Imitation** | The uniquely human tendency of children to faithfully imitate irrelevant, functionally opaque dummy actions alongside causal actions, increasing with age to facilitate the transmission of opaque cultural tools and customs. |
| **Generalized Imitation (Baer & Sherman, 1964)** | An operant phenomenon where imitation itself becomes a generalized habit; children reinforced for imitating specific modeled actions spontaneously generalize imitation to unrewarded novel actions. |
| **Template Theory** | A pattern recognition model matching sensory input against exact stored memory templates (lock-and-key mechanism), failing due to combinatorial explosion requiring infinite stored variations. |
| **Recognition by Components (Biederman, 1987)** | A structural object recognition theory positing that visual objects are parsed into approximately 40 viewpoint-invariant 3D volumetric primitives called **Geons**, recognized via non-accidental properties. |
| **Viewpoint Independence** | An empirical property of object recognition where recognition speed and accuracy remain invariant across different viewing angles, supported by Geon-based structural theories. |
| **Viewpoint Dependence** | A recognition property where processing latency and accuracy vary systematically with the viewing angle, characteristic of template-matching and mental rotation models. |
| **Specialized Modules (Fodor, 1983)** | Domain-specific, innate neural architectures in the brain dedicated to processing restricted classes of inputs, such as the Fusiform Face Area (FFA) implicated in face perception. |
| **Prosopagnosia** | A selective neurological impairment resulting in the inability to recognize familiar faces, demonstrating functional modularity in visual cortex organization. |
| **Feature Nets & Bigrams** | Hierarchical neural network models consisting of Feature, Letter, Bigram, and Word detectors communicating via bidirectional excitatory and inhibitory connections to process visual text. |
| **Word-Superiority Effect** | The empirical finding that target letters are identified faster and more accurately when presented inside a real word than when presented in isolation or within unstructured non-words. |
| **Well-Formedness Effect** | The facilitation observed in recognizing letter strings that conform to English orthographic spelling rules (e.g., KLANE) due to high resting activation of frequent bigram detectors. |
| **Statistical Learning** | Domain-general cognitive mechanisms that track environmental regularities, operating by computing statistical transitional probabilities ($P(Y \mid X)$) between sequential sensory events (e.g., syllables). |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    subgraph Feature["Network Hierarchy (Word Recognition)"]
        FD["Feature Detectors <br><i>e.g., curves, straight lines</i>"] --> LD["Letter Detectors <br><i>e.g., C, O, R, N</i>"]
        LD --> BD["Bigram Detectors <br><i>e.g., CO, OR, RN</i>"]
        BD --> WD["Word Detectors <br><i>e.g., CORN</i>"]
        
        WD -.->|Top-down Excitatory Feedback| LD
        BD -.->|Resolves Sensory Ambiguity| LD
    end

    subgraph Object["Recognition Models"]
        TT["Template Theory <br><i>Viewpoint-Dependent</i>"] --> Limit["Flaw: Infinite Templates <br>Requires Mental Rotation"]
        RBC["Recognition by Components <br><i>View-Invariant Geons</i>"] --> Prop["Non-Accidental Properties <br>~40 Volumetric Primitives"]
    end

    subgraph Speech["Segmentation (Saffran et al., 1996)"]
        Stream["Monotone Speech Stream <br><i>bidakupadotigolabutupiro</i>"] --> Comp["Compute Transitional Probabilities <br>P(Y|X)"]
        Comp --> High["Within-Word TP = 1.0 <br><i>bi -> da -> ku</i>"]
        Comp --> Low["Across-Boundary TP = 0.33 <br><i>ku -> pa</i>"]
        High --> Pref["Preferential Looking <br>Longer Fixation on Novel Part-Words"]
    end
```

---

## 4. Quantitative & Statistical Formalism

### Transitional Probability (TP) Formalism
In statistical learning paradigms (such as Saffran et al., 1996), the conditional probability $P(Y \mid X)$ of hearing syllable $Y$ immediately following syllable $X$ is quantified mathematically as:

$$P(Y \mid X) = \frac{\text{Frequency}(X, Y)}{\text{Frequency}(X)}$$

* **Within-Word Transitional Probability**: For syllables occurring contiguously within an artificial word (e.g., sequence $bi \to da$), the transitional probability approaches unity:
  $$P(da \mid bi) = 1.0$$
* **Across-Word-Boundary Transitional Probability**: For syllables spanning a word boundary (e.g., sequence $ku \to pa$ where $ku$ ends word 1 and $pa$ begins word 2), the transitional probability drops significantly due to combinatorial variability across vocabulary items:
  $$P(pa \mid ku) = 0.33$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: The Expectancy Hypothesis vs. Reinforcement History
> > [!info] Scenario
> > In an experimental card-choice task modeled after Estes (1969), participants repeatedly selected between two cards. Unbeknownst to the participants, the experimenters secretly rigged the reward schedule so that high-value reward cards were never rewarded upon selection, whereas lower-value cards were rewarded on a partial schedule. During the subsequent test phase, participants predominantly chose the unrewarded high-value cards over the rewarded low-value cards. 
> > 
> > Which theoretical framework best explains this behavioral choice, and why do strict behaviorist reinforcement histories fail to account for it?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > The **Expectancy Hypothesis (Estes, 1969)** best explains this finding. 
> > * **Explanation:** Strict behaviorist theories posit that learning consists entirely of automatic S-R associations formed through historical frequency and direct reinforcement outcomes (i.e., organisms should strictly repeat behaviors that have been historically rewarded). However, the experimental results demonstrate that participants' choices were driven by their *internal expectations* of reward value rather than actual reinforcement history. Because participants expected high-value cards to yield better outcomes, their cognitive model overrode historical reward frequency, proving that reinforcement acts as informative feedback rather than a direct behavioral compulsion.

---

Upvoting or saving this study guide ensures permanent access to high-yield COGS 101B cognitive science archives.