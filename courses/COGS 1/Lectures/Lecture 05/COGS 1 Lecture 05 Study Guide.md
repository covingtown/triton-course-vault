# COGS 1 Lecture 05: Artificial Intelligence: Past, Present, and Future

## What this lecture is about

Artificial intelligence (AI) is the project of building computer programs that exhibit intelligent behavior, and the field has gone through several eras, from hand-written logic and rules to learned features to today's large foundation models. The history is followed by how a machine learns to classify patterns, and then a survey of what modern AI can do: large language models, agents, image and video generators, robots, and applications in science, health and music. It ends with the risks. The assigned reading (Sarker, 2022) supplies the vocabulary for types of AI and a list of open research issues. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=4|S4]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=5|S5]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=26|S26]]

## What AI is

The name "Artificial Intelligence" was given in 1956 at a meeting held at Dartmouth College by John McCarthy. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=4|S4]]

Intelligence covers many cognitive skills: solving problems, learning, and understanding language. AI addresses all of them, but most progress so far has been in problem solving, meaning programs that reason about problems rather than just calculate a solution. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=5|S5]] AI's scientific goal is to understand intelligence by building computer programs that exhibit intelligent behavior. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=5|S5]]

AI is a broad field of computer science concerned with building smart machines that perform tasks that typically require human intelligence. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=1&selection=98,32,100,58|Sarker-2022 PDF p. 1]] %%q: a broad field of computer science concerned with building smart machines capable of performing tasks that typically require human intelligence%% Its primary goal is to enable computers and machines to perform cognitive functions such as problem solving, decision making, perception and comprehension of human communication. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=2&selection=13,25,14,53|Sarker-2022 PDF p. 2]] %%q: the primary goal of AI is to enable computers and machines to perform cognitive functions%%

> [!definition] Expert system
> An AI program that reaches expert-level competence in a task area by bringing to bear a body of knowledge about specific tasks is called a knowledge-based or expert system. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=5|S5]]

AI has three aspects: logic reasoning; knowledge representation (acquisition and abstraction), whose example is expert systems; and machine learning, which is mostly statistics-driven with measurable performance. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=6|S6]] Expert systems reason through knowledge that is mostly represented as IF-THEN rules rather than traditional procedural code. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=17&selection=32,16,33,45|Sarker-2022 PDF p. 17]] %%q: mostly represented by such IF-THEN rules rather than traditional procedural code%%

## A short history of neural networks

Artificial neural networks have a long history that runs in waves, not a straight line. The timeline marks eras at 1950-70, 1980, 1990, 2000, 2006, 2009, 2012, 2017 and 2023, and the landmark papers it cites are: [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=7|S7]]

| Year | Paper |
| --- | --- |
| 1958 | Rosenblatt, "The Perceptron: A Probalistic Model For Information Storage And Organization In The Brain" ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=7\|S7]]) |
| 1982 | Hopfield, "Neural networks and physical systems with emergent collective computational abilities", PNAS ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=7\|S7]]) |
| 1986 | Rumelhart, Hinton, Williams, "Learning internal representations by error-propagation" ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=7\|S7]]) |
| 1990 | Elman, "Finding Structure in Time" ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=7\|S7]]) |
| 2006 | Hinton, Osindero, Teh, "A fast learning algorithm for deep belief nets" ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=7\|S7]]) |
| 2012 | Krizhevsky, Sutskever, Hinton, "ImageNet Classification with Deep Convolutional Neural Networks" ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=7\|S7]]) |
| 2017 | Vaswani et al., "Attention Is All You Need" ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=7\|S7]]) |
| 2022 | Ouyang et al., "Training language models to follow instructions with human feedback" ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=7\|S7]]) |

> [!figure] Line graph: the rise and fall of neural networks over time
> A single curve plotted against time rises and falls in several waves between 1950-70 and 2006, then climbs steeply from about 2009 and ends at ChatGPT in 2023. Small sketches of network diagrams sit along the curve, from a single perceptron at the start to a transformer diagram near the end. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=7|S7]])

### The perceptron

The perceptron is the earliest model in the timeline. An input pattern on a "retina" feeds an associative area that produces a vector $x$; a linear threshold unit multiplies it by weights and outputs the sign. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=8|S8]])

$$\mathrm{sign}(w'x)$$
[[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=8|S8]]

Here $x$ is the vector from the associative area, $w$ is the vector of weights, and $w'x$ is the weighted sum that enters the linear threshold unit. The weights are learned by supervised learning with the Perceptron algorithm. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=8|S8]])

The perceptron is built as a simplified neuron. Each input from another neuron's axon is multiplied by a weight at the synapse; the cell body adds up the weighted inputs plus b; and an activation function produces the output that travels down the output axon. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=9|S9]])

```mermaid
flowchart LR
    A["x0: axon from a neuron"] --> B["w0 (synapse)"]
    B --> C["w0x0 (dendrite)"]
    C --> D["cell body: sum of w_i x_i + b"]
    D --> E["f (activation function)"]
    E --> F["output axon: f(sum of w_i x_i + b)"]
```

([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=9|S9]])

The neuron's output is the activation function applied to the weighted sum: [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=9|S9]]

$$f\left(\sum_i w_i x_i + b\right)$$
[[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=9|S9]]

Here $x_i$ are the inputs, $w_i$ are the weights, $f$ is the activation function and the sum runs over the inputs $i$. The symbol $b$ appears in the formula without a definition. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=9|S9]]) One example of an activation function is the sigmoid, which squeezes any input into the range between 0 and 1: [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=9|S9]]

$$f(x)=\frac{1}{1+e^{-x}}$$
[[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=9|S9]]

([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=9|S9]])

> [!figure] Diagram and photos: the perceptron and a biological neuron
> Photographs of Frank Rosenblatt with the hardware perceptron sit above a drawing of the retina, associative area and linear threshold unit, and a labeled drawing of a neuron (dendrites, nucleus, cell body, axon, axon terminals) is placed beside the artificial-neuron diagram, with a plot of the sigmoid curve below. The point of the pairing is that the artificial unit mirrors the neuron's parts. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=8|S8]], [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=9|S9]])

## Humans, computers and large models

Humans are good at knowledge abstraction, adaptation and online learning, fine-grained reasoning, understanding the context, and having feelings. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=10|S10]] The older view of what computers are good at is different: storing and retrieving big data, fast large-scale numerical computing, fault tolerance, and strict reasoning given the rules. That strength comes from statistical learning plus representation plus infrastructure plus data. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=11|S11]]

Large AI models are also good at the first four human strengths; the fifth, "We have feelings," carries a question mark and is struck through. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=12|S12]]

| Human strengths | Old view of computers | Large AI models are also good at |
| --- | --- | --- |
| Knowledge abstraction ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=10\|S10]]) | Storing and retrieving big data ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=11\|S11]]) | Knowledge abstraction ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=12\|S12]]) |
| Adaptation and online learning ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=10\|S10]]) | Fast large-scale numerical computing ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=11\|S11]]) | Adaptation and online learning ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=12\|S12]]) |
| Fine-grained reasoning ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=10\|S10]]) | Fault tolerant ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=11\|S11]]) | Fine-grained reasoning ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=12\|S12]]) |
| Understanding the context ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=10\|S10]]) | Strict reasoning given the rules ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=11\|S11]]) | Understanding the context ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=12\|S12]]) |
| We have feelings ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=10\|S10]]) | | We have feelings? (struck through) ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=12\|S12]]) |

### Games as a measure of progress

Chess is about building an effective search strategy, which computers are particularly good at once it is well designed. Humans can only look beyond 2-4 steps ahead. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=13|S13]]

> [!figure] Diagram: a chess game tree
> A starting chess board sits above a tree of board positions in which one position branches into many next positions, and each of those branches again. The picture shows why search is demanding: the number of positions multiplies at each step ahead. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=13|S13]])

What is new is Go. Silver et al. (2017) report "Mastering the game of Go without human knowledge," and the 2016 match between AlphaGo (white) and Lee Sedol (black). [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=14|S14]]

> [!figure] Bar charts: AlphaGo versions compared on power use and skill
> Two bar charts compare AlphaGo Fan (176 GPUs), AlphaGo Lee (48 TPUs), AlphaGo Master (4 TPUs) and AlphaGo Zero (4 TPUs). Power consumption falls steeply from Fan to Zero, while the Elo rating rises from Fan to Zero, with Crazy Stone shown as a lower reference bar. No values are printed on the bars. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=14|S14]])

Other applications of deep learning are shown as images, and so are three generations of robots: the DARPA challenge in 2015, Boston Dynamics in 2020 and Unitree at the 2026 Spring Festival Gala. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=15|S15]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=18|S18]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=19|S19]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=20|S20]]

> [!figure] Photo: a humanoid robot stepping onto blocks
> A Boston Dynamics robot (2020) is shown mid-step onto a raised blue block in a workshop. The robots shown over 2015, 2020 and 2026 illustrate how physical robots have progressed. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=19|S19]])

## Pattern recognition and machine learning

Pattern recognition is the process of identifying a stimulus, that is, recognizing a correspondence between a stimulus and information in permanent memory (S. Schmidt's definition). [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=21|S21]] It is often accomplished with incomplete or ambiguous information, and many variations on a pattern may be recognized as the same class. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=21|S21]]

```mermaid
flowchart LR
    A[sensor] -->|data| B[Feature Extraction]
    B --> C[Recognition/Classification]
```

([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=21|S21]])

The example is a fish-sorting task. An image goes through preprocessing, then feature extraction, then classification into "salmon" or "sea bass." Grey arrows point back up from feature extraction to preprocessing and from classification to feature extraction. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=22|S22]]

```mermaid
flowchart TD
    A[Preprocessing] --> B[Feature extraction]
    B --> C[Classification]
    B -.-> A
    C -.-> B
    C --> D["salmon"]
    C --> E["sea bass"]
```

([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=22|S22]])

A video titled "Why is machine learning difficult?" features Luis von Ahn of Carnegie Mellon University. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=16|S16]] A follow-up slide on ambiguities and uncertainties in machine learning shows a quiz clue about a Keanu Reeves film from 1999. The connection to machine learning is not explained. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=17|S17]]

### What is a pattern?

Texture, a collection of objects and randomness are all offered as candidates for "a pattern." [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=23|S23]] The in-class poll question offers: being repetitive, sharing common features, the definition is subjective, explicit and implicit descriptions, or all of the above. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=24|S24]] Even items that are not repetitive or do not share common features count: "No 'pattern' is also a pattern." [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=25|S25]]

> [!figure] Pictures: texture, objects and randomness as candidate patterns
> Three images (a wall of stones, a spread of everyday objects, and a noisy frequency plot labeled FFT Magnitude) are each captioned with a question: Texture? Objects? Randomness? ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=23|S23]])

### The classification problem

Classification turns each example into a feature vector and a label. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]] For a bird detector: [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]]

$$\mathbf{x} = (x_1, x_2, \ldots), \qquad y = 1\ (bird), \quad y = -1\ (non\text{-}bird)$$
[[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]]

Here $x_1$ is color and $x_2$ is weight, with more features possible; $y=1$ marks a bird and $y=-1$ a non-bird. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]]) A training set is a list of examples: [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]]

$$\{(\mathbf{x}_1, y_1), (\mathbf{x}_2, y_2), (\mathbf{x}_3, y_3), (\mathbf{x}_4, y_4), (\mathbf{x}_5, y_5)\}$$
[[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]]

Each pair holds one animal's feature vector and its label; five animals are drawn above the five pairs. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]]) The classifier is: [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]]

$$\mathbf{w}\cdot\mathbf{x}+b$$
[[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]]

where $\mathbf{w}$ and $b$ are the model parameters. The decision boundary is where $\mathbf{x}\cdot\mathbf{w}+b=0$. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]])

> [!figure] Scatterplot: points separated by a linear decision boundary
> Red and black points, labeled $\mathbf{x}_1$ to $\mathbf{x}_7$, lie on either side of a straight red line marked "Decision Boundary". The line is where $\mathbf{x}\cdot\mathbf{w}+b=0$, with an arrow drawn from the line. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]])

Notice how this connects to the perceptron: the same weighted sum plus bias is the core of both. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=9|S9]], [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]])

## Four eras of AI

Today's AI is positioned against its past by what is done by hand and what is learned. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=26|S26]]

| Era | Approach |
| --- | --- |
| Before 1997 | Manually defined logics and features with some rules and simplified statistical models on relatively small data ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=26\|S26]]) |
| 1997-2012 | Manually designed features with principled statistical learning on relatively small data ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=26\|S26]]) |
| 2012-2022 | Automatically learned features/representations on big data with/without deep learning ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=26\|S26]]) |
| 2022-Present | Large foundation models at scale ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=26\|S26]]) |

The dividing line is who builds the features: people before 2012, the learning algorithm after. The dates are "roughly speaking." [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=26|S26]]

## The many faces of AI

AI draws on many fields: computer science, mathematics and statistics, cognitive science, neuroscience, social and behavioral sciences, art and design, and, inside AI itself, machine learning, logics and reasoning, computer vision, robotics, language and speech, neural computation and brain-computer interfaces, policy and ethics, and operations research. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=29|S29]] Flagship conferences include NeurIPS, CVPR, ICML, ICLR, ICCV, ACL and ECCV. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=30|S30]]

## The rise of deep learning

Three things drove the success of modern AI. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=32|S32]]

1. **Big data**, for example ImageNet, with 1.2 million training images, 1,000 classes and 150k test images.
2. **Modern computing infrastructure**, for example Nvidia GPUs.
3. **New neural networks with deep structures**, for example AlexNet.

Two architectures anchor deep learning: deep convolutional neural networks (2012) and transformers (2017, "attention is all you need!"). [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=34|S34]]

> [!figure] Architecture diagrams: a deep convolutional network and attention in transformers
> The left diagram runs an input image through convolution and pooling layers (feature extraction) and then fully connected layers to an output that classifies a cat. The right diagram shows self-attention: to understand the word "IT" in a sentence about an animal that did not cross the street because it was tired, the model finds the most relevant words in the same sentence (like "animal" and "tired"), and a decoder then generates the next word while looking back at the source words. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=34|S34]])

The 2018 ACM A.M. Turing Award went to Yoshua Bengio, Geoffrey Hinton and Yann LeCun for conceptual and engineering breakthroughs that made deep neural networks a critical component of computing. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=35|S35]] The 2024 chemistry Nobel went to John Jumper and Demis Hassabis at Google DeepMind for AlphaFold, an AI tool for predicting protein structures, and to David Baker for computational protein design; it was the first Nobel for a scientific breakthrough enabled by AI. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=36|S36]] A 2024 Turing Award was also shown, to Andrew Barto and Richard Sutton for the conceptual and algorithmic foundations of reinforcement learning. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=50|S50]]

Generative products such as ChatGPT (OpenAI), DALL-E 2 (OpenAI) and Stable Diffusion are the visible face of this rise. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=37|S37]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=38|S38]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=39|S39]]

## Large language models

Large foundation models rose after the transformer. Popular large language models (LLMs) include ChatGPT o1 (OpenAI), Claude (Anthropic) and Llama (Meta, open source). [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=40|S40]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=41|S41]] Open-source models include Llama, Qwen and Deepseek; closed-source models include ChatGPT, Gemini, Claude, Grok and Doubao. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=42|S42]]

The transformer architecture enabled massive scaling, models now exceed 1 trillion parameters, and emergent capabilities at scale surprise researchers. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=43|S43]]

```mermaid
flowchart LR
    A["Early Research (2003-2017)<br/>Neural probabilistic models, Word2Vec, GloVe, Seq2Seq"] --> B["Transformer Era Begins (2017)<br/>Attention Is All You Need paper, Transformer architecture"]
    B --> C["Pre-training & Scaling (2018-2020)<br/>BERT, GPT-1, T5, GPT-2, GPT-3 (massive scaling)"]
    C --> D["Foundation & Instruction Tuning (2021-2022)<br/>FLAN, InstructGPT, Chinchilla, PaLM, RLHF"]
    D --> E["Current Generation & Beyond (2023-Present)<br/>GPT-4, Gemini, LLaMA, Claude, Multimodality, Agents, Efficiency"]
```

([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=44|S44]])

Scale also changes how well a model learns from examples given in its prompt. Larger models make increasingly efficient use of in-context information, shown by steeper "in-context learning curves" for large models (Brown et al., 2020). [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=45|S45]]

> [!figure] Line chart: in-context learning for GPT-3 models of three sizes
> Accuracy (%) is plotted against the number of examples in context for models with 175B, 13B and 1.3B parameters, with zero-shot, one-shot and few-shot regions marked and lines for prompts with and without a natural language task description. The 175B model climbs much higher and faster than the 13B and 1.3B models. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=45|S45]])

### How an LLM is trained

An LLM is trained in three stages, each with different data and a different kind of learning. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=46|S46]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=47|S47]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=48|S48]]

| Stage | Goal | Data | Learning type | Result |
| --- | --- | --- | --- | --- |
| Pretraining (The Student) | Learn fundamental structures of language, grammar, and world knowledge ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=46\|S46]]) | Massive, Internet-Scale unlabeled datasets ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=46\|S46]]) | Self-Supervised Learning where the model predicts "next token" in a sequence ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=46\|S46]]) | A "Base Model" that is highly capable but often struggles to follow specific instructions ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=46\|S46]]) |
| Supervised Fine-Tuning (The Specialist) | Transform the base model into an assistant that can complete tasks ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=47\|S47]]) | Curated, high-quality labeled datasets of Input-Output pairs ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=47\|S47]]) | Supervised Learning: the model learns to map inputs to correct outputs ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=47\|S47]]) | An "Instruct Model" that is technically accurate and task-oriented ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=47\|S47]]) |
| RLHF (Aligning with Human Values) | Align the model's outputs with human preferences (helpfulness, safety) ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=48\|S48]]) | Human rankings of multiple model outputs (preference data) ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=48\|S48]]) | Reinforcement Learning: a Reward Model guides the LLM to maximize a "reward" score ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=48\|S48]]) | A polished assistant that is not just correct, but also helpful and safe ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=48\|S48]]) |

> [!warning] Common confusion
> Pretraining does not use labeled answers: it is self-supervised, predicting the next token on unlabeled data. Labeled input-output pairs come only in the supervised fine-tuning stage, and human rankings (preference data) come only in RLHF. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=46|S46]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=47|S47]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=48|S48]]

### What LLMs get wrong

LLMs have four limitations: hallucination (confident but incorrect outputs), reasoning (logical consistency breaks down), grounding (lack of real-world understanding) and efficiency (massive compute requirements). [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=49|S49]]

## Agentic AI

Agentic AI moves from passive AI (chatbots) to active agents, with the LLM as the "Reasoning Engine or brain." [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=51|S51]] An agent works in four steps: [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=51|S51]]

1. **Query**: the user asks for a complex task, for example "Analyze this folder and update the API."
2. **Planning**: the LLM decides it needs to access the local file system and the browser.
3. **Tool execution**: the agent uses "Tool Calling" to pull data and perform actions.
4. **Verification**: the LLM reviews the tool output and gives the final response.

```mermaid
flowchart LR
    U[User] -->|Query| L1[LLM]
    L1 -->|Tool calling| T["Vector DB / APIs / Local file system / Browser"]
    T --> L2[LLM]
    L2 --> R[LLM response]
```

([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=51|S51]])

The future of agentic AI is described as a shift from tools to teammates. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=52|S52]] Collaborative multi-agent systems have specialized agents (Coder, Analyst, Researcher) working in parallel as swarms, a "Manager Agent" delegating tasks to sub-agents, and humans shifting from "directing" to "supervising" high-level goals. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=52|S52]] Self-optimizing workflows add self-correction (agents that debug their own tool failures in real time), continuous learning (systems that update their "memory" from past successes) and proactive action (background execution instead of reactive prompts). [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=52|S52]]

Two worked demonstrations: an agent given a request to prepare slides on frontier AI research produces an HTML slide presentation, and "vibe coding" is a new way of coding where you do not write a single line of code and instead tell the AI what you want to build. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=53|S53]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=54|S54]]

> [!figure] Screenshots: an agent turns one request into a slide deck
> Three numbered panels show the input (a request for slides on frontier AI research), the agent's working process (a to-do list and an HTML file being generated) and the output (a title slide, "Frontier AI Research"). ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=53|S53]])

## Generative models and embodied AI

| Model type | What it does | Capabilities |
| --- | --- | --- |
| Image generation/editing | Creates or modifies images based on prompts ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=55\|S55]]) | Text-guided image generation; image editing and inpainting; style and appearance control ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=55\|S55]]) |
| Video generation | Learns how scenes and actions evolve over time to produce realistic videos ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=57\|S57]]) | Temporal consistency; realistic motion and dynamics; high visual fidelity; prompt- and condition-controlled ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=57\|S57]]) |
| World models | Uses an understanding of physical environments to simulate, so agents can predict how a world evolves and how their actions affect it ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=59\|S59]]) | Real time; interactive and controllable; photorealistic quality; world consistency and stability ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=59\|S59]]) |

Embodied AI integrates AI into physical systems such as humanoids and autonomous vehicles so that agents can perceive, reason and act in real-world environments. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=60|S60]] Examples shown are Mobile Aloha (Stanford Robotics Center) and CES 2025 (Jensen Huang). [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=61|S61]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=62|S62]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=63|S63]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=64|S64]]

Multi-modality foundation models (Zou et al., 2024, NeurIPS) combine vision and language in one model. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=65|S65]]

> [!figure] Diagram: a multimodal foundation model pipeline
> Three panels (Preliminary, Model Pipeline, FIND Interface) show vision and language inputs encoded, combined through an interface with learnable queries and human input, and passed to retrieval, grounding and segmentation heads. No further explanation of the diagram is given. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=65|S65]])

## AI in science, health and music

**AI for science.** AI accelerates scientific discovery by learning from data, guiding experiments and exploring complex hypothesis spaces. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=66|S66]]

> [!figure] Cycle diagram: AI in the science loop
> A loop runs from Observations to Hypotheses to Experiments and back, surrounded by examples such as weather forecasting, battery design optimization, planning chemical synthesis pathways, high-throughput virtual screening and super-resolution 3D live-cell imaging. ([[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=66|S66]])

**AI for healthcare.** AI is applied to improve diagnosis, treatment and healthcare delivery. The key challenges are growing data volume, limited clinical resources, and high cost and inefficiency. The key data modalities are medical imaging (X-ray, CT, MRI, pathology), electronic health records, biomedical signals (ECG, EEG), genomics and molecular data, and clinical text and reports. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=67|S67]]

Further application slides are drawn from NeurIPS'25 workshop talks: drug discovery and development, an AI-driven digital organism, finance, health and brain dynamics. They are shown as images with no explanatory text. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=68|S68]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=69|S69]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=70|S70]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=71|S71]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=72|S72]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=73|S73]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=74|S74]]

**AI for music.** AI is transforming music creation by generating melodies, assisting songwriting and shaping new artistic styles; it streamlines production through automated mixing, mastering and audio enhancement; and it personalizes music discovery through recommendation systems and adaptive playlists. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=75|S75]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=77|S77]]

## Danger of AI

The risks are deepfakes, misinformation, widespread automation that may disrupt the job market, and unregulated AI systems that raise risks around privacy, security and loss of human control. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=78|S78]]

Sarker takes a more optimistic line on work: AI-powered automation does not pose a threat to jobs in the workplace for individuals, businesses or countries with the appropriate skills. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=17&selection=83,19,84,37|Sarker-2022 PDF p. 17]] %%q: automation does not pose a threat to jobs in the workplace for individuals%% Governments need public policies that promote AI innovation while minimizing unexpected societal consequences. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=17&selection=104,0,104,48|Sarker-2022 PDF p. 17]] %%q: public policies that promote AI innovation while%% AI's potential is limitless, and its future will be shaped by our decisions and actions. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=16&selection=67,23,68,43|Sarker-2022 PDF p. 16]] %%q: potential is limitless and its future will be shaped by our decisions and actions%%

## Reading: Sarker (2022), types of AI and research issues

Three key terms frame today's applications: automation (reducing human interaction in operations), intelligent (the ability to extract insights or usable knowledge from data) and smart computing (self-monitoring, analyzing and reporting). [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=1&selection=71,0,78,4|Sarker-2022 PDF p. 1]] %%q: Automation, i.e., reducing human interaction in operations, Intelligent, i.e., ability to extract insights or usable knowledge from data%% Smart computing strives to construct a smart system by monitoring, analyzing and reporting data in a faster and smarter manner. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=16&selection=34,27,36,27|Sarker-2022 PDF p. 16]] %%q: it strives to construct a smart system by monitoring, analyzing, and reporting data in a faster and smarter manner%%

### Five types of AI

Sarker sorts AI by what it does in real-world problems.

| Type | What it does | Example |
| --- | --- | --- |
| Analytical AI | Discovers new insights, patterns and relationships in data to support data-driven decisions and gives recommendations ([[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=3&selection=80,24,81,41\|Sarker-2022 PDF p. 3]] %%q: Analytical AI aims to discover new insights, patterns, and relationships%%) | A data-driven model to assess business risk |
| Functional AI | Explores data like analytical AI but executes actions rather than making recommendations ([[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=3&selection=98,12,98,47\|Sarker-2022 PDF p. 3]] %%q: executes actions rather than making%%) | Robotics and IoT applications that take immediate actions ([[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=4&selection=6,0,6,57\|Sarker-2022 PDF p. 4]] %%q: useful in robotics and IoT applications to take immediate%%) |
| Interactive AI | Enables efficient and interactive communication automation ([[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=4&selection=12,0,13,40\|Sarker-2022 PDF p. 4]] %%q: Interactive AI typically enables efficient and interactive communication automation%%) | Chatbots and smart personal assistants |
| Textual AI | Covers textual analytics or natural language processing ([[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=4&selection=25,0,26,30\|Sarker-2022 PDF p. 4]] %%q: Textual AI typically covers textual analytics or natural language processing%%) | Text recognition, speech-to-text, machine translation, content generation |
| Visual AI | Recognizes, classifies and sorts items and converts images and videos into insights ([[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=4&selection=37,0,39,24\|Sarker-2022 PDF p. 4]] %%q: Visual AI is typically capable to recognize, classify, and sorting items, as well as converting images and videos into insights%%) | Computer vision and augmented reality |

### AI, machine learning and deep learning

The three terms are often used interchangeably but are nested: DL is a subset of ML, which is also a subset of AI. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=4&selection=64,44,65,34|Sarker-2022 PDF p. 4]] %%q: DL is a subset of ML which is also a subset of AI%% ML is a way of learning from data or experience, which automates analytical model building. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=4&selection=67,12,68,10|Sarker-2022 PDF p. 4]] %%q: whereas ML is a way of learning from data or experience%%

> [!figure] Diagram: AI, ML and DL as nested sets
> Sarker's Fig. 2 shows machine learning inside artificial intelligence, and deep learning inside machine learning. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=4&selection=64,44,65,34|Sarker-2022 PDF p. 4]] %%q: DL is a subset of ML which is also a subset of AI%%

### Research issues

Open research questions show where AI is still unsettled. Sarker's assigned pages include: [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=16&selection=89,3,90,18|Sarker-2022 PDF p. 16]] %%q: design an effective AI-based framework to achieve the target outcome%%

- Choosing the AI technique best suited to a specific real-world problem, and designing a general framework to handle the issues involved. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=16&selection=89,3,90,18|Sarker-2022 PDF p. 16]] %%q: design an effective AI-based framework to achieve the target outcome%%
- Extracting useful insights from raw data and feeding data effectively to a machine or deep learning model, which calls for data pre-processing. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=16&selection=100,42,101,53|Sarker-2022 PDF p. 16]] %%q: How to extract useful insights or knowledge from real-world raw data%%
- Context-awareness: a system's ability to gather information about its surroundings at any given time and adapt its behavior accordingly. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=17&selection=17,7,18,45|Sarker-2022 PDF p. 17]] %%q: gather information about its surroundings at any given time and adapt its behavior accordingly%%
- Rule-based systems that emulate a human expert by discovering a concise set of IF-THEN rules from data. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=17&selection=32,16,33,45|Sarker-2022 PDF p. 17]] %%q: mostly represented by such IF-THEN rules rather than traditional procedural code%%
- Uncertainty: lack of confidence or certainty, for example information from unreliable sources, handled with probability-based models or fuzzy logic. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=17&selection=54,33,55,53|Sarker-2022 PDF p. 17]] %%q: lack of confidence or certainty, e.g., information occurred from unreliable%%
- Lightweight AI models for mobile and IoT devices. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=17&selection=70,19,72,22|Sarker-2022 PDF p. 17]] %%q: lightweight solution that promises high-performing artificial intelligence applications for mobile and IoT devices%%

## Know for the exam

- [ ] State when and by whom the name "Artificial Intelligence" was given, and define AI and expert systems. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=4|S4]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=5|S5]]
- [ ] Name the three aspects of AI and say what each emphasizes. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=6|S6]]
- [ ] Place the perceptron, "Learning internal representations by error-propagation" (1986), deep belief nets (2006), "ImageNet Classification with Deep Convolutional Neural Networks" (2012), the transformer (2017) and instruction tuning with human feedback (2022) on the neural-network timeline. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=7|S7]]
- [ ] Explain how the artificial neuron maps onto a biological neuron, and write the neuron output $f\left(\sum_i w_i x_i + b\right)$ and the sigmoid. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=9|S9]]
- [ ] Contrast what humans, computers (old view) and large AI models are each good at. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=10|S10]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=11|S11]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=12|S12]]
- [ ] Explain why chess is a search problem and what is new about AlphaGo. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=13|S13]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=14|S14]]
- [ ] Describe the pattern-recognition pipeline (sensor, feature extraction, classification) and the fish example. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=21|S21]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=22|S22]]
- [ ] Say what a pattern is, and why "no pattern" is also a pattern. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=24|S24]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=25|S25]]
- [ ] Set up the classification problem: $\mathbf{x}$, $y$, the classifier $\mathbf{w}\cdot\mathbf{x}+b$ and the decision boundary. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=27|S27]]
- [ ] Give the four eras of AI and what changes between them. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=26|S26]]
- [ ] Name the three ingredients behind deep learning's success. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=32|S32]]
- [ ] Describe the three stages of LLM training and the result of each. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=46|S46]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=47|S47]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=48|S48]]
- [ ] List the four LLM limitations. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=49|S49]]
- [ ] Describe the four steps of an agent's workflow. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=51|S51]]
- [ ] Give example application areas of AI and the risks listed. [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=66|S66]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=67|S67]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=75|S75]] [[COGS 1 Lecture 05 Slides - AI: Past, Present, and Future (Deák & Tu).pdf#page=78|S78]]
- [ ] Name Sarker's five types of AI and explain how AI, ML and DL are nested. [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=3&selection=80,24,81,41|Sarker-2022 PDF p. 3]] %%q: Analytical AI aims to discover new insights, patterns, and relationships%% [[Sarker (2022) - AI-Based Modeling Techniques Applications and Research Issues.pdf#page=4&selection=64,44,65,34|Sarker-2022 PDF p. 4]] %%q: DL is a subset of ML which is also a subset of AI%%
