# COGS 14A Lecture 08: The Research Process: The Practice of Cognitive Science

## What this lecture is about

Decision errors (Type I and Type II), the steps of the research process, and one running example (noticing or failing to notice things while driving): identifying a topic, learning about it, forming a hypothesis, designing the study (ethics review, pilot study, ecological versus external validity), and collecting data ([[COGS 14A Lecture 08 Slides.pdf#page=3|S3]]).

## Decisions and decision errors

In any experiment there are two possible states of the world, H0 is true or H1 is true, and two possible decisions, retain H0 or reject H0. The two states are mutually exclusive and together exhaustive, so their probabilities sum to 1 ([[COGS 14A Lecture 08 Slides.pdf#page=4|S4]]).

- Retain H0 means the sample value is not extreme, so there is probably no effect. ([[COGS 14A Lecture 08 Slides.pdf#page=4|S4]])
- Reject H0 means the sample value is extreme, so it is probably due to an effect. ([[COGS 14A Lecture 08 Slides.pdf#page=4|S4]])

Both decisions rest on the probability of the measurements (and other factors), so errors are always possible ([[COGS 14A Lecture 08 Slides.pdf#page=4|S4]]). Crossing the two states with the two decisions gives four cells:

| Decisions \ Truth | There is no effect (H0 is true) | There is an effect (H1 is true) |
| --- | --- | --- |
| Retain H0 (probably no effect) | Correct! | Incorrect, Type II Error, p = $\beta$ ([[COGS 14A Lecture 08 Slides.pdf#page=5\|S5]]) |
| Reject H0 (probably some effect) | Incorrect, Type I Error, p = $\alpha$ ([[COGS 14A Lecture 08 Slides.pdf#page=5\|S5]]) | Correct! |

([[COGS 14A Lecture 08 Slides.pdf#page=5|S5]])

### Type I Error: the false alarm

A Type I Error is the decision to reject the null hypothesis when it is actually true in the population. No effect is really present, but the decision says one exists. This is why it is called a "false alarm" or "false positive" ([[COGS 14A Lecture 08 Slides.pdf#page=6|S6]]).

The false alarm rate is chosen by the experimenter: $p = \alpha$ (critical value), and $\alpha$ is the probability of a Type I Error, and choosing it means deciding how rare an event or measurement has to be before you call it an effect (5% of the time? 1%?). If the null is true, you will be wrong with probability $\alpha$ from chance alone ([[COGS 14A Lecture 08 Slides.pdf#page=6|S6]]).

### Type II Error: the miss

A Type II Error is the decision to retain the null when the null is false in the population and the alternative is true. An effect is present, but the decision does not detect it, so it is called a "miss" or "false negative". The probability of a miss is $p = \beta$ ([[COGS 14A Lecture 08 Slides.pdf#page=7|S7]]). Here $\beta$ is the probability of a Type II Error ([[COGS 14A Lecture 08 Slides.pdf#page=7|S7]]).

> [!definition] Type I vs. Type II
> Type I: reject H0 when H0 is true ($p = \alpha$, false alarm). Type II: retain H0 when H1 is true ($p = \beta$, miss). ([[COGS 14A Lecture 08 Slides.pdf#page=5|S5]], [[COGS 14A Lecture 08 Slides.pdf#page=6|S6]], [[COGS 14A Lecture 08 Slides.pdf#page=7|S7]])

> [!warning] Common confusion
> Only one error is possible for any given decision. If you retained the null, you can only have made a Type II Error: if the null is true you are correct, and if it is false you missed a real effect. Retaining the null cannot produce a Type I Error. ([[COGS 14A Lecture 08 Slides.pdf#page=9|S9]])

### Why the errors matter for real studies

The primary objective in most experiments is to find a real effect from the manipulation of the independent variable ([[COGS 14A Lecture 08 Slides.pdf#page=10|S10]], [[COGS 14A Lecture 08 Slides.pdf#page=11|S11]]).

- **Misses (Type II):** From one experimenter's point of view a miss is a bad outcome, though someone else might find the effect. A null result is also hard to publish, which leads to the **file-drawer problem** ([[COGS 14A Lecture 08 Slides.pdf#page=11|S11]]).
- **False alarms (Type I):** These will likely be discovered in replication experiments or in other studies of the same relationships. For science as a whole they are bad because they lead us in the wrong direction, which makes this the stronger decision. Because they claim significant effects, they are much more likely to be published, which is called **publication bias** ([[COGS 14A Lecture 08 Slides.pdf#page=11|S11]]).

## The research process

The scientific method is a cycle: Theory/Descriptions lead to a Hypothesis, then Research Design, Data Collection, Descriptive Statistics, Inferential Statistics, and Report/Publish, which feeds back into Theory/Descriptions ([[COGS 14A Lecture 08 Slides.pdf#page=12|S12]]).

```mermaid
flowchart TD
    A["Theory/Descriptions"] --> B["Hypothesis"]
    B --> C["Research Design"]
    C -.-> B
    C --> D["Data Collection"]
    D --> E["Descriptive Statistics"]
    E --> F["Inferential Statistics"]
    F --> G["Report/Publish"]
    G --> B
    G --> A
```

([[COGS 14A Lecture 08 Slides.pdf#page=12|S12]])

The practice of research breaks into eight steps, and in reality every step may point back to steps 1 to 3 ([[COGS 14A Lecture 08 Slides.pdf#page=13|S13]]). The final step feeds back to Theory.

```mermaid
flowchart TD
    S1["1. Identify a topic"] --> S2["2. Learn about the topic"]
    S2 --> S3["3. Form a hypothesis"]
    S3 --> S4["4. Design the study"]
    S4 --> S5["5. Collect Data"]
    S5 --> S6["6. Analyze Data"]
    S6 --> S7["7. Interpret results"]
    S7 --> S8["8. Communicate results"]
    S8 --> S1
    S8 --> T["Theory"]
    T --> S1
```

([[COGS 14A Lecture 08 Slides.pdf#page=13|S13]])

The steps below use a single example topic.

## Step 1: Identify a topic

The research process can be used to study anything that interests you. Examples include how teams of people solve complex math problems, brain processes involved in language acquisition, and how a specific neurotransmitter helps form emotional attachments ([[COGS 14A Lecture 08 Slides.pdf#page=14|S14]]). A topic can also come from a real-world problem, even one outside the traditional realm of science: how consumer preferences affect driverless car sales, how users interact with a new software interface, how memes can be manipulated for more effective marketing, or how we notice (or fail to notice) things while driving ([[COGS 14A Lecture 08 Slides.pdf#page=15|S15]]).

### The running example: distracted driving

Distracted driving has been identified as an issue equal to or worse than driving while intoxicated. Sending or reading a text can take about 5 seconds, long enough to go about 100 yards at 55 mph ([[COGS 14A Lecture 08 Slides.pdf#page=17|S17]]). The statistics given are:

- 58% of car accidents involving teenagers result from distracted driving (CDC).
- In 2022, 3,308 people were killed due to distracted driving; in 2016 approximately 391,000 injuries were related to distracted driving (NHTSA). ([[COGS 14A Lecture 08 Slides.pdf#page=17|S17]])
- Accidents (unintentional injuries, including car accidents) are one of the leading causes of death for adolescents and young adults (CDC). ([[COGS 14A Lecture 08 Slides.pdf#page=17|S17]])

([[COGS 14A Lecture 08 Slides.pdf#page=17|S17]])

To study how easily distracted people become in real life (ecologically valid), focusing on how visual distractions affect detection time, reaction time and accuracy, these open questions are posed: What are some ways to do this without putting anyone at risk? How could you study the phenomenon underlying distracted driving so the results apply to other situations (and who would pay for it)? What hypotheses could you test? What kinds of experiments could you design? ([[COGS 14A Lecture 08 Slides.pdf#page=18|S18]]) No answers are printed.

### Change blindness

> [!definition] Change blindness
> A psychological phenomenon in which a large visual change (for example a stop light changing or a car appearing) is not noticed by the observer if it is accompanied by a visual disruption that prevents attention from shifting to the change. ([[COGS 14A Lecture 08 Slides.pdf#page=21|S21]])

It is usually studied in laboratory settings using two-dimensional images. The open question is whether it could also occur in real-life settings outside the lab, such as when you glance quickly down to check a text message ([[COGS 14A Lecture 08 Slides.pdf#page=21|S21]]).

## Step 2: Learn about the topic

Background information usually begins with a literature search, typically a keyword search. Use more than one search engine, identify the main authors working on the issue, find the existing theories, and check whether your issue has already been answered. One example searches for review papers on "change blindness" ([[COGS 14A Lecture 08 Slides.pdf#page=22|S22]]).

> [!figure] Screenshots: a review-paper search for "change blindness"
> One search-tool screenshot lists review results for a change blindness search, including a paper titled Change blindness: past, present, and future. A Google Scholar screenshot shows a similar search with a review-articles filter, again pointing to that paper. A third image shows the first page of that paper, with its reference list. Red arrows point to the title, the authors, the introduction and the reference list. ([[COGS 14A Lecture 08 Slides.pdf#page=23|S23]], [[COGS 14A Lecture 08 Slides.pdf#page=24|S24]], [[COGS 14A Lecture 08 Slides.pdf#page=25|S25]])

## Step 3: Form a hypothesis

Use background theories to form a general research question or hypothesis, which becomes the prediction of your alternative hypothesis. The more specific statistical hypotheses come later, while designing the experiment. Your hypothesis may end up different from the original question of interest ([[COGS 14A Lecture 08 Slides.pdf#page=26|S26]]).

> [!example] Worked example
> The question "How do we notice (or fail to notice) things while driving?" may become the hypothesis "Transient changes in a 3-dimensional visual environment make normally aware individuals 'blind' to changes that would otherwise be obvious." ([[COGS 14A Lecture 08 Slides.pdf#page=26|S26]])

## Step 4: Design the study

Designing the study means coming up with an experimental task and operationalizing the independent and dependent variables. Practical limits may prevent you from addressing your question, and you may need to alter the hypothesis. Ask: ([[COGS 14A Lecture 08 Slides.pdf#page=27|S27]])

- Do you have the resources you need (funding, equipment, personnel)?
- How much time would it take to prepare and run the study? ([[COGS 14A Lecture 08 Slides.pdf#page=27|S27]])
- Who are your participants, how many do you need, and are they hard to find? ([[COGS 14A Lecture 08 Slides.pdf#page=27|S27]])
- Is the study ethical in its current form?

([[COGS 14A Lecture 08 Slides.pdf#page=27|S27]])

### The naturalistic design

If a driving task is not feasible, the design becomes an experiment in a naturalistic setting in which a change occurs and you record whether participants noticed it. You pick a spot on campus and create a situation in which two strangers are talking. They are visually disrupted and the identity of one person changes. Does the other person notice? ([[COGS 14A Lecture 08 Slides.pdf#page=28|S28]])

- One stranger is an experimenter (a confederate); the other is a "participant" who is asked for directions. ([[COGS 14A Lecture 08 Slides.pdf#page=28|S28]])
- All exchanges are videotaped from a discreet location.
- The participant also answers survey questions at the end.

If change blindness happens outside the laboratory, you would predict the participant would not notice the change in identity a significant percentage of the time ([[COGS 14A Lecture 08 Slides.pdf#page=28|S28]]).

> [!warning] Common confusion
> The prediction that the participant will not notice the change a significant percentage of the time is the alternative hypothesis. It is the opposite of the null, which says there is no effect and people will notice the change. ([[COGS 14A Lecture 08 Slides.pdf#page=30|S30]])

### Ethics review

How you treat participants is an important part of the design. An Institutional Review Board (IRB) examines the design of every experiment, and if it finds an unacceptable risk to participants' safety or rights, the experiment is rejected. You need approval before you collect data. The example raises two ethical questions: is it acceptable to videotape someone without prior consent, and are people really volunteering if they take part without prior informed consent? ([[COGS 14A Lecture 08 Slides.pdf#page=31|S31]])

### Pilot study

> [!definition] Pilot study
> A "trial run" of your study, done with a small number of participants, that lets you test procedures, stimuli, programs and your basic design. ([[COGS 14A Lecture 08 Slides.pdf#page=32|S32]])

Once you have a basic design and approval, you typically run a pilot first. It lets you find and correct problems before the full experiment, and you can analyze the pilot data to see whether the experiment is likely to work as designed. Pilots save time and resources in the long run, so they almost always precede the full experiment ([[COGS 14A Lecture 08 Slides.pdf#page=32|S32]]).

### Ecological validity vs. external validity

| | Ecological validity | External validity |
| --- | --- | --- |
| Question | Are the findings relevant to real-world settings where the behavior occurs? ([[COGS 14A Lecture 08 Slides.pdf#page=33\|S33]]) | How well do the findings generalize outside the current experiment? ([[COGS 14A Lecture 08 Slides.pdf#page=33\|S33]]) |
| Example | Laboratory experiments are criticized for low ecological validity because of the artificial setting. ([[COGS 14A Lecture 08 Slides.pdf#page=33\|S33]]) | Will you get the same results with a different sample of participants or a change in the task? ([[COGS 14A Lecture 08 Slides.pdf#page=33\|S33]]) |

([[COGS 14A Lecture 08 Slides.pdf#page=33|S33]])

A study may replicate well in other laboratories yet not apply well in the real world. You can have high external validity but low ecological validity, and vice versa: they are similar but independent ([[COGS 14A Lecture 08 Slides.pdf#page=33|S33]]).

## Step 5: Collect data

Depending on the design, data collection can take a long time ([[COGS 14A Lecture 08 Slides.pdf#page=34|S34]]).

> [!figure] Video title card: The "Door" Study from Simons & Levin (1998)
> A black card that reads The "Door" Study from Simons & Levin (1998). ([[COGS 14A Lecture 08 Slides.pdf#page=34|S34]])

## Know for the exam

- [ ] Fill in the four-cell table of decisions (retain or reject H0) against truth (H0 or H1) and label the Type I and Type II errors with $\alpha$ and $\beta$ ([[COGS 14A Lecture 08 Slides.pdf#page=5|S5]]).
- [ ] Define Type I Error (false alarm) and Type II Error (miss), and say which error is possible after retaining the null ([[COGS 14A Lecture 08 Slides.pdf#page=9|S9]]).
- [ ] Explain the file-drawer problem and publication bias and which error each relates to ([[COGS 14A Lecture 08 Slides.pdf#page=11|S11]]).
- [ ] List the eight steps of the research process and note that any step may point back to steps 1 to 3 ([[COGS 14A Lecture 08 Slides.pdf#page=13|S13]]).
- [ ] Define change blindness ([[COGS 14A Lecture 08 Slides.pdf#page=21|S21]]).
- [ ] Describe how to do a literature search ([[COGS 14A Lecture 08 Slides.pdf#page=22|S22]]).
- [ ] Turn a general research question into a hypothesis, and identify the alternative-hypothesis prediction in the example ([[COGS 14A Lecture 08 Slides.pdf#page=30|S30]]).
- [ ] State the practical and ethical questions to ask when designing a study, and the role of an IRB ([[COGS 14A Lecture 08 Slides.pdf#page=31|S31]]).
- [ ] Explain what a pilot study is and why it comes first ([[COGS 14A Lecture 08 Slides.pdf#page=32|S32]]).
- [ ] Distinguish ecological validity from external validity ([[COGS 14A Lecture 08 Slides.pdf#page=33|S33]]).
