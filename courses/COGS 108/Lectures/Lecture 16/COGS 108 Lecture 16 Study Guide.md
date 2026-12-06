# COGS 108 Lecture 16: P-Hacking and Reproducibility

## What this lecture is about

How to be wrong II is a tour of three places where an analysis goes wrong: bad tools, bad scientific method and bad brains ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=1|S1]], [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=2|S2]], [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=3|S3]], [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=16|S16]]). Spreadsheets and machine-learning shortcuts break results from the tool side. Deciding on a hypothesis after seeing the data, and hiding non-significant results, break them from the method side. Human cognitive biases are the third source. Countermeasures are given for method errors and biases.

## Errors from bad tools

### Spreadsheets

Spreadsheet errors reach the news at a steady rate. The European Spreadsheet Risks Interest Group (EuSPRIG) keeps a collection of "horror stories" ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=10|S10]]). One entry, dated 08 October 2020, is titled Data not controlled, 16000 UK Covid-19 test results lost for a week ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=10|S10]]). Its logic runs like this:

1. Labs sent their test results as text-based CSV files ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=10|S10]]).
2. Public Health England pulled the data into Excel templates built on an old file format, XLS ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=10|S10]]).
3. Each XLS template could hold only about 65,000 rows, not the million-plus rows Excel can actually handle ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=10|S10]]).
4. Each test result took several rows, so a template filled at about 1,400 cases and later cases were left off ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=10|S10]]).
5. Result: nearly 16,000 coronavirus cases went unreported and the contact-tracing process was delayed ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=10|S10]]).

> [!figure] Screenshot: EuSPRIG "Horror Stories" web page
> A web page of news stories about spreadsheet mistakes, with an entry listing identifier, title, source, release date, risk and discrepancy for the lost Covid-19 test results. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=10|S10]])

Excel can also change your data by misreading it. Scientists renamed human genes so that Excel would stop misreading the names as dates ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=11|S11]]).

> [!figure] Screenshot: The Verge headline on gene names and Excel
> The headline reads: Scientists rename human genes to stop Microsoft Excel from misreading them as dates, dated Aug 6, 2020. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=11|S11]])

Using Excel exactly as intended is no safer. A study of Enron's spreadsheets examined 15k spreadsheets, 97M cells and 20M formulas, and found that 24% of the spreadsheets with formulas had errors ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=12|S12]]). The error counts by type are:

| Error type | Spreadsheets | Formulas | Unique Ones |
| --- | --- | --- | --- |
| #DIV/0! | 580 | 76,656 | 4,779 |
| #N/A | 635 | 948,194 | 6,842 |
| #NAME? | 297 | 33,9365 | 29,422 |
| #NUM! | 52 | 4,087 | 178 |
| #REF! | 931 | 18,3014 | 6824 |
| #VALUE! | 423 | 11,1024 | 1751 |
| Total | 2,205 | 1,662,340 | 49,796 |

Table: [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=12\|S12]]. Three entries in the Formulas column (33,9365; 18,3014; 11,1024) do not match the printed Total and are not explained.

### Moving to code (and a warning)

A meme on the next slide rejects Excel in favor of machine-learning tools ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=13|S13]]). The very next topic is that those tools make their own mistakes.

> [!figure] Meme: Excel rejected, machine-learning tools approved
> A two-panel disapprove/approve meme: the top panel (disapproval) sits beside the Excel logo, the bottom panel (approval) beside two software logos and a picture of a robot in front of equations. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=13|S13]])

### Machine learning loves the shortcut

A deep neural network (DNN) trained for a task will often succeed by using something other than what you intended. "ML loves the shortcut" ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=14|S14]]). Four examples:

| **Task for DNN** | Caption image | Recognise object | Recognise pneumonia | Answer question |
| --- | --- | --- | --- | --- |
| **Problem** | Describes green hillside as grazing sheep | Hallucinates teapot if certain patterns are present | Fails on scans from new hospitals | Changes answer if irrelevant information is added |
| **Shortcut** | Uses background to recognise primary object | Uses features irrecognisable to humans | Looks at hospital token, not lung | Only looks at last sentence and ignores context |

Table copied from [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=14\|S14]].

The common thread is learning the irrelevant ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=14|S14]]). One failure is on scans from new hospitals ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=14|S14]]).

A second diagram sorts the ways human and DNN categories disagree. The top band is labelled i.i.d. and the bottom band o.o.d. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=15|S15]]).

| Direction | Variation | Reference printed on slide |
| --- | --- | --- |
| Same category for humans but not for DNNs (intended generalisation) | domain shift | e.g. Wang '18 |
| | adversarial examples | Szegedy '13 |
| | distortions | e.g. Dodge '19 |
| | pose | Alcorn '19 |
| | texture | Geirhos '19 |
| | background | Beery '18 |
| Same category for DNNs but not for humans (unintended generalisation) | excessive invariance | Jacobsen '19 |
| | fooling images | Nguyen '15 |
| | natural adversarials | Hendrycks '19 |
| | texturised images | Brendel '19 |

Table built from [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=15\|S15]]. Each variation is drawn as a pair of images, an i.i.d. example above an o.o.d. example, with no explanatory text.

## Errors from bad scientific method

### The Texas Sharpshooter

The Texas Sharpshooter fallacy is "a lack of a specific hypothesis prior to the gathering of data, or the formulation of a hypothesis only after data have already been gathered and examined" ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=3|S3]]). The cartoon makes it concrete: the shooter fires first, then paints the target around wherever the bullets landed ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=3|S3]]).

> [!figure] Cartoon: the Texas Sharpshooter
> Two panels. In the first, a cowboy fires at a board and the shots land scattered. In the second, he paints a bullseye around the cluster of holes. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=3|S3]])

> [!warning] Common confusion
> A hypothesis written down after you have looked at the data is not a test of anything. The data were already shaped by what you saw, so a significant result proves much less than it seems to.

### Avoiding HARKing

"Avoiding HARKing" ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=4|S4]]) is the remedy for the fallacy above. The acronym is never spelled out. Not explained in lecture. The fixes are:

- Best possible: do exploratory data analysis (EDA) on a separate dataset from the one you use for null-hypothesis significance testing (NHST) ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=4|S4]]).
- Build up knowledge across multiple studies that do the same thing ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=4|S4]]).
- In many data-science settings neither is possible, so say plainly that p-values are suggestive, not definitive ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=4|S4]]).

### Preregistration, open data and negative results

A cartoon under the preregistration heading shows two office workers at a filing cabinet, captioned: and this is where we put the non-significant results. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=5|S5]]) Its subtitle is the phrase "Data available upon reasonable request" ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=5|S5]]).

> [!figure] Cartoon: the filing cabinet for non-significant results
> Two colleagues stand at an open file cabinet with the caption: and this is where we put the non-significant results. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=5|S5]])

> [!figure] Histogram: z-values from Medline, with the p>0.05 zone marked
> Figure 1 of the source is captioned: The distribution of more than one million z-values from Medline (1976-2019). Red vertical lines mark the central region labelled p>0.05. The histogram has two tall peaks outside those lines and a shallow plateau between them; the shape is not interpreted in words. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=6|S6]])

> [!figure] Histogram with red marks beside a diagram of a plane with red dots
> The same Medline histogram appears again, now with red marks on it, next to an outline of an aeroplane covered in red dots. The pairing is not explained. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=7|S7]])

The histogram's lesson is never put into words. Not explained in lecture.

How science should work, in outline ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=8|S8]]):

```mermaid
flowchart TD
    A["How science should work"] --> B["Pre-registration"]
    A --> C["Reproducibility"]
    B --> B1["Decide what and how you will analyze in advance"]
    B --> B2["Publish the pre-registration"]
    C --> C1["Open data!!!"]
    C --> C2["Open source"]
    C --> C3["Containerized software"]
```

([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=8|S8]])

> [!definition] Pre-registration
> Deciding what and how you will analyze in advance, and publishing that plan ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=8|S8]]).

> [!definition] Reproducibility
> Open data, open source and containerized software ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=8|S8]]).

## Errors from bad brains

The section's framing: errors "because nobody ever gave you an owner's manual for being a human" ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=16|S16]]).

> [!figure] Photo: a human brain
> A side view of a brain, used as the section's title image. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=16|S16]])

> [!figure] Two perception images: an illusory triangle and a blotchy black-and-white dog
> The left image is three black discs with wedges cut out, plus three open angle marks, that together suggest a white triangle. The right image is a high-contrast scene of irregular black and white patches. No text accompanies it. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=17|S17]])

> [!figure] Diagram: the Cognitive Bias Codex
> A ring of bias names grouped into four headed clusters, each with sub-statements. The headings are What Should We Remember?, Too Much Information, Not Enough Meaning and Need To Act Fast. Credit line: designhacks.co, categorization by Buster Benson, algorithmic design by John Manoogian III (JM3), data by Wikipedia. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=18|S18]])

Four in-class exercises appear, with a bias slide after each in slide order. The exercises themselves are QR codes ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=19|S19]], [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=20|S20]], [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=22|S22]], [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=27|S27]]) and one rule-finding puzzle ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=29|S29]]). The QR codes are not readable here, so the exercise content is not in the materials.

### Anchoring bias

Exercise 1A went to the left side of the room and Exercise 1B to the right ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=19|S19]], [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=20|S20]]). The next slide, in slide order, covers anchoring.

> [!definition] Anchoring bias
> The tendency for decision makers to start their decision process from a specific point of reference and subsequently make insufficient adjustments from the anchored point ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=21|S21]]).

Ways to reduce it ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=21|S21]]):

- Document the rationale for a decision.
- Learn to anticipate and correct the bias.
- Develop your own expectations through experience.

### Overconfidence bias

After Exercise 2 ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=22|S22]]) comes a bicycle drawing, labelled with Frame, Pedals and Chain ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=23|S23]]), and four more bicycle drawings ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=24|S24]]).

> [!figure] Drawing: a bicycle with Frame, Pedals and Chain labelled
> A simple hand-drawn bicycle with a seat, handlebars and two wheels. A legend on the right shows the line style used for the frame, the pedals and the chain. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=23|S23]])

> [!figure] Drawings: four more hand-drawn bicycles
> Four sketches, each with different parts drawn or misplaced (for example the frame, the chain and the pedals sit in different places). No caption is given. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=24|S24]])

> [!definition] Overconfidence bias
> The tendency for decision makers to overestimate their own abilities ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=25|S25]]).

Overconfidence comes in two types: overplacement and illusion of explanatory depth ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=25|S25]]). Neither term is defined. Not explained in lecture.

The events listed as "related or triggered by bias/overconfidence and a failing (safety) culture", taken from Wikipedia ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=25|S25]]):

- Chernobyl disaster
- Sinking of the Titanic
- Space Shuttle Challenger disaster
- Space Shuttle Columbia disaster
- Deepwater Horizon oil spill
- Titan submersible implosion

### Availability bias

Exercise 3 uses a list of 21 names ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=26|S26]], [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=27|S27]]), and the bias is defined next.

> [!definition] Availability bias
> The tendency for decision makers to consider information that is easily retrievable from memory as being more likely, more relevant, and more important for a judgment ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=28|S28]]).

> [!warning] Common confusion
> Availability bias makes us mistake the ease of recall for true frequency ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=28|S28]]). More generally, "memory is weird and wonky" ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=28|S28]]). Something coming to mind quickly is not evidence that it happens often.

Disasters caused in part by availability bias ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=28|S28]]):

- **The "Jaws" effect.** After the release of the movie Jaws in 1975, fear of shark attacks skyrocketed and led to unnecessary, widespread shark hunts. People worry about shark attack, yet drowning is a far more likely danger at the beach.
- **Terrorism overestimation.** After a high-profile, televised terrorist attack, people overestimate the likelihood of another one, because intense media coverage makes the event readily available in their minds, for example the post-9/11 dip in air travel.
- **Rare disease fear,** and some forms of vaccine hesitancy or avoidance.

### Confirmation bias

Exercise 4 is titled Figure out the rule and shows a row of three green squares above a row of three squares marked ? ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=29|S29]]). The hidden rule and the intended answer are not given. Not explained in lecture.

> [!figure] Cartoon: "time to do my own research on the real truth"
> Three panels. A person says they will do their own research, the search results show the first link, which agrees with what you already believe, and the person delights in finding a "jackpot". ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=30|S30]])

> [!figure] Venn diagram: objective facts, what confirms your beliefs, and what you see
> Two overlapping circles, Objective Facts and What confirms your beliefs. The overlap is labelled What you see. ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=31|S31]])

The case study is Iran Air Flight 665 in 1988, where confirmation bias contributed to a major disaster ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=32|S32]]):

- A scheduled short-hop commercial flight across the gulf, during active hostilities in the Iran-Iraq war ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=32|S32]]).
- One year before, an Iranian airplane had sunk USS Stark, and USS Vincennes had already engaged gunboats that day ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=32|S32]]).
- Radar saw the airliner at takeoff. It was thought to be an attack because a technical glitch briefly confused the aircraft's ID with that of an Iranian F-14 ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=32|S32]]).
- There were 7 minutes from radar detection to launch of the SAM, with lots of time to figure it out and lots of evidence against it being an F-14 ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=32|S32]]).
- 290 people were killed ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=32|S32]]).

## Where biases come from, and what to do

Kahneman and Tversky's "Thinking Fast and Slow" is listed under One origin of biases ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=33|S33]]):

| | System 1 | System 2 |
| --- | --- | --- |
| Description | Fast, effortless, feels involuntary | Slower, effort + attention, feels like agency |

Table from [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=33\|S33]].

> [!warning] Common confusion
> System 1 and System 2 are "not real brain systems or regions!" ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=33|S33]]). There are evolutionary needs for both, so biases and illusions are often adaptive ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=33|S33]]).

### How biases can affect analysis

| Bias | Effect on an analysis |
| --- | --- |
| Anchoring bias and confirmation bias | False negatives: reject a truth because it is too far from expected. False positives: accept a wrong result because it matched expected. |
| Illusion of explanatory depth | Confidently wrong, "like ChatGPT is sometimes" |
| Availability bias | Decisions based on familiar results, so novel (correct) ones matter less |

Table from [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=34\|S34]].

### Fighting biases

- Instruction, feedback and practice ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=35|S35]]).
- Learn how to test your hypotheses ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=35|S35]]).
- Develop the habit of questioning yourself and your ideas aggressively ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=35|S35]]).
- Justification of judgements and accountability ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=35|S35]]).
- Procedures that force you into questioning the basis of the decision ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=35|S35]]).
- Involve others, if they are independent thinkers (beware groupthink!) ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=35|S35]]).

## Know for the exam

- [ ] Explain, with the Covid-19 test-results case, how a spreadsheet's hidden limits (XLS format, about 65,000 rows) can lose data ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=10|S10]]).
- [ ] State the Enron spreadsheet finding: 24% of spreadsheets with formulas had errors ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=12|S12]]).
- [ ] Describe the shortcut problem for DNNs using the four examples in the table: green hillside as sheep, teapot hallucination, hospital token, last-sentence answers ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=14|S14]]).
- [ ] Define the Texas Sharpshooter fallacy ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=3|S3]]).
- [ ] List the ways to avoid HARKing and the rule that p-values are "suggestive not definitive" ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=4|S4]]).
- [ ] Define pre-registration and reproducibility and list what each requires ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=8|S8]]).
- [ ] Define anchoring, overconfidence and availability bias; give the techniques for anchoring, the examples for overconfidence and availability, and the Iran Air case for confirmation bias ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=21|S21]], [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=25|S25]], [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=28|S28]], [[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=30|S30]]).
- [ ] Describe the Iran Air Flight 665 example as a confirmation-bias case ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=32|S32]]).
- [ ] Distinguish System 1 from System 2 and say what they are not ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=33|S33]]).
- [ ] Link anchoring and confirmation bias to false negatives and false positives, explanatory depth to confident errors, and availability to decisions based on familiar results ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=34|S34]]).
- [ ] List the strategies for fighting biases ([[COGS 108 Lecture 16 Slides - P-Hacking and Reproducibility.pdf#page=35|S35]]).
