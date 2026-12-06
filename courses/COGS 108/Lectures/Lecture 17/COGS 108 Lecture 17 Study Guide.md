# COGS 108 Lecture 17: Communication and Errors; Final Projects and Challenger Case

## What this lecture is about

A decision under risk is paired here with the ways data science goes wrong in practice. First comes what the final project requires ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=1|S2.1]]). It then works through the Shoemaker Racing case, where a team must decide whether to race on a morning when the temperature sign reads 39°F, using payoffs and a decision tree ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=9|S2.9]], [[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=13|S2.13]]). Low temperature at launch (26°F) caused the Space Shuttle Challenger failure ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=4|S1.4]]). Next come errors of communication (bad charts, bad slides), ethical errors (biased algorithms) and the problems of AI ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=5|S1.5]], [[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=16|S1.16]], [[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=27|S1.27]]). It closes with broader advice on how to be more right and less wrong ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=33|S1.33]]).

## The final project

The final project has three graded pieces ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=1|S2.1]]).

| Piece | Weight | Who | What it needs |
| --- | --- | --- | --- |
| Report | 15% of grade | Group | Copy and paste from the proposal and checkpoints, then update. Add an Overview, an Analysis (with "strong" data visualizations) and a Conclusion & Discussion. You also choose whether you give permission to make it public. ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=1\|S2.1]]) |
| Video | 3% of grade | Group | 3-5 minutes, posted so it is publicly visible (Google Drive, Dropbox, TikTok, YouTube, whatever), with the link right after the title of the final project notebook. Everyone should participate; not everyone has to be in the video. ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=1\|S2.1]]) |
| Team Evaluation Survey | 1% of grade | Individual | Tells the staff who contributed and who did not, and this affects individual grades. It also includes questions for the pedagogical experiment on group dynamics. ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=1\|S2.1]]) |

A report is not a data dump: it is a report, not a vomiting of data. Write it in the diamond structure of technical reports. Dead ends, massive codebases and irrelevant explorations do not belong in it; put them in a separate file that the report references. Edit for correctness and conciseness at the end ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=1|S2.1]]).

Week 10 and finals week offer extra credit ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=2|S2.2]]):

| Extra credit | Condition |
| --- | --- |
| 0.5% | Fill out all 7 group progress surveys |
| 0.5% | More than 75% of the class fills out the teaching evaluations (SET, used to be CAPE), each completed before 8AM on the Saturday after Week 10, no exceptions. This happens only half the time. ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=2\|S2.2]]) |
| 0.25% | Post-course survey |

([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=2\|S2.2]])

## Shoemaker Racing: race or no?

### The situation

Jeff Shoemaker has to decide whether the team runs the Sonoma race, and only has another hour to decide ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=9|S2.9]]). The race matters because of prize money and TV exposure, and the team's first season has been hard ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=4|S2.4]]). The team's car has failed 7 times in 24 outings, and no one can figure out why ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=4|S2.4]]). The record is good otherwise: top five in twelve of the fifteen races it completed ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=8|S2.8]]). Michelin will sponsor the Sonoma race for \$200,000, and it is considering a \$5 million a year contract if the car finishes in the top five ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=8|S2.8]]).

The stakes are lopsided. If the team withdraws, it gets back half the \$75,000 entry fee, loses Michelin and must repay \$125,000 of Michelin's money ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=9|S2.9]]). If it runs and loses another engine on live TV, it loses the Michelin sponsorship and for sure its \$2.5 million oil contract ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=9|S2.9]]). The thermometer across the street reads 39°F at 9:23 AM ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=9|S2.9]]).

### The money

Before the decision, the team's present finances are ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=10|S2.10]]):

| Item | Amount |
| --- | --- |
| At end of Auto Club race | -\$287,500 |
| Michelin sponsorship | +\$200,000 |
| Sonoma entry fee | -\$75,000 |
| Total | -\$162,500 |

Each outcome has a payoff ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=11|S2.11]]):

| Outcome | Components (dollars) | Payoff (dollars) |
| --- | --- | --- |
| Finish in the money | +5,000,000 Michelin contract | +5,000,000 |
| Do not finish (blown engine) | -2,500,000 oil sponsorship; -100,000 replacing engine | -2,600,000 |
| Finish out of the money (< 5th) | none | +0 |
| Do not finish (other reason) | none | +0 [[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=13\|S2.13]] |
| Withdraw | +37,500 entry-fee reimbursement; -125,000 repay Michelin | -87,500 |

([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=11\|S2.11]])

### The probabilities come from the season's record

The season's record turns into probabilities for each branch ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=12|S2.12]]):

| Racing record | Count | Share |
| --- | --- | --- |
| Races entered | 24 | |
| Finished | 15 | |
| Not finished | 9 | |
| Finished in Top 5 | 12 | 50% |
| Finished, not in Top 5 | 3 | 12.5% |
| Not finished, blown engine | 7 | 29.2% |
| Not finished, other reasons | 2 | 8.3% |

([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=12\|S2.12]])

### The decision tree

The tree has one decision (race or don't race) and one chance node ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=13|S2.13]]).

```mermaid
flowchart LR
    D["Decision"] -->|Race| C(("Chance"))
    D -->|"Don't Race"| W["Withdraw: -87,500 (EV = -87,500)"]
    C --> A1["Finish, top 5: $5,000,000"]
    C --> A2["Finish, out of money: $0"]
    C --> A3["Blown engine: -$2,600,000"]
    C --> A4["Not finish, other: $0"]
```

Don't Race has EV = -87,500, the same as the Withdraw payoff ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=13|S2.13]]).


### The temperature argument

Antonio, the engine mechanic, guesses the failures are related to ambient air temperature: when it is cold, the head and block expand at different rates and damage the head gasket ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=5|S2.5]]). Tom, the chief mechanic, has data and says temperature is not the issue, because the 10 gasket failures occurred over the entire temperature range ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=5|S2.5]]). Tom's note says the team ran 24 races with temperatures at race time from 53 to 82 degrees and found no correlation ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=6|S2.6]]).

> [!figure] Scatterplot: gasket breaks per race against temperature, failures only
> Each red triangle is a race with head-gasket breaks: temperature on the horizontal axis (50 to 80 degrees Fahrenheit), breaks in the head gasket during each race on the vertical axis (0 to 4). No point sits at 0 breaks. ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=6|S2.6]])

> [!figure] Scatterplot: temperature and races with no gasket failure
> Green circles, with number of races on the vertical axis (0 to 4) and ambient temperature on the horizontal axis (65 to 85 degrees Fahrenheit). ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=7|S2.7]])

> [!figure] Scatterplot: temperature and all races
> The two plots combined, with failure races as red triangles and no-failure races as green circles on the same axes, breaks per race against temperature (45 to 85°F). A vertical line near 65°F separates them: to its left (the arrow points left) every race has failures, and to its right the failure-free races pile up along 0, with a few failures mixed in. A red X at 0 breaks, left of the axis, is labeled "temperature that morning". ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=18|S2.18]])

> [!warning] Common confusion
> Tom's plot only includes races where gaskets failed ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=6|S2.6]]). The combined plot adds the races with no failure ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=7|S2.7]], [[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=18|S2.18]]).

## Space Shuttle Challenger

The Challenger (January 28, 1986) suffered a failure of the SRB o-rings 73 seconds into the 25th shuttle flight. The cause was low temperature at launch (26°F) ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=4|S1.4]]). Seven crew members died, with an estimated \$3.2 billion loss ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=4|S1.4]]).

Reasons that surrounded the launch ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=4|S1.4]]):

- NASA was under severe budget pressure, and the decision makers considered the program's success vital to future congressional support ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=4|S1.4]]).
- The launch was a media event to drum up more support. Prior delays meant it would have to be scrubbed because of other scheduled launches: there were no second chances ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=4|S1.4]]).
- Shuttle launches were widely considered routine and the vehicle safe ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=4|S1.4]]).
- The record of 24 successful launches was a powerful decision context. Engineers were asked to prove a failure was going to occur, not that success was questionable ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=4|S1.4]]).


Edward Tufte's images of the O-ring damage data are reproduced ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=9|S1.9]]).

> [!figure] Charts: O-ring damage against temperature, and the shuttle's field joint
> Top left: the original History of O-Ring Damage in Field Joints tables, with rocket drawings labeled by development or qualification motor number and SRM number, each with its O-ring temperature printed above it. Top right: Tufte's plot of the O-ring damage index for each launch (vertical axis, 0 to 12) against temperature of the field joints at launch (25° to 85°F), with a red curve drawn over it and a black bar at 26° to 29° marking the forecasted temperature range for the Challenger launch. Bottom right: a drawing of the shuttle stack, 185 feet (56.4 meters) tall, with the field joint that leaked marked. ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=9|S1.9]])


## Errors of communication: Columbia and slide decks

The next group of slides is headed "Errors of communication: Teamwork and comm failures" ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=5|S1.5]]).

Foam from the external tank struck the wing at launch, and a crack in the leading edge caused by the impact let superheated gas (3,000°C) penetrate during attempted re-entry ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=11|S1.11]]). Tufte's critique targets a NASA briefing slide from the Columbia investigation ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=12|S1.12]]).

> [!figure] Photo and diagram: Columbia crew and the damage sequence
> A crew portrait on the left; on the right, a two-step diagram. Step 1, launch: foam from the external tank strikes the wing. Step 2, attempted re-entry: a crack in the leading edge caused by the impact lets superheated gas penetrate, and the wing interior melts and disintegrates. ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=11|S1.11]])

The debris that hit the wing was 640x larger than the experimental data used to build the models, and there was no clue what would happen on re-entry ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=13|S1.13]]). Tufte's critique of the PowerPoint slide that reported the result is below ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=12|S1.12]]).

> [!figure] Annotated slide: a PowerPoint slide with Tufte's critique
> A busy slide with a headline claiming that review of test data indicates conservatism for tile penetration, with six levels of nested bullets for 11 phrases, surrounded by Tufte's margin notes. The reassuring headline is undercut by the lowest-level bullet, volume of ramp is 1920cu in vs 3 cu in for test, which means the debris was 1920/3 = 640 times larger than the data used to test the model. Tufte's corrected headline would be that review of test data indicates irrelevance of two models. ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=12|S1.12]])

The headline is a reassuring conclusion, and the fourth-level bullet at the bottom of that briefing slide shows the debris was 640 times larger than the test data ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=12|S1.12]]).

> [!figure] Diagram: Afghanistan stability dynamics
> A dense web of boxes and arrows (a stability dynamics diagram for Afghanistan) with the overlaid caption saying PowerPoint is just as bad as Excel but used by non-tech people too. ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=10|S1.10]])

### How to communicate

Communication follows five steps ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=14|S1.14]]):

```mermaid
flowchart TD
    A["Identify audience & setting"] --> B["Identify key insight, main points of evidence, and assumptions"]
    B --> C["Organize into a story focussed on ⬆"]
    C --> D["Create supporting visualizations"]
    D --> E["Revise to be as precise and concise as possible"]
```

([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=14|S1.14]])

The up-arrow symbol in step 3 is not explained ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=14|S1.14]]).

## Ethical errors

Data science and algorithms raise six kinds of problems: bias, ethics of use, accountability, societal impacts, economic impacts and environmental impacts ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=16|S1.16]]).

### Algorithms can be weapons of math destruction

Don't be a tool for creating WMDs. Algorithms (and data science) implement our biases yet look objective. They can implement those biases at scale, can have huge impacts on people's lives, and are not transparent or accountable to the people being impacted ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=17|S1.17]]).

### Predictive policing as a feedback loop

Predictive policing software maps predicted crime by area and type ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=18|S1.18]]).

> [!figure] Screenshot: predictive policing software
> A map interface (a public demonstration of mapping software) with a "Our Predictions" panel listing Theft, Auto Crime, Burglary, Robbery and Assault, and red boxes over map squares marking where crime is predicted. ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=18|S1.18]])

The data going in is the problem. Blacks are arrested for possession at 4x the rate of whites even though usage rates are the same ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=19|S1.19]]). That sets up a loop ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=19|S1.19]]):

```mermaid
flowchart TD
    A["Data indicating higher crime density"] --> B["Predict higher crime there"]
    B --> C["Over policing minority areas"]
    C --> A
```

More policing produces more arrests, which produces more data showing "higher crime density" in those areas, which sends more policing there. The algorithm's output confirms itself ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=19|S1.19]]).

> [!figure] Map panels: predicted-crime counts in neighborhoods by percent White
> Pairs of neighborhood outlines for Birmingham, Ala., Elgin, Ill., Fresno, Calif., Fort Meyers, Fla., Haverhill, Mass. and Tacoma, Wash.; each red square represents 100 predictions. In each pair, the neighborhood that is mostly non-White (0% to 27% White) is dense with predictions and the one that is mostly White (83% to 100% White) has few or zero ("0 predictions"). The analysis covered more than five million predictions, and neighborhoods with fewer predictions consistently had a higher population of White residents. ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=20|S1.20]])

Timnit Gebru's point is that fairness fixes aim too narrowly: "A lot of times, people are talking about bias in the sense of equalizing performance across groups. They're not thinking about the underlying foundation, whether a task should exist in the first place, who creates it, who will deploy it on which population, who owns the data, and how is it used?" ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=21|S1.21]])

## Problems with AI

### The same problems, scaled up

The same six problems apply to AI: bias, ethics of use, accountability, societal impacts, economic impacts and environmental impacts ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=22|S1.22]]).

**Environmental impact.** Data-center electricity use remained quite flat from 2005 to 2017 thanks to efficiency gains. After AI-specific hardware arrived in 2017, data centers doubled their electricity consumption by 2023, and 4.4% of all the energy in the US now goes toward data centers. The carbon intensity of electricity used by data centers was 48% higher than the US average. By 2028, AI alone could consume as much electricity annually as 22% of all US households ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=24|S1.24]]).

**Economic impact.** A Stanford study of ADP payroll data finding that for professions at risk of being replaced by AI, such as software engineering and customer service, entry-level employment has fallen 13% since 2022. Employment for software developers ages 22 to 25 has fallen by almost 20% since ChatGPT's public release ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=25|S1.25]]). Links are also given to articles on wage discrimination by gig-work algorithms and to Anthropic's labor-market research ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=25|S1.25]]).

**Who owns the stuff?** AI is a powerful engine of economic inequality. There are copyright cases galore about training data: fair use or theft? The business sells a monthly subscription that everyone needs to keep their jobs against stiff competition, and the service actually creates that competition. Instead of lots of jobs, the money (and training data) goes to AI companies ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=26|S1.26]]).

### New problems: interpretability and alignment

Two newer problems are interpretability and alignment ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=27|S1.27]]).

> [!definition]
> **Orthogonality**: greater intelligence does not imply greater alignment to human values. **Instrumental convergence**: all final goals pursued by sufficiently intelligent agents have subgoals in common ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=29|S1.29]]).

Together they mean a (super)intelligent AI may (un)intentionally make decisions misaligned with human values even while pursuing harmless goals ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=29|S1.29]]). The paperclip thought experiment (from Bostrom's *Superintelligence*) illustrates it: an AI that says "I NEED LOTS OF PAPERCLIPS" ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=28|S1.28]]).

> [!figure] Cartoon: Paperclip AI thought experiment
> A book cover (Nick Bostrom, *Superintelligence: Paths, Dangers, Strategies*) beside a cartoon paperclip in a graduation cap saying "I NEED LOTS OF PAPERCLIPS" to a person in a suit. ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=28|S1.28]])

Bostrom's claimed "cognitive superpowers" are what an AI would need to be able to do for world domination, human extinction and other fun activities ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=30|S1.30]]):

| Task | Skillset |
| --- | --- |
| Hacking | Access and manipulate computational resources remotely |
| Technology Research | Develop technology with real-world possibilities |
| Economic Productivity | Perform economically productive activity to acquire resources |
| Strategizing | Achieve distant goals and overcome opposition via planning |
| Social Manipulation | Leverage human and institutional support via persuasion |
| Intelligence Amplification | Bootstrap its own capabilities independently |

([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=30\|S1.30]])

The alignment problem is fighting the law of unintended consequences ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=31|S1.31]]).

### Examples in the news

Recent headlines, each with a one-line gloss ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=32|S1.32]]):

| Headline | Gloss |
| --- | --- |
| Instagram's AI Chatbots Lie About Being Licensed Therapists | LLMs are trained to be polite and not upset users [[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=32\|S1.32]] |
| Most AI Chatbots Easily Tricked Into Giving Dangerous Responses, Study Finds | (same gloss as the row above) [[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=32\|S1.32]] |
| Ghost Students Are Creating an 'Agonizing' Problem For California Colleges | LLMs make it easy to do some kinds of homework  [[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=32\|S1.32]] |
| Zuckerberg's Grand Vision: Most of Your Friends Will Be AI | "Wonder what might go wrong here? Wonder why he wants this?"  [[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=32\|S1.32]] |


## Broader questions: how to be more right and less wrong

How can we be more right and less wrong? ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=33|S1.33]])

- Be aware of our biases; use external review and checks to minimize them ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=33|S1.33]]).
- Think about tools; know their strengths and limitations.
- Worry about process and rigorous methods more than outcomes.
- Social factors influence decision making; good communication and procedures are essential.
- Be a systems-level thinker. Stay curious. Question yourself and your team as much as possible ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=33|S1.33]]).

## Know for the exam

- [ ] Describe the final project deliverables: the report (15%, group), the video (3%, group, 3-5 minutes, publicly visible, linked after the notebook title), and the team evaluation survey (1%, individual) ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=1|S2.1]]).
- [ ] Describe the report's expectations: copy from proposal and checkpoints, add Overview, Analysis and Conclusion & Discussion, use the diamond structure, and leave dead ends in a separate file ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=1|S2.1]]).
- [ ] Compute a payoff for each outcome in the Shoemaker case and read the probabilities off the season record ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=11|S2.11]], [[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=12|S2.12]]).
- [ ] Describe what Tom's failures-only plot shows and what the plots of no-failure races and of all races add ([[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=6|S2.6]], [[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=7|S2.7]], [[COGS 108 Lecture 17 Slides - Final Projects and Challenger Case.pdf#page=18|S2.18]]).
- [ ] State what went wrong in the Challenger decision context: budget pressure, no second chances, routine launches, and engineers asked to prove failure rather than success ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=4|S1.4]]).
- [ ] Explain the Columbia slide: the conservatism headline and the 640x figure at the bottom ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=12|S1.12]], [[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=13|S1.13]]).
- [ ] List the five steps of communication ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=14|S1.14]]).
- [ ] List the six problems of data science and algorithms, and explain why algorithms can be WMDs ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=16|S1.16]], [[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=17|S1.17]]).
- [ ] Draw and explain the predictive-policing feedback loop ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=19|S1.19]]).
- [ ] Define orthogonality and instrumental convergence, and explain the paperclip thought experiment ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=28|S1.28]], [[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=29|S1.29]]).
- [ ] List the broader questions for being more right and less wrong ([[COGS 108 Lecture 17 Slides - Communication and Errors.pdf#page=33|S1.33]]).
