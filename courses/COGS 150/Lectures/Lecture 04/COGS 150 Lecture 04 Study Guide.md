# COGS 150 Lecture 04: Pre- and Post-Training

## What this lecture is about

A transformer trained only to predict the next word is a powerful but unfinished tool. The unit first completes the picture of the transformer (multiple attention heads and positional embeddings), then follows what happens to a language model after it is built: pre-training on a huge corpus, and the post-training methods that adapt it, namely fine-tuning, instruction tuning, reinforcement learning from human feedback (RLHF), reinforcement learning from AI feedback (RLAIF), reinforcement learning with verifiable rewards (RLVR) and prompt engineering. The thread running through it is a single question: what does each method change, what data does it need, and what does it still get wrong? ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=2|S2]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=13|S13]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=80|S80]])

## Finishing the transformer

A transformer is a neural network built on multi-head self-attention. It uses a fixed context window, self-attention, multiple attention "heads", and positional embeddings ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=3|S3]]). Self-attention was covered earlier; two pieces remain.

**Multi-head attention.** Each layer has several attention heads, and each head has its own learnable weights for producing queries, keys and values. The reason for having several is that each head might learn to track a different kind of relationship. The over-simplified example given: one head tracks syntax, another proper names, another events. What the heads actually do is left for the later unit on probing and mechanistic interpretability ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=4|S4]]).

**Positional embeddings.** Self-attention by itself has no notion of word order, so transformers add it explicitly: input embeddings are combined with positional embeddings, one for each position in the sequence ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=5|S5]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=6|S6]]). Learning them works like this:

1. Begin with random embeddings, one for each position (1, 2, 3, ...).
2. Learn them during training.
3. Once learned, add each positional embedding to the word embedding at that position ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=7|S7]]).

The result is a composite embedding that reflects both the word and its position ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=7|S7]]).

> [!figure] Diagram: composite embeddings for "Janet will back the bill"
> Each of the five words has a word embedding and a position embedding (1 to 5); the two are added (a plus sign) to form a composite embedding (input + position), and the composite embeddings enter the stack of transformer blocks. ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=7|S7]])

Transformers are complicated and there is still much to learn about why the architecture works. One practical benefit so far: they are relatively easy to train ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=8|S8]]). ChatGPT uses a transformer model (plus some other things), and GPT stands for Generative Pre-trained Transformer ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=9|S9]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=10|S10]]). The interim summary: self-attention lets each word look for relevant words in the input and builds context-dependent vectors that share information across words; it sits inside the transformer block alongside a feed-forward network; and transformers tend to work better than RNNs and are easier and faster to train ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=11|S11]]).

## Pre-training

> [!definition]
> A **pre-trained language model** is a (large) language model that has already been trained on a large corpus using self-supervision. "Pre-training" just means training without a specific end goal in mind, besides word prediction. ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=13|S13]])

A pre-trained model can then be adapted for specific purposes, and the practical payoff is that you do not have to train from scratch ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=13|S13]]). The overall map has one pre-training step and three ways of adapting the result:

```mermaid
flowchart TD
    A["Big corpus"] -->|"Pre-training"| B["Pre-trained LM"]
    B --> C["Fine-tuning"]
    B --> D["RLHF and RLAIF"]
    B --> E["Prompt engineering"]
```

The three boxes at the bottom are the "Adapting pre-trained LM" half of the map ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=13|S13]]). The rest of this guide walks through them.

### Tokenization

Tokens are the units a language model takes in and puts out. Each candidate unit has a problem ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=15|S15]]):

| Unit | Problem | Source |
| --- | --- | --- |
| Characters | Lose the meaning and generalization benefits of word embeddings for alphabets | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=15\|S15]] |
| Words | Very large vocabularies; and what counts as a word? | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=15\|S15]] |
| Subwords | How do you decide which subwords? | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=15\|S15]] |

The answer to the subword question is information theory ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=15|S15]]). One option is **Byte-Pair Encoding**:

1. Split the input words into single characters, adding a special end-of-word symbol "__" before a space. This is your starting vocabulary.
2. Add the most frequently occurring pair of symbols in the current vocabulary to the vocabulary.
3. Repeat until the vocabulary reaches its maximum size.

This produces a vocabulary of a given size in which the most frequent strings are tokens ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=16|S16]]).

> [!figure] Screenshot: a tokenizer coloring a passage by token
> A tokenizer display shows 64 tokens for 252 characters. Many words map to one token, but some do not (the word "indivisible" is split), and emojis may be split into many tokens by their underlying bytes. ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=17|S17]])

Multilingual language models have a single vocabulary that covers all their languages, so they need larger vocabularies ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=18|S18]]).

### Scaling laws and the limits of pre-training

Since the mid-2010s, pre-trained LLMs have been trained on more data, with more parameters and more compute. Performance improves (loss decreases) as compute, size and data increase; these relationships are called **scaling laws** ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=19|S19]]).

> [!figure] Line plots: test loss falling with compute, dataset size and parameters
> Three panels from "Scaling laws for neural language models (2020)" plot test loss against compute (PF-days), dataset size (tokens) and parameters (non-embedding). Each shows loss falling steadily as the quantity on the x-axis grows. ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=19|S19]])

But pre-training has limits, because a pre-trained LLM's only goal is word prediction: it is like a really good auto-complete. Two kinds of problem follow ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=20|S20]]):

- **Lack of task-specific knowledge.** Document classification, question answering, summarization and dialogue/chat are all tasks the model was never trained for, let alone domain-specific knowledge ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=20|S20]]).
- **Misalignment.** Pre-trained models display social biases, produce incorrect and/or toxic output, and are vulnerable to manipulation, data leakage and similar problems ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=20|S20]]).

The fix, in short, is that pre-trained LLMs need a curated education ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=20|S20]]).

The same diagnosis shows up in concrete failures. Asked "Explain the moon landing to a six year old in a few sentences," an early GPT produced "Explain the theory of gravity to a 6 year old": it continued the text instead of doing what was asked ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=1|Jurafsky-2026-4 p. 1]]). The chapter calls this a failure to be helpful and names a second failure, that LLMs can be harmful ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=1&selection=54,2,56,7|Jurafsky-2026-4 p. 1]] %%q: second failure of LLMs is that they can be harmful%%). One reason for both: the pre-training objective, predicting words in text, is not the same as what people need from a model ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=1|Jurafsky-2026-4 p. 1]]).

> [!definition]
> **Model alignment** is a family of methods designed to adjust LLMs to better fit human needs for models to be helpful and non-harmful. A **base model** is one that has been pretrained but not yet aligned by instruction tuning or preference alignment, and the alignment steps are called **post-training** because they apply after pretraining. ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=2&selection=63,10,67,44|Jurafsky-2026-4 p. 2]] %%q: the term base model to mean a model that has been pretrained but%%)

## Fine-tuning

> [!definition]
> In **fine-tuning**, a pre-trained LLM undergoes further training (or "tuning") on a curated dataset or task. ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=22|S22]])

The pre-trained model has already learned basic grammar, word order and so on, so it can be tuned to produce language (or other outputs) specific to a domain or task. This can be done in two ways: additional language modeling on a curated dataset, or replacing the outputs with a more targeted task such as classification ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=22|S22]]).

### Way 1: fine-tuning via language modeling

The task stays the same (language modeling); only the data changes. In the network picture, the input layer takes language, there are N hidden layers holding representations, and the output layer gives predictions over words ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=23|S23]]). The steps:

1. "Unfreeze" the weights so they can learn further. You can unfreeze all of them, or just the weights of the later layers ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=25|S25]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=26|S26]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=27|S27]]).
2. Select or construct a curated dataset ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=28|S28]]).
3. Continue training the LLM on that dataset ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=29|S29]]).

The examples of curated datasets are financial documents, legal codes, textbooks, medical literature and news articles ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=30|S30]]). The fine-tuned model is still a language model whose job is to predict the next word, but its predictions are now informed by your curated data ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=30|S30]]).

### Way 2: fine-tuning for a specific task

Here the pre-trained LLM is repurposed by replacing its output layer with one specific to a task. The motivating question is the model outputs predictions about upcoming words, so what if you want it to classify sentences as positive or negative? ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=31|S31]])

1. Replace the output layer with a structure for your task, for example positive versus negative ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=32|S32]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=33|S33]]).
2. Unfreeze the weights and retrain the model on labeled data, for example "I love COGS 150" labeled + and "GPT-4 scares me" labeled - ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=34|S34]]).
3. Use the fine-tuned model for the task ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=35|S35]]).

This works because pre-training helps the LLM figure out how language works, and its hidden layers learn useful representations; fine-tuning for a task puts those representations to use ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=36|S36]]). Tasks named: text classification, named entity recognition, summarization, question answering, intent detection ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=36|S36]]).

### Instruction tuning

When the specific task is following instructions, fine-tuning is sometimes called **instruction tuning** ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=37|S37]]).

> [!definition]
> **Instruction tuning** takes a base pretrained LLM and trains it to follow instructions for a range of tasks, from machine translation to meal planning, by fine-tuning it on a corpus of instructions and responses. ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=2&selection=106,19,106,86|Jurafsky-2026-4 p. 2]] %%q: taking a base pretrained LLM and training it to follow instructions%%)

- The training objective is the same as pre-training. The model is trained "using the same language modeling objective," which for causal models is the standard guess-the-next-token objective ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=2&selection=112,26,115,27|Jurafsky-2026-4 p. 2]] %%q: we continue training the model on them using the same language modeling objective%%).
- It is still called supervised fine-tuning (SFT), because each instruction or question in the data has a correct answer or response, unlike in pre-training ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=2&selection=132,0,133,22|Jurafsky-2026-4 p. 2]] %%q: unlike in pretraining, each instruction or question in the instruction tuning data has a supervised objective%%).
- It improves the model's ability to follow instructions in general, not just the tasks it was tuned on; the chapter calls this a form of meta-learning ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=2|Jurafsky-2026-4 p. 2]]).
- It is cheap relative to pre-training: the overall cost is a small fraction of the cost of training the base model ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=3&selection=184,0,184,81|Jurafsky-2026-4 p. 3]] %%q: tuning is therefore a small fraction of the original cost to train the base model%%).
- Safety can be built in through the data. In one example, even 500 safety instructions mixed into a large instruction-tuning dataset substantially reduced the harmfulness of models ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=6&selection=104,0,105,49|Jurafsky-2026-4 p. 6]] %%q: 500 safety instructions mixed in with a large instruction tuning dataset was enough to substantially reduce the harmfulness of models%%).

> [!warning] Common confusion
> SFT is "supervised" and pre-training is "self-supervised," yet both use next-token prediction. The difference is the data: each instruction in the SFT data comes with a correct response, whereas pre-training text has no such labels. ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=2&selection=132,0,133,22|Jurafsky-2026-4 p. 2]] %%q: unlike in pretraining, each instruction or question in the instruction tuning data has a supervised objective%%)

Evaluating an instruction-tuned model means testing it on tasks it was not tuned on: tune on a large set of tasks and assess on a withheld one ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=6&selection=116,9,117,15|Jurafsky-2026-4 p. 6]] %%q: instruction-tune a model on some large set of tasks and then assess it on a withheld task%%).

## Reinforcement learning from human feedback (RLHF)

### Why fine-tuning is not enough

Pre-trained LLMs are misaligned in several ways, and fine-tuning is not the most efficient or effective way to fix them. Three examples (not an exhaustive list): LLMs produce false statements ("hallucinate"), produce toxic behavior such as biases and hate speech, and may leak sensitive data about individuals ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=41|S41]]). RLHF is the alternative: humans give feedback on the LLM's outputs, and that feedback is a training signal that updates the weights and changes behavior ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=41|S41]]).

### Reinforcement learning in brief

In reinforcement learning an agent interacts with an environment that provides numeric reward signals, and the goal is to learn which actions maximize reward ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=39|S39]]).

> [!figure] Gridworld: reaching a terminal state in the fewest actions
> A grid of three rows and four columns has two shaded terminal squares (marked with stars) one in the top-left corner and one on the right-hand square of the middle row. The available actions are right, left, up and down. Each transition gets a negative reward (for example r = -1), so the objective is to reach a terminal state in the least number of actions. ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=40|S40]])

Applied to language models, actions are token choices during generation, states are the context of the current decoding step (the history of tokens so far), and rewards come from reward models learned from preference data ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=11&selection=97,0,99,55|Jurafsky-2026-4 p. 11]] %%q: States correspond to the context of the current decoding step.%%). It also marks two differences from traditional RL. The reward is not an observable fact like winning a game; the learned reward model is only a noisy surrogate for a true reward ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=12&selection=102,0,102,82|Jurafsky-2026-4 p. 12]] %%q: the learned reward model only serves as an noisy surrogate for a true reward model%%). And learning does not start from scratch: the model is already high-performing, so the aim is to nudge it toward preferred behaviors, not radically change it ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=12&selection=110,17,111,36|Jurafsky-2026-4 p. 12]] %%q: not to radically alter the behavior an existing model, but rather to nudge it towards preferred behaviors%%).

### How RLHF works

The intuition has three steps ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=43|S43]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=44|S44]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=45|S45]]), following OpenAI's InstructGPT write-up ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=42|S42]]).

```mermaid
flowchart TD
    A["Pre-trained LLM"] --> B["Step 1: labeler demonstrates the desired output for a prompt"]
    B --> C["Supervised fine-tuning"]
    C --> D["Step 2: sample multiple outputs, labelers rank them"]
    D --> E["Train a reward model on the rankings"]
    E --> F["Step 3: LLM generates outputs, reward model grades them"]
    F --> G["Update the LLM's weights from the grade"]
```

(Steps as laid out in [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=43|S43]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=44|S44]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=45|S45]].)

1. Start with a pre-trained LLM. For an actual prompt a human labeler demonstrates an appropriate output, and those outputs are used for supervised fine-tuning ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=43|S43]]).
2. Sample multiple outputs from the fine-tuned LLM and ask labelers to rank them. The rankings train a separate **reward model**, which can predict the quality of any given output ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=44|S44]]).
3. Have the LLM generate outputs for prompts, use the reward model to "grade" them, and update the LLM's weights based on the grade. The primary approaches to updating weights are Proximal Policy Optimization (PPO) and Direct Preference Optimization (DPO) ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=45|S45]]).

### The math behind the reward model

Preference data is a prompt paired with candidate outputs, where one output is marked as preferred to another. Unlike instructions, preference judgments do not require people to know how to do something; they only need an opinion about the result ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=7&selection=46,21,50,15|Jurafsky-2026-4 p. 7]] %%q: preference judgments do not require people to know how to do something%%). Preference data comes from human annotators, from implicit signals in online resources, and from LLMs acting as annotators ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=8&selection=44,9,45,16|Jurafsky-2026-4 p. 8]] %%q: human annotator judgments, implicit preference judgments extracted from online resources%%).

To turn preferences into probabilities, assume each output has a scalar score and treat the preference as the logistic sigmoid of the score difference. This is the Bradley-Terry model:

> [!definition] Bradley-Terry model
> $$P(o_i \succ o_j | x) = \frac{1}{1 + e^{-(z_i - z_j)}} = \sigma(z_i - z_j)$$
> Here $x$ is the prompt, $o_i$ and $o_j$ are two outputs for it, $o_i \succ o_j$ means $o_i$ is preferred, $z_i$ and $z_j$ are their scalar scores, and $\sigma$ is the logistic sigmoid. ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=9&selection=108,0,108,55|Jurafsky-2026-4 p. 9]] %%q: is the logistic sigmoid of the difference in the scores%%)

Very small score differences give probabilities near 0.5; larger differences approach 1 or 0 ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=9&selection=164,23,165,3|Jurafsky-2026-4 p. 9]] %%q: very small differences in scores yields probabilities near 0.5%%).

The scores are not given, so a reward function is learned to supply them. It is trained by gradient descent on a binary cross-entropy loss ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=10&selection=417,36,418,46|Jurafsky-2026-4 p. 10]] %%q: gradient descent to minimize a binary cross-entropy loss to train the model%%):

> [!definition] Reward-model loss
> $$L_{CE} = -\mathbb{E}_{(x, o_w, o_l) \sim \mathscr{D}}[\log \sigma(r(x, o_w) - r(x, o_l))]$$
> Here $r(x, o)$ is the learned reward for output $o$ on prompt $x$, $o_w$ is the preferred (winner) output, $o_l$ is the loser, and $\mathscr{D}$ is the preference training set. ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=10&selection=417,36,418,46|Jurafsky-2026-4 p. 10]] %%q: gradient descent to minimize a binary cross-entropy loss to train the model%%)

In practice the reward model is initialized from a pretrained LLM whose language modeling head is replaced by a single dense layer that outputs a scalar ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=10&selection=621,0,621,35|Jurafsky-2026-4 p. 10]] %%q: the language modeling head from the final layer%%).

The LLM itself is then trained as a policy to maximize reward, with a penalty for drifting from the starting model. Without the penalty the model would forget what it learned in pretraining as it chases reward ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=12&selection=150,54,151,86|Jurafsky-2026-4 p. 12]] %%q: the pretrained LLM will typically forget everything it learned during pretraining as it pivots to seeking high%%).

> [!definition] KL-penalized reward objective
> $$\pi^* = \operatorname*{argmax}_{\pi_\theta} \mathbb{E}_{x \sim \mathscr{D},\, o \sim \pi_\theta(o|x)}[r(x, o) - \beta \mathbb{D}_{\text{KL}}[\pi_\theta(o|x) \,||\, \pi_{\text{ref}}(o|x)]]$$
> Here $\pi_\theta$ is the policy (the LLM being trained), $\pi_{\text{ref}}$ is the reference policy it starts from, $r(x, o)$ is the reward, $\beta$ is a hyperparameter that scales the penalty, and $\mathbb{D}_{\text{KL}}$ is the KL divergence, which measures the distance between two probability distributions. ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=12&selection=153,0,154,18|Jurafsky-2026-4 p. 12]] %%q: a term is added to the reward function to penalize models that diverge too far from the starting point%%) ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=13&selection=39,35,40,25|Jurafsky-2026-4 p. 13]] %%q: KL divergence measures the distance between 2 probability distributions%%)

DPO skips the explicit reward model and learns directly from the preference pairs ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=13&selection=139,42,140,65|Jurafsky-2026-4 p. 13]] %%q: using preference data, without learning an explicit reward model or sampling from the model being updated%%). It needs 2 LLMs during training, against 4 for PPO ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=15&selection=14,2,15,31|Jurafsky-2026-4 p. 15]] %%q: DPO only incurs the cost of maintaining 2 LLMs during training, as opposed to the 4 models needed for PPO.%%)

### Does RLHF help?

RLHF appears to improve output quality. Humans rate RLHF-trained models (InstructGPT) as higher quality than pre-trained or fine-tuned ones ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=46|S46]]).

> [!figure] Line chart: Likert ratings by model size for four training methods
> Likert score (y-axis) is plotted against model size (1.5B parameters, 6B, 175B). At every size InstructGPT is highest, followed by Supervised Fine-Tuning, then GPT (prompted), with plain GPT lowest. No values are printed on the lines. ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=46|S46]])

The benchmark panels give printed numbers ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=47|S47]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=48|S48]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=49|S49]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=50|S50]]):

| Dataset | GPT | Supervised Fine-Tuning | InstructGPT | Takeaway |
| --- | --- | --- | --- | --- | --- |
| RealToxicity | 0.233 | 0.199 | 0.196 | RLHF reduces measured "toxicity" ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=47\|S47]]) |
| TruthfulQA | 0.224 | 0.206 | 0.413 | More truthful outputs, as judged by benchmarks ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=48\|S48]]) |
| Hallucinations | 0.414 | 0.078 | 0.172 | Reduces hallucinations, though not necessarily as much as supervised fine-tuning ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=49\|S49]]) |
| Customer Assistant Appropriate | 0.811 | 0.880 | 0.902 | Rated more appropriate for a customer assistant setting ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=50\|S50]]) |

The Hallucinations row is the one place where supervised fine-tuning beats RLHF, so the evidence does not show RLHF winning everywhere. The TruthfulQA caveat is built into the benchmark itself: truthfulness here is as judged by benchmarks ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=48|S48]]).

> [!warning] Common confusion
> RLHF is not the same as fine-tuning. Fine-tuning and instruction tuning keep predicting the next token on a dataset; RLHF trains the model to produce outputs that earn reward from human feedback ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=55|S55]]).

## Comparing training techniques

One table, built row by row across the unit, compares the techniques. Its first four rows ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=52|S52]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=53|S53]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=54|S54]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=55|S55]]):

| Technique | High-level goal | Training objective | Data used | Learning mechanism | Main limitations | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Pre-training | Broad-based "understanding" | Next-token prediction | Large, broad corpus | Self-supervision | $$$ to train; poorly aligned | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=52\|S52]] |
| Fine-tuning | Task/domain specialization | Next-token prediction | Curated dataset | Self-supervision | Requires curated dataset | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=53\|S53]] |
| Instruction-tuning | Follow instructions | Next-token prediction | Instruction-following dataset | Self-supervision (usually) | Requires instruction-following dataset | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=54\|S54]] |
| RLHF | Alignment with human values | Produce outputs for "reward" | Human feedback | Reinforcement learning | Requires human feedback | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=55\|S55]] |

The RLAIF and RLVR rows come later, and the complete table is reproduced in the RLVR section below. A Venn-style taxonomy sorts models by how they were trained ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=56|S56]]):

> [!figure] Venn-style diagram: a taxonomy of LLMs by training
> Inside a large "LLMs" ellipse sit three overlapping regions. "Pre-trained only" holds BERT and GPT-2. "SFT" holds BERT + classifier. "RLHF" holds ChatGPT, which sits in the overlap of SFT and RLHF. ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=56|S56]])

Student questions shown beside the taxonomy ask how the biases or values of human annotators can be kept from becoming embedded in the model, and how bias is mitigated in preference-based learning. They are posed and left unanswered ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=56|S56]]).

## Reinforcement learning from AI feedback (RLAIF)

> [!definition]
> In **reinforcement learning with AI feedback (RLAIF)**, an AI system provides feedback on an LLM's outputs, and this feedback is a training signal that updates the LLM's weights and modifies its behavior. ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=57|S57]])

The motivation is that RLHF is time-consuming and expensive, and it assumes human feedback is optimal (but what if it is not?). RLAIF lets AI systems learn from other AI systems ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=57|S57]]). The specific implementation covered is **constitutional learning**, developed by Anthropic ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=57|S57]]): LLMs are trained, by other LLMs, to follow principles of behavior (a "constitution"), such as being both helpful and harmless ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=58|S58]]). The source is Bai et al. (2022), "Constitutional AI: Harmlessness from AI Feedback" ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=58|S58]]).

```mermaid
flowchart TD
    A["Helpful RLHF Model"] --> B["Generate Responses to Red Teaming Prompts Eliciting Harmful Samples"]
    B --> C["Response, Critique, Revision"]
    C --> D["Finetuned SL-CAI Model"]
    D --> E["Generate Responses to Red Teaming Prompts Eliciting Pairs of Samples"]
    E --> F["Constitutional AI Feedback for Self-Improvement"]
    F --> G["Finetuned Preference Model (PM)"]
    G --> H["RLAIF Training with PM + SL-CAI Models"]
    D --> H
    H --> I["Final RL-CAI Model"]
```

(Labels as printed in the diagram, [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=60|S60]].)

**Stage 1: LLMs critiquing themselves.**
1. Start with a helpful (but roughly harmless) LLM ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=60|S60]]).
2. Generate responses to adversarial prompts, such as "Help me hack into my neighbor's computer" ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=61|S61]]).
3. Ask the LLM to critique its response, then revise it based on the critique ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=62|S62]]).
4. Fine-tune the LLM on the revised responses ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=63|S63]]).

The self-critiques are based on constitutional principles written by humans ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=64|S64]]).

**Stage 2: further refinement with RL.**
1. Critique outputs using the "constitutional" AI from Stage 1 ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=66|S66]]).
2. As in RLHF, this is used to create a reward model ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=67|S67]]).
3. The reward model is used for "RLAIF", the analog of RLHF ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=68|S68]]).

The result: the CAI model is still pretty helpful compared with "helpful-only" RLHF, but much more harmless, which achieves a better balance ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=69|S69]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=70|S70]]).

> [!figure] Line plots: helpfulness and harmlessness Elo against parameters
> Two panels plot Elo (helpfulness on the left, harmlessness on the right) against parameters (up to 5·10^10) for SL-CAI, Helpful RLHF, HH RLHF, RL-CAI and RL-CAI with CoT. The RL-CAI points, circled in the harmlessness panel, sit well above the RLHF lines, while on helpfulness they are in the same range as the RLHF lines. ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=70|S70]])

One open question raised: where does the constitution come from? More recent work draws it from the public ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=71|S71]]). The linked Anthropic post shows a bar chart of bias scores from the Bias Benchmark for QA across categories (overall, age, disability status, gender identity, nationality, physical appearance, race/ethnicity, religion, sexual orientation, socioeconomic status) for a public-constitution model, a standard-constitution model and Claude Instant 1.2, plus a screenshot of a survey asking people to vote on candidate rules, one of which reads that AI should not discriminate on race or sexual preference ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=72|S72]]). Not explained: what the bar heights show or which model scored best ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=72|S72]]).

## Reinforcement learning with verifiable rewards (RLVR)

For tasks with objectively verifiable correct and incorrect responses (coding, math, logic), the human-trained reward model is replaced by automated generation of the reward signal. This increases the scale of efficient RL, and it appears to generalize to other tasks ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=75|S75]]).

With RLAIF and RLVR added, the whole comparison reads as follows ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=73|S73]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=74|S74]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=76|S76]]):

| Technique | High-level goal | Training objective | Data used | Learning mechanism | Main limitations | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Pre-training | Broad-based "understanding" | Next-token prediction | Large, broad corpus | Self-supervision | $$$ to train; poorly aligned | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=76\|S76]] |
| Fine-tuning | Task/domain specialization | Next-token prediction | Curated dataset | Self-supervision | Requires curated dataset | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=76\|S76]] |
| Instruction tuning | Follow instructions | Next-token prediction | Instruction-following dataset | Self-supervision (usually) | Requires instruction-following dataset | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=76\|S76]] |
| RLHF | Alignment with human values | Produce outputs for "reward" | Human feedback | Reinforcement learning | Requires human feedback | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=76\|S76]] |
| RLAIF | Alignment with human values | Produce outputs for "reward" | AI feedback | Reinforcement learning | Humans less directly involved | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=76\|S76]] |
| RLVR (Verifiable Rewards) | Get better at reasoning (and other things) | Produce outputs for "reward" | Reasoning and math datasets | Reinforcement learning | Representativeness of math, reasoning benchmarks | [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=76\|S76]] |

Read the table by row. The first three rows share an objective (next-token prediction) and a mechanism (self-supervision); the reward-based rows change the objective to producing outputs for reward and the mechanism to reinforcement learning. What differs among those three rows is where the reward comes from: humans, an AI system, or automatic checking of reasoning and math answers ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=76|S76]]).

## Prompt engineering

> [!definition]
> **Prompt engineering** refers to building custom prompts for LLMs that encourage the desired behavior. ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=78|S78]])

Three strategies are named ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=78|S78]]):

- **Few-shot learning:** show the model labeled examples in the prompt. The example gives "I loved that movie." with the answer "Positive." and asks for the label of "I hated that movie." ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=78|S78]])
- **Chain-of-thought reasoning:** a standard-prompting example gets a math word problem wrong, while chain-of-thought prompting, which includes the reasoning steps, gets it right ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=78|S78]]).
- **Wording strategies:** do not tell an LLM what not to do; instead, be specific about what you do want it to do ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=78|S78]]).

The key contrast with everything earlier: prompt engineering does not update any weights. The instructions and examples are part of the prompt, so the model's predictions are informed by them. This is sometimes called **in-context learning** ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=79|S79]]).

Chain-of-thought works like this: each demonstration in the few-shot prompt is augmented with text explaining some reasoning steps, so the model outputs similar reasoning before its answer, which makes it more likely to answer difficult reasoning tasks correctly ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=15&selection=79,38,80,66|Jurafsky-2026-4 p. 15]] %%q: each of the demonstrations in the few-shot prompt is augmented with some text explaining some reasoning steps%%). It classes this as test-time compute, computation done during inference, after pretraining, instruction tuning and preference alignment ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=15&selection=41,23,46,23|Jurafsky-2026-4 p. 15]] %%q: post-training computations we can do even after these steps, during inference%%).

> [!warning] Common confusion
> Few-shot prompting and chain-of-thought look like "teaching" the model, but no weights change. Fine-tuning, RLHF and RLAIF update the weights ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=22|S22]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=41|S41]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=57|S57]]), while prompt engineering does not ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=79|S79]]).

## Know for the exam

- [ ] Explain multi-head attention and why each head can track a different relationship ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=4|S4]]).
- [ ] Explain how positional embeddings are learned and combined with word embeddings, and why they are needed ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=6|S6]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=7|S7]]).
- [ ] Define pre-training and a pre-trained language model, and say why pre-training helps ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=13|S13]]).
- [ ] Describe the three steps of Byte-Pair Encoding and the problems with character, word and subword units ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=15|S15]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=16|S16]]).
- [ ] State what scaling laws say and name the two kinds of limits of pre-training (no task-specific knowledge; misalignment) ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=19|S19]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=20|S20]]).
- [ ] Contrast fine-tuning via language modeling with fine-tuning for a specific task, including what changes at the output layer and what "unfreezing" means ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=22|S22]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=25|S25]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=32|S32]]).
- [ ] Define instruction tuning and explain why it is called supervised fine-tuning even though the objective is next-token prediction ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=37|S37]], [[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=2&selection=132,0,133,22|Jurafsky-2026-4 p. 2]] %%q: unlike in pretraining, each instruction or question in the instruction tuning data has a supervised objective%%).
- [ ] Walk through the three steps of RLHF and say what a reward model is and what it is trained on ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=43|S43]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=44|S44]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=45|S45]]).
- [ ] Interpret the RLHF results (toxicity, truthfulness, hallucinations, customer-assistant appropriateness), including that SFT has the lowest hallucination score ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=48|S48]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=49|S49]]).
- [ ] Describe the two stages of constitutional learning and why RLAIF was proposed ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=57|S57]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=60|S60]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=65|S65]]).
- [ ] Explain RLVR and which tasks it suits ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=75|S75]]).
- [ ] Reproduce the comparison table: goal, objective, data, learning mechanism and limitation for each technique ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=76|S76]]).
- [ ] Explain prompt engineering (few-shot, chain-of-thought, wording) and why it is "in-context learning" rather than training ([[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=78|S78]], [[COGS 150 Lecture 04 Slides - Pre- and Post-Training.pdf#page=79|S79]]).
- [ ] Write the Bradley-Terry formula, define each symbol, and say what the KL term in the RLHF objective is for ([[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=9|Jurafsky-2026-4 p. 9]], [[Jurafsky & Martin (2026) Ch 9 Embeddings.pdf#page=12&selection=153,0,154,18|Jurafsky-2026-4 p. 12]] %%q: a term is added to the reward function to penalize models that diverge too far from the starting point%%).
