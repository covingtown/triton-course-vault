# COGS 118A Lecture 01: Course overview, introduction to machine learning

## What this lecture is about

This opening lecture introduces COGS 118A, "Supervised Machine Learning Algorithms" ([[COGS118A_2026_Intro.pdf#page=1|S1]]), and then tours pattern recognition, AI and machine learning, from early rule-based systems to large language models ([[COGS118A_2026_Intro.pdf#page=7|S7]], [[COGS118A_2026_Intro.pdf#page=31|S31]], [[COGS118A_2026_Intro.pdf#page=40|S40]]). The whole quarter is built on one equation for a linear decision boundary, $y = sign(\mathbf{w} \cdot \mathbf{x} + b)$ ([[COGS118A_2026_Intro.pdf#page=6|S6]]). It looks simple, yet it sits underneath modern AI, which is why the fundamentals still matter even when AI can write the code for you ([[COGS118A_2026_Intro.pdf#page=59|S59]]). %%T¶25%% %%T¶35%%

## Course logistics

- Grading: assignments 40% (6 assignments, with the lowest one dropped), midterm exams (2) 40%, final exam/project 20%, plus bonus points of 3% from classroom participation, Piazza activity and the final project ([[COGS118A_2026_Intro.pdf#page=3|S3]]).
- The heading on S3 reads "COGS 118A, Spring 2019" even though the course page given is for Fall 2026; the mismatch is not explained ([[COGS118A_2026_Intro.pdf#page=3|S3]]).
- Both midterms are planned in person, because solutions are too easy to find online. The first midterm is October 22 and the second is November 19. If you need a makeup, write to the teaching team in advance. The final is a project, not an exam, and the basic requirements are individual; teamwork is allowed only for work beyond the basics, and the report must label which part is the team part ([[COGS118A_2026_Intro.pdf#page=3|S3]]). %%T¶6%% %%T¶21%% %%T¶22%% %%T¶24%%
- The final project plan is posted around the middle of the quarter so you can finish early ([[COGS118A_2026_Intro.pdf#page=3|S3]]). %%T¶23%%
- Piazza bonus points come from answering questions; posting questions earns nothing ([[COGS118A_2026_Intro.pdf#page=3|S3]]). %%T¶12%%
- Study sections are cancelled and replaced by office hours with the two TAs ([[COGS118A_2026_Intro.pdf#page=3|S3]]). %%T¶3%%
- The class schedule has a topic and linked readings for each week, plus Midterm I and Midterm II rows ([[COGS118A_2026_Intro.pdf#page=4|S4]], [[COGS118A_2026_Intro.pdf#page=5|S5]]). The text on these two slides is too small to read reliably, so it is not summarized here.
- Topics, in order: representation and problem formulation, decision boundaries and vector calculus, errors and optimization, linear regression, perceptron, logistic regression, support vector machines and kernels, boosting and random forests, and decision trees ([[COGS118A_2026_Intro.pdf#page=14|S14]]).
- You are expected to arrive with linear algebra and basic vector calculus, basic probability theory, Python programming, and calculus and numeric analysis ([[COGS118A_2026_Intro.pdf#page=34|S34]]).

### Policy on large language models (LLMs)

1. Strongly encouraged: use LLMs interactively to learn machine learning concepts and to help read papers, remembering that LLMs can be wrong ([[COGS118A_2026_Intro.pdf#page=32|S32]]).
2. Not allowed: using LLMs in exams, or to complete the homework assignments ([[COGS118A_2026_Intro.pdf#page=32|S32]]).

## The one equation

Everything this quarter is about is one equation, written in two equivalent forms ([[COGS118A_2026_Intro.pdf#page=6|S6]]). %%T¶26%%

$$y = \begin{cases} +1 & \text{if } \mathbf{w} \cdot \mathbf{x} + b \geq 0 \\ -1 & \text{otherwise} \end{cases}$$ ([[COGS118A_2026_Intro.pdf#page=6|S6]])

Or

$$y = sign(\mathbf{w} \cdot \mathbf{x} + b)$$ ([[COGS118A_2026_Intro.pdf#page=6|S6]])

The boundary itself is $\mathbf{x} \cdot \mathbf{w} + b = 0$, drawn as a line with seven points $\mathbf{x}_1, \dots, \mathbf{x}_7$ in two colors on either side of it ([[COGS118A_2026_Intro.pdf#page=6|S6]]). Later the same rule is written as a function under the title "Train your classifier" ([[COGS118A_2026_Intro.pdf#page=33|S33]]):

$$f(\mathbf{x}; \mathbf{w}, b) = \begin{cases} +1 & \text{if } \mathbf{w} \cdot \mathbf{x} + b \geq 0 \\ -1 & \text{otherwise} \end{cases}$$ ([[COGS118A_2026_Intro.pdf#page=33|S33]])

Symbols: S6 labels only the boundary, so the definitions below come from the spoken explanation ([[COGS118A_2026_Intro.pdf#page=6|S6]]).

- $\mathbf{x}$ is the input, the data point to classify ([[COGS118A_2026_Intro.pdf#page=6|S6]]). %%T¶37%%
- $\mathbf{w}$ is the vector orthogonal to the decision boundary ([[COGS118A_2026_Intro.pdf#page=6|S6]]). %%T¶30%%
- $b$ is the bias ([[COGS118A_2026_Intro.pdf#page=6|S6]]). %%T¶38%%
- $y$ is the final decision. In this class it is either positive or negative, so the task is binary classification ([[COGS118A_2026_Intro.pdf#page=6|S6]]). %%T¶38%%
- $\mathbf{x}_1, \dots, \mathbf{x}_7$ are the labelled points in the figure; which color is which class is not stated ([[COGS118A_2026_Intro.pdf#page=33|S33]]).

Here is how to read the equation:

1. The goal is to learn the decision boundary from the data you are given ([[COGS118A_2026_Intro.pdf#page=6|S6]]). %%T¶30%%
2. In this class the boundary is always linear: a line in two dimensions, a plane or hyperplane in higher dimensions ([[COGS118A_2026_Intro.pdf#page=6|S6]]). %%T¶31%%
3. The expression $\mathbf{w} \cdot \mathbf{x} + b$ measures how far the point is from the boundary, and its sign says which side the point is on ([[COGS118A_2026_Intro.pdf#page=6|S6]]). %%T¶33%%
4. "Above" means above relative to the direction $\mathbf{w}$ points, not above on the page ([[COGS118A_2026_Intro.pdf#page=6|S6]]). %%T¶32%%

> [!warning] Common confusion
> The sign reports only the side of the boundary, measured along the direction of $\mathbf{w}$ ([[COGS118A_2026_Intro.pdf#page=6|S6]]). It does not mean "up" in the picture: if $\mathbf{w}$ points to the bottom right, the points on that side count as "above". %%T¶32%%

The two-class output is the starting point. Later classes extend it to many classes or continuous values, a natural extension of this same equation ([[COGS118A_2026_Intro.pdf#page=6|S6]]). %%T¶39%%

## Input space, output space, mapping

Before choosing any algorithm, ask two questions about your problem: what is the input space, and what is the output space? Different data types (tabular data such as weather, text, images) live in different input spaces, and different tasks have different output spaces, for example binary classification with 0 (No Rain) and 1 (Rain), image generation, and captioning. A model learns a mapping from the input space to the output space, written $x \in \mathcal{X} \rightarrow y \in \mathcal{Y}$ ([[COGS118A_2026_Intro.pdf#page=35|S35]]). In this course the output is always binary, written as 0 or 1 or as -1 and +1 ([[COGS118A_2026_Intro.pdf#page=35|S35]]). %%T¶175%% %%T¶176%%

## What is pattern recognition?

> [!definition]
> Pattern recognition (attributed to S. Schmidt) is a process of identifying a stimulus, that is, recognizing a correspondence between a stimulus and information in permanent memory ([[COGS118A_2026_Intro.pdf#page=7|S7]]).

Pattern recognition works as a pipeline: a sensor collects data, feature extraction turns it into something usable, and recognition/classification makes the decision ([[COGS118A_2026_Intro.pdf#page=7|S7]]).

```mermaid
flowchart LR
    A[sensor] --> B[Feature Extraction] --> C[Recognition / Classification]
```

Two complications make this hard: the process often runs on incomplete or ambiguous information, and many variations of a pattern must be recognized as the same class ([[COGS118A_2026_Intro.pdf#page=7|S7]]). The pipeline has not gone away. Today's AI follows it too, with feature extraction replaced by what is now called embedding or encoding, and its basic building block is still binary classification ([[COGS118A_2026_Intro.pdf#page=7|S7]]). %%T¶43%% %%T¶44%% %%T¶49%%

### Fish example (reading)

The fish-sorting example shows the pipeline end to end: a camera image goes through preprocessing, feature extraction and classification, ending in the label "salmon" or "sea bass" ([[COGS118A_2026_Intro.pdf#page=8|S8]]). S8 itself adds no explanation. The Duda reading fills it in: each fish becomes a feature vector $\mathbf{x}$ in a feature space, and the problem is to partition that space into two regions ([[Duda et. al (2001) - Pattern Classification.pdf#page=19&selection=91,0,91,66|Duda p. 7]] %%q: Our problem now is to partition the feature space into two regions%%). Be careful with very flexible boundaries: a very complicated decision boundary can separate the training samples perfectly yet generalize poorly to new fish ([[Duda et. al (2001) - Pattern Classification.pdf#page=20&selection=36,9,36,61|Duda p. 8]] %%q: it would lead to poor performance on future patterns%%).

> [!definition]
> Generalization (Murphy) means making predictions on novel inputs, ones not seen before, because predicting the response on the training set is easy ([[Murphy (2012) - Machine Learning A Probabilistic Perspective.pdf#page=34&selection=154,14,154,66|Murphy p. 3]] %%q: Our main goal is to make predictions on novel inputs%%).

### Supervised learning (reading)

In the supervised approach the goal is to learn a mapping from inputs to outputs given labeled input-output pairs ([[Murphy (2012) - Machine Learning A Probabilistic Perspective.pdf#page=33&selection=28,0,28,56|Murphy p. 2]] %%q: Machine learning is usually divided into two main types.%%)

## What is a pattern?

Three images, labeled Texture?, Objects? and Randomness?, pose the question ([[COGS118A_2026_Intro.pdf#page=28|S28]]). The five answer choices are: A. being repetitive, B. share common features, C. the definition is subjective, D. explicit and implicit descriptions, E. all of above ([[COGS118A_2026_Intro.pdf#page=29|S29]]). The answer is E ([[COGS118A_2026_Intro.pdf#page=29|S29]]). %%T¶154%%

Each image points to some of these choices. Texture brings to mind repetition, objects have features you can describe, and randomness is a pattern too ([[COGS118A_2026_Intro.pdf#page=28|S28]], [[COGS118A_2026_Intro.pdf#page=29|S29]]). %%T¶148%% %%T¶150%% %%T¶151%% %%T¶153%%

The next question is what is not a pattern, and the answer is that "no pattern" is also a pattern ([[COGS118A_2026_Intro.pdf#page=30|S30]]). Randomness and non-repetition carry information you can use. Two examples: not replying to a scam message is itself a pattern, and so is a person who suddenly stops doing something they always did ([[COGS118A_2026_Intro.pdf#page=30|S30]]). %%T¶153%% %%T¶161%% %%T¶164%% %%T¶167%%

## AI, intelligence and machine learning

- The name "Artificial Intelligence" was given in 1956 at a meeting at Dartmouth College by John McCarthy ([[COGS118A_2026_Intro.pdf#page=10|S10]]).
- Intelligence covers many cognitive skills, including solving problems, learning and understanding language. AI's scientific goal is to understand intelligence by building computer programs that exhibit intelligent behavior ([[COGS118A_2026_Intro.pdf#page=11|S11]]).
- Programs that reach expert-level competence on a task by using a body of knowledge about that task are called knowledge-based or expert systems ([[COGS118A_2026_Intro.pdf#page=11|S11]]).

AI has several aspects ([[COGS118A_2026_Intro.pdf#page=12|S12]]):

| Aspect | Description |
| --- | --- |
| Logic reasoning | listed with no further description |
| Knowledge representation | (acquisition and abstraction): expert systems |
| Machine learning | mostly statistics-driven with measurable performances |

> [!example] Worked example
> Why did machine learning take over from hand-written logic? A student wrote a program with many nested if-and-else rules to read an LED panel. It worked in the first test, then broke when the panel moved slightly or a light changed, and every fix meant editing the whole chain of rules. Hand-written rules do not scale. Machine learning grew out of trying to solve exactly this problem, using statistics-driven methods with measurable performance ([[COGS118A_2026_Intro.pdf#page=12|S12]]). %%T¶65%% %%T¶66%% %%T¶67%% %%T¶69%% %%T¶70%%

Main machine learning venues: the flagship conferences NeurIPS, ICML and ICLR, and the conferences with focused topics COLT, AISTATS and UAI ([[COGS118A_2026_Intro.pdf#page=13|S13]]).

Potential pitfalls when thinking about AI: it is not just about data; representation is the key; top-down and bottom-up information are equally important; human cognition needs to be understood for insights; and neural structures and statistics both matter ([[COGS118A_2026_Intro.pdf#page=15|S15]]).

## Humans versus computers

Who is good at what? The comparison has shifted over time.

| | Listed |
| --- | --- |
| What humans are good at | knowledge abstraction; adaptation and online learning; fine-grained reasoning; understanding the context; "we have feelings" ([[COGS118A_2026_Intro.pdf#page=16\|S16]]) |
| What computers are good at (an old view) | storing and retrieving big data; fast large-scale numerical computing; fault tolerant; strict reasoning given the rules ([[COGS118A_2026_Intro.pdf#page=17\|S17]]) |
| What large AI models are also good at | the same four skills as humans, with "We have feelings?" left as a question ([[COGS118A_2026_Intro.pdf#page=18\|S18]]) |

S17 ends with the line "Statistical learning + Representation + Infrastructure + Data" ([[COGS118A_2026_Intro.pdf#page=17|S17]]). This course focuses lightly on statistical learning, representation and data, and less on infrastructure. Feelings are what still separates humans from machines ([[COGS118A_2026_Intro.pdf#page=18|S18]]). %%T¶87%% %%T¶88%%

## From chess to Go to robots

- Chess is about building an effective search strategy, which computers are particularly good at once it is well designed. Humans can only look beyond 2-4 steps ahead ([[COGS118A_2026_Intro.pdf#page=19|S19]]).
- Go: "Mastering the game of Go without human knowledge" (Nature, 2017) and the 2016 AlphaGo vs. Lee Sedol match are the landmarks ([[COGS118A_2026_Intro.pdf#page=20|S20]]). AlphaZero learned from scratch, but this has not carried over to everyday settings because Go is a self-contained game. That is one reason for the interest in world models ([[COGS118A_2026_Intro.pdf#page=20|S20]]). %%T¶92%% %%T¶93%% %%T¶94%%
- Deep learning applications from 2013 appear as a figure ([[COGS118A_2026_Intro.pdf#page=21|S21]]); it comes with no explanation.
- Robots progress from the DARPA 2015 Challenge to Boston Dynamics 2020 and a Unitree 2026 show ([[COGS118A_2026_Intro.pdf#page=24|S24]], [[COGS118A_2026_Intro.pdf#page=25|S25]], [[COGS118A_2026_Intro.pdf#page=26|S26]]). The caveat: acrobatic moves are impressive, but grasping everyday objects remains very hard for robots ([[COGS118A_2026_Intro.pdf#page=26|S26]]). %%T¶136%% %%T¶138%% %%T¶140%%

## Why machine learning is hard: the Watson example

Even binary classification is difficult. A clip with Luis von Ahn of Carnegie Mellon and a Jeopardy clue about a sci-fi movie make the point ([[COGS118A_2026_Intro.pdf#page=22|S22]], [[COGS118A_2026_Intro.pdf#page=23|S23]]); S22 and S23 give no explanation beyond the clue itself.

Take a single letter A. It has so many variations that deciding whether a letter is an A is hard to do with hand-written rules. Watson faced the same problem at larger scale: it generates many candidate answers, scores the evidence for each, and learning combines the conflicting scores into one answer ([[COGS118A_2026_Intro.pdf#page=23|S23]]). %%T¶96%% %%T¶100%% %%T¶116%% %%T¶124%% %%T¶127%%

The same last step survives in today's models. Choosing among competing hypotheses is still the final move: next-token prediction is a classification over the whole vocabulary of words or subwords, but the mechanism is now simpler and more transparent ([[COGS118A_2026_Intro.pdf#page=23|S23]]). %%T¶117%% %%T¶118%% %%T¶119%%

The Murphy reading also mentions Watson: it contains a module estimating how confident it is, and it buzzes in only if sufficiently confident ([[Murphy (2012) - Machine Learning A Probabilistic Perspective.pdf#page=35&selection=234,87,235,76|Murphy p. 4]] %%q: The system only chooses to “buzz in” its answer if sufficiently conﬁdent it is correct.%%)

## Lessons learned

Twelve lessons are listed, without explanation ([[COGS118A_2026_Intro.pdf#page=27|S27]]):

1. Learning = Representation + Evaluation + optimization
2. It's Generalization that counts
3. Data alone is not enough
4. Overfitting has many faces
5. Intuition fails in high dimensions
6. Theoretical guarantees are not what they seem
7. Feature engineering is the key
8. More data beats a cleverer algorithm
9. Learn many models, not just one
10. Simplicity does not imply accuracy
11. Representable does not imply learnable
12. Correlation does not imply causation

## Where we are in history

Things become more automatic and more generalizable from one period to the next ([[COGS118A_2026_Intro.pdf#page=31|S31]]). %%T¶169%%

| Period | Approach |
| --- | --- |
| Before 1997 | Manually defined logics and features with some rules and simplified statistical models on relatively small data ([[COGS118A_2026_Intro.pdf#page=31\|S31]]) |
| 1997-2006 | Manually designed features with principled statistical learning on relatively small data ([[COGS118A_2026_Intro.pdf#page=31\|S31]]) |
| 2006-present | Automatically learned features/representations on big data with/without deep learning ([[COGS118A_2026_Intro.pdf#page=31\|S31]]) |

The periods are marked "Roughly speaking" ([[COGS118A_2026_Intro.pdf#page=31|S31]]).

## Large language models and modern AI

The era of "The rise of Large Foundation Models" ([[COGS118A_2026_Intro.pdf#page=40|S40]]) includes ChatGPT o1 (OpenAI), Claude (Anthropic), Llama (Meta, open-source) and more ([[COGS118A_2026_Intro.pdf#page=41|S41]]). The GPT-3 paper, "Language Models are Few-Shot Learners", makes the point that larger models use in-context information increasingly efficiently ([[COGS118A_2026_Intro.pdf#page=43|S43]]).

> [!warning] Common confusion
> Model size cuts opposite ways in the two traditions. In traditional machine learning, among models with the same training performance you prefer the simpler one, since complex models do not generalize well. In today's large language models, larger models tend to be more capable at generalizing. The course starts with the traditional view and later asks why it seems reversed for LLMs ([[COGS118A_2026_Intro.pdf#page=43|S43]]). %%T¶190%% %%T¶191%% %%T¶192%%

### Three training stages ([[COGS118A_2026_Intro.pdf#page=44|S44]], [[COGS118A_2026_Intro.pdf#page=45|S45]], [[COGS118A_2026_Intro.pdf#page=46|S46]])

| Stage | Data | Learning type | Result |
| --- | --- | --- | --- |
| Pretraining ("The Student") ([[COGS118A_2026_Intro.pdf#page=44\|S44]]) | Massive, internet-scale unlabeled datasets | Self-supervised: the model predicts the next token | A "Base Model", highly capable but often struggles to follow specific instructions |
| Supervised fine-tuning ("The Specialist") ([[COGS118A_2026_Intro.pdf#page=45\|S45]]) | Curated, high-quality labeled input-output pairs | Supervised: learns to map inputs to correct outputs | An "Instruct Model", technically accurate and task-oriented |
| RLHF ("Aligning with Human Values") ([[COGS118A_2026_Intro.pdf#page=46\|S46]]) | Human rankings of multiple model outputs (preference data) | Reinforcement learning: a Reward Model guides the LLM to maximize a "reward" score | A polished assistant that is correct, helpful and safe |

A cooking analogy separates the last two kinds of learning ([[COGS118A_2026_Intro.pdf#page=46|S46]]). Supervised learning tells you every step of the recipe. Reinforcement learning has only a judge who says at the end whether the result is liked. RL therefore needs much less supervision and is more automatic, but it is less efficient than fully supervised learning. %%T¶193%% %%T¶194%% %%T¶195%%

### Limitations and agents

- LLM limitations: hallucination (confident but incorrect outputs), reasoning (logical consistency breaks down), grounding (lack of real-world understanding), efficiency (massive compute requirements) ([[COGS118A_2026_Intro.pdf#page=47|S47]]). A concrete failure is counting letters in a word, which even strong models get wrong ([[COGS118A_2026_Intro.pdf#page=47|S47]]). %%T¶199%% %%T¶200%% %%T¶201%%
- Agentic AI moves from passive chatbots to active agents, with the LLM as the "Reasoning Engine or brain". The steps are Query, Planning, Tool Execution, Verification ([[COGS118A_2026_Intro.pdf#page=48|S48]]).
- The future of agentic AI: collaborative multi-agent systems (swarms, orchestration, human-in-the-loop) and self-optimizing workflows (self-correction, continuous learning, proactive action) ([[COGS118A_2026_Intro.pdf#page=49|S49]]).
- Examples: an agent designing a slide draft ([[COGS118A_2026_Intro.pdf#page=50|S50]]) and vibe coding, "a new way of coding where you don't write a single line of code" ([[COGS118A_2026_Intro.pdf#page=51|S51]]).
- Generative models cover image generation and editing (text-guided generation, editing and inpainting, style control) ([[COGS118A_2026_Intro.pdf#page=52|S52]]). World models simulate physical environments so agents can predict how a world evolves and how their actions affect it ([[COGS118A_2026_Intro.pdf#page=55|S55]]). Two further slides are images with no explanation ([[COGS118A_2026_Intro.pdf#page=53|S53]], [[COGS118A_2026_Intro.pdf#page=54|S54]]).
- Embodied AI integrates AI into physical systems such as humanoids and autonomous vehicles so agents can perceive, reason and act in real-world environments ([[COGS118A_2026_Intro.pdf#page=56|S56]]).
- AI for Science accelerates discovery by learning from data, guiding experiments and exploring complex hypothesis spaces ([[COGS118A_2026_Intro.pdf#page=57|S57]]). AI for Healthcare improves diagnosis, treatment and healthcare delivery, with data modalities including medical imaging, electronic health records, biomedical signals, genomics and clinical text ([[COGS118A_2026_Intro.pdf#page=58|S58]]). Doctors use LLMs for summaries but do not fully rely on them for diagnosis, because of trust and liability ([[COGS118A_2026_Intro.pdf#page=58|S58]]). %%T¶85%%

## Why still learn COGS 118A?

What you will learn and be able to do ([[COGS118A_2026_Intro.pdf#page=36|S36]], [[COGS118A_2026_Intro.pdf#page=37|S37]]):

- Understand data representations; formulate problems with sound mathematics; be comfortable with optimization; understand the essence of various supervised learning methods; implement your own classifier and use existing ML packages ([[COGS118A_2026_Intro.pdf#page=36|S36]]).
- Given a standard classification task, collect, store and convert the data; connect data to the right mathematical formulation; train classifiers with a variety of algorithms; build a pipeline from input to internal representation to trained classifier to output; choose, tune hyper-parameters and interpret results ([[COGS118A_2026_Intro.pdf#page=37|S37]]).

There are reasons not to take the course (it is not just an introductory class, the math matters, Python coding connects abstract concepts to mathematics, and so on) and reasons to consider it, such as an overview of basic supervised techniques and preparation for later study of machine learning ([[COGS118A_2026_Intro.pdf#page=38|S38]], [[COGS118A_2026_Intro.pdf#page=39|S39]]).

The closing argument: when coding becomes easy with vibe coding, understanding becomes more valuable ([[COGS118A_2026_Intro.pdf#page=59|S59]]). The course is not primarily about implementing a classifier such as an SVM or logistic regression. It is about how problems are represented, how models learn from data, how decisions are made and how to decide whether they can be trusted ([[COGS118A_2026_Intro.pdf#page=59|S59]]). %%T¶216%%

Seven reasons that fundamentals still matter ([[COGS118A_2026_Intro.pdf#page=60|S60]]):

1. AI can write code, but you still need to know what problem you are solving (vectors, features, labels, one-hot encoding, decision boundaries, objective functions). ([[COGS118A_2026_Intro.pdf#page=60|S60]])
2. Fundamentals let you understand rather than merely operate AI systems. ([[COGS118A_2026_Intro.pdf#page=60|S60]])
3. Training, validation and testing matter more than ever: the harder question is whether a system generalizes. ([[COGS118A_2026_Intro.pdf#page=60|S60]])
4. You cannot debug what you do not understand (for example a leaked validation set or wrongly encoded labels). ([[COGS118A_2026_Intro.pdf#page=60|S60]])
5. Simple models build intuition that transfers to complex models. ([[COGS118A_2026_Intro.pdf#page=60|S60]])
6. Choosing and evaluating an AI system requires more knowledge than implementing one. ([[COGS118A_2026_Intro.pdf#page=60|S60]])
7. The concepts outlive particular technologies. ([[COGS118A_2026_Intro.pdf#page=60|S60]])

### How to work with AI

Work in a loop: Think, Ask AI, Build, Run, Observe, Improve. Your advantage is how quickly you can turn a good idea into a working system, not how fast you type code ([[COGS118A_2026_Intro.pdf#page=61|S61]]). The seven encouragements are: become fluent with frontier LLMs; move from chatting to working with AI agents; practice disciplined vibe coding; prototype ideas immediately; use agents to accelerate research; learn to orchestrate multiple agents and tools; use AI to expand the ambition of your projects ([[COGS118A_2026_Intro.pdf#page=62|S62]]). Above all, use AI in the right way and for good ([[COGS118A_2026_Intro.pdf#page=62|S62]]). %%T¶226%% %%T¶227%%

## Know for the exam

- [ ] Write the decision rule $y = sign(\mathbf{w} \cdot \mathbf{x} + b)$ and say what $\mathbf{x}$, $\mathbf{w}$, $b$ and $y$ are ([[COGS118A_2026_Intro.pdf#page=6|S6]]). **(instructor emphasis)** %%T¶36%% %%T¶41%%
- [ ] Explain that $\mathbf{w}$ is orthogonal to the linear decision boundary and the sign tells which side a point is on ([[COGS118A_2026_Intro.pdf#page=6|S6]]). %%T¶30%% %%T¶33%%
- [ ] Give the definition of pattern recognition and its pipeline of sensor, feature extraction, recognition/classification ([[COGS118A_2026_Intro.pdf#page=7|S7]]).
- [ ] Explain why "no pattern is also a pattern" ([[COGS118A_2026_Intro.pdf#page=30|S30]]).
- [ ] Describe the input space, output space and mapping view of a learning problem ([[COGS118A_2026_Intro.pdf#page=35|S35]]). %%T¶175%%
- [ ] Contrast logic/expert-system AI with statistics-driven machine learning and say why hand-written rules do not scale ([[COGS118A_2026_Intro.pdf#page=12|S12]]).
- [ ] State the three historical periods on the "Position ourselves" slide ([[COGS118A_2026_Intro.pdf#page=31|S31]]).
- [ ] Name and distinguish the three LLM training stages: pretraining, supervised fine-tuning, RLHF ([[COGS118A_2026_Intro.pdf#page=44|S44]], [[COGS118A_2026_Intro.pdf#page=45|S45]], [[COGS118A_2026_Intro.pdf#page=46|S46]]).
- [ ] List the LLM limitations: hallucination, reasoning, grounding, efficiency ([[COGS118A_2026_Intro.pdf#page=47|S47]]).
- [ ] Explain why fundamentals still matter, using the reasons on slide 60 ([[COGS118A_2026_Intro.pdf#page=60|S60]]). **(instructor emphasis)** %%T¶216%% %%T¶218%%
- [ ] Know the grading breakdown and the LLM policy ([[COGS118A_2026_Intro.pdf#page=3|S3]], [[COGS118A_2026_Intro.pdf#page=32|S32]]).
