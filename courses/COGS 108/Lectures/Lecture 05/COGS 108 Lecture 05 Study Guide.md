# COGS 108 Lecture 05: Analytical Approaches; DS Process

## What this lecture is about

Data analysis starts with a question. You get two tools. The first is a toolbox of six analytical approaches, from descriptive to causal analysis ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5|S1.5]]). The second is the data science process, whose first step, asking the right question, is the focus here ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=6|S2.6]]). You practice turning a vague general question into a data science question you can actually answer ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=2|S2.2]]).

## The analytic toolbox

Data goes in one side of the analysis and "the goods" come out the other; the analytic approach is the toolbox in the middle ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5|S1.5]]). Descriptive analysis comes first and leads into exploratory analysis. From exploratory analysis a decision point leads to four further approaches ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5|S1.5]]).

```mermaid
flowchart TD
    D["Data"] --> T["The Analytic Approach: Your Tool Box"]
    T --> DA["Descriptive Analysis"]
    DA <--> EA["Exploratory Analysis"]
    EA --> Q{"?"}
    Q --> IA["Inferential Analysis"]
    Q --> PA["Predictive Analysis"]
    Q --> CA["Causal Analysis"]
    Q --> MA["Mechanistic Analysis"]
    IA --> G["The Goods"]
```

[[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5|S1.5]]

The same slide marks the approaches with green check marks and red crosses: checks on descriptive, exploratory, inferential, predictive and causal, crosses on causal and mechanistic. What the marks mean is not explained in the course material. ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5|S1.5]])

### Six approaches, from less to more effort

Typically the approaches run from less effort (descriptive, exploratory, inferential) to more effort (predictive, mechanistic, causal) ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=6|S1.6]]).

| Approach | What it does | Typical features |
| --- | --- | --- |
| Descriptive | Summarizes the data. It is the first thing you do on new data. | Univariate plots of variables ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=6\|S1.6]]) |
| Exploratory | Explores relationships and asks or defines questions. | Univariate, bivariate and multivariate analysis and plotting; formulating hypotheses ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=6\|S1.6]]) |
| Inferential | Estimates uncertainty and tests theories about the population (the data generating process). | Building inference models ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=6\|S1.6]]) |
| Predictive | Builds predictive models that use historical knowledge to predict future events. | Finding patterns ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=6\|S1.6]]) |
| Mechanistic | Understands the precise changes one variable has on another. | Typically modeled with deterministic equations; breaks complex systems into constituent parts ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=6\|S1.6]]) |
| Causal | Determines the average change in one variable when you alter another. | Typically requires experiments, such as randomized studies; you manipulate one variable and observe the effect on the other ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=6\|S1.6]]) |

### Tools that go with each approach

The toolbox slide attaches methods to some of the approaches ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5|S1.5]]):

- Inferential: classic statistics (parametric and nonparametric), frequentist and Bayesian methods, text and geospatial analysis. ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5|S1.5]])
- Predictive: statistical learning/ML (supervised and unsupervised), Monte Carlo simulations ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5|S1.5]]).

### Causal versus mechanistic

Both describe how one variable affects another, but at different levels of precision ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5|S1.5]]).

| | Causal | Mechanistic |
| --- | --- | --- |
| Statement | variable X (up arrow) causes variable Y (down arrow) | variable X (up arrow) 3.2 units results in variable Y (down arrow) 1.1 units ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5\|S1.5]]) |
| Example | effects of new medication on some illness by randomized trial | electric current governed by wire size ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5\|S1.5]]) |

[[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5|S1.5]]

> [!warning] Common confusion
> Causal analysis determines the average change in one variable when you alter another, and it typically needs an experiment ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=6|S1.6]]). Mechanistic analysis goes further: it gives the precise change in one variable for a given change in another, usually as a deterministic equation ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=6|S1.6]]).

## Mapping a project onto the toolbox

A project question usually draws on several approaches at once. Each example below narrows a general question (where one is given) it to a data science question, and is tagged with the approaches it uses. ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=7|S1.7]])

| General question | Data science question | Approaches tagged |
| --- | --- | --- |
| What impacts politics in America? | Is there a relationship between the sentiment of political words in South Park and America's presidential approval rating? ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=7\|S1.7]]) | Descriptive, Exploratory, Inferential, Text Analysis, Classic Statistics |
| How has COVID-19 impacted students? | At UCSD, is there a difference between students' grades and how they rate their classes before COVID-19 and during remote learning, due to COVID-19? ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=8\|S1.8]]) | Descriptive, Exploratory, Inferential, Classic Statistics |
| Why isn't police response time always the same? | Where should police cars be stationed, accounting for crime levels and time of day, to make police response times equitable throughout San Diego? ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=9\|S1.9]]) | Predictive, Descriptive, Exploratory, Inferential, Geospatial Analysis |
| What gets too much attention in the news? | Is there a relationship over time between cause of death terms in the NYT, The Guardian, and Google trends data relative to data from the CDC? ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=10\|S1.10]]) | Descriptive, Exploratory, Inferential, Text Analysis, Classic Statistics |
| (none stated) | In case of the total drought in California, how many desalination plant projects we need to supply residential use water for population who live in urban areas in California? ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=11\|S1.11]]) | Predictive, Descriptive, Exploratory |

> [!figure] Line charts: mentions of "Vote" and a swear word by season of South Park
> Two line charts, one per word, plot the number of times the word is mentioned in each season (1 to 21), with dashed vertical lines marking the 2000, 2004, 2008, 2012 and 2016 elections. They illustrate the descriptive and exploratory steps behind the South Park project: look at how often political words appear, and when. ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=7|S1.7]])

Every example is tagged descriptive and exploratory ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=7|S1.7]]–[[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=11|S1.11]]). Descriptive analysis is the first thing you do on new data ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=6|S1.6]])..

## Why model choice matters: the retrograde-motion story

From Earth, a planet such as Mars sometimes appears to move backward against the stars (retrograde motion) ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=15|S1.15]]). Retrograde occurs when a planet appears to move "backwards" in the sky relative to the stars ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=15|S1.15]]). The class is asked to explain or predict it in a think-pair-share: think alone for 1 minute, pair up for 1 minute, then 3 or more hands go up for discussion ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=14|S1.14]]).

> [!figure] Animation still: Mars retrograde, 2020
> A frame from an animation shows the Sun, Earth and Mars on their orbits, with the path of Mars in Earth's sky and an inset titled View from Earth (east to west). The 2020 Mars retrograde runs Sep 9 to Nov 15. ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=15|S1.15]])

Copernicus (1543) supplied a model, and models, especially math models, help us understand, explain, predict and analyze ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=16|S1.16]]). Before Copernicus, planets were placed on orbits around the Earth, and the extra loops were produced by a planet moving on an epicycle whose center rides on the orbit ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=17|S1.17]]).

> [!figure] Diagrams: the pre-Copernican model
> Left: concentric rings around Earth, labeled Moon, Mercury, Venus, Sun, Mars, Jupiter and Saturn, with stars outside. Right: a planet moves on an epicycle whose center travels on an orbit around Earth, tracing a looping curve as the resulting motion of the planet. ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=17|S1.17]])

The punchline: both the heliocentric and the geocentric model predict apparent planetary motion well. The moral is that it is easy to screw up data analysis ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=18|S1.18]]).

> [!figure] Animation still: Heliocentrism and Geocentrism side by side
> Two dark panels, labeled Heliocentrism and Geocentrism, each show the Sun and a row of planets in nearly identical positions, which makes the point that the two models give the same apparent motion. ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=18|S1.18]])

## The data science process

The data (scientific) process has five steps: ask the right question, get the data, explore the data, construct a model, and communicate the results ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=6|S2.6]]). The process diagram marks the first step in a red box, and shows arrows both forward through the steps and back to earlier ones ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=5|S2.5]]).

```mermaid
flowchart TD
    A["Ask an interesting question.<br/>What is the scientific goal?<br/>What would you do if you had all the data?<br/>What do you want to predict or estimate?"]
    B["Get the data.<br/>How were the data sampled?<br/>Which data are relevant?<br/>Are there privacy issues?"]
    C["Explore the data.<br/>Plot the data.<br/>Are there anomalies?<br/>Are there patterns?"]
    D["Model the data.<br/>Build a model.<br/>Fit the model.<br/>Validate the model."]
    E["Communicate and visualize the results.<br/>What did we learn?<br/>Do the results make sense?<br/>Can we tell a story?"]
    A --> B --> C --> D --> E
    B --> A
    C --> B
    D --> C
    E --> D
    E --> A
```

[[COGS 108 Lecture 05 Slides - DS Process.pdf#page=5|S2.5]]

The loop-back arrows matter: the process is iterative, not a straight line ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=5|S2.5]]).

Zooming in on the first two steps ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=7|S2.7]]):

- Ask the right question: What is the goal? What is the right metric? What prediction or analysis is needed to answer the question? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=7|S2.7]])
- Get the data: How is the sampling? Are these data relevant? Are privacy issues addressed? How will you handle missing data? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=7|S2.7]])

### The nature of a data scientist

A data scientist is data-driven, cares about answers, and analyzes data to discover something about how the world works ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=3|S2.3]]). A data scientist also knows several things that keep the work honest ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=3|S2.3]]):

- Each analysis is just one viewpoint on a complex whole that cannot easily be perceived. ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=3|S2.3]])
- Data have errors, and there is more than one way to analyze the same data. ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=3|S2.3]])
- Nothing is ever completely true or false in science, yet you can still learn something and make decisions despite the uncertainty. ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=3|S2.3]])
- Communicating those subtleties matters as much as communicating the results ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=3|S2.3]]).

A great data scientist is conscientious and uses proven, understood methods, triple-checking things, yet stays open and creative about new methods (checking them thoroughly). They are methodical, and after working in the details they step back and question the big picture ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=4|S2.4]]).

## Asking good questions

A quotation attributed to Einstein sets the tone: with an hour to solve a problem, spend the first 55 minutes determining the proper question, because once you know it, solving takes less than five minutes ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=8|S2.8]]).

> [!definition] A good data science question
> A data science question should be ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=9|S2.9]]):
> - answerable with data it is possible to collect
> - unambiguous in meaning
> - specific about exactly what data, metrics and analysis are required to answer it ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=9|S2.9]])
> - big enough to be interesting, small enough to be accomplishable

### Specify what you will measure

A poor question leaves wiggle room for a useless answer; a good question makes the answer impossible to avoid ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=10|S2.10]]).

| Poor (wiggle room) | Good (answer unavoidable) | Realistic poor questions from projects |
| --- | --- | --- |
| What can my data tell me about my business? | How many Model 3s will Tesla sell in San Diego during the third quarter? | What characteristics make a character in my favorite battle game more likely to win? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=10\|S2.10]]) |
| How can I increase my profits? | How many students will apply for admission to UCSD in 2030? | Do days when public events take place have worse traffic? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=10\|S2.10]]) |
| | How many students should UCSD admit in 2030 for a target class size of 50,000? | Is there a relationship between weather and people's mood? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=10\|S2.10]]) |

[[COGS 108 Lecture 05 Slides - DS Process.pdf#page=10|S2.10]]

### From a vague question to a data science question

The method is to start too vague and keep narrowing, step by step, until the measurement is specified ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=12|S2.12]]).

> [!example] Worked example: politics
> 1. Too vague: What impacts politics in America?
> 2. Does pop culture have an impact on American politics?
> 3. Do American TV shows have an impact on American politics?
> 4. Does South Park affect American politics?
> 5. Is there a relationship between words in South Park episodes and American politics? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=12|S2.12]])
> 6. Is there a relationship between the sentiment of political words in South Park and American politics? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=12|S2.12]])
> 7. Is there a relationship between the sentiment of political words in South Park and America's presidential approval rating? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=12|S2.12]])
>
> ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=12|S2.12]])

> [!example] Worked example: cause of death
> 1. Too vague: What gets attention in the news?
> 2. Do terrorist attacks get reported too much?
> 3. Is there a relationship between the number of people who die relative to the amount of media attention a story gets? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=13|S2.13]])
> 4. What causes of death are over reported in the news relative to CDC death data? Underreported? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=13|S2.13]])
> 5. Is there a relationship over time between cause of death terms in the NYT, The Guardian, and Google trends data relative to data from the CDC? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=13|S2.13]])
>
> A follow-up prompt asks whether the final question would give different results on data up to 2019 versus a dataset that includes through 2021. ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=13|S2.13]])

The politics example's final question is the same one that the earlier project-mapping slide ties to descriptive, exploratory and inferential analysis ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=7|S1.7]]).

### Practice prompts

Four prompts ask you to do the narrowing yourself:

- Refining a poll question: starting from the much too vague "What racial disparities exist in policing?", pick the best possible data science question from the choices offered. The answer choices are not visible in the material. ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=14|S2.14]])
- Student success: start from "Who does well at university?" and write improvements. The improvements are left blank. ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=15|S2.15]])
- San Diego costs: start from "Why is it so expensive to live in San Diego?" Think for 3 minutes, work in groups of 2 to 4 for 5 minutes, then share for 5 minutes. ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=16|S2.16]])
- Are these good enough questions? What could be improved? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=20|S2.20]]) The questions to critique are:
  - Does one US political party have a tendency to disproportionately use more negative sentiment on Twitter than the other and if so, what motivates this? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=20|S2.20]])
  - Is the city's population, game day weather conditions, and this season's win rate sufficient to predict attendance at a professional sports match? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=20|S2.20]])
  - What effects do demographic factors such as age structure, median household income and racial diversity have in influencing pet (cat and dog) adoption rates per state during 2019? ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=20|S2.20]])

Use the four criteria in S2.9 as your checklist: answerable with collectable data, unambiguous, specific about data and analysis, and right-sized ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=9|S2.9]]). Three slides after the San Diego prompt (S2.17 to S2.19) have no content.

## After the question: should it become a project?

Software engineering methods serve as a metaphor and tool for data science projects ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=22|S2.22]]). Three are named: waterfall, spiral and prototyping.

```mermaid
flowchart LR
    R["Requirements"] --> De["Design"] --> I["Implementation"] --> V["Verification"] --> M["Maintenance"]
```

[[COGS 108 Lecture 05 Slides - DS Process.pdf#page=22|S2.22]] (the Waterfall panel)

> [!figure] Diagrams: Spiral and Prototyping
> Spiral is a circular diagram labeled Analysis, Evaluation, Development and Planning around a spiral of arrows. Prototyping shows "Determine Objectives" feeding a cycle labeled Develop, Refine and Demonstrate, which exits to "Test" and then "Implement". ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=22|S2.22]])

Once a question is defined, ask whether it should become a project ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=23|S2.23]]):

- What are the constraints?
- What are the resources available?
- Is the necessary data gettable? (stressed in capitals)
- What are the sure costs and benefits?
- What are the potential risks and rewards, including ethical ones?
- Can we define a metric to determine the success of the project?

### Unanswerable questions worth asking

A well-specified question can still be unanswerable, because often only bits and pieces of the data puzzle are available ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=24|S2.24]]). The options:

1. Guide the project to good questions that can be answered with the data available. ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=24|S2.24]])
2. Create a new project to gather the data needed to answer the question (an opportunity). ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=24|S2.24]])

Raising an unanswerable question can also change how people think and react ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=24|S2.24]]).

> [!figure] Cartoon: the streetlight effect
> A man searches on his hands and knees under a streetlight. A police officer asks whether this is where he lost his wallet, and he answers that he lost it in the park but this is where the light is. It is captioned "The streetlight effect". ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=24|S2.24]])

A slide also jokes that the boss or customer often gives you the question, so you don't need to define one ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=21|S2.21]]). It is a joke, not a rule.

## Course project

Project proposals are due October 29 ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=19|S1.19]]). A proposal needs a good research question that is unambiguous and detailed enough to tell us what data you will need and what kinds of analysis it takes to answer the question. Think about how to get data, but also what you will do with it. Brainstorm, then refine ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=19|S1.19]]).

Sample project ideas are offered ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=20|S1.20]]):

- How many e-scooter accidents are there at UCSD, and are there more than e-bike accidents? ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=20|S1.20]])
- EMS or hospital admissions data for UCSD Medical and/or Scripps Green. ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=20|S1.20]])
- Is crime on campus changing year on year, in what is committed and in rates? Are most crimes committed by students or outsiders? Are crime rates positively correlated with student population size? ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=20|S1.20]])
- Is there a relationship between a student's sleep onset time, sleep duration and academic performance, or between their normal work time of day and academic performance (and/or wellbeing)? The suggested design is a survey asking for GPA, typical work schedule for assignments and Apple Watch sleep data. ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=20|S1.20]])

The reminders on the first slides of each deck (due dates, project review, discussion labs, quizzes) are housekeeping ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=1|S1.1]], [[COGS 108 Lecture 05 Slides - DS Process.pdf#page=1|S2.1]]).

## Know for the exam

- [ ] State the learning objectives: how to think about the data science process, and how to move from a general question to a data science question ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=2|S2.2]]).
- [ ] Name the five steps of the data science process in order and the guiding questions for each ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=5|S2.5]], [[COGS 108 Lecture 05 Slides - DS Process.pdf#page=6|S2.6]]).
- [ ] List the four properties of a good data science question ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=9|S2.9]]).
- [ ] Take a vague question and narrow it in steps to a specific one, as in the South Park and cause-of-death examples ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=12|S2.12]], [[COGS 108 Lecture 05 Slides - DS Process.pdf#page=13|S2.13]]).
- [ ] Say why a question like "How can I increase my profits?" is poor and "How many Model 3s will Tesla sell in San Diego during the third quarter?" is good ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=10|S2.10]]).
- [ ] Name the six analytical approaches, say what each does, and order them from less to more effort ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=6|S1.6]]).
- [ ] Tell causal from mechanistic analysis and give the example for each ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=5|S1.5]]).
- [ ] Tag a project question with the approaches it uses ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=7|S1.7]]).
- [ ] Explain the moral of the retrograde-motion story: two different models both predicted apparent planetary motion well, so it is easy to screw up data analysis ([[COGS 108 Lecture 05 Slides - Analytical Approaches.pdf#page=18|S1.18]]).
- [ ] List what to weigh before turning a question into a project, and the two options when a good question is unanswerable with the data at hand ([[COGS 108 Lecture 05 Slides - DS Process.pdf#page=23|S2.23]], [[COGS 108 Lecture 05 Slides - DS Process.pdf#page=24|S2.24]]).
