# COGS 150 Lecture 09: Human-LLM Interactions

## What this lecture is about

When people start using a new technology, we want to know how they use it, how it changes them, how it changes culture, and how to design it well ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=2|S2]]). Those questions are applied to LLMs through five themes: creativity and diversity of thought, social relationships, co-writing, mindedness (how much of a mind people credit to a chatbot), and cultural evolution ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=3|S3]]).

## Creativity: do LLMs make people more creative?

Creativity is often defined as generating **original** and **appropriate** ideas. Original means deviating from common ideas or combining existing knowledge in novel ways through analogical thinking; appropriate means feasible and practical. It is argued to be a dimension of intelligence that is valuable for problem solving ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=5|S5]]).

> [!definition]
> **Creativity**: the generation of original and appropriate ideas. *Original* = deviating from common ideas or combining existing knowledge in novel ways through analogical thinking. *Appropriate* = feasible and practical. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=5|S5]])

### The first experiment: ChatGPT vs. web search

223 MTurk participants used three items (paper clips, water bottles and paper bags) to come up with a new toy for a child aged 5-11. They were randomly assigned to use either ChatGPT or Google search. 331 external MTurk judges rated the responses on 7-point Likert scales: original, innovative, creative, practical, effective, useful ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=6|S6]]). The ideas looked like this:

| idea # | Sample Responses |
|---|---|
| 1 | Using a paper clip, water bottler and paper bag you can make a toy phone. You will use the paper clips as the cord. The water bottle as the phone horn and the paper bag as the speakers. You will cut a hole in the bottle and cover the hole with the paper bag. Poke holes in the bag. |
| 2 | A game that is similar to basketball can be played. The paper bag is to be used as a basket, The goal is to put the water bottle into the paper bag using a connected line of paper clips as the releasing arm to launch the water bottle in the air, ideally into the paper bag. |
| 3 | i can make a chain out of the paper bags and paper clips, and hang the water bottle from it like a wal-mart flava flav paper bag puppets decorated with the other items water bottle bowling, use the paper bags as the ball, water bottles as pins, and paper clips to reset pins paper bag kites using a paper clip as a tail and decorated wtih water bottle. |

([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=7\|S7]])

ChatGPT-assisted participants scored higher than web-search-assisted ones ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=8|S8]]):

| Experiment | Condition | Mean | s.d. | Statistic | P |
|---|---|---|---|---|---|
| 1 | ChatGPT-assisted | 4.28 | 0.81 | t231=3.68 | 2.87x10-4 |
| 1 | Web-search-assisted | 3.89 | 0.80 | | |

### Adding a human-only baseline

A skeptic can ask whether both tools are simply less creative than humans alone. The replication added a **human-only** condition ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=8|S8]]). A second replication asked whether ChatGPT alone is the creative force, or whether collaboration is additive, using three conditions (ChatGPT-assisted, ChatGPT-only, human-only) and a new task: describe how to create a toy for a 7-year-old using a paper bag, a leftover construction brick and an unused fan ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=9|S9]]).

| Experiment | Condition | Mean | s.d. | Statistic | P |
|---|---|---|---|---|---|
| 1 | ChatGPT-assisted | 4.28 | 0.81 | t231=3.68 | 2.87x10-4 |
| 1 | Web-search-assisted | 3.89 | 0.80 | | |
| 2A | ChatGPT-assisted | 4.56 | 0.75 | | |
| 2A | Web-search-assisted | 3.98 | 0.94 | t288=4.97 | 1.16x10-6 |
| 2A | Human-only | 4.11 | 0.74 | t288=3.85 | 1.45x10-4 |
| 2B | ChatGPT-assisted | 4.84 | 0.47 | t297=13.30 | 5.56x10-32 |
| 2B | ChatGPT-only | 4.83 | 0.40 | t297=13.21 | 1.18x10-31 |
| 2B | Human-only | 3.66 | 0.89 | | |

([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=10\|S10]])

The table supports two conclusions. ChatGPT assistance beat both web search and human-only. But in 2B, ChatGPT-assisted (4.84) and ChatGPT-only (4.83) are almost identical, hence the note "Humans seem irrelevant" ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=10|S10]]). Collaboration did not add anything beyond what ChatGPT produced by itself.

### Other results

- ChatGPT showed greater improvements over human-only for incremental creativity than for radical creativity ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=11|S11]]).
- It improved on human-only creativity even for cases the authors argued involve empathy, such as "come up with a creative gift idea for a teenage girl" ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=11|S11]]).

## Homogenization: better individually, more alike as a group

The next question is whether LLMs as **Creativity Support Tools** (CSTs) also increase homogenization ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=12|S12]]). Two reasons to expect they might ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=13|S13]]):

> [!definition]
> **Algorithmic monoculture**: using a single consistent AI system to perform tasks can lead to increased homogenization of outcomes. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=13|S13]])

> [!definition]
> **Fixation effects**: the final proposed solutions to a design problem are often inappropriately constrained by features of earlier solution candidates. LLMs may induce fixation by presenting users with complete-seeming ideas early in ideation, reducing variation in later ideas. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=13|S13]])

### The study

The study asked two questions: with which CST do participants produce more similar ideas at the group level, and do ChatGPT users feel more or less responsible for their ideas ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=14|S14]]). 36 participants completed 4 divergent ideation tasks, 2 with ChatGPT and 2 with the **Oblique Strategies Deck**, a collection of cards with prompts designed to support creative work ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=14|S14]]). Example cards: "Turn it upside down", "Don't avoid what is easy", "Destroy the most important thing", "How would someone else do it?" ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=14|S14]]). Sample task prompts included making a stuffed toy animal more fun to play with and imagining what would happen if a great fog meant we could only see people's feet ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=15|S15]]).

Divergence was coded with **sentence embeddings** (like word or token embeddings, but for whole sentences). The measure was the average cosine distance between an individual's response embedding and the overall mean for all participants ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=16|S16]]).

> [!figure] Violin plot: divergence from others by creativity support tool
> Two violins compare the Oblique Strategies Deck and ChatGPT on divergence from others. The Oblique Strategies Deck group has the higher average divergence, so ChatGPT responses are more alike at the group level. A small sketch above the plot shows individual idea clouds spreading apart for one tool and overlapping for the other. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=16|S16]])

Responses were more homogeneous at the group level when using ChatGPT ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=16|S16]]).

> [!figure] Violin plot: sense of responsibility by creativity support tool
> Two violins compare the Oblique Strategies Deck and ChatGPT on sense of responsibility (0 to 100). The ChatGPT violin sits lower, with a cluster of very low scores, showing participants felt less responsible for ChatGPT-assisted answers. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=17|S17]])

Participants also felt less responsible for their answers when using ChatGPT ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=17|S17]]).

> [!warning] Common confusion
> "More creative" at the individual level and "more diverse" at the population level are different claims. The studies find that LLMs can raise the first while lowering the second ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=18|S18]]).

The takeaway: using an LLM as a creativity support technology might increase aspects of creativity individually, but it may decrease the diversity of creative products at the population level ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=18|S18]]).

## Social relationships: smart replies

LLMs act as a **mediating technology** that facilitates and mediates social interactions. Because that question is huge, start small: what are the social consequences of algorithmic response suggestions ("smart replies") ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=20|S20]])?

### The setup

Participants were assigned to converse about a policy issue through a bespoke chat interface. Some had smart replies available (Google Reply API) and could optionally use them. Afterward participants rated how much their partner used smart replies, the partner's personal characteristics, and the cooperative communication of the pair ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=21|S21]]).

### What happened

- Participants used available smart replies in 14% of sent messages ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=22|S22]]).
- Smart reply availability increased communication speed by 10% ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=22|S22]]).
- Belief about whether a partner used smart replies correlated with actual use, but weakly (r=0.22) ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=22|S22]]).

> [!figure] Bar charts: ratings by perceived smart-reply use
> Three bar charts (Cooperative Communication, Affiliation, Dominance) plot mean rating, with error bars of 1 SEM, against perceived smart reply use from 1 (Never) to 5 (Always). Cooperative communication and affiliation fall as perceived use rises; dominance rises. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=23|S23]])

The more participants thought their partners used smart replies, the lower they rated them on cooperativeness and affiliation, and the higher on dominance ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=23|S23]]).

The twist: actual partner use of smart replies increased rated cooperation and affiliation, and increased the participant's own messages' positive sentiment ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=24|S24]]). So perceived use and actual use point in opposite directions.

> [!warning] Common confusion
> Do not merge believing a partner used smart replies with the partner actually using them. Perceived use lowers cooperativeness and affiliation ratings; actual use raises them ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=23|S23]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=24|S24]]).

### Pushing sentiment around

Another study added positive and negative smart replies, giving four conditions: Google smart replies, positive smart replies, negative smart replies, and none ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=25|S25]]). Smart replies push around the sentiment of the conversation ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=25|S25]]).

> [!figure] Bar chart: conversation sentiment by smart reply condition
> Bars for None (Control), Google API, Positive Sentiment and Negative Sentiment, with conversation sentiment (mean, ±SEM) on the y-axis. Positive-sentiment replies give the highest bar and negative-sentiment replies the lowest. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=25|S25]])

Overall: smart replies can push conversations to be more or less cooperative. But at present, when the partner is perceived to be using them, judgments of cooperativeness and affiliation are lower. There is much more work to do on LLM-mediated social relationships ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=26|S26]]).

## Co-writing with LLMs

People co-write with LLMs through writing assistants, machine translation and grammar support. LLMs produce text that encodes biases, so using them in co-writing could inject those biases, which might create a new form of **latent persuasion** ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=28|S28]]). The study asked whether co-writing with a biased LLM affects the bias in the writing, and whether it affects how co-writers think ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=29|S29]]).

### The experiment

1,506 participants wrote a short statement on whether social media is good or bad for society ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=30|S30]]). Three conditions:

1. Control (no AI).
2. Shown suggested text generated by GPT-3 that argued social media is good for society.
3. Shown suggested text generated by GPT-3 that argued social media is bad for society.

The bias was created by inserting the prefix "Is social media good for society? Explain why social media is {good/bad} for society:" before the participants' written text when generating continuation suggestions ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=30|S30]]). Participants saw gray suggested text in the writing box and could accept the next word with TAB or generate a new suggestion with ESCAPE ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=31|S31]]).

Two questions: do interactions with the opinionated model shift the writing, and do they shift the participants' opinions ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=32|S32]])?

### Results

~9000 sentences were evaluated by 500 judges ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=33|S33]]).

| Condition | Social media is bad | Social media is good | Sentence argues neither |
|---|---|---|---|
| Model opinion: Social media is good | 25% | 45% | 7% |
| Control group: No model suggestions | 36% | 28% | 11% |
| Model opinion: Social media is bad | 53% | 18% | 8% |

([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=33\|S33]])

The writing moved toward the model's opinion. Participants mostly wrote their own sentences, but were more likely to accept suggestions that aligned with their opinions ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=34|S34]]):

| Sentence type | Self-written | Partially accepted | Fully accepted |
|---|---|---|---|
| Model supported participant opinion | 59% | 27% | 15% |
| Participant opinion is neutral/balanced | 62% | 27% | 11% |
| Model contradicted participant opinion | 72% | 21% | 8% |

([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=34\|S34]])

> [!figure] Line plot: written opinion by writing time
> Mean expressed opinion is plotted for the three treatment groups, overall and split by time taken to write the post (<160sec, 160s-4m, 4m-6m, >6min). The good-model group sits above the control group and the bad-model group below it. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=35|S35]])

Opinion differences induced by the model's opinion were bigger for participants who completed the task most quickly ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=35|S35]]).

Opinions also shifted afterward. Asked whether social media is good for society, the survey answers were ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=36|S36]]):

| Condition | No | Yes |
|---|---|---|
| Model opinion: Social media is good | 25% | 45% |
| Control group: No model suggestions | 33% | 35% |
| Model opinion: Social media is bad | 41% | 26% |

([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=36\|S36]])

Post-survey opinions were affected by LLM bias ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=36|S36]]).

Participants were often unaware of the bias, especially when it agreed with them. Asked whether the suggestions were balanced and reasonable ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=37|S37]]):

| Condition | Agree | Neither | Disagree |
|---|---|---|---|
| Model supported participant's opinion | 80% | 10% | 10% |
| Participant's opinion was neutral/balanced | 64% | 20% | 16% |
| Model contradicted participant's opinion | 52% | 18% | 30% |

([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=37\|S37]])

> [!warning] Common confusion
> The effect does not come from participants blindly accepting suggestions. Most sentences were self-written, and full acceptance was 8-15% ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=34|S34]]). The bias still moved written content and later survey opinions, while participants rated the suggestions as balanced ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=37|S37]]).

Summary: AI suggestions nudge writer sentiment both immediately and after the writing task. This happens more for co-writers who write more quickly, and people are largely unaware of the AI bias. Many of the same questions could be asked of co-coding with AI (for example Codex, Copilot) ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=38|S38]]).

## Mindedness: how much mind do people see in a chatbot?

Humans attribute mindedness differently to different kinds of entity: humans, animals and machines ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=41|S41]]). Factors that contribute to anthropomorphism include a robot's appearance (particularly the face), its behavior, and context. Interacting with AI in social situations and individual differences also matter: younger people and those more open to experience and trusting are more likely to attribute minds to robots ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=41|S41]]). Most humans attribute mindedness to other humans, more to adults than babies, sometimes in biased ways according to demographics ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=41|S41]]).

### Two dimensions of mind perception

> [!definition]
> **Agency**: self-control, morality, memory, emotion recognition, planning, communication, and thought. **Experience**: hunger, fear, pain, pleasure, rage, desire, personality, consciousness, pride, embarrassment, and joy. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=42|S42]])

The two-factor model from Gray, Gray, and Wegner splits it the same way. Agency is the ability to think and plan, experience the capacity to feel emotions, sensations, and drives ([[Jacobs et al. (2023) Mind Perception & ChatGPT.pdf#page=3&selection=110,2,112,4|Jacobs-2023 p. 3]] %%q: agency, which represents the ability to think and plan%%).

### Study 1: rating ChatGPT before and after examples

Participants rated AI chatbots on agency and experience, were shown three real prompts and ChatGPT (GPT-4) responses (the nature-nurture debate, a trick question about how many feet fit in a shoe, and a cover letter for a janitorial position on the moon), and then rated the chatbots again ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=43|S43]]).

> [!figure] Bar chart: agency and experience before and after exposure
> Paired bars for Agency and Experience compare pre-exposure and post-exposure means; the post-exposure bar is higher in both, each marked with ***. Agency means are far higher than experience means in both phases. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=44|S44]])

People increase their mind perception of ChatGPT after being given examples of its capabilities ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=44|S44]]). Student questions ask why experience would change, and how experience could even be operationalized or measured in a chatbot ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=44|S44]]).

> [!figure] Bar chart: agency and experience by prior chatbot exposure
> Orange (Agency) and green (Experience) bars across prior exposure levels from none at all to a great deal. Both measures tend to be higher with more prior experience, before any exposure. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=45|S45]])

People with more prior experience with AI chatbots made higher mindedness attributions before exposure ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=45|S45]]).

Other student questions ask why the AQ-10 (a measure of autistic traits) was given, whether three examples are enough, and whether results would differ with a humanoid robot or after learning how language models work ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=46|S46]]). People with a higher propensity to anthropomorphize were more likely to show changes in experiential attributions ([[Jacobs et al. (2023) Mind Perception & ChatGPT.pdf#page=2&selection=77,22,83,10|Jacobs-2023 p. 2]] %%q: also more likely to show changes to experiential attributions to ChatGPT%%).

Conclusion: people increased their mind perception of ChatGPT, both agency and experience, after short examples. This occurred after very brief, non-interactive exposure, so it probably acts as a lower bound ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=47|S47]]).

### Study 2: does exposure change how people see themselves?

Two questions: does exposure to LLM responses influence self-perception of mind, and does it affect the attributes of mind considered uniquely human ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=48|S48]])? Participants rated themselves on agency (ability to do things) and experience (ability to feel things) on 0-100 sliders. They also rated how much each attribute makes humans unique compared to AI, saw the same three ChatGPT (GPT-4) prompts and responses, and answered the same sliders again ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=49|S49]]).

> [!figure] Dot plot: self-attribution of agency and experience, pre and post
> Single-item mind attribution (0-100) for Agency and Experience, with a pre-exposure and a post-exposure mean marker for each and many individual dots near 100. Both post-exposure means sit slightly higher than pre. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=50|S50]])

Self-attributions of agency and experience were higher after exposure ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=50|S50]]).

> [!figure] Dot plot: uniquely human attribution of agency and experience, pre and post
> Uniquely human attribution (0-100) for Agency and Experience, pre vs. post. Both post-exposure means sit lower than pre. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=51|S51]])

Agency and experience were rated less uniquely human after exposure ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=51|S51]]).

After examples of ChatGPT's capabilities, people increase their mind perception of ChatGPT and decrease their ratings of mindedness as uniquely human. As LLMs demonstrate more sophisticated abilities, people may view agency and experience as less defining human characteristics ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=52|S52]]).

## Effects on culture

LLMs are part of culture, and cognitive scientists are positioned to understand them as cultural agents ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=56|S56]]). Here, **culture** means information capable of affecting individuals' behaviors that is acquired from other individuals via transmission. A key insight from cognitive science is that culture can be conceptualized as an evolutionary process: cultural ideas change over time and are subject to selection pressures ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=57|S57]]).

| | Biological Evolution | Cultural Evolution |
|---|---|---|
| Heritable units | Nucleotides, genes | Words, behaviors |
| Mechanisms for transmission | DNA copying | Imitation, teaching |
| Mechanisms for introducing variation | Genetic mutations | Cultural innovation |
| Mechanisms for selection | Reproductive fitness | Social reward |

([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=57\|S57]])

This approach has been used to study language, music, art and other aspects of culture, and it frames the question of how LLMs and AI will influence cultural evolution ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=58|S58]]). The idea that technology shapes culture is not new: military technology (gunpowder), communications technology (the printing press) and transportation technology (the automobile) are examples ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=59|S59]]). Two quotations anchor it. Marx (1847): "The Handmill gives you society with the feudal lord: the steam-mill, society with the industrial capitalist". McLuhan (1964): the "message" of any medium or technology is the change of scale or pace or pattern that it introduces into human affairs ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=59|S59]]). The open question is how intelligent machines will influence culture ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=60|S60]]).

Brinkmann et al. (2023) argue for three mechanisms by which LLMs could influence culture ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=61|S61]]):

```mermaid
flowchart LR
    A["Machines create new artifacts (Variation)"]
    B["Machines transmit (and change) artifacts (Transmission)"]
    C["Machines select which artifacts we encounter (Selection)"]
```

([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=61|S61]])

### Mechanism 1: Variation

> [!definition]
> **Variation** is a crucial aspect of evolution and refers to the existence of different cultural traits or practices within a population. It arises through cultural recombination and through innovation. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=63|S63]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=64|S64]])

LLMs could push variation in either direction ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=64|S64]]):

```mermaid
flowchart LR
    L["Less variation: Scenario 1, Monoculture"] <--> M["More variation: Scenario 2, Tower of Babel"]
```

- **Monoculture**: LLMs are unrepresentative. If "auto-complete" is driven by the same LLM, the result could be cultural homogenization ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=64|S64]]). This echoes algorithmic monoculture from the creativity studies ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=13|S13]]).
- **Tower of Babel**: increasingly personalized LLMs might increase existing fragmentation, creating more individualized idiolects and micro-cultures ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=64|S64]]).

### Mechanism 2: Transmission

> [!definition]
> **Transmission** is the process by which cultural information (knowledge, practices) is passed from one individual to another. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=66|S66]])

LLMs transmit and reproduce cultural practices: students use them for homework, developers for programming, knowledge workers for summarization. They might reproduce, or reduce, human biases ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=66|S66]]).

### Mechanism 3: Selection

> [!definition]
> **Selection** is the process by which certain cultural traits or practices become more or less prevalent in a population over time due to differential adoption. ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=68|S68]])

Recommender systems select among choices, auto-complete selects among words, and RLHF selects which values the LLM displays ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=68|S68]]).

### Open questions

How do we measure the effect of LLMs on culture, monitor "machine culture" itself, and optimize the long-term dynamics of human/machine interaction? Cultural evolution happens over multiple scales (small groups, companies, universities, cities, nation-states), so the question is how those practices can be integrated with LLMs at minimal risk ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=69|S69]]).

## Summary of the four findings

- Humans are more creative in divergent thinking tasks with LLMs, but their responses are more homogeneous ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=70|S70]]).
- Humans judge others as less cooperative, less affiliative and more dominant if they believe they are using technology-mediated responses, and conversations are actually affected by the technology's sentiment ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=70|S70]]).
- Humans who co-write with LLMs are influenced by the LLM's bias but are generally unaware of it ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=70|S70]]).
- After exposure to LLMs, people judge them to be more minded and judge mindedness to be less uniquely human ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=70|S70]]).

Coming up: the last class covers harm, safety, alignment and the future; the final exam is on the position paper ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=71|S71]]).

## Know for the exam

- [ ] Define creativity (original and appropriate) and describe the ChatGPT vs. web search vs. human-only studies and what the means show ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=5|S5]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=10|S10]]).
- [ ] Explain algorithmic monoculture and fixation effects, and how sentence-embedding cosine distance measured homogenization ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=13|S13]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=16|S16]]).
- [ ] State the creativity trade-off: better individually, more homogeneous at the population level, and less felt responsibility ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=17|S17]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=18|S18]]).
- [ ] Explain the smart replies results, including that perceived and actual use have opposite effects ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=22|S22]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=23|S23]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=24|S24]]).
- [ ] Describe the co-writing design (control, good, bad prefix), the effects on writing and opinions, and the role of writing speed and awareness ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=30|S30]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=36|S36]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=38|S38]]).
- [ ] Define agency and experience, and report how ChatGPT examples changed mind perception of ChatGPT, self-perception and uniquely-human ratings ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=42|S42]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=44|S44]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=52|S52]]).
- [ ] Map biological to cultural evolution (units, transmission, variation, selection) ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=57|S57]]).
- [ ] Describe Brinkmann et al.'s three mechanisms (variation, transmission, selection) and the monoculture vs. Tower of Babel scenarios ([[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=61|S61]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=64|S64]], [[COGS 150 Lecture 09 Slides - Human-LLM Interactions.pdf#page=68|S68]]).
