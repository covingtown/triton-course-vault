# COGS 150 Lecture 01: Large Language Models and Cognitive Science

## What this lecture is about

A large language model (LLM) is a neural network with many parameters, trained on text to predict the next word ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=16|S16]]). The first meeting introduces that idea, argues that cognitive science is well placed to study these systems, and then retells the history behind them: from the 1943 artificial neuron, through the perceptron and the first "AI winter", to hidden layers, backpropagation and ChatGPT ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=35|S35]]). The history matters because many current debates about neural networks are old ones ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=34|S34]]).

## What a language model does

A **language model** is a probabilistic model of language that assigns probabilities to words or word sequences ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=7|S7]]). Given the context "She likes her coffee with cream and ____", the model must say how likely each candidate continuation is: *sugar*, *salt*, *mercury*, *happen* ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=8|S8]]).

> [!definition] Language model
> A probabilistic model of language that assigns probabilities to words or word sequences. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=7|S7]])

### The simple counting solution (an n-gram model)

How would a model know the probabilities? The "simple" solution has three steps ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=9|S9]]):

1. Find a text corpus. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=9|S9]])
2. Count the number of times $w_i$ appears in context $c$. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=9|S9]])
3. Divide this by the number of times context $c$ occurs overall. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=9|S9]])

Here $w_i$ is a candidate word and $c$ is the context ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=12|S12]]). The exact sentence may never occur in the corpus, so the context is simplified, here to "cream and …" ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=10|S10]]). Counting what follows "cream and …" in 100 occurrences gives the probabilities $P(w|c)$:

| Word | Count after "cream and …" (100x) | P(w\|c) |
| --- | --- | --- |
| sugar | 90x | 90% |
| salt | 10x | 10% |
| mercury | 0x | 0% |
| happen | 0x | 0% |

([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=12|S12]])

This is a simple implementation of an **n-gram language model** ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=13|S13]]). It raises the question of what makes an LLM "large" ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=13|S13]]).

## What makes an LLM an LLM

A **large language model** is a large neural network trained to predict upcoming (or masked) words or word sequences ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=14|S14]]). Three ingredients define it: a neural-network architecture, a big size (billions or trillions of parameters), and lots of training data (sometimes trillions of words) ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=14|S14]]). The course promises to explain what all this means by the end ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=14|S14]]).

> [!definition] Large Language Model (LLM)
> A neural network with many parameters trained on text data, typically using a next- (or masked-) token prediction paradigm. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=16|S16]])

The pieces of the network:

- An LLM has multiple **layers** ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=19|S19]]).
- Each layer contains some number of "neurons" (nodes) ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=20|S20]]).
- Connections between nodes are called **weights** (or **parameters**) ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=21|S21]]).

> [!figure] Diagram: text going into a stack of layers
> The prompt "I like my coffee with cream and ___" enters a box labeled BERT with encoder layers numbered 1, 2 and 12; the box stands for a stack of layers. A small diagram beside it shows one layer's nodes connected to the next layer's nodes by arrows of different thickness, which are the weights. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=21|S21]])

The output is a ranking of candidate words ("Sugar? … Salt? … Dog?") ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=22|S22]]).

### Prediction goes a long way

LLMs are "just" auto-complete, but auto-complete can be surprisingly powerful ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=24|S24]]). They also have non-linguistic applications ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=25|S25]]).

> [!figure] Collage of headlines and screenshots: non-linguistic uses of LLMs
> A set of screenshots: a headline about researchers populating a tiny virtual town with AI, a paper on predicting atomic-level protein structure with a language model, an AgentGPT page, a self-driving lab illustration, and an essay on text as the universal interface. They are examples of uses beyond text completion. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=25|S25]])

They could have huge impacts on society: on the labor market, scientific discovery, creativity and security ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=26|S26]]). Since ChatGPT's release in late 2022, the news has included a bar-exam headline, a chatbot that unsettled a reporter, a paper on labor market impact, an open letter calling for a pause on giant AI experiments, an executive order on trustworthy AI, and Geoffrey Hinton saying he is scared of the technology he helped build ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=6|S6]]).

> [!figure] Timeline of headlines since ChatGPT (2022)
> Along an arrow starting at the 2022 ChatGPT release, news items, undated: a headline that GPT-4 beats 90% of lawyers trying to pass the bar; a story on Bing's AI chatbot unsettling a US reporter; a paper on the labor market impact potential of large language models; an open letter calling for a pause on giant AI experiments; a fact sheet on a presidential executive order on safe, secure and trustworthy AI; and Geoffrey Hinton on why he is now scared of the tech he helped build. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=6|S6]])

## Why cognitive science

Despite having built LLMs, we know surprisingly little about how they work ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=27|S27]]). Open questions include: whether LLMs "understand" the language they produce, what they "know" about the world, what abilities they have and how to measure them, what "kind of thing" an LLM is, what different layers "do", and whether LLMs could have "goals" and pose a threat ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=27|S27]]).

Cognitive scientists already probe similar black boxes: human and animal cognition ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=28|S28]]). That is why cognitive science is "uniquely situated" to study LLMs, and it brings a blend of perspectives ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=28|S28]]):

| Field | Question it asks about LLMs |
| --- | --- |
| Psychology | What cognitive capacities does an LLM have? |
| Philosophy | What "kind of thing" is an LLM? |
| Neuroscience | How do LLMs work under the hood? |
| Anthropology | How do LLMs interact with human culture? |

([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=28|S28]])

The course has three goals, each covering roughly a block of meetings ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=30|S30]]):

| Goal | Topics | Meetings | Source |
| --- | --- | --- | --- |
| Building foundational knowledge | History of AI; basic n-gram models; "neural" models, transformers | 1-4 | ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=30\|S30]]) |
| Probing capacity and mechanism | What can LLMs "do"? What can't they do?; LLM-ology: behavioral and internalist approaches | 5-7 | ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=30\|S30]]) |
| Explore applications and impacts | Frontier models; harms, concerns; linguistic and non-linguistic applications | 8-10 | ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=30\|S30]]) |

([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=30|S30]]; the schedule is approximate.)

## Two paradigms for understanding a mind

The history is organized around major paradigm shifts and major debates about the nature of the mind ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=35|S35]]). Questions that sound new were already argued: can a neural network "think"; are cognitive capacities learned or innate; does cognition require symbolic representations; does it require a body; can it "emerge" from distributed neural circuits ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=34|S34]])?

**Behaviorism** studies observable behavior and learned stimulus-response associations ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=37|S37]]). Before it, the dominant paradigm was introspectionism; behaviorists argued for focusing on what can be observed and measured, and treated "cognition" as learned associations between inputs, actions and rewards ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=37|S37]]). A dog learns to pair a bell with a reward; a rat learns that pressing a button leads to food ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=38|S38]]). The insight is that generating the right behavior is about the right "training data", and the slide asks whether this reminds you of anything ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=38|S38]]).

Around the mid-1950s, **cognitivism** challenged behaviorism on three grounds ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=39|S39]]):

| Argument | Theme |
| --- | --- |
| #1: To understand the mind, we need to study mental states, not just behavior. | Mental representations ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=39\|S39]]) |
| #2: Much of what we know can't be learned from data, like language. | Nature vs. nurture ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=39\|S39]]) |
| #3: How can learned associations ever generate novel behavior? | Creativity and adaptivity ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=39\|S39]]) |

([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=39|S39]])

Its questions include how many items a person can hold in mind, how people solve reasoning tasks, and what rules underlie the use and acquisition of language ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=40|S40]]). The insight is that understanding behavior benefits from studying the representations that produce it ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=40|S40]]).

> [!definition] Behaviorism vs. cognitivism
> Behaviorism emphasizes associations between inputs (data) and outputs (behaviors). Cognitivism emphasizes the representations or rules that govern behavior. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=41|S41]])

### Marr's levels of analysis

In the 1980s, the neuroscientist David Marr argued that any cognitive process can and should be studied at multiple levels ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=42|S42]]):

1. **Computational:** what is the system doing?
2. **Representational:** what representations mediate input/output?
3. **Implementational:** how is it implemented in the physical world?
4. **Evolutionary:** how does the system or process increase fitness, and what selected for it? ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=42|S42]])

This framework is meant as a guide to thinking about the study of LLMs ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=42|S42]]).

## The artificial neuron (1943)

Walter Pitts (1923-1969) and Warren McCulloch (1898-1969) asked whether the nervous system is a kind of "computing device" ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=44|S44]]). Pitts was self-taught and fascinated by mathematical logic, computing and neurobiology; McCulloch was a neurophysiologist with similar interests ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=44|S44]]).

The starting observation: biological neurons appear to be all-or-none. If activation exceeds a threshold the neuron "fires", otherwise it does not ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=45|S45]]). Real neurons are more complex, but the system is also categorical, which suggests an analogy to logic gates ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=46|S46]]).

Two gates, in truth-table form:

| Gate | Rule | Example |
| --- | --- | --- |
| AND | requires that both inputs be TRUE ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=47\|S47]]) | TRUE AND FALSE gives FALSE ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=48\|S48]]) |
| OR | fire if ≥1 input is 1 ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=49\|S49]]) | FALSE OR FALSE gives FALSE ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=50\|S50]]) |

The **McCulloch-Pitts artificial neuron** (1943) was a proof of concept that certain logical operations could be implemented with the machinery of simplified neurons ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=52|S52]]). It has two stages: $g$ aggregates the inputs and $f$ makes the decision ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=53|S53]]).

```mermaid
flowchart LR
    x1["x1"] --> g["g (aggregates inputs)"]
    x2["x2"] --> g
    g --> f["f (makes decision)"]
    f --> y["y"]
```

([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=53|S53]])

### Building gates from the neuron

- **OR gate:** fire if at least 1 input is 1; the threshold test is "≥1?" ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=54|S54]]). With inputs 0 and 1 the sum is 1, so the output is 1 ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=58|S58]]).
- **AND gate:** fire if all inputs are 1; the threshold test is "≥N?" where N is the number of inputs ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=59|S59]]). With inputs 1 and 1 the sum is 2 and the output is 1 ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=61|S61]]). With inputs 0 and 1 the output is 0 ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=62|S62]]).
- **NOT gate:** return the opposite of the input. The input is multiplied by a weight of −1 and tested with "≥0?" ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=64|S64]]). Input 1 gives −1, and the output is 0 ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=65|S65]]). Input 0 gives 0, and the output is 1 ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=66|S66]]).

> [!example] Worked example: the AND gate with inputs 0 and 1
> 1. Sum the inputs: 0 + 1 = 1.
> 2. The AND gate has two inputs, so N (the number of inputs) is 2.
> 3. 1 is not ≥ N, so the neuron does not fire and the output is 0. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=62|S62]])

Takeaways: this was the first implementation of logic in a biology-inspired system; inputs can be transformed using weights, aggregated, and passed through a threshold; but the weights and thresholds were fixed, not learned, which was a key limitation ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=67|S67]]).

## Learning the weights

**Hebbian learning.** Donald Hebb (1904-1985), a neuropsychologist, formalized a theory of synaptic plasticity ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=68|S68]]). Its premise: cells that fire together, wire together; repeated activation of neuron B by neuron A strengthens the connection between them ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=68|S68]]). The usable insight is that experience can update the connections ("weights") between neurons ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=68|S68]]).

**The perceptron.** Frank Rosenblatt's perceptron is based on the M-P neuron but includes a mechanism to learn weights ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=69|S69]]). It has an aggregation function and an activation function ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=69|S69]]). Krogh's primer describes the same unit as a threshold unit that weighs each input, adds them up, and outputs one above a threshold and zero otherwise ([[Krogh (2008) - What are Artificial Neural networks (Reading 1).pdf#page=1&selection=111,13,112,2|Krogh-2008 PDF p. 1]] %%q: weighs each input and adds them up%%).

The aggregation function (steps 1 to 3 on [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=72|S72]]):

$$\left(\sum_{i}^{n} x_i w_i\right) + b$$ ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=72|S72]])

1. Multiply each input by its weight.
2. Sum these products.
3. Add a bias term (toward or against activation).

The term $b$ is the bias term, which pushes toward or against activation ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=72|S72]]). The sum is then passed through an activation function, which maps the activation level to some decision threshold ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=73|S73]]; [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=69|S69]]).

### How weights are learned

The recipe ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=75|S75]]):

1. Show the network examples of the function you want to learn.
2. Adjust weights according to the prediction errors the network makes.
3. Repeat until the network can predict the example data.

> [!example] Worked example: one weight, three tries
> A single-input network uses the "identity" activation function ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=76|S76]]).
> 1. Initialize $w_1$ at 0 and generate predictions $y'$. Predictions are way too low, so change $w_1$ ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=78|S78]]).
> 2. Try $w_1 = 2$. Now predictions are too large, so decrease $w_1$ ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=79|S79]]).
> 3. Try $w_1 = 1$. Close enough ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=80|S80]]).

> [!figure] Scatterplot: predictions against data as the weight changes
> Grey dots rise in a staircase from lower left to upper right (the data). Light-blue dots are the model's predictions. With $w_1 = 0$ the blue dots lie flat along the bottom axis; with $w_1 = 2$ they sit above the grey dots; with $w_1 = 1$ they lie on top of them. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=78|S78]]; [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=79|S79]]; [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=80|S80]])

In practice a learning rule is applied to adjust the weights, but the key idea is that experience ("training data") provides information for finding the optimal weights; weights are no longer fixed or hard-coded ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=81|S81]]). In a 1958 press release the Navy announced an "embryo of an electronic computer" it expected to walk, talk, see, write, reproduce itself and be conscious of its existence, but not everyone was convinced ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=81|S81]]).

## The XOR problem and the first AI winter

A perceptron can implement a range of logical functions, but in the 1960s Minsky and Papert showed that perceptrons struggle with X-OR ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=89|S89]]). Compare the three truth tables:

| X1 | X2 | OR (Y) | AND (Y) | X-OR (Y) |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 |

(OR: [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=86|S86]]; AND: [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=87|S87]]; X-OR, "Exclusive OR": [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=88|S88]])

The reason is geometric. Plot the four input pairs on a grid, marking the ones with Y = 1. The OR function is **linearly separable** ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=95|S95]]), and so is AND ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=97|S97]]). X-OR is not: there is no way to "draw a line" to separate the two classes ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=99|S99]]).

> [!figure] Grid plots: separating the Y = 1 points with a line
> A 2-by-2 grid with X1 and X2 each running 0 to 1. For OR, three points are blue (Y = 1) and one grey (0,0), and a straight line cuts the grey point off from the blue ones. For AND, one point is blue (1,1), the other three are grey, and a line again separates them. For X-OR, the blue points are (0,1) and (1,0) and the grey points are (0,0) and (1,1), diagonally opposite, so no single line separates the colors. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=95|S95]]; [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=97|S97]]; [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=99|S99]])

> [!definition] Linear separability
> A function is linearly separable if a line can be drawn separating its two classes. X-OR is not linearly separable. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=99|S99]])

Krogh gives the general version: a threshold unit's output flips where the weighted sum equals the threshold; those points form a hyperplane, which is a line in two dimensions, and a problem is linearly separable if the two classes can be separated by a hyperplane ([[Krogh (2008) - What are Artificial Neural networks (Reading 1).pdf#page=1&selection=118,19,119,20|Krogh-2008 PDF p. 1]] %%q: In two dimensions, a hyperplane is a line%%). He also calls the "exclusive or" the canonical example of a nonlinearly separable function ([[Krogh (2008) - What are Artificial Neural networks (Reading 1).pdf#page=2&selection=59,25,60,43|Krogh-2008 PDF p. 2]] %%q: it is the canonical example of a nonlinearly separable function%%).

In *Perceptrons*, Minsky and Papert showed that a single-neuron network cannot implement X-OR. This was devastating to connectionist research and launched the first AI winter ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=104|S104]]). X-OR set an upper bound on what perceptrons could do, so research funding and interest in AI dried up ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=105|S105]]). Both McCulloch and Pitts died in 1969, believing their work would not go anywhere ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=105|S105]]). Even decades later, the question of what neural networks can and can't do never really went away ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=105|S105]]).

## Hidden layers and backpropagation

An in-principle solution was known even in the 1960s: hidden layers ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=107|S107]]). A single-layer perceptron cannot solve X-OR ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=107|S107]]). Adding a hidden layer between input and output adds parameters, which lets the model solve more complex functions ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=110|S110]]).

```mermaid
flowchart LR
    x1["x1"] -->|w| h1["h1"]
    x1 -->|w| h2["h2"]
    x2["x2"] -->|w| h1
    x2 -->|w| h2
    h1 -->|w| y["y"]
    h2 -->|w| y
```

Input layer: x1, x2. Hidden layer: h1, h2. Output layer: y. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=110|S110]])

Krogh makes the same point for his cancer example: an X-OR-like problem requires a multi-layer network ([[Krogh (2008) - What are Artificial Neural networks (Reading 1).pdf#page=2&selection=63,17,65,6|Krogh-2008 PDF p. 2]] %%q: it would be necessary to use a multi-layer network to classify the tumors%%).

The catch: learning the weights of larger models was computationally intractable until the 1980s ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=110|S110]]).

**Backpropagation** is a method for "training" neural network models, that is, identifying the optimal configuration of weights ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=111|S111]]). It has four steps ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=113|S113]]):

1. **Forward pass:** given a configuration of weights, run the input through the network and obtain predictions. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=113|S113]])
2. **Compute error:** compare predictions to real values; how much error? ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=113|S113]])
3. **Backward pass:** propagate the error signal back through the network to figure out how much each weight "mattered". ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=113|S113]])
4. **Update weights** to minimize error. ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=113|S113]])

The real implementation relies on calculus; this is the conceptual intuition ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=113|S113]]).

Krogh adds detail: training starts with all weights set to small random numbers, and the squared difference between the output and the desired output is measured ([[Krogh (2008) - What are Artificial Neural networks (Reading 1).pdf#page=2&selection=71,33,72,40|Krogh-2008 PDF p. 2]] %%q: Training starts by setting all the weights in the network to small random numbers.%%).

> [!warning] Common confusion
> The "backward" in backpropagation refers to the error signal, which is propagated back through the network to work out how much each weight "mattered". ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=113|S113]])

Krogh also warns about **over-fitting**, which occurs when the network has too many parameters to be learned from the number of examples available ([[Krogh (2008) - What are Artificial Neural networks (Reading 1).pdf#page=3&selection=23,8,24,4|Krogh-2008 PDF p. 3]] %%q: Over-fitting occurs when the network has too many parameters to be learned from the number of examples%%). A network that overfits is unlikely to generalize well to inputs it was not trained on ([[Krogh (2008) - What are Artificial Neural networks (Reading 1).pdf#page=3&selection=24,19,25,48|Krogh-2008 PDF p. 3]] %%q: A network that overfits the training data is unlikely to generalize well%%).

## Winter #2 and modern times

Backpropagation brought a resurgence of interest and another hype cycle, but computational limits still capped what the systems could do ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=114|S114]]). Funding dried up again, alongside interest in symbolic approaches to AI and in alternative machine-learning approaches such as support vector machines ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=114|S114]]). An "eternal debate" is whether AI systems should be primarily symbolic (rule-based, explicit symbols) or connectionist (neural networks) ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=115|S115]]).

In the 2000s, deep learning brought another resurgence, through improvements in training and architectures, more computational resources and larger datasets ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=116|S116]]). In 2012, neural networks won the ImageNet challenge, and since then they have been applied more and more to language: word2vec (2013), BERT (2018), ChatGPT (2022) ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=116|S116]]).

```mermaid
flowchart LR
    a["1943: M-P neuron"] --> b["1957: implemented perceptron"]
    b --> c["1969: Perceptrons published"]
    c --> d["AI winter #1"]
    d --> e["1986: back-propagation paper"]
    e --> f["1988-1990s: AI winter #2"]
    f --> g["2012: ImageNet challenge won"]
    g --> h["2013: word2vec"]
    h --> i["2017-2018: attention, transformers"]
    i --> j["2022: ChatGPT"]
    j --> k["2023: more LLMs, concerns, debates"]
    k --> l["2026: ????"]
```

([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=117|S117]])

## What comes next

The lab meeting that day is a scaffolded introduction to Python in Google Colab; next time is help with Lab 1. The initial Canvas survey and the response to reading [2] are also due. The next lecture is on language modeling and distributional semantics ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=120|S120]]).

## Know for the exam

- [ ] Define a language model and an LLM, and explain what makes an LLM "large" ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=14|S14]]; [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=16|S16]]).
- [ ] Compute $P(w|c)$ from counts in a simple n-gram model ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=12|S12]]).
- [ ] Define layers, neurons (nodes) and weights/parameters ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=21|S21]]).
- [ ] Contrast behaviorism and cognitivism, with the three arguments against behaviorism ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=39|S39]]; [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=41|S41]]).
- [ ] List Marr's four levels of analysis ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=42|S42]]).
- [ ] Trace an input through an M-P neuron acting as an AND, OR or NOT gate ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=54|S54]]; [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=59|S59]]; [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=64|S64]]).
- [ ] State what the perceptron added to the M-P neuron and write the aggregation function ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=69|S69]]; [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=72|S72]]).
- [ ] Explain why X-OR is not linearly separable and why that caused the first AI winter ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=99|S99]]; [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=104|S104]]).
- [ ] Explain how hidden layers address X-OR and list the four steps of backpropagation ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=110|S110]]; [[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=113|S113]]).
- [ ] Place the key events on the timeline from 1943 to 2022 ([[COGS 150 Lecture 01 Slides - LLMs and Cognitive Science.pdf#page=117|S117]]).
