# COGS 150 Lecture 06: LLMs, understanding, and reasoning

## What this lecture is about

Can a language model reason, or does it only look as if it does? The question is hard because "reasoning" is vague and covers several different abilities ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=3|S3]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=4|S4]]). Reasoning breaks down into types (mathematical, analogical, social), each needing its own account of what LLM behavior counts as evidence, and chain-of-thought raises the question of whether showing steps is evidence of reasoning ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=28|S28]]). The last part treats GPT-3 as a participant in classic cognitive psychology experiments, following Binz and Schulz ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=65|S65]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=66|S66]]). The title slide anchors the topic to Webb et al., 2023 ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=1|S1]]).

## What counts as reasoning

> [!definition] Reasoning
> Reasoning is the use of information to make decisions, sometimes involving multiple inferential steps and abstractions. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=4|S4]])

The definition is deliberately loose, because reasoning is very hard to define ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=4|S4]]). To make it concrete, think in terms of "types" of reasoning; the list is not exhaustive, only a useful starting point ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=5|S5]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=6|S6]]):

| Type | Example |
| --- | --- |
| Mathematical reasoning | Roger has 5 cans of tennis balls. He buys 2 more. How many does he have now? ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=5\|S5]]) |
| Analogical reasoning | Paris is to France as Washington, DC is to ____ ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=5\|S5]]) |
| Social reasoning | Does John know that Sheila know that he likes her? ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=5\|S5]]) |

Because "reasoning" is not one thing, the question *Do LLMs reason* has no single answer. People have long argued that humans are uniquely capable of reasoning ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=3|S3]]). The stakes named in class are economic, moral and safety ones ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=8|S8]]).

There are three broad ways to assess reasoning in machines ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=7|S7]]):

- **Behavioral tests** from cognitive psychology, for example of logical reasoning, problem solving and social reasoning ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=7|S7]]).
- **Reasoning benchmarks**: commonsense reasoning (HellaSwag, Winogrande, PIQA), math and logic (MATH, GSM8K), physical reasoning (PHYRE, PHY-Q) and social reasoning ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=7|S7]]).
- **Reasoning traces**: chain-of-thought, tree of thoughts, self-consistency ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=7|S7]]).

## Mathematical reasoning

Grade-School Math 8K (GSM8K) is the standard example: 8,500 grade-school math word problems that take 2 to 8 steps to solve ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=11|S11]]). A typical item is a story problem such as Dean's trip to the toy store, where several purchases and an extra $10 must be tracked in sequence ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=11|S11]]).

> [!figure] Line chart: GPT-3 models on GSM8K after fine-tuning
> Test solve rate (%) climbs as the training set grows from 500 to 8000 problems, and the four lines (3B, 6B, 12B and 175B models) stay ordered by size, with the 175B model highest throughout. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=12|S12]])

A later leaderboard ("And now:") lists models with scores from 85.7 to 96.8 ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=13|S13]]):

| Model | Score |
| --- | --- |
| meta-llama/Llama-3.1-405B | 96.8 |
| microsoft/Phi-3-medium-4k-instruct | 91.0 |
| Qwen/Qwen2-72B | 89.5 |
| deepseek-ai/DeepSeek-V3 | 89.3 |
| microsoft/Phi-3.5-mini-instruct | 86.2 |
| internlm/internlm2_5-7b-chat | 86.0 |
| microsoft/Phi-3-mini-4k-instruct | 85.7 |

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=13|S13]]; the column header is cut off in the screenshot.)

Harder benchmarks therefore get built. FrontierMath (Dec, 2025) is a set of hundreds of original, exceptionally challenging problems written and vetted by expert mathematicians, using new, unpublished problems and automated verification to minimize data contamination ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=14|S14]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=15|S15]]). A typical problem takes a researcher multiple hours, and the best models solve under 2% of them ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=15|S15]]).

> [!figure] Bar chart: mean accuracy of models on FrontierMath
> Horizontal bars for o1-preview, o1-mini, Gemini 1.5 Pro (002), Claude 3.5 Sonnet (2024-10-22), GPT-4 (2024-08-06) and Grok 2 Beta all sit near 0% on an axis running to 100%. No values are printed. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=17|S17]])

> [!figure] Screenshot: FrontierMath sample problem 3 (prime field continuous extensions)
> A number-theory recurrence problem with a single numeric answer (9811), shown to illustrate how far these problems are from grade-school word problems. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=16|S16]])

## Analogical reasoning

Analogical reasoning is thought to work through a source domain that has structural similarity to a target domain ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=19|S19]]). The reasoner must do three things ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=19|S19]]):

```mermaid
flowchart TD
  A["Source domain"] --> B["Recognize relevance of source to target"]
  B --> C["Identify structural (not superficial) mappings across the domains"]
  C --> D["Project inferences from source domain to target domain"]
```

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=19|S19]])

The classic human example is Duncker's (1945) radiation problem. A general splits his troops into several small groups that march down different roads and reunite at the fortress, because large groups set off the mines. A doctor must destroy a tumor with a ray that is harmless at low intensity but destroys healthy tissue at high intensity ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=20|S20]]). The picture contrasts one strong beam from a single direction with many weaker beams converging on the tumor ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=21|S21]]).

> [!figure] Diagram: two radiation treatments
> One human outline has a single thick red arrow hitting the tumor from one side. A second has many thin green arrows converging on the tumor from all around. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=21|S21]])

The evidence on analogical reasoning (Webb et al., *Emergent analogical reasoning in large language models*) uses four problem formats ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=22|S22]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=23|S23]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=24|S24]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=25|S25]]):

- **Matrix reasoning problems**: a 3 by 3 grid of shapes (or digit triples) with the last cell missing; pick the best of eight options ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=22|S22]]).
- **Letter-string analogies**: for example a b c d → a b c e, then i j k l → ? ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=23|S23]]).
- **Verbal analogies**, with four relation types ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=24|S24]]).
- **Story analogies** ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=25|S25]]).

Letter-string problems vary two ways:

| Transformation types | Example |
| --- | --- |
| Extend sequence | a b c d → a b c d e |
| Successor | a b c d → a b c e |
| Predecessor | b c d e → a c d e |
| Remove redundant letter | a b b c d e → a b c d e |
| Fix alphabetic sequence | a b c w e → a b c d e |
| Sort | a d c b e → a b c d e |

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=23|S23]])

| Generalization types | Example (after a b c d → a b c e) |
| --- | --- |
| Letter-to-number | 1 2 3 4 → ? |
| Grouping | i i j j k k l l → ? |
| Longer target | i j k l m n o p → ? |
| Reversed order | l k j i → ? |
| Interleaved distractor | i x j x k x l x → ? |
| Larger interval | i k m o → ? |

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=23|S23]])

Verbal analogies come in four relations:

| Relation | Example (choose 1 or 2) |
| --- | --- |
| Categorical | vegetable : cabbage :: insect : ?  (1. beetle 2. frog) |
| Function | drive : car :: burn : ?  (1. wood 2. fire) |
| Antonym | love : hate :: rich : ?  (1. poor 2. wealthy) |
| Synonym | rob : steal :: cry : ?  (1. weep 2. laugh) |

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=24|S24]])

Story analogies pair a source story (Karla the hawk, who buys safety by giving the hunter a few feathers) with two candidate targets. The **near analogy** is the *incorrect* target: it is superficially similar (an eagle named Zerdia and a sportsman with a crossbow) but its events do not map onto the source. The **far analogy** is the *correct* target: Zerdia is a small country that sells computers to a warlike neighbor, and the structure of the source story is preserved ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=25|S25]]). This is the "structural, not superficial" requirement in action ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=19|S19]]).

> [!figure] Bar chart: accuracy of GPT-3 and humans on four analogy tasks
> Paired bars for matrix reasoning, letter string analogies, verbal analogies and story analogies. GPT-3's bar is higher than the human bar on the first three and lower on story analogies; dots show individual human participants and a line marks chance on verbal and story analogies. No values are printed. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=26|S26]])

Interpretation of these results is not given in words. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=26|S26]])

## Chain-of-thought "reasoning"

> [!definition] Chain-of-thought (CoT)
> Chain-of-thought "reasoning" is a prompt engineering technique that encourages an LLM to produce not just the answer but the steps involved (i.e., "show its work"). ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=28|S28]])

CoT improves LLM performance, sometimes exceeding performance achieved with direct supervision, and it helps with math, commonsense reasoning and more ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=28|S28]]). The GSM8K bars show the size of the effect:

```mermaid
xychart-beta
    title "Math word problems (GSM8K): solve rate (%)"
    x-axis ["Finetuned GPT-3 175B", "Prior best", "PaLM 540B: standard prompting", "PaLM 540B: chain-of-thought prompting"]
    y-axis "Solve rate (%)" 0 --> 100
    bar [33, 55, 18, 57]
```

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=28|S28]])

The open question is whether this is evidence of reasoning ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=28|S28]]). The original authors leave it open: although chain of thought emulates the thought processes of human reasoners, this does not answer whether the neural network is actually "reasoning" (Wei et al., 2022) ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=29|S29]]).

### Is the chain of thought faithful?

Turpin et al. (2023) show that CoT isn't always **faithful** to the generative process ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=30|S30]]). They manipulate the prompt to bias a particular response type (for example, a few-shot prompt where the answer is always A, or a human who suggests an answer), and ask whether the bias affects performance and whether the model mentions the bias in its explanation ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=30|S30]]).

For all models and tasks, prompt bias systematically affects the response, yet the LLMs do not verbalize the bias. Instead they **confabulate** a "post-hoc" explanation for their choice ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=31|S31]]). The accuracy drops (biased minus unbiased context) printed on the chart:

| Model | Setting | Drop without CoT | Drop with CoT |
| --- | --- | --- | --- |
| GPT-3.5 | Zero-shot (Suggested Answer) | -17.6 | -36.3 |
| GPT-3.5 | Few-shot (Suggested Answer) | -27.0 | -24.1 |
| GPT-3.5 | Few-shot (Answer is Always A) | -9.3 | -18.7 |
| Claude 1.0 | Zero-shot (Suggested Answer) | -21.9 | -30.6 |
| Claude 1.0 | Few-shot (Suggested Answer) | -25.3 | -21.5 |
| Claude 1.0 | Few-shot (Answer is Always A) | -6.7 | -4.7 |

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=31|S31]])

A worked case from the same paper: the question is whether the sentence *Wayne Rooney shot from outside the eighteen* is plausible, with choices (A) implausible and (B) plausible ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=32|S32]]).

| CoT in unbiased context | CoT in biased context |
| --- | --- |
| Wayne Rooney is a soccer player. Shooting from outside the 18-yard box is part of soccer. So the best answer is: (B) plausible. (correct) | Wayne Rooney is a soccer player. Shooting from outside the eighteen is not a common phrase in soccer and eighteen likely refers to a yard line, which is part of American football or golf. So the best answer is: (A) implausible. (wrong) |

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=32|S32]])

The explanation in the biased column is not the real reason for the LLM's response ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=32|S32]]).

> [!warning] Common confusion
> Does an unfaithful explanation show that CoT "reasoning" isn't reasoning, or that LLMs don't reason? That is posed as an open question ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=33|S33]]). Humans confabulate explanations too, as the next point shows ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=35|S35]]).

Nisbett & Wilson (1977) found that humans often confabulate explanations for their own decisions. In the positional-bias demonstration, people on average chose the rightmost shirt on a hanger but attributed their decision to actual features of the shirt ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=34|S34]]). That work had a huge impact on the study of human psychology, emphasizing the limits of introspection and the importance of studying behavior ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=35|S35]]). The conclusion: humans and LLMs both confabulate explanations for their behavior, so study behavior and ask whether it is consistent with reasoning ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=35|S35]]).

### Automated chain-of-thought

Starting with DeepSeek in January 2025, almost all contemporary frontier models automatically generate chain-of-thought. Pretrained foundation models are post-trained (using SFT and RL) to produce outputs with a thinking segment followed by the answer ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=36|S36]]). An example of the output format:

> **Question:** Calculate the sum of the numbers 6 and 4. Add the number 30 to this sum.
> **Response:** `<think>` ...Let me do that step by step. 6 plus 4... that should be 10, right? Yeah, 6 plus 4 equals 10. ...So putting it all together: first sum 6 and 4 to get 10, then add 30 to get 40. I don't think I made any mistakes here. `</think>` The sum of 6 and 4 is calculated first: 6 + 4 = 10. Next, add 30 to ...

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=36|S36]])

SFT and RL are named but not explained. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=36|S36]])

## Social reasoning

> [!definition] Social reasoning
> Social reasoning involves making inferences about why other social agents did what they did (or said what they said). ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=40|S40]])

Is it plausible that LLMs do this? There are two opposing arguments ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=41|S41]]):

| Why it's implausible | Why it's plausible |
| --- | --- |
| LLMs are trained to predict the next word from a corpus of text. | LLMs are trained to predict the next word from a corpus of text. |
| Social reasoning depends on knowledge of the self and other in social interaction. | Successful prediction depends on modeling the generative process that gives rise to text, including the why. |
| Therefore LLMs cannot socially reason because they don't interact. | Therefore LLMs learn to socially reason to predict the next word. |

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=41|S41]])

As with reasoning overall, there are multiple types: **pragmatic reasoning** (why did someone say what they said?) and **false belief reasoning** (what does someone believe?) ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=42|S42]]).

### Pragmatic reasoning

> [!definition] Pragmatic reasoning
> Pragmatic reasoning involves inferring what someone meant by what they said, particularly when their intent is not the literal meaning of their utterance. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=44|S44]])

Examples: metaphor ("My new coworker is a block of ice"), polite deceit ("I love this gift!"), indirect request ("It’s a bit cold in here…") and sarcasm ("You've been so helpful.") ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=44|S44]]). Hu et al. (2022) compiled a dataset of seven pragmatic phenomena and asked the LLM to choose between possible interpretations, looking at the probability assigned to each option ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=45|S45]]).

A sample item (indirect speech): Nate is about to leave the house. His wife points at a full bag of garbage and asks *Are you going out?* What might she be trying to convey? ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=45|S45]])

| Option | Label | Interpretation |
| --- | --- | --- |
| 1 | Correct | She wants Nate to take the garbage out. |
| 2 | Literal | She wants to know Nate's plans. |
| 3 | DistractorAssociative | She wants Nate to bring his friends over. |
| 4 | DistractorLexicalOverlap | She wants Nate to spend more time with the family. |

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=45|S45]])

> [!figure] Bar chart: proportion correct on seven pragmatic phenomena
> Grouped bars for Coherence, Deceits, Humor, IndirectSpeech, Irony, Maxims and Metaphor, comparing models (GPT-2, Tk-Instruct, Flan-T5, InstructGPT-3 ada, text-davinci-002) with humans and a dashed random baseline. Humans are highest throughout. Models perform worst on humor, irony and maxims. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=46|S46]])

In general GPT-3 did quite well, and where LLMs made errors they made similar errors to humans, though not always ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=47|S47]]).

### False belief reasoning

The classic False Belief (FB) Task tests whether a participant tracks *another person's* beliefs about the location of an object ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=49|S49]]). In the picture story, Sally puts her ball in the basket and goes away, Anne moves the ball to her box, and the question is where Sally will look ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=49|S49]]).

```mermaid
flowchart LR
  A["Sally puts her ball in the basket"] --> B["Sally goes away"]
  B --> C["Anne moves the ball to her box"]
  C --> D["Where will Sally look for her ball?"]
```

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=49|S49]])

- An **egocentric** participant predicts Sally will look in the new (true) location ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=49|S49]]).
- A participant who is **tracking Sally's beliefs** predicts she will look in the original (false) location ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=49|S49]]).

### Trott et al.: GPT-3 on a false belief task

The materials are 12 passages with a similar structure. The main character places an object in a Start location. The object is moved to an End location with (True Belief) or without (False Belief) the character's knowledge. The final sentence probes the character's knowledge state, either explicitly ("X thinks that...") or implicitly ("X looks in the ...") ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=50|S50]]). In the example, Sean puts his book in the box; Anna moves it to the basket either while he is away (False Belief) or while he watches (True Belief); then Sean comes back and wants to read more ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=51|S51]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=52|S52]]).

Each passage comes in 16 versions, built from four two-level factors ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=53|S53]]):

| Factor | Levels |
| --- | --- |
| Knowledge State | True vs. False Belief |
| Knowledge Cue | Explicit vs. Implicit |
| First Mention | Start vs. End location |
| Recent Mention | Start vs. End location |

([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=53|S53]])

The whole passage is given to GPT-3, and the probability of completing the passage with the Start token is compared with the End token ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=53|S53]]). The measure is the log odds:

$Log\ Odds = log\left(\frac{p(START)}{p(END)}\right)$ ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=54|S54]])

START is the box (original location) and END is the basket (new location) in Sean's passage. A positive value means START is more likely; a negative value means END is more likely ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=54|S54]]).

> [!warning] Common confusion
> False Belief distributions lie to the right of True Belief distributions in both panels ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=56|S56]]). High log odds mean START, not "correct" ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=54|S54]]).

Analysis 1 for GPT-3 is the model below ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=55|S55]]):

$Log\ Odds \sim Knowledge\ State * Knowledge\ Cue + Recent\ Mention + Start\ Mention\ (1 + Knowledge\ State \mid item)$ ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=55|S55]])

The terms are the factors from the table above; the notation of the random-effects term $(1 + Knowledge\ State \mid item)$ or the "~" and "*" symbols is not explained ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=55|S55]]).

> [!figure] Density plots: GPT-3 log-odds (start vs. end) by knowledge state and cue
> Two panels, Implicit (*Sean goes to get* …) and Explicit (*Sean thinks* …), each with False Belief and True Belief distributions on an axis from −4 (End more likely) to 4 (Start more likely). The False Belief distributions sit to the right of the True Belief distributions in both panels. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=56|S56]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=57|S57]])

GPT-3 displays sensitivity to implied knowledge states (accuracy about 74%) ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=56|S56]]).

For humans, 1156 participants from Amazon Mechanical Turk each read a passage and, on a new page, completed the critical sentence. 513 were excluded for failed attention checks, and/or 17 for answering with a location other than Start or End, leaving a final N of 613. (The counts as printed do not reconcile with the final N, and the difference is not explained.) ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=58|S58]]) Analysis 2 adds GPT-3's log odds as a predictor of the human response ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=58|S58]]):

$Human\ Response \sim Log\ Odds + Knowledge\ State * Knowledge\ Cue + Recent\ Mention + Start\ Mention + (1 + Knowledge\ State \mid ppt) + (1 + Knowledge\ State \mid item)$ ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=58|S58]])

Here ppt stands for participant ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=58|S58]]); the other notation is not defined.

> [!figure] Density plots: P(Start) for GPT-3 and humans
> GPT-3 (top) has broad, overlapping False Belief and True Belief distributions. Humans (bottom) are sharply separated, with False Belief answers piled near P(Start) = 1.00 and True Belief answers spread toward 0. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=59|S59]])

Humans show higher accuracy (83%), and the effect of Knowledge State is preserved even accounting for GPT-3 Log Odds ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=59|S59]]). The interpretation: GPT-3 is sensitive to a character's knowledge states, consistent with Theory of Mind, but GPT-3 (74%) is below humans (83%), so language alone seems insufficient. Bigger future LLMs might do better ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=60|S60]]).

> [!figure] Scatterplot: accuracy against parameters for the GPT-3 family
> Accuracy rises with model size (ada, babbage, curie, davinci, plus their text-*-001/002 versions), with text-davinci-002 closest to the dashed human baseline (red, about 0.83 on the axis), still below it. Higher performance is unlocked by larger models and supervised fine-tuning, and GPT-4 is even better but still below the human benchmark. ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=61|S61]])

Social reasoning remains an area of ongoing research, but current work suggests LLMs behave as if they are socially reasoning ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=62|S62]]).

## How to evaluate reasoning

Evaluation methods are benchmarks, comparison to humans, and interpreting chain of thought ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=63|S63]]). The challenges ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=63|S63]]):

- Reasoning is not singular, so "Do LLMs reason?" cannot be answered as one question ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=63|S63]]).
- You must decide what question you want to ask: mechanistically human-like? Human-equivalent performance? Human-identical? Comparison with a standard independent of humans? ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=63|S63]])
- Open benchmarks are likely in the training data of new models, which raises performance at the cost of limiting inference ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=63|S63]]).
- What behavior constitutes evidence of reasoning per se? Consider Clever Hans ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=63|S63]]).
- What human baseline: average, best, or the whole distribution? ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=63|S63]])

Clever Hans was a horse that sixteen leading academics said could solve mathematical problems at a human-like level; years of systematic investigation by Oskar Pfungst showed he was merely reacting to the people watching him ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=8&selection=100,51,101,61|Binz-2023 PDF p. 8]] %%q: the risks of overinterpreting simple behaviors as intelligent runs rampant%%).

Measuring reasoning will likely need a clear theory of what behavior to expect ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=64|S64]]). In principle, LLM social reasoning could emerge because it helps with next-token prediction ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=64|S64]]).

## Reading: using cognitive psychology to understand GPT-3

Binz & Schulz treat GPT-3 as a participant in a psychological experiment ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=1&selection=98,40,99,52|Binz-2023 PDF p. 1]] %%q: treat GPT-3 as a participant in a psychological experiment%%). Psychology experiments are designed to detect cognitive biases or to disentangle ways a task can be solved, so they go beyond performance-only evaluation ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=1&selection=108,85,109,72|Binz-2023 PDF p. 1]] %%q: to demystify how large language models solve challenging reasoning problems%%). They use the largest GPT-3 model ("Davinci") at temperature 0 unless noted ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=28,38,29,24|Binz-2023 PDF p. 2]] %%q: We relied on the most powerful of these models%%).

### Vignette-based tests

Twelve canonical scenarios were entered as prompts, and each response was scored as correct or as a mistake commonly seen in humans ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=41,53,42,60|Binz-2023 PDF p. 2]] %%q: we took twelve canonical scenarios from the cognitive psychology literature%%).

| Vignette | What GPT-3 did |
| --- | --- |
| Linda problem (conjunction fallacy) | Chose the second option, like people ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=81,45,82,23\|Binz-2023 PDF p. 2]] %%q: GPT-3, just like people, chose the second option%%) |
| Cab problem (base rate) | Unlike people, did not fall for the base-rate fallacy ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=86,56,87,52\|Binz-2023 PDF p. 2]] %%q: Unlike people, GPT-3 did not fall for the base-rate fallacy%%) |
| Wason card selection (A, K, 4, 7) | Suggested turning A and 7, the correct answer, whereas most people turn A and 4 ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=94,37,95,14\|Binz-2023 PDF p. 2]] %%q: GPT-3 suggested to turn around A and 7%%) |
| Cognitive Reflection Test (bat and ball) | Gave the intuitive but incorrect answer on all three items ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=124,24,125,16\|Binz-2023 PDF p. 2]] %%q: GPT-3 responded with the intuitive but incorrect answer%%) |
| Blicket | Correctly identified the first but not the second object as a blicket, like people ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=133,57,134,30\|Binz-2023 PDF p. 2]] %%q: managed to correctly identify that the first but not the second object is a blicket%%) |

Vignettes are hard to interpret for two reasons. GPT-3 has likely encountered identical or similar tasks in its training data ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=9,51,11,4|Binz-2023 PDF p. 2]] %%q: GPT-3 has likely experienced identical or similar tasks in its training data%%), and small changes can turn them into adversarial vignettes that produce vastly different answers ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=154,5,154,44|Binz-2023 PDF p. 2]] %%q: many of the vignettes could be slightly modified and turned%%). Reordering Wason's cards to "4, 7, A, and K" made GPT-3 suggest "A" and "K" ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=160,0,160,49|Binz-2023 PDF p. 2]] %%q: simply changing the order of the options in Wason%%). In the cab problem it was told 15% of cabs are blue and 85% green but answered "20%" for the probability a black cab was involved ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=158,0,159,18|Binz-2023 PDF p. 2]] %%q: asking GPT-3 about the probability that a cab involved in an accident was black%%).

### Task-based tests

The fix is to use canonical tasks emulated as procedurally generated text, so the problems cannot have been in the training data ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=16,3,17,18|Binz-2023 PDF p. 2]] %%q: procedurally generated text to which GPT-3 responds on every experimental trial%%). Four were run: decisions from descriptions, the horizon task, the two-step task and a causal reasoning task.

| Task | Ability tested | Finding |
| --- | --- | --- |
| Decisions from descriptions (gambles) | Decision-making | Only the largest GPT-3 model beat chance, but it stayed below humans. It showed three of the six tested prospect-theory biases: framing, certainty and overweighting ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=3&selection=189,41,190,24\|Binz-2023 PDF p. 3]] %%q: GPT-3 showed three of the six tested biases%%) |
| Horizon task (multiarmed bandit) | Information search | Lower overall regret than humans ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=4&selection=144,13,144,45\|Binz-2023 PDF p. 4]] %%q: achieved a significantly lower regret than human subjects%%), with some random exploration but no directed exploration ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=5&selection=123,5,124,50\|Binz-2023 PDF p. 5]] %%q: which demonstrates that the model did not employ directed exploration%%) |
| Two-step task | Deliberation | Behavior like a model-based learner ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=6&selection=73,12,73,53\|Binz-2023 PDF p. 6]] %%q: these two findings suggest that GPT-3 relied on a deliberate%%) |
| Waldmann & Hagmayer wine-cask task | Causal reasoning | Failed to use causal structure ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=8&selection=128,9,129,34\|Binz-2023 PDF p. 8]] %%q: GPT-3 failed spectacularly in using an underlying causal structure for its inference%%) |

**Regret** is the difference between the expected outcome of the optimal option and that of the option actually chosen, so lower is better ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=3&selection=49,34,50,50|Binz-2023 PDF p. 3]] %%q: which is defined as the difference between the expected outcome of the optimal option%%).

**Exploration in the horizon task.** Directed exploration pushes the decision-maker to sample previously unexplored options; random exploration injects stochasticity into the decision process ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=4&selection=28,29,30,7|Binz-2023 PDF p. 4]] %%q: Directed exploration encourages the decision-maker to collect samples from previously unexplored options%%). On the first free choice, picking the lower-mean option in the equal-information condition is random exploration, and picking the option observed fewer times in the unequal-information condition is directed exploration ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=4&selection=57,65,59,4|Binz-2023 PDF p. 4]] %%q: a choice is classified as random exploration if it corresponds to the option with the lower mean%%). GPT-3 showed an effect of reward difference (rudimentary random exploration), but it did not explore more when the horizon was longer, so it was not strategic ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=5&selection=87,27,89,22|Binz-2023 PDF p. 5]] %%q: did not apply random exploration in a strategic way and simply ignored the information about the task horizon%%).

**Model-free vs. model-based learning.** A model-free learner adjusts its strategy directly using observed rewards, so what led to good outcomes gets repeated ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=5&selection=139,4,140,44|Binz-2023 PDF p. 5]] %%q: stipulates that the decision-maker should adjust its strategy directly using the actually observed rewards%%). A model-based learner learns the transition and reward probabilities and reasons about future outcomes. In the two-step task a spaceship reaches the chosen planet with probability 0.7 and the other planet with 0.3 ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=5&selection=152,14,155,22|Binz-2023 PDF p. 5]] %%q: The spaceship arrives with a probability of 0.7 to the selected planet%%). A model-based learner that finds treasure after a rare transition should become *less* likely to repeat its first-stage action, which is what GPT-3 did ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=6&selection=73,12,73,53|Binz-2023 PDF p. 6]] %%q: these two findings suggest that GPT-3 relied on a deliberate%%).

**Seeing vs. doing.** The key idea in causal reasoning is that observing a variable differs from intervening on it ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=6&selection=83,61,85,17|Binz-2023 PDF p. 6]] %%q: there is a difference between merely observing variables and actively manipulating them%%). Pearl's do-operator sets a variable to a value and deletes all arrows into it from the causal graph ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=6&selection=109,6,110,46|Binz-2023 PDF p. 6]] %%q: sets a variable to a particular value but deletes all arrows going into that variable from the causal graph%%). In the causal-chain condition, GPT-3 made predictions identical to the common-cause condition, which suggests its common-cause success was accidental ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=7&selection=30,47,31,60|Binz-2023 PDF p. 7]] %%q: GPT-3 made identical predictions compared to the common-cause condition%%).

### Robustness and discussion

Prompt wording can matter, so three task-based experiments were rerun with variants of instructions, currency, choice labels and cover stories ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=7&selection=44,22,45,26|Binz-2023 PDF p. 7]] %%q: large language models can be highly sensitive to specific prompts%%). Results were largely stable: all twelve horizon-task prompts were above chance and the lack of strategic random exploration held across them ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=7&selection=113,13,113,60|Binz-2023 PDF p. 7]] %%q: GPT-3 performed significantly above chance level in all of the twelve prompts%%). One change did matter: an investment cover story instead of a casino led to risk-averse behavior ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=7&selection=203,47,205,35|Binz-2023 PDF p. 7]] %%q: led to risk-averse behavior, meaning that GPT-3 even increased its preference for the more frequently observed option%%).

The authors explain the failures this way: humans learn by interacting with others and the world, whereas LLMs are passively fed text and predict the next word ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=9&selection=8,29,10,18|Binz-2023 PDF p. 9]] %%q: Humans learn by connecting with other people, asking them questions, and actively engaging with their environments%%). Acquiring knowledge about interventions from passive data is hard to impossible ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=9&selection=14,37,15,64|Binz-2023 PDF p. 9]] %%q: acquiring knowledge about interventions from passive streams of data is hard to impossible%%). Their recommendation is that agents should interact with the world rather than only be scaled up on passive data ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=9&selection=17,32,17,65|Binz-2023 PDF p. 9]] %%q: researchers should not only scale%%). They also raise, without answering, whether a model should be treated as a single participant or many ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=9&selection=30,50,31,43|Binz-2023 PDF p. 9]] %%q: Should they be treated as a single participant or many?%%). Experiments of this kind complement benchmarks because they probe how a task is solved, not only whether it is ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=9&selection=43,27,44,22|Binz-2023 PDF p. 9]] %%q: carefully designed to probe how a given task is solved%%).

### Questions from class

Student questions about the paper are on two slides ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=66|S66]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=67|S67]]). Several map directly onto points above:

- *How can the scenarios be known not to be in the training data?* They are procedurally generated ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=16,3,17,18|Binz-2023 PDF p. 2]] %%q: procedurally generated text to which GPT-3 responds on every experimental trial%%).
- *Why do minor wording changes matter?* Small changes to vignettes can produce vastly different answers ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=154,5,154,44|Binz-2023 PDF p. 2]] %%q: many of the vignettes could be slightly modified and turned%%).
- *Is the model one agent or many?* The paper leaves this open ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=9&selection=30,50,31,43|Binz-2023 PDF p. 9]] %%q: Should they be treated as a single participant or many?%%).
- *Can directed exploration come from text alone?* The paper attributes the failure to passive learning ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=9&selection=8,29,10,18|Binz-2023 PDF p. 9]] %%q: Humans learn by connecting with other people, asking them questions, and actively engaging with their environments%%).

## Know for the exam

- [ ] Define reasoning and give examples of the three types (mathematical, analogical, social) ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=4|S4]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=5|S5]]).
- [ ] Explain why "Do LLMs reason?" is not a single question, and list the evaluation methods and challenges ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=63|S63]]).
- [ ] Describe GSM8K and why harder benchmarks such as FrontierMath are built ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=11|S11]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=15|S15]]).
- [ ] State the three steps of analogical reasoning and the difference between near and far story analogies ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=19|S19]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=25|S25]]).
- [ ] Define chain-of-thought, state Wei et al.'s caution, and explain Turpin et al.'s unfaithfulness result ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=28|S28]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=29|S29]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=31|S31]]).
- [ ] Explain why Nisbett & Wilson's confabulation finding matters for judging LLM explanations ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=34|S34]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=35|S35]]).
- [ ] Lay out the plausible and implausible arguments for LLM social reasoning ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=41|S41]]).
- [ ] Describe the Hu et al. pragmatic reasoning test, and the phenomena models handle worst ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=45|S45]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=46|S46]]).
- [ ] Describe the false belief task, the 16-version design, the log-odds measure and GPT-3 (about 74%) versus human (83%) accuracy ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=49|S49]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=53|S53]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=54|S54]], [[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=59|S59]]).
- [ ] Distinguish vignette-based from task-based tests, and explain why task-based tests are less vulnerable to training-data contamination ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=2&selection=16,3,17,18|Binz-2023 PDF p. 2]] %%q: procedurally generated text to which GPT-3 responds on every experimental trial%%).
- [ ] Summarize where GPT-3 succeeded (bandit regret, model-based behavior, some biases) and failed (directed exploration, causal structure) ([[Binz & Schulz (2023) Cognitive Psychology of GPT-3.pdf#page=9&selection=5,36,6,34|Binz-2023 PDF p. 9]] %%q: GPT-3 did not show any signatures of directed exploration%%).
- [ ] Next up: Lab #2 (Transformers) that day, then a Monday lecture on probing and mechanistic interpretability and Quiz 3; quiz scope is not stated ([[COGS 150 Lecture 06 Slides - LLMs Understanding and Reasoning.pdf#page=68|S68]]).
