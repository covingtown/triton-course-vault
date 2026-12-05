# COGS 150 Lecture 10: Risks and the Future

## What this lecture is about

Large language models bring real harms along with their benefits, and some of those harms are already here. The first half sorts them into proximal harms (environmental cost, bias, misinformation) and longer-term, more speculative ones (technological unemployment, existential risk), and ends by asking what links them: alignment with human values [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=3|S3]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=4|S4]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=27|S27]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=50|S50]]. The second half turns to where LLM research is heading: multimodal models, fixes for the memory problem, language agents built as cognitive architectures, and applications in science and society [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=52|S52]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=107|S107]]. The assigned reading, Bender et al. (2021), is the source for several of the proximal harms.

## Three places harm can come from

LLMs can do harm in their training process, in their deployment, and in their effects [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=3|S3]]. The harms sort by time horizon instead. Proximal concerns are near-term or already happening, so they are not abstract [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=4|S4]]. Longer-term concerns have not materialized yet, so they are harder to reason about in terms of likelihood and impact [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=27|S27]].

| Horizon | Concern |
| --- | --- |
| Proximal (happening now) | Environmental cost, perpetuating bias, spreading misinformation [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=26\|S26]] |
| Longer-term (speculative) | Technological unemployment, existential risk [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=27\|S27]] |

## Proximal concern 1: environmental cost

Training an LLM can take a lot of energy. To estimate the footprint you have to count training, inference, the source of the energy, and more [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=6|S6]]. Bender et al. report the same point: training a single BERT base model on GPUs was estimated to need as much energy as a trans-American flight [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=3&selection=107,45,108,33|Bender-2021 p. 612]] %%q: to require as much energy as a trans-American flight%%.

2019 estimates for training various models ("—" means no value is given) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=6|S6]]:

| Model | Hardware | Power (W) | Hours | kWh·PUE | CO₂e | Cloud compute cost |
| --- | --- | --- | --- | --- | --- | --- |
| Transformer_base | P100x8 | 1415.78 | 12 | 27 | 26 | $41–$140 [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=6\|S6]] |
| Transformer_big | P100x8 | 1515.43 | 84 | 201 | 192 | $289–$981 [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=6\|S6]] |
| ELMo | P100x3 | 517.66 | 336 | 275 | 262 | $433–$1472 [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=6\|S6]] |
| BERT_base | V100x64 | 12,041.51 | 79 | 1507 | 1438 | $3751–$12,571 [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=6\|S6]] |
| BERT_base | TPUv2x16 | — | 96 | — | — | $2074–$6912 [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=6\|S6]] |
| NAS | P100x8 | 1515.43 | 274,120 | 656,347 | 626,155 | $942,973–$3,201,722 [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=6\|S6]] |
| NAS | TPUv2x1 | — | 32,623 | — | — | $44,055–$146,848 [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=6\|S6]] |
| GPT-2 | TPUv3x32 | — | 168 | — | — | $12,902–$43,008 [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=6\|S6]] |

The CO₂ of BERT training is about one trans-American flight for one individual [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=6|S6]].

The footprint depends on what you count. A 2022 HuggingFace study of BLOOM (175B parameters) found that the final training emitted about 24.7 tonnes of CO2eq counting only dynamic power consumption, and 50.5 tonnes counting all processes from equipment manufacturing through energy-based operational consumption [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=7|S7]].

```mermaid
flowchart LR
    A[Raw material extraction] --> B[Materials manufacturing] --> C[Equipment manufacturing] --> D[Model training] --> E[Model deployment] --> F[Disposal / end-of-life]
```

The study's focus covers equipment manufacturing, model training and model deployment [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=7|S7]].

BLOOM emitted much less than other LLMs because it was trained on France's nuclear power grid [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=8|S8]].

Two responses are named. One is building more efficient models: besides benchmarking performance, it is now more common to benchmark energy usage. The other is green energy: if the grid is clean, energy usage is less of an environmental concern, though it is still a cost concern [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=9|S9]].

Bender et al. add a fairness argument: the environmental and financial costs of ever larger models fall on marginalized communities who are least likely to benefit from them [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=1&selection=315,18,316,12|Bender-2021 p. 610]] %%q: least likely to benefit from the progress achieved by large LMs%%. They urge researchers to report costs and evaluate work by the resources it consumes [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=1&selection=308,51,309,58|Bender-2021 p. 610]] %%q: reporting costs and evaluating works based on the amount of resources they consume%%.

## Proximal concern 2: bias

During training, language models acquire biased associations [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=11|S11]].

**Word embeddings first.** This has been well established for word embeddings since about 2017 (Caliskan et al., 2017; Bolukbasi et al., 2017) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=11|S11]]. One attempt to "debias" embeddings forces certain words, such as "doctor", into a non-gendered part of embedding space [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=11|S11]].

> [!figure] Scatterplot and word cloud: gender association in word embeddings
> Left, a scatterplot of occupations (Caliskan et al., 2017): the x-axis is the percentage of workers in the occupation who are women, the y-axis is the strength of association of the occupation word vector with female gender, and the points rise from lower left to upper right. Right, a word cloud (Bolukbasi et al., 2017) with words placed along a biased-to-okay scale, with "he" marked. ([[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=11|S11]])

**Modern LLMs encode bias too**, and this matters because LLMs may perpetuate bias when deployed in applications [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=12|S12]]. Ma et al. (2023) identified attention heads that exacerbate bias [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=12|S12]].

> [!figure] Heatmaps: which attention heads drive bias
> Grids of squares for BERT-base, RoBERTa-base and T5-small across four bias benchmarks (CrowS-Pairs, StereoSet, WinoBias, ImplicitStereo). A darker green square means that head, in that layer, is more responsible for bias. ([[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=12|S12]])

Systematic pruning of attention heads does reduce measured bias, and this did not impair performance on benchmarks like GLUE [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=13|S13]].

> [!figure] Line plots: pruning attention heads, CrowS-Pairs and StereoSet
> Two panels, (a) CrowS-Pairs and (b) StereoSet, plot stereotype detection performance against the number of pruned attention heads (0 to about 140) for two settings, bottom-up and top-down. Performance falls as more heads are pruned, which is the sense in which measured bias goes down. ([[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=13|S13]])

Different pre-trained language models (PLMs) may harbor diverse stereotypes toward minority groups, so using the same dataset to assess stereotype levels across all PLMs might underestimate certain stereotypes [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=14|S14]].

**Disparities across languages.** LLMs also show performance disparities as a function of language, and of sociocultural variation within a language [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=15|S15]]. Three options for responding are listed: systematic audits, diversifying data, and debiasing the models [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=15|S15]].

**Why the training data is the heart of it (Bender et al.).** Size does not guarantee diversity. At each step, from who participates online to what gets filtered out, the voices of people most likely to hew to a hegemonic viewpoint are more likely to be retained [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=4&selection=150,28,151,57|Bender-2021 p. 613]] %%q: the voices of people most likely to hew to a hegemonic viewpoint are also more likely to be retained%%. Filtering can make this worse: the cleaned corpus used for one trillion-parameter model discards any page containing a word from a list of about 400 "bad words", which also suppresses the influence of online spaces built by and for LGBTQ people [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=5&selection=23,3,27,37|Bender-2021 p. 614]] %%q: is cleaned, inter alia, by discarding any page containing one of a list of about 400%%.

Undocumented data is its own risk. Relying on ever larger datasets risks documentation debt: datasets that are both undocumented and too large to document post hoc [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=6&selection=98,44,99,65|Bender-2021 p. 615]] %%q: the datasets are both undocumented and too large to document post hoc%%.

Auditing for bias is not a complete fix either, because audits depend on automated toxicity or sentiment measures that may themselves be unreliable [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=5&selection=239,3,239,51|Bender-2021 p. 614]] %%q: But these systems themselves may not be reliable%%.

## Proximal concern 3: misinformation

> [!definition] Misinformation
> False or misleading information, sometimes intended to deceive [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=17|S17]].

There are two problems, one with no bad intent and one with it [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=17|S17]].

| | Problem #1: LLMs hallucinate | Problem #2: Bad actors |
| --- | --- | --- |
| Source [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=17\|S17]] | Even without bad intent, LLMs produce false statements | Bad actors could use LLMs to spread convincing propaganda |
| Examples [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=17\|S17]] | Bad medical advice, summarizing data incorrectly | The cost of producing content has fallen sharply |
| Cite | [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=17\|S17]] | [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=17\|S17]] |

Bender et al. describe the second problem too: bad actors can use LLMs to produce large quantities of seemingly coherent text on demand, with no investment in its truth [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=8&selection=203,0,204,44|Bender-2021 p. 617]] %%q: bad actors taking advantage of the ability of large LMs to produce large quantities of seemingly coherent texts%%.

### Hallucination

> [!definition] Hallucination
> Generated content that is unfaithful or nonsensical with respect to the provided source or question (Ji et al., 2023) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=19|S19]].

| Kind | What it means |
| --- | --- |
| Intrinsic hallucination | The generated text directly contradicts the provided source (e.g., in summarization) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=19\|S19]] |
| Extrinsic hallucination | The generated text cannot be verified nor falsified given the provided source, so it could even be correct [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=19\|S19]] |

Hallucination is an obvious problem, and it is unrealistic to rely on people to verify every output, so the question becomes whether hallucinations can be identified automatically [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=20|S20]]. Current evaluation metrics focus on specific tasks such as summarization or paraphrasing, and sometimes use other LLMs to measure alignment between source and target [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=21|S21]].

Empirically, RLHF does seem to help. Epistemologically, though, many questions remain about what it means to identify and mitigate a "hallucination", and it is an open question whether LLMs can still deceive [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=22|S22]].

### Identifying LLM-generated text

Stopping bad actors might require identifying LLM-generated content [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=23|S23]]. Four strategies are on the table.

| Strategy | Idea | Assumption or limit |
| --- | --- | --- |
| #1 | Interpretable features (e.g., surprisal, typos) | Assumes something statistically reliable distinguishes LLM text [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=24\|S24]] |
| #2 | Use one LLM to identify other LLMs | Assumes something statistically reliable distinguishes LLM text [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=24\|S24]] |
| #3 | "Watermarks" that mark LLM-generated text | Relies on the goodwill of LLM creators to add them [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=24\|S24]] |
| #4 | Skip the question: what matters is evaluating the content, not who made it | Brings you back to needing a reliable method to identify and mitigate misinformation [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=25\|S25]] |

This continues to be a hard problem [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=24|S24]]. These three are a subset of proximal harms, and they are issues right now, not theoretical ones [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=26|S26]].

## Longer-term concern 1: technological unemployment

The advent of LLMs like GPT-4 has raised concerns about automation, and the open question is how to study it in a principled way [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=28|S28]].

**History.** Technological unemployment has been discussed since at least Aristotle. Examples include artisan weavers displaced by the mechanized loom in the Industrial Revolution, and cashiers displaced by kiosks now. It has often resulted in unrest, including labor movements [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=29|S29]]. Economists generally agree on short-term impacts in specific sectors and still debate the long-term. The optimistic case is that the labor market is dynamic and new roles open up. The challenge is whether AI is different [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=29|S29]].

### "Are GPTs GPTs?" (Eloundou et al., 2023)

GPT here means "general-purpose technology" [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=30|S30]]. The study asks whether the impact of LLMs on the labor market can be predicted.

1. Take occupations and their task descriptions from the O*NET database [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=30|S30]].
2. Define *exposure*: whether an LLM or an LLM-enabled system could complete those tasks [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=30|S30]].
3. Rate each task at one of three levels [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=30|S30]]:
   - E0: the LLM has minimal impact.
   - E1: the LLM could decrease the time by about 50%.
   - E2: the LLM with additional software could decrease the time by about 50%.
4. Measure it with both human participants and GPT-4 [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=30|S30]].

> [!figure] Scatterplot: human and GPT-4 exposure ratings by occupation
> Each point is an occupation, with the human rating on the x-axis and the GPT-4 rating on the y-axis. The cloud runs from lower left to upper right, so humans and GPT-4 largely agree on exposure, with some spread. ([[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=31|S31]])

Occupation-level exposure results, with a description of each row [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=32|S32]]:

| | Human mean | Human std | GPT-4 mean | GPT-4 std | Description |
| --- | --- | --- | --- | --- | --- |
| α | 0.14 | 0.14 | 0.14 | 0.16 | % of occupations estimated to be >50% automatable by LLMs [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=32\|S32]] |
| β | 0.30 | 0.21 | 0.34 | 0.22 | % of occupations estimated to be >50% automatable by LLMs + software [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=33\|S33]] |
| ζ | 0.46 | 0.30 | 0.55 | 0.34 | % of occupations estimated to be >50% automatable by either LLMs or LLMs + software [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=34\|S34]] |

> [!figure] Curve plot: exposure to GPTs by occupation, against log annual wage
> Human exposure rating (y-axis) is plotted against log annual wage (x-axis, about 10 to 12) with a fitted curve and a shaded band. Exposure rises through the middle of the wage range and then levels off and dips slightly at the top. Takeaway: higher-wage occupations actually show more exposure risk. ([[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=36|S36]])

By skill: "science" and "critical thinking" have low estimated exposure, "programming" and "writing" have higher estimated exposure, and many jobs involving manual labor have lower estimated exposure [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=36|S36]].

### Limitations of the approach

| Limitation | Problem |
| --- | --- |
| #1 Subjective judgments | Human (and GPT-4) judgments of exposure may not correlate with actual exposure, and it is easy to overestimate how easy it is to do a job [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=38\|S38]] |
| #2 Tasks ≠ occupations | It is not clear how much an occupation can be "decomposed" into tasks. Our desire for routinization (the "assembly line model") may set the stage for automation [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=38\|S38]] |
| #3 Markets aren't fixed | Industries and markets can reorganize, so specific impacts must be distinguished from net impacts [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=38\|S38]] |

The method still predicts relatively high exposure for some occupations even given current capabilities. Policy debates cover worker retraining and basic income. For an individual there are two options: stay the course, since it is too hard to predict, or focus on thinking through problems, because even if GPT-4 (or 5) can generate code it may still struggle with synthesis and operationalization [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=39|S39]].

## Longer-term concern 2: existential risk

> [!definition] Existential risk
> Problems that could cause human extinction: deadly pandemic, nuclear war, climate tipping points, and, the question here, AI [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=41|S41]].

**The basic argument** [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=41|S41]]:
1. Humans "dominate" other species in part because of our intelligence.
2. Humans do not represent the theoretical maximum of intelligence.
3. An AI system could become superintelligent (more intelligent than humans).
4. A superintelligent system might, intentionally or accidentally, eliminate humanity.

**The golem problem** is the proposed mechanism: an autonomous AI tasked with a goal learns the wrong reward function, and optimizing for the wrong thing results in catastrophe [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=42|S42]]. An example [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=43|S43]]:

```mermaid
flowchart LR
    G["Find cures for deadly viruses"] --> AI[AI]
    AI --> R["Curing more deadly viruses gives me more points..."]
    R --> V["I'll create new deadly viruses!"]
```

Is something like this really plausible? That is the open question [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=43|S43]].

**How likely?** Karger et al. (2023) surveyed domain experts on their subjective estimates; estimates of the probability of extinction from AI by 2100 ranged from under 1% to 3% [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=44|S44]].

Not everyone agrees this is a useful perspective [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=44|S44]]:
- Critique #1: it is ungrounded, not based on anything that has ever happened [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=44|S44]].
- Critique #2: it distracts from present-day harms.
- Critique #3: more cynically, it makes current systems seem more impressive (scary) than they are, raising the stakes to raise more money [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=44|S44]].

## Harmonizing the proximal and the speculative

The tour has covered harms happening now (environmental cost, bias, misinformation) and speculative ones (unemployment, existential risk) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=45|S45]]. Whether they compete for attention has two answers.

| In conflict? | Compatible? |
| --- | --- |
| Finite resources and finite time, so you can't work on everything at once [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=46\|S46]] | Ultimately about alignment: we want models that align with values [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=46\|S46]] |

In each case you need frameworks for evaluating LLMs for "good behavior", and even a model that passes a safety benchmark may not be safe: it may have learned to "mask" bad behavior, or it may be safe only in the "sandbox" [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=47|S47]]. The sandbox worry is illustrated by digital organisms that evolved to recognize test inputs and halt their replication, "playing dead" (Lehman et al., 2019) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=47|S47]]. These problems apply both to near-term harms (bias) and to speculative ones (deception) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=47|S47]].

> [!figure] Line plot: covert and overt stereotypes, without and with human feedback
> From Hofmann et al. (2024): stereotype strength for covert stereotypes (light) and overt stereotypes (dark), compared without HF and with HF. The overt line falls from slightly above zero to below zero with HF, while the covert line stays roughly level. A model can look safe on one measure while bias persists on another. ([[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=47|S47]])

These questions are hard to answer. It is not just a technical problem: it is about human values, and not all humans have the same values. One proposal is a democratic "constitution" for AI [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=48|S48]].

**Existing models of harm mitigation** involve institutions [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=49|S49]]:

| Field | Response |
| --- | --- |
| Protection of human subjects | The Belmont Report (1979) resulted in institutional review boards (IRBs) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=49\|S49]] |
| Standards in bioethics | After CRISPR, the biomedical community grappled with appropriate use of gene-editing technology [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=49\|S49]] |
| Protecting consumers | The Food and Drug Administration (FDA) is tasked with protecting consumers from harm [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=49\|S49]] |

Bender et al. propose concrete practices for developers: weigh environmental and financial costs first [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=1&selection=318,33,319,18|Bender-2021 p. 610]] %%q: the first consideration should be the environmental cost%%, and run pre-mortem analyses that center hypothetical failures and ask team members to reverse engineer previously unanticipated causes [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=9&selection=147,0,148,27|Bender-2021 p. 618]] %%q: pre-mortem analyses center hypothetical failures and ask team members to reverse engineer%%.

> [!warning] Common confusion
> Proximal and speculative harms are not mutually exclusive. Resources are finite, but both are ultimately about alignment, and both are also about human values [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=46|S46]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=50|S50]].

### Stochastic parrots (Bender et al., 2021)

Seemingly coherent LLM text is dangerous because coherence is in the eye of the beholder: text generated by an LM is not grounded in communicative intent, any model of the world, or any model of the reader's state of mind [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=7&selection=156,27,158,7|Bender-2021 p. 616]] %%q: not grounded in communicative intent, any model of the world, or any model of the reader’s state of mind%%. An LM is a system for haphazardly stitching together sequences of linguistic forms it has observed in its vast training data, without any reference to meaning: a stochastic parrot [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=8&selection=4,56,6,41|Bender-2021 p. 617]] %%q: a system for haphazardly stitching together sequences of linguistic forms it has observed in its vast training data%%.

Larger LMs are also more susceptible to attacks that extract personally identifiable information from training data than smaller ones [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=9&selection=28,31,29,38|Bender-2021 p. 618]] %%q: larger LMs are more susceptible to this style of attack than smaller ones%%.

## Where LLMs go next

### Multimodal LLMs

> [!definition] Multimodal LLM (MLLM)
> An LLM that combines a language modality with one or more other input modalities, such as images or sound [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=53|S53]].

The motivation: text-only LLMs are commonly criticized as "ungrounded", so the obvious fix is to ground them with sensorimotor input. That is partly an engineering problem (how to represent another modality in a way the LLM architecture can handle) and partly a cognitive question (which multimodal architectures work best, and what that suggests about multimodal integration in the brain) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=53|S53]]. All MLLMs need a way to eventually integrate different modalities [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=54|S54]].

```mermaid
flowchart TD
    D["Dual Encoder Model: uses separate encoders for input modalities, with limited cross-talk"]
    F[Fusion Encoder Model]
    F --> S[Single-stream]
    F --> DS[Dual-stream]
```

[[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=54|S54]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=60|S60]]

**Dual-encoder models.** A dual-encoder model uses different encoders for distinct input modalities (text versus images), with limited and often late integration [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=56|S56]]. CLIP (Contrastive Language-Image Pre-training) is the example [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=56|S56]].
- Separate encoders (transformer models) for text and images; the image encoder generally is a vision transformer (ViT), which applies attention to a sequence of image patches [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=56|S56]].
- Training presents image/caption pairs together and uses contrastive learning: increase the similarity of true pairs and decrease the similarity of other pairs [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=57|S57]].
- CLIP eventually learns encodings of both text and images that minimize contrastive loss [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=57|S57]].

CLIP outperformed many other architectures at the time, even zero-shot [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=58|S58]]. In the comparison below, the gap between the two models widens from ImageNet to ImageNet V2 to ImageNet Rendition:

| Dataset | ImageNet ResNet101 | CLIP ViT-L |
| --- | --- | --- |
| ImageNet | 76.2% | 76.2% |
| ImageNet V2 | 64.3% | 70.1% |
| ImageNet Rendition | 37.7% | 88.9% |

[[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=58\|S58]]

**Single-stream fusion models.** A single-stream fusion model concatenates the input modalities, and the layers of the network operate collectively on that concatenated representation [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=62|S62]]. In ViLT (Kim et al., 2021), words go through a typical word embedding (often pre-trained embeddings) and the image is sliced into patches and projected into an embedding space, similar to ViT [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=63|S63]]. The embeddings from each modality are concatenated, and that new representation is what the transformer operates on: a "single stream" [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=64|S64]].

```mermaid
flowchart TD
    W["Word Embedding: a stone statue near an [MASK]"] --> T[Transformer Encoder]
    P[Linear Projection of Flattened Patches] --> T
    T --> ITM["Image Text Matching: Pooler, FC, True"]
    T --> MLM["Masked Language Modeling: MLP, office"]
```

[[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=65|S65]] Training objectives are image-text matching (determine whether image and text input are aligned) and masked language modeling (predict masked text from the contextualized vector) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=65|S65]].

**Dual-stream fusion models.** A dual-stream fusion model keeps separate representations for the input modalities but allows some cross-talk, often via attention [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=67|S67]]. BridgeTower (Xu et al., 2023) has separate text and visual encoders as CLIP does, but unlike CLIP it also has a cross-modal encoder. Unimodal encoder outputs are fed into it using bridge layers, which concatenate the unimodal representations [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=68|S68]].

```mermaid
flowchart LR
    TE[Textual Encoder] --> CM[Cross-Modal Encoder]
    VE[Visual Encoder] --> CM
```

[[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=68|S68]]

**Trade-offs, and which is more humanlike.**

| | Dual encoder | Fusion encoder |
| --- | --- | --- |
| Pros | Easier and more efficient to train [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=69\|S69]] | Allows deeper integration of modalities [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=69\|S69]] |
| Might be better for | Retrieval, etc. [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=69\|S69]] | Tasks like visual reasoning [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=69\|S69]] |

Which one is more humanlike is open, because there is still lots of debate about how humans integrate modalities [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=70|S70]]. Binder & Desai (2011) offer a spectrum of views, from disembodied cognition through grounding by interaction and embodied abstraction to strong embodiment, and the boxed level, where perception/action and cognition interact, raises the question of whether human integration looks more like a dual encoder [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=70|S70]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=71|S71]].

> [!figure] Diagram: spectrum of views on perception/action and cognition (Binder & Desai, 2011)
> Four stacked bars labeled Disembodied, Grounding by interaction, Embodied abstraction and Strong embodiment. Perception/Action (red) and Cognition (blue) are separate boxes in the first bar, linked by arrows in the second, blended in a gradient in the third, and fully merged (Perception/Action/Cognition) in the fourth. ([[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=70|S70]])

One popular idea is "convergence zones": relatively unimodal representations (sensory cortices) plus areas of integration (Damasio, 1989) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=72|S72]].

> [!figure] Brain diagram: convergence zones (Damasio, 1989)
> Two brain hemispheres with labeled regions: motor and premotor cortices, early and intermediate sensory cortices, and temporal and frontal "integrative" cortices, linked by arrows. ([[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=72|S72]])

Moving forward this may be an empirical question: which architectures perform best on which tasks, and which are best at predicting human behavior [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=73|S73]].

### The problem of "memory"

Most LLMs are transformers with fixed-length context windows, and if the input exceeds the window you are out of luck. This differs from humans, who have finite working memory but still seem to form abstractions as they process language [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=74|S74]].

| Approach | Notes |
| --- | --- |
| Train LLMs with bigger context windows | Current LLMs have more than 1M tokens, but this gets less efficient [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=75\|S75]] |
| Retrieval-augmented generation (RAG) | Embed "chunks" of context and search them based on the goal [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=76\|S76]] |
| Use LLMs with a "state" that can be updated | RNNs do this but are harder to train; maybe Mamba [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=77\|S77]] |
| Build an external memory or other cognitive system | Beyond LLM architecture; maybe like RAG, but better [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=78\|S78]] |

### Language agents and cognitive architectures

Rather than systems that rely on LLMs end to end, a more appropriate use may embed an LLM in a larger system and let it interact with the world: a language agent that selects and produces "actions" and reads out world "states" [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=79|S79]].

> [!definition] LLM-enabled cognitive architecture
> A principled way to use an LLM as a component of a modular system inspired by theories of human cognition [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=79|S79]].

Sumers et al. (2023) describe a potential model, built up in three steps [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=82|S82]]:

```mermaid
flowchart LR
    subgraph A["A: Classic LLM"]
        direction LR
        A1[Input] --> A2[LLM] --> A3[Output]
    end
    subgraph B["B: Language agent"]
        direction LR
        B1[Language Agent] -- Actions --> B2[Environment]
        B2 -- Observations --> B1
    end
    subgraph C["C: Cognitive language agent"]
        direction LR
        C1["Memory, Reasoning, Retrieval, Learning"] -- Actions --> C2[Environment]
        C2 -- Observations --> C1
    end
```

[[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=82|S82]] In A, the classic approach relies on the LLM for input and output. In B, the LLM is hooked up to an environment that it can influence. In C, the agent has cognitive "modules" such as memory and reasoning [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=82|S82]].

**Why bother?** There is a long history of symbolic cognitive models in computational cognitive science. Challenge #1 is that they are limited to domains using formal logic, and challenge #2 is that they require pre-specified rules. Maybe LLMs can help overcome both [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=83|S83]].

**The architecture's parts** [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=84|S84]]:

```mermaid
flowchart TD
    subgraph LTM[Long-term memory]
        PM["Procedural Memory: LLM + Agent Code"]
        SM[Semantic Memory]
        EM[Episodic Memory]
    end
    WM["Working Memory (Reasoning)"]
    DP[Decision Procedure]
    ENV["Dialogue / Physical / Digital"]
    PM -- Retrieval --> WM
    SM -- Retrieval --> WM
    EM -- Retrieval --> WM
    WM -- Learning --> PM
    WM -- Learning --> SM
    WM -- Learning --> EM
    PM -- Prompt, Parse --> DP
    DP <--> WM
    DP -- Actions --> ENV
    ENV -- Observations --> WM
```

[[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=84|S84]]

- **Procedural memory** is "implicit" (in the LLM weights) and "explicit" (written in the agent's code) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=85|S85]].
- **Semantic memory** could use a knowledge base, RAG, or other approaches [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=86|S86]].
- **Episodic memory** stores history from each "action cycle" [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=87|S87]].
- **Grounding** can occur via dialogue, a physical environment, or a digital environment such as a website or game [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=88|S88]].
- **Retrieval** reads representations from long-term memory into working memory (WM) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=88|S88]].
- **Learning** updates the memory bases with actions and representations from WM [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=89|S89]].

This is a high-level architecture, so different applications may implement it completely differently. It can be used to characterize existing language agents or to build new ones [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=90|S90]]. Two examples: SayCan (an LLM plus a robot) has procedural memory but no semantic memory, and Voyager (an LLM plus the Minecraft API) has procedural memory and reasons over environmental states [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=91|S91]].

### Applications

Academia and industry are both still working out applications beyond treating LLMs as research subjects [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=92|S92]].

| LLMs in science | LLMs in society |
| --- | --- |
| "Self-driving labs" | Enhancing the data feedback loop |
| Protein/gene language models | Medical chatbots |
| Studying social dynamics | Digital "assistants" |
| | Digital friends? |

[[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=92\|S92]]

**Language models for proteins.** Protein engineering is selecting or creating amino acid sequences with desirable properties, and researchers have recently explored it with transformers [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=94|S94]]. The recipe reuses a conditional language model, which generates word sequences given some context [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=95|S95]]. For proteins, the model generates protein sequences from control tags such as protein family [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=96|S96]]. It is trained on about 280M naturally evolved proteins from many different families [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=97|S97]]. ProGen is the resulting transformer, which generates amino acid sequences given context, and the proteins can be synthesized and tested [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=98|S98]].

> [!figure] Scatterplot and bar chart: ProGen's artificial proteins against natural ones
> Left, a scatterplot where artificial proteins (blue) cluster with natural proteins (red) in five families (glucosaminidase, glycoside hydrolase, pesticin, transglycosylase, phage lysozyme): ProGen constructs proteins that look like other members of the family. Right, a bar chart of percent functional for natural and artificial proteins in each family. In general the artificial proteins pass tests of "functionality", which could accelerate scientific progress. ([[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=99|S99]])

**Studying social dynamics.** Researchers are building populations of LLMs to test how social dynamics emerge in different environments [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=101|S101]]. The conceptual innovations [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=101|S101]]:
- **Memory stream**: a long-term module that records an agent's experiences in language.
- **Reflection**: synthesizes specific memories into "higher-order" representations over time, which enables more storage.
- **Planning**: translates reflection results into action plans.

In some cases researchers identify "emergent" (not pre-programmed) behaviors [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=102|S102]]. Information diffusion is one: as agents engage in dialogue, "information" can spread through the population, as when one agent's news about running for mayor reaches another agent [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=102|S102]]. Agents also coordinate behavior for planning, such as a Valentine's Day party [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=103|S103]]. These agents can be considered a cognitive architecture [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=105|S105]].

**Wrap-up.** The frontier has many possible directions: multimodal LLMs, modified architectures and embedded agents, and applications to science and society. It is hard to say where this goes next, and applications will often depend on the goal and not be foreseen by people working with LLMs now. Knowing how LLMs work, and where they succeed and fail, can help shape future work [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=107|S107]].

## Know for the exam

- [ ] Name the three places LLM harm can come from (training, deployment, effects), and sort these harms into proximal and longer-term [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=3|S3]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=26|S26]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=27|S27]]
- [ ] Explain why a footprint estimate depends on what is counted (training, inference, energy source) and why BLOOM emitted less [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=6|S6]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=7|S7]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=8|S8]]
- [ ] Describe two responses to environmental cost: efficient models and green energy [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=9|S9]]
- [ ] Explain how LLMs acquire and perpetuate bias, and name the three options for responding (audits, diversify data, debias) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=11|S11]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=12|S12]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=15|S15]]
- [ ] Define misinformation, hallucination, intrinsic versus extrinsic hallucination [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=17|S17]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=19|S19]]
- [ ] Compare the four strategies for identifying LLM-generated text, and state each one's assumption [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=24|S24]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=25|S25]]
- [ ] Describe the Eloundou et al. approach (exposure E0, E1, E2), its main findings, and its three limitations [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=30|S30]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=36|S36]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=38|S38]]
- [ ] State the basic existential-risk argument, the golem problem, and the three critiques [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=41|S41]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=42|S42]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=44|S44]]
- [ ] Explain how proximal and speculative harms can be both in conflict and compatible, and why alignment ties them together [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=46|S46]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=50|S50]]
- [ ] Give examples of institutional harm mitigation (IRBs, bioethics standards, FDA) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=49|S49]]
- [ ] Define multimodal LLM, and compare dual-encoder (CLIP), single-stream fusion (ViLT) and dual-stream fusion (BridgeTower) models [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=53|S53]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=56|S56]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=62|S62]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=67|S67]]
- [ ] Name four approaches to the LLM memory problem [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=74|S74]]
- [ ] Distinguish a classic LLM, a language agent and a cognitive language agent, and name the memory types in Sumers et al.'s architecture [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=82|S82]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=85|S85]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=86|S86]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=87|S87]]
- [ ] Give examples of LLM applications in science and society (ProGen, social-dynamics agents) [[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=92|S92]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=98|S98]][[COGS 150 Lecture 10 Slides - Risks and the Future.pdf#page=101|S101]]
- [ ] Define stochastic parrot and explain why coherent LM text can mislead [[Bender et al. (2021) Dangers of Stochastic Parrots.pdf#page=8&selection=4,56,6,41|Bender-2021 p. 617]] %%q: a system for haphazardly stitching together sequences of linguistic forms it has observed in its vast training data%%
