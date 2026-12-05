# COGS 150 Lecture 07: Probing and Interpretability

## What this lecture is about

So far the course has studied what language models do. The next question is what happens inside them. Mechanistic interpretability (MI) is the field that tries to explain how individual circuits in an LLM produce its behavior ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=72|S72]]). Four techniques are covered: probing, knockout, patching and sparse auto-encoders ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=12|S12]]). Each answers a different question, and each has a limitation that the next one is designed to fix.

## Why look inside the model?

Behavior is not all that matters ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=7|S7]]). The open questions are inside the "gray box": do different layers perform different functions? ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=9|S9]])

Knowing how a model was trained, or even holding every one of its weights, does not explain its behavior. There is an explanatory gap between knowing all the details of training and understanding how the weights give rise to specific, predictable behaviors ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=3&selection=1,6,1,81|Trott-2024 PDF p. 3]] %%q: there’s an explanatory gap between knowing all the details of how an LLM is%%). The weights are necessary at most; to understand the system you run experiments on what they do to inputs ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=3&selection=13,16,17,24|Trott-2024 PDF p. 3]] %%q: Access to the weights is certainly helpful for understanding how an%%).

## Technique 1: probing

> [!definition] Classifier probe
> A classifier probe is used to identify what information is available at different parts of a neural network ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=14|S14]]). Researchers train a classifier, a supervised machine-learning tool for sorting observations into categories, on the representations from different layers ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=8&selection=35,10,35,57|Trott-2024 PDF p. 8]] %%q: researchers train something called a classifier%%).

A classifier learns from labeled examples to split observations into categories. A toy example is rows of numbers (a word's representation) labeled Noun or Verb; linear classifiers, support vector machines, neural networks and decision trees are all classifiers ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=19|S19]]).

The network is drawn as an input layer (language), N hidden layers (representations) and an output layer (predictions over words) ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=14|S14]]). To find out what the different layers "know", ask: given examples of input text and a particular task, how well can a classifier trained on a particular layer perform that task? ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=16|S16]]) The example task is part-of-speech (POS) labeling of "The cat chased the mouse." as Det Noun Verb Det Noun ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=16|S16]]). The question to answer is which layer or layers are most useful for the task ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=17|S17]]).

### Tenney et al. (2019): BERT and cumulative scoring

Tenney et al. (2019) probe the BERT model across 8 tasks, such as POS labeling and semantic role labeling. For each task, a classifier is trained on each layer and all previous layers ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=18|S18]]). Two summary numbers come out of this.

**Expected layer (cumulative scoring).** First measure the improvement each layer adds, then average the layer numbers weighted by that improvement ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=23|S23]]):

$$\Delta_\tau^{(\ell)} = \mathrm{Score}(P_\tau^{(\ell)}) - \mathrm{Score}(P_\tau^{(\ell-1)}) \qquad \bar{E}_\Delta[\ell] = \frac{\sum_{\ell=1}^{L} \ell \cdot \Delta_\tau^{(\ell)}}{\sum_{\ell=1}^{L} \Delta_\tau^{(\ell)}}$$ ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=23|S23]])

$\Delta_\tau^{(\ell)}$ is the improvement in performance on task $\tau$ from layer $\ell$, the score with the classifier on layers up to $\ell$ minus the score with layers up to $\ell-1$. $\bar{E}_\Delta[\ell]$ is the expected layer at which the information is resolved. $P_\tau^{(\ell)}$ and $\mathrm{Score}$ are not defined further ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=23|S23]]).

**Center of gravity.** If a classifier is trained on all layers, what is the average layer attended to or used for a given task? ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=24|S24]])

$$\bar{E}_s[\ell] = \sum_{\ell=0}^{L} \ell \cdot s_\tau^{(\ell)}$$ ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=24|S24]])

$s_\tau^{(\ell)}$ are the "mixing weights" learned for task $\tau$, with an intuition similar to attention ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=24|S24]]). The weights are not explained further.

> [!warning] Common confusion
> Both numbers are an average layer, but they ask different questions. Expected layer asks where performance *improves*. Center of gravity asks which layers the classifier *uses* when it is given the whole model ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=24|S24]]). The two disagree (see the table below).

### The results

The F1 columns give the probe's score at t=0 and t=24. The next two columns are the expected layer (cumulative scoring) and the center of gravity ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=27\|S27]]).

| Task | F1 t=0 | F1 t=24 | Expected layer (cumulative scoring) | Center of gravity |
| --- | --- | --- | --- | --- |
| POS | 88.5 | 96.7 | 3.39 | 11.68 |
| Consts. | 73.6 | 87.0 | 3.79 | 13.06 |
| Deps. | 85.6 | 95.5 | 5.69 | 13.75 |
| Entities | 90.6 | 96.1 | 4.64 | 13.16 |
| SRL | 81.3 | 91.4 | 6.54 | 13.63 |
| Coref. | 80.5 | 91.9 | 9.47 | 15.80 |
| SPR | 77.7 | 83.7 | 9.93 | 12.72 |
| Relations | 60.7 | 84.2 | 9.40 | 12.83 |

([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=27\|S27]]; row labels: POS part-of-speech, Consts. constituents, Deps. dependencies, SRL semantic role labeling, Coref. coreference, SPR semantic proto-roles, Relations relation classification, [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=26\|S26]].)

Reading the table gives the key findings:

- More syntactic tasks (for example POS labeling) benefit most from early layers. More semantic tasks (for example coreference) benefit most from middle and later layers ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=30|S30]]).
- The center of gravity tends to give later layers in general. When given the entire model, later layers are still useful, but cumulative scoring shows that their marginal benefit is not large for many tasks such as POS labeling ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=31|S31]]).
- Traditional NLP pipelines parse syntax first and semantics second, so BERT (maybe) "rediscovers" the classical NLP pipeline ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=32|S32]]). More recent work has challenged the reliability of this approach ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=32|S32]]).

### The limitation: correlation, not cause

Information being extractable at layer $L_N$ does not mean the model uses it ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=33|S33]]). Probing only shows the ability of a probe to learn certain information, not whether the model uses it to do its task ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=10&selection=41,27,45,2|Trott-2024 PDF p. 10]] %%q: Probing really just tells you about the ability of a probe to%%). The analogy is fMRI, which reveals correlations rather than the causal role of brain regions ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=33|S33]]). Hewitt & Liang (2019) ask whether a high-accuracy probe shows that the representation encodes linguistic structure or that the probe has just learned the task ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=33|S33]]).

Probing has a second weakness: it is supervised, so researchers need explicit hypotheses about what the network should encode, which can stop them discovering that the network carves up the space differently ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=10&selection=26,0,26,83|Trott-2024 PDF p. 10]] %%q: researchers need to have fairly explicit hypotheses about which kinds of informatio%%).

## Technique 2: knockout (ablation)

> [!definition] Knockout (ablation)
> "Deleting" part of a network to determine its impact on performance ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=35|S35]]).

Knockout answers probing's problem. It lets researchers identify the causal impact of part of a neural network ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=35|S35]]). The analogies are TMS, optogenetics, surgical ablation or lesion studies, and behavioral interference ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=35|S35]]).

What does "deleting" mean? Three common ways ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=36|S36]]):

| Method | What it does |
| --- | --- |
| Zero ablation | set output (or weight) to zero |
| Mean ablation | set output to average |
| Random ablation | set output to random number |

([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=36\|S36]])

All three are limited. Setting an output to zero can have non-obvious effects on downstream neurons, for instance if they depend on it for a bias. LLMs trained with dropout may learn to be robust to this kind of ablation ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=36|S36]]).

Knockout is often paired with probing. Use a probe to hypothesize which layer or neuron performs a function, then knock it out to confirm it is necessary for that task ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=37|S37]]).

### Worked case: indirect objects in GPT-2 small

Wang et al. (2022) ask how GPT-2 small attention heads predict indirect objects ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=38|S38]]). In "When Mary and John went to the store, Mary bought a bottle of milk and gave it to ______" the answer is John, and swapping the buyer's name flips the answer to Mary ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=39|S39]]). On average GPT-2 predicts the correct indirect object more than 99% of the time ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=41|S41]]).

To find out how, they systematically knock out different heads in each layer using mean ablation and watch the effect on the output logits (the predictions). The logic is that of a double dissociation: looking for selective impairment ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=42|S42]]).

They claim to identify distinct circuits (sets of heads) that perform distinct functions ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=43|S43]]):

1. Identify the names in the sentence. This is done by the Previous Token Heads ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=44|S44]]).
2. Remove duplicate names. This is done by the Duplicate Token Heads and the S-Inhibition Heads ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=45|S45]]).
3. Output the remaining name. This is done by the Name Mover Heads, the Negative Name Mover Heads and the Backup Name Mover Heads ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=46|S46]]).

```mermaid
flowchart LR
    A["Previous Token Heads"] --> B["Induction Heads"]
    C["Duplicate Token Heads"] --> B
    B --> D["S-Inhibition Heads"]
    D --> E["Name Mover Heads, Negative Name Mover Heads, Backup Name Mover Heads"]
```

([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=44|S44]], [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=45|S45]], [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=46|S46]]; the original circuit diagram also labels specific head numbers and input tokens, left out here.)

> [!warning] Common confusion
> Knocking out the Name Mover heads does not break the model: the network still does pretty well. The LLM has redundancy, in the form of "Backup Name Mover Heads". Redundancy makes it harder to establish causal effects ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=47|S47]]).

### Induction heads

The same authors used more than knockout ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=48|S48]]). Induction heads are the next circuit examined ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=49|S49]]).

> [!definition] Induction head
> A circuit that looks back over the sequence for previous instances of the current token (call it A), finds the token that came after it last time (call it B), and predicts the same completion will occur again: [A][B] ... [A] -> [B]. Induction heads "complete the pattern" by copying and completing sequences that occurred before. The circuit uses two attention heads: a "previous token head" copies information from the previous token into the next token, and the induction head uses that information to find tokens preceded by the present token ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=50|S50]]).

> [!figure] Diagram: previous token head and induction head on the sequence b a d c # b a
> The previous token head writes each token's predecessor into the residual stream of the next token at some layer L. At a later layer, the induction head at the second "a" asks when it was a predecessor, finds the earlier "a" followed by "d", passes its identity forward and predicts "d" ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=51|S51]]).

> [!figure] Line plots: induction heads form in a phase change
> Each line is an attention head, scored by prefix matching over elapsed training tokens. The one-layer attention-only model has no induction heads. Models with more than one layer have induction heads form during a phase change ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=52|S52]]).

> [!figure] Line plots: in-context learning score and ablation
> During the phase change, in-context learning improves by about 250%, from about -0.15 nats to about -0.4 nats. The heads whose ablation reduces in-context learning most are almost entirely induction heads; they form as in-context learning increases and drive its increase. The one-layer model shows no change ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=53|S53]]).

## Technique 3: activation patching

> [!definition] Activation patching
> Researchers replace activations obtained for input A with activations for input B to determine how this affects predictions ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=56|S56]]). Activation patching amounts to copying and pasting activations from one run of the model into another ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=12&selection=8,11,8,73|Trott-2024 PDF p. 12]] %%q: copying and pasting activations elicited by Input A to another%%).

The intuition is that this reveals which parts of the model matter for a given task ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=56|S56]]). The example is "The Eiffel tower is in ______" (Paris) against "The Coliseum is in ______" (Rome). The question is how patching activations from A into B shapes B's predictions ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=58|S58]]).

The procedure, as Meng et al. (2022) use it to ask how and where LLMs store factual knowledge ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=59|S59]]):

1. **Clean run:** obtain all activations (and predictions) for the original sentence.
2. **"Corrupted" run:** obtain all activations (and predictions) for the modified sentence.
3. **Corrupted with restoration:** selectively replace the corrupted run with clean activations.

For each modification, compare p(correct output) for the clean run with the corrupted-with-restoration run. The intuition is which changes, when and where, make predictions more like the clean run ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=60|S60]]).

> [!figure] Heat map: restoring single layers within GPT-2-XL
> Rows are tokens ("The", "Space", "Need", "le", "is", "in", "downtown") and columns are the single restored layer; color shows p(Seattle). An "early site" lights up at the subject token and a "late site" at the final token ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=60|S60]]).

Meng et al.'s working mechanistic hypothesis: mid-layer feedforward networks (MLP) encode the subject and produce outputs with memorized information about it (for example the Eiffel Tower). That summed information is copied to the attention heads in the final layer for the final token, to make predictions ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=61|S61]]). They also show that these "edits" generalize, and that at least some information is localized. Manipulating the LLM's internal states activates different "knowledge" ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=62|S62]]).

### Why patching supports causal claims

Compared with probing, you can be more confident you are isolating a causal mechanism: the minimal-pair stimuli are carefully controlled yet lead to different predictions, and you intervene on the model's representations rather than measure correlations ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=13&selection=28,0,28,59|Trott-2024 PDF p. 13]] %%q: more confident that we’re isolating a causal mechanism here%%). Proper patching needs careful experimental design, such as minimal-pair sentences ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=11&selection=16,0,16,63|Trott-2024 PDF p. 11]] %%q: Proper activation patching requires careful experimental design%%).

A way to score a patch: divide the log ratio of the patched run by the log ratio of the clean run, and look for the operations that get closest to 1 ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=13&selection=42,54,42,84|Trott-2024 PDF p. 13]] %%q: by dividing the log ratio from%%, [[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=14&selection=0,0,0,83|Trott-2024 PDF p. 14]] %%q: We want these log ratios to be as similar as possible, so we can look for whichever%%).

### Limitations

Researchers can be overly hasty to assign a narrow function to a component based on one task, when it serves a more general role ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=15&selection=41,28,41,80|Trott-2024 PDF p. 15]] %%q: researchers might be overly hasty to assign a narrow%%). Patching also has the advantages and disadvantages of a psycholinguistics experiment, because its power comes from a narrow prediction task and tightly controlled stimuli ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=16&selection=10,0,10,62\|Trott-2024 PDF p. 16]] %%q: advantages and disadvantages of a psycholinguistics experiment%%).

## Technique 4: sparse auto-encoders (SAEs)

> [!definition] Sparse auto-encoder
> SAEs project representations from a polysemantic space to a sparser, more easily interpretable one ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=64|S64]]).

**The problem: polysemanticity.** A polysemantic unit is active in varied contexts (examples: cat, Eiffel tower and lozenge). This arises because representations are distributed and because the network needs generalization and compression. It makes interpretation difficult ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=64|S64]]). The same neuron might fire for cats, linen shirts and Bayesian inference ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=16&selection=54,0,57,34|Trott-2024 PDF p. 16]] %%q: neurons are polysemantic: that means that the same unit is%%).

**The fix.** ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=65|S65]])

- An auto-encoder encodes a representation into a different format and decodes it again, to ensure it preserves the relevant information ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=65|S65]]).
- It is sparse because a sparsity penalty ensures that most units are inactive most of the time ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=65|S65]]).
- It is high-dimensional so that representations can be orthogonal ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=65|S65]]).

```mermaid
flowchart TD
    A["Polysemantic representation (cat)"] -->|encoder| B["Sparse, high-dimensional representation"]
    B -->|decoder| C["Reconstruction of the original"]
```

([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=65|S65]])

The result is that each unit in the sparse space stands for something more specific ("lozenge" lights up one unit), which makes it easier to interpret what the model is representing ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=66|S66]], [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=67|S67]]). Whether the sparse space is a fair stand-in for the original is checked by reconstruction loss: how well the SAE's representation can be decoded back into the original ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=18&selection=22,0,24,6|Trott-2024 PDF p. 18]] %%q: “reconstruction loss”. This is a measure of how well we can decode%%).

Learned features can be browsed at the transformer-circuits page linked in the deck ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=68|S68]]).

**Feature steering** is like a gradient version of patching: increase or decrease the activation patterns that correspond to identified features ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=69|S69]]). Steering gives causal evidence, since showing that units are active for certain inputs is only correlation ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=20&selection=24,36,24,86|Trott-2024 PDF p. 20]] %%q: evidence of a causal, functional role, the authors%%).

## Comparing the four techniques

| Technique | What you do | What it tells you | Main limitation |
| --- | --- | --- | --- |
| Probing | Train a classifier on a layer's representations | What information is available there | No causal role ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=33\|S33]]) |
| Knockout | Delete part of the network | Whether that part is necessary | Ablation side effects; redundancy ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=36\|S36]], [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=47\|S47]]) |
| Patching | Replace activations from input A with those from input B | Which parts matter, when and where | Narrow task scope ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=16&selection=10,0,10,62\|Trott-2024 PDF p. 16]] %%q: advantages and disadvantages of a psycholinguistics experiment%%) |
| SAEs | Re-encode representations into a sparse space | More interpretable features ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=64\|S64]]) | Not stated |

No SAE limitation is stated in the deck; a further question is the question of whether SAE-based steering is more precise than clever prompt engineering ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=23&selection=15,0,15,55|Trott-2024 PDF p. 23]] %%q: achieved similar results via clever prompt engineering?%%).

## Other techniques and wrap-up

Interpretability is a new and growing field with a range of techniques still being developed ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=71|S71]]). Representation engineering (Zou et al., 2023) is like patching for honesty. Another idea is to show the neuron-by-neuron activations of an LLM to another LLM and ask it to interpret what they code for ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=71|S71]]).

The wrap-up claims ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=72|S72]]):

- Understanding LLMs needs both behavior and internal mechanics.
- MI tries to understand how individual circuits produce output behaviors, using probing, knockout, patching and sparse auto-encoders ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=72|S72]]).
- Polysemanticity is rampant (few "grandmother nodes").
- Probing can classify lots of things better than chance, but causation is tougher to assess ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=72|S72]]).
- Specific kinds of circuits, like induction heads, have been identified.
- The field is very much active and growing.

### Why bother, and will it work?

There are two reasons to do MI. It is interesting, and it matters for using a system safely: predicting and controlling behavior, for example to mitigate bias or avoid deception ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=21&selection=22,33,22,81|Trott-2024 PDF p. 21]] %%q: important to understand how a system works if we%%). It also raises doubts about feasibility and usefulness; the author notes MI may still be in a "pre-paradigmatic" stage ([[Sean Trott (2024) Mechanistic Interpretability Explained.pdf#page=22&selection=30,0,30,42|Trott-2024 PDF p. 22]] %%q: may still be in a “pre-paradigmatic” stage%%).

## Know for the exam

No learning goals or exam-scope statements are given.

- [ ] Explain why behavior alone is not enough and what "peeking inside the gray box" asks ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=7|S7]], [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=9|S9]]).
- [ ] Define a classifier probe and describe the layer-by-layer logic, using POS labeling as the example ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=14|S14]], [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=16|S16]]).
- [ ] Explain cumulative scoring (expected layer) and center of gravity, and write both formulas with every symbol defined ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=23|S23]], [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=24|S24]]).
- [ ] State the key probing findings on BERT: syntactic tasks early, semantic tasks in middle and later layers ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=30|S30]]).
- [ ] Explain why probing cannot establish a causal role, and give the fMRI analogy ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=33|S33]]).
- [ ] Define knockout (ablation) and distinguish zero, mean and random ablation with their limitations ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=35|S35]], [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=36|S36]]).
- [ ] Describe the Wang et al. indirect-object circuits and what the Backup Name Mover Heads show about redundancy ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=43|S43]], [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=47|S47]]).
- [ ] Define an induction head and its two-head circuit ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=50|S50]]).
- [ ] Define activation patching and the clean, corrupted and corrupted-with-restoration runs ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=56|S56]], [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=59|S59]]).
- [ ] State Meng et al.'s working hypothesis about where factual knowledge sits ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=61|S61]]).
- [ ] Define polysemanticity and explain how sparse auto-encoders address it, including feature steering ([[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=64|S64]], [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=65|S65]], [[COGS 150 Lecture 07 Slides - Probing and Interpretability.pdf#page=69|S69]]).
- [ ] Match each of the four techniques to what it can and cannot show (see the comparison table above).
