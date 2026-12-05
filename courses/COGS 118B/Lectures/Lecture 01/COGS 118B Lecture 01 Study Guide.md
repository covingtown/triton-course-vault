# COGS 118B Lecture 01: Machine Learning Introduction

## What this lecture is about

Machine learning is the practice of getting a computer to improve its performance with experience ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=7|S7]]). This first lecture sets up the course (grading, schedule, topics) and then maps the field: what ML is used for, the split between classifying data and understanding data, and a first look at Bayesian networks as a way to model the relationships among variables. Nothing here is derived in detail; it is the vocabulary and the picture that the rest of the course fills in.

## Course logistics

Grades come from five pieces: a midterm (25%), a final exam (40%), Assignment 0 (5%), Assignment 1 (15%) and Assignment 2 (15%) ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=2|S2]]). Questions go on Canvas and Piazza, and you are asked to register on Piazza ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=5|S5]]).

The tentative schedule runs from a machine learning overview and statistics, through linear algebra and PCA, K-Means, hierarchical clustering, probability and Bayes' rule, a midterm, MLE and the EM algorithm, to a review and a final exam ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=3|S3]]). The dates printed there are from a different term and inconsistent with each other, so use them only for the order of topics, not for the calendar.

The topics to be covered are statistical distributions, maximum likelihood estimates, the EM algorithm, K-Means, hierarchical clustering, PCA and a machine learning overview ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=4|S4]]). Two optimization algorithms are also promised: gradient descent and genetic algorithms ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=15|S15]]).

TA office hours are listed on [[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=6|S6]]; the lecturer and a second TA, Owen Chang, determine office hours as needed, and the lecturer is available in the evenings and early mornings with quick appointments.

## What "learning" means

You are learning if you improve your performance with experience ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=7|S7]]). That one sentence is the working definition of machine learning for the course: a program whose performance improves with experience.

## The big picture

ML sits where many fields meet. Input data goes into a collection of machine learning tools and an output comes out ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=8|S8]]).

```mermaid
flowchart LR
    A[Input Data] --> B
    subgraph B[Machine Learning Tools]
        direction TB
        L1[Linear Algebra]
        L2[Statistics]
        L3[Domain Expertise]
        L4[Information Theory]
        L5[Graph Theory]
        L6[Computer Science]
        L7[Algorithms]
        L8[Game Theory]
        L9[Probability Theory]
        L10[Analytical Geometry]
    end
    B --> C[Output]
```

([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=8|S8]])

The tools listed include statistics, probability theory, linear algebra and algorithms, alongside domain expertise ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=8|S8]]).

## What ML is used for

ML tasks include identifying a speaker or language from a voice stream, recognizing handwritten numbers, evaluating the "lifetime value" of a customer or sales lead, face or object recognition in a video stream, diagnosing a disease from symptoms, adjusting a stock portfolio based on sentiment and clustering, telling a weed from a plant sapling, and hand gesture analysis (a glove that sends text messages) ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=9|S9]]). There are too many to count individually, and that breadth is what makes ML useful ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=9|S9]]).

Agriculture is one concrete example: Blue River Technologies differentiates weeds from plant saplings, and Root AI identifies ripe tomatoes to pick ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=10|S10]]).

## Two broad categories: classifying vs. understanding data

The course starts from two canonical categories ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=11|S11]]).

| | Supervised | Unsupervised |
| --- | --- | --- |
| Model family | Discriminant (discriminative) models | Generative models |
| Goal | Classifying data | Understanding data |
| Kind of task | Tasks humans can technically do ourselves, but it is nice to get help and automate them ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=11\|S11]]) | Tasks humans cannot do, e.g. potentially generating new insights and extracting hidden information the data contains ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=11\|S11]]) |

([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=11|S11]])

> [!definition]
> **Discriminative models** are used for classifying data; **generative models** are used for understanding data ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=14|S14]]).

Typical uses of each ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=14|S14]]):

| Discriminative (classifying data) | Generative (understanding data) |
| --- | --- |
| Spam filter (Spam, Not Spam) | Detect anomalies |
| Identify language from a voice stream | Finding probability of a scenario |
| Facial expression recognition | Predicting future outcomes |
| Classify species according to some physical features | Completing the missing data |

Supervised learning needs labeled data, as a handwritten note beside "Supervised" marks it ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=11|S11]]). The same hand-written notes tie the unsupervised, generative side to MLE and the EM algorithm, which are course topics ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=11|S11]], [[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=4|S4]]).

> [!figure] Annotated slide: supervised vs. unsupervised, with handwritten notes
> The two-category slide is overwritten in red pen. Next to "Supervised" it adds "labeled" and perceptron and single-layer neural network, and ChatGPT; next to "Unsupervised - Generative Models" it adds "MLE" and "EM Algorithm", a note that only some expert subject-matter people can do such tasks while A.I. can do better, and a note that 2023 has been the year of generative A.I. At the bottom it lists reinforcement learning (game playing). Handwriting is partly hard to read. ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=11|S11]])

> [!figure] Handwritten slide: image generation and reinforcement learning
> A blank slide with red handwriting: a prompt to draw the Statue of Liberty in the style of Van Gogh, with an arrow to DALL-E and OpenAI, and a note that ChatGPT also uses reinforcement learning to learn to behave. ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=12|S12]])

> [!figure] Handwritten slide: generative AI timeline
> A blank slide headed "Generative A.I." It places discriminative models (example: face recognition) on one side and generative models (completing missing data, predicting the next Netflix movie) on the other. It marks 2023 and "Deep learning" with convolutional neural networks and recurrent neural networks. Some of the years are hard to read. ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=13|S13]])

## Running example: handwritten digits

One database holds 20,000 images of handwritten digits, each labeled by a human, so it is a supervised setting ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=17|S17]]). Two different things can be done with the same data.

**Classify.** Use the labeled images to learn a classifier that labels new digit images automatically ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=17|S17]]). The task is: given an image, what is the number? ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=18|S18]])

> [!figure] Handwritten digit images: what is the number?
> Two pixelated handwritten digits, a "5"-like shape and a "7"-like shape, each with an arrow to a question mark. The classifier has to fill in the question mark. ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=18|S18]])

**Understand.** Use the 20,000 images to learn something about the digits and handwriting ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=19|S19]]). The proof that a model understands the data is that it can generate the numbers ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=20|S20]]).

> [!figure] Image grid: regenerating digits from a "2" model and a "5" model
> Rows show a sample of the digit "2" and a damaged copy (either 80% of pixels randomly removed, or the right 10 columns removed). Two more columns show the digit regenerated using the model of digit 2 and, for comparison, using the model of digit 5. The "2" model regenerates a recognizable 2 from the damaged image; the "5" model produces a messier result. The results come from a graduate-student project. ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=20|S20]])

## Naive Bayes example: fishing data

A small table of 14 days records outlook, water temperature, pollutants in water, wind, and whether fish were present ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=21|S21]]).

| Day | Outlook | Water Temperature | Pollutants in Water | Wind | Fish Present |
| --- | --- | --- | --- | --- | --- |
| Day1 | Sunny | Hot | High | Weak | No |
| Day2 | Sunny | Hot | High | Strong | No |
| Day3 | Overcast | Hot | High | Weak | Yes |
| Day4 | Rain | Mild | High | Weak | Yes |
| Day5 | Rain | Cool | Normal | Weak | Yes |
| Day6 | Rain | Cool | Normal | Strong | No |
| Day7 | Overcast | Cool | Normal | Strong | Yes |
| Day8 | Sunny | Mild | High | Weak | No |
| Day9 | Sunny | Cool | Normal | Weak | Yes |
| Day10 | Rain | Mild | Normal | Weak | Yes |
| Day11 | Sunny | Mild | Normal | Strong | Yes |
| Day12 | Overcast | Mild | High | Strong | Yes |
| Day13 | Overcast | Hot | Normal | Weak | Yes |
| Day14 | Rain | Mild | High | Strong | No |

([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=21|S21]])

The first four columns are the conditions, "Fish Present" is the outcome to predict. Count: fish were present on 9 of the 14 days and absent on 5 ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=21|S21]]). The data is given without a method; how Naive Bayes uses it is not explained here. The next slide (S22) is blank.

## Bayesian networks

Bayesian networks begin from a set of variables. In the fishing example the variables are Depth, Temperature, Light, Corals, Food Source and Fish Present ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=23|S23]]). You can map out relationships among them through "expert knowledge," then refine the map and learn the exact parameters ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=23|S23]]). Once the network exists you can ask questions such as: what is the probability of fish in shallow, cold water with corals? ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=23|S23]])

```mermaid
flowchart TD
    Depth --> Temperature
    Depth --> Light
    Temperature --> FoodSource[Food Source]
    Temperature --> Corals
    Light --> FoodSource
    Light --> Corals
    FoodSource --> FishPresent[Fish Present]
    Corals --> FishPresent
```

([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=23|S23]])

An arrow records a relationship between two variables. Depth points to Temperature and Light; Temperature and Light each point to Food Source and Corals; Food Source and Corals point to Fish Present ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=23|S23]]).

> [!definition]
> A **complete Bayes net** is the graph together with its probability tables ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=24|S24]]).

The example has five variables: Burglary and Earthquake both point to Alarm, and Alarm points to JohnCalls and MaryCalls ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=24|S24]]).

```mermaid
flowchart TD
    Burglary --> Alarm
    Earthquake --> Alarm
    Alarm --> JohnCalls
    Alarm --> MaryCalls
```

([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=24|S24]])

Each variable has a table. A variable with no incoming arrow gets a plain probability; a variable with parents gets a table with one row per combination of parent values ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=24|S24]]).

| Table | Values |
| --- | --- |
| P(B) | .001 |
| P(E) | .002 |

| B | E | P(A\|B,E) |
| --- | --- | --- |
| T | T | .95 |
| T | F | .94 |
| F | T | .29 |
| F | F | .001 |

| A | P(J\|A) | P(M\|A) |
| --- | --- | --- |
| T | .90 | .70 |
| F | .05 | .01 |

([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=24|S24]]) (P(J|A) and P(M|A) are separate tables in the figure, merged here for space.)

Networks can get large: a liver disorder diagnostic Bayesian network is shown with dozens of linked variables ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=25|S25]]).

> [!figure] Network diagram: liver disorder diagnosis
> A very large Bayesian network with "Liver disorder" near the center, linked to many symptoms, test results and history variables (for example Jaundice, Total bilirubin, Ascites, Gallstones, Diabetes).  ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=25|S25]])

## Bayesian vs. frequentist

Two quotes are set against each other. Sherlock Holmes, "I have no data yet. It is a capital mistake to theorize before one has data" (A Scandal in Bohemia), is described as frequentist-sounding. John Naisbitt's remark that intuition becomes increasingly valuable in the new information society precisely because there is so much data "sounds like a Bayesian" ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=26|S26]]). Bayesian networks are for Bayesians, though frequentists are also welcome ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=23|S23]]).

## Where Bayesian networks went

Complex Bayesian networks have given way to "deep learning": new algorithms replaced the idea of Bayesian networks, though the networks still influence many unsupervised learning algorithms ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=27|S27]]). Other algorithms, such as the EM algorithm, also help model the "true" nature of the data ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=27|S27]]).

## Know for the exam

- [ ] State the working definition of learning: improving performance with experience ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=7|S7]]).
- [ ] Name the fields that feed ML tools (statistics, probability theory, linear algebra, algorithms and others) ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=8|S8]]).
- [ ] Contrast supervised/discriminative models (classifying data) with unsupervised/generative models (understanding data), with an example of each ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=14|S14]]).
- [ ] Explain, with the handwritten digits, how the same data supports classification and generation ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=17|S17]], [[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=20|S20]]).
- [ ] Say what a complete Bayes net contains (the graph and probability tables) and read the burglary/alarm example ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=24|S24]]).
- [ ] Recall the grading breakdown and the course topic list ([[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=2|S2]], [[COGS 118B Lecture 01 Slides - Intro to ML.pdf#page=4|S4]]).
