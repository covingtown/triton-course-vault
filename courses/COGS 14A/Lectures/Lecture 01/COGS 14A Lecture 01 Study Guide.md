# COGS 14A Lecture 01: Introduction to Research Methods

## What this lecture is about

Research methods matter because the way you interpret scientific information shapes your opinions on critical issues ([[COGS 14A Lecture 01 Slides.pdf#page=4|S4]]). Scientific research is defined, then traced through how it changed in the early 20th century through the work of Fisher and others ([[COGS 14A Lecture 01 Slides.pdf#page=10|S10]]), and previews what COGS 14A and 14B cover ([[COGS 14A Lecture 01 Slides.pdf#page=13|S13]], [[COGS 14A Lecture 01 Slides.pdf#page=14|S14]]). The second half is course logistics: lectures, sections, grading, assignments, exams, academic integrity and study tips.

## Why research methods matter

Science keeps producing results, such as new antibiotics, personalized gene-editing treatment, and an Alzheimer's drug that reversed symptoms in mice ([[COGS 14A Lecture 01 Slides.pdf#page=3|S3]]). The problem is that many people still misread scientific information.

Education changes how people read it. A Pew Research poll of 9,654 U.S. adults asked whether the coronavirus outbreak was intentionally planned by powerful people. The more education a group had, the less often it called the theory true ([[COGS 14A Lecture 01 Slides.pdf#page=4|S4]]):

| Group | Definitely true (%) | Probably true (%) | NET true (%) | Probably not true (%) | Definitely not true (%) | NET not true (%) |
| --- | --- | --- | --- | --- | --- | --- |
| All U.S. adults | 5 | 20 | 25 | 20 | 16 | 36 |
| HS or less | 12 | 36 | 48 | 25 | 11 | 36 |
| Some college | 7 | 31 | 38 | 28 | 20 | 48 |
| College grad | not printed | 20 | 24 | 34 | 33 | 67 |
| Postgrad | not printed | 12 | 15 | 31 | 47 | 78 |

([[COGS 14A Lecture 01 Slides.pdf#page=4|S4]])

Carl Sagan's warning makes the same point: science is a way of thinking, not only a body of knowledge. A public that cannot question authority or tell what feels good from what is true is open to superstition ([[COGS 14A Lecture 01 Slides.pdf#page=5|S5]]). Bruno Latour adds that if you want people to grasp science, you must show how it is produced ([[COGS 14A Lecture 01 Slides.pdf#page=6|S6]]).

## What scientific research is

> [!definition]
> Scientific research is a prescribed set of activities and way of thinking that tries to objectively explain how some natural phenomenon operates. It yields a body of scientific knowledge ([[COGS 14A Lecture 01 Slides.pdf#page=7|S7]]).

It is defined by the systematic application of prediction, experimentation, observation, measurement, evaluation, and communication ([[COGS 14A Lecture 01 Slides.pdf#page=11|S11]]). "Systematic" is the key word. The steps run as a cycle ([[COGS 14A Lecture 01 Slides.pdf#page=11|S11]]):

```mermaid
flowchart TD
    A[Identify a topic] --> B[Scientific question]
    B --> C[Learn about the topic]
    C --> D[Form a hypothesis]
    D --> E[Design the study]
    E --> F["Collect data / Measurements"]
    F --> G["Analyze data (Statistical analysis)"]
    G --> H[Interpret results]
    H --> I[Communicate results]
    I --> A
```

([[COGS 14A Lecture 01 Slides.pdf#page=11|S11]])

The same approach serves two kinds of research ([[COGS 14A Lecture 01 Slides.pdf#page=7|S7]]):

- **Basic research** (fundamental or "pure") aims to expand knowledge.
- **Applied research** attempts to solve specific, practical problems.

> [!warning] Common confusion
> Basic research is not "simple" research, and it is not research meant to prove a single fact. It expands our knowledge of the physical world without regard to immediate use ([[COGS 14A Lecture 01 Slides.pdf#page=23|S23]]). Solving a practical problem is the mark of applied research ([[COGS 14A Lecture 01 Slides.pdf#page=7|S7]]).

## A Lady Tasting Tea

At a 1920s tea party, a woman said she could tell whether tea or milk had been added to the cup first. The question was whether anyone can tell the difference between tea added to milk and milk added to tea. Some mathematicians, including R. A. Fisher, were present, and the open question is how you would go about solving the problem ([[COGS 14A Lecture 01 Slides.pdf#page=8|S8]]).

Fisher, a mathematician and geneticist, ran the experiment. It stressed randomization and probability in experimentation ([[COGS 14A Lecture 01 Slides.pdf#page=9|S9]]). He also worked on maximizing crop yields and developed experimental designs with statistical tests that evaluate the variability expected by chance. Those tests became the basis for modern regression analysis and analysis of variance (ANOVA) ([[COGS 14A Lecture 01 Slides.pdf#page=9|S9]]). His books were *Statistical Methods for Research Workers* (1925) and *The Design of Experiments* (1935) ([[COGS 14A Lecture 01 Slides.pdf#page=9|S9]]).

## A scientific revolution

Early in the 20th century, research changed radically ([[COGS 14A Lecture 01 Slides.pdf#page=10|S10]]):

- The certainty of the "clockwork universe" was lost. Newtonian physics was questioned, and new instruments could not eliminate measurement error. ([[COGS 14A Lecture 01 Slides.pdf#page=10|S10]])
- Science put more weight on what is probable than on what is certain. ([[COGS 14A Lecture 01 Slides.pdf#page=10|S10]])
- Practice became more systematic and transparent, so methods and results were open to everyone. ([[COGS 14A Lecture 01 Slides.pdf#page=10|S10]])
- This democratized science: anyone with training could do it. Fisher's work and that of others helped set the new methods. ([[COGS 14A Lecture 01 Slides.pdf#page=10|S10]])

## The point

Precise, reliable research applies in any domain: agriculture, economics, medicine, marketing, product design, sports, politics and cognitive science ([[COGS 14A Lecture 01 Slides.pdf#page=12|S12]]). Effective research begins with good observations and clear, testable predictions (hypotheses). It continues with controlled experimentation and analysis, reporting both successes and failures ([[COGS 14A Lecture 01 Slides.pdf#page=12|S12]]).

## 14A versus 14B

The sequence splits in two. COGS 14A, Introductions to Research Methods, aims to ([[COGS 14A Lecture 01 Slides.pdf#page=13|S13]]):

- understand how to apply the scientific method,
- determine how to formulate competing scientific hypotheses,
- identify possible experimental confounds and strategies for minimizing them,
- compare experimental and observational studies and when each should be used,
- know when between- versus within-group comparisons are appropriate,
- recognize the ethical considerations in research projects.

COGS 14B covers statistical analysis ([[COGS 14A Lecture 01 Slides.pdf#page=14|S14]]):

- learn statistical tools that make sense of variability in different types of data,
- use descriptive statistics to summarize and display data,
- use inferential statistics to generalize from small samples to unknown population parameters,
- decide when and how to use different analyses (for example t-tests and ANOVAs).

## Specific goals for 14A

By the end of the course you should be able to ([[COGS 14A Lecture 01 Slides.pdf#page=15|S15]]):

- understand and express how science works,
- read a typical journal article and basically understand the logic of its experimental design and whether the hypothesis was supported, ([[COGS 14A Lecture 01 Slides.pdf#page=15|S15]])
- construct a simple experiment on your own,
- understand scientific data as the media and popular science represent it, debunking when necessary ("the voice of reason"), ([[COGS 14A Lecture 01 Slides.pdf#page=15|S15]])
- add a resume line: experience with experimental design and analysis.

## Course organization

The course proceeds through five areas: resources, sections, grading, assignments, exams ([[COGS 14A Lecture 01 Slides.pdf#page=16|S16]]).

### Resources

- **Canvas** holds the course materials. A schedule of readings and topics (subject to change) is in the Course Information module, weekly assignments are posted as quizzes, and lecture slides are posted in advance. A brief required survey records "commencement of academic activity" (a financial-aid requirement) ([[COGS 14A Lecture 01 Slides.pdf#page=18|S18]]).
- **Recordings** are available in the Media Gallery on Canvas, usually the same day before midnight ([[COGS 14A Lecture 01 Slides.pdf#page=18|S18]]).
- **Contact:** the instructor and three section leaders hold office hours, and the instructor is usually available right after lecture ([[COGS 14A Lecture 01 Slides.pdf#page=17|S17]]).
- **Textbook:** *Research Methods in Psychology*, 4th ed., by Wendy Schweigert, is recommended, not strictly required. It is an ebook in Canvas, and the access is opt-out, so you are charged if you do nothing ([[COGS 14A Lecture 01 Slides.pdf#page=26|S26]]).

### Lectures and participation

Lectures introduce and review topics, and they are the basis for the exams ([[COGS 14A Lecture 01 Slides.pdf#page=19|S19]]). Participation may count as 10% of your final grade. It is scored through Canvas quizzes available only during lecture, using a code you must not share outside the classroom. Accuracy does not affect the score, only participation ([[COGS 14A Lecture 01 Slides.pdf#page=19|S19]]).

> [!example] Worked example
> You can miss 6 lectures without penalty, for any reason, with no excused or unexcused absences. Missing 7 lectures gives a participation score of 19/20 = 95% ([[COGS 14A Lecture 01 Slides.pdf#page=19|S19]]).

**No-fault participation.** If you feel certain that participation will not help you learn, you are not required to attend. If the participation score does not help your final grade, the 10% goes to your exams as 3%, 3% and 4%. You do not need to do anything; the grade is calculated with and without participation and you get the higher total ([[COGS 14A Lecture 01 Slides.pdf#page=19|S19]]).

### Why participation earns so much credit

Grades, leaving out the 10% for participation, are positively correlated with attendance. Spacing your learning is known to improve understanding and retention, and participating in lecture locks in study time and gives you repetitions with the material ([[COGS 14A Lecture 01 Slides.pdf#page=20|S20]]).

> [!figure] Scatterplot: lectures attended against final grade
> Number of lectures attended (0 to 25) is on the horizontal axis and final grade (0% to 100%) on the vertical axis, with a fitted line labeled R² = 0.1413. ([[COGS 14A Lecture 01 Slides.pdf#page=20|S20]])

The next question is whether students who have already taken a similar class benefit too. A second plot splits students into three groups by statistics experience: no experience, AP Stats, and College Stats ([[COGS 14A Lecture 01 Slides.pdf#page=21|S21]]).

> [!figure] Scatterplot: attendance and final grade by statistics experience
> The same axes as before, with separate dots and fitted lines for no experience, AP experience and college experience. The labeled values are R² = 0.1685, R² = 0.1446 and R² = 0.1119. Which value belongs to which group is not labeled. ([[COGS 14A Lecture 01 Slides.pdf#page=21|S21]])

The point of the plot is that attendance predicts grades across experience levels ([[COGS 14A Lecture 01 Slides.pdf#page=21|S21]]).

### Discussion sections

Sections clarify concepts, work on exercises and answer questions not resolved during lecture. Some assignments are done in section and announced. You may switch sections only if there is space, so choose one and stick with it. Attending 6 of the 10 weeks earns 2% extra credit, and you must attend at least half of the period to count ([[COGS 14A Lecture 01 Slides.pdf#page=24|S24]]).

### Grading

You get the higher of the two scores ([[COGS 14A Lecture 01 Slides.pdf#page=25|S25]]):

| Grade element | With participation | Without participation |
| --- | --- | --- |
| Lecture participation | 10% | 0% |
| Quizzes and Assignments | 15% | 15% |
| Midterm 1 | 25% | 28% |
| Midterm 2 | 25% | 28% |
| Final Exam | 25% | 29% |

([[COGS 14A Lecture 01 Slides.pdf#page=25|S25]])

Extra credit is 2% maximum: 2% for section attendance (6 weeks) or 3 SONA credits ([[COGS 14A Lecture 01 Slides.pdf#page=25|S25]]).

### Assignments and quizzes

- Quizzes are released on Canvas. You get three attempts and the highest score is recorded ([[COGS 14A Lecture 01 Slides.pdf#page=27|S27]]).
- They are due before midnight on the day listed in the schedule, and before the exam if an exam falls that day ([[COGS 14A Lecture 01 Slides.pdf#page=27|S27]]).
- They are timed as practice for the exams, which makes them very good practice ([[COGS 14A Lecture 01 Slides.pdf#page=27|S27]]).
- Use only class resources (slides, lectures, your notes and the textbook). Outside websites, search engines, writing aides and any GenAI are not allowed on graded work, and you may not copy and paste from or into assignments ([[COGS 14A Lecture 01 Slides.pdf#page=27|S27]]).

### Exams

- Exams are based on lecture content and are given in person during class time ([[COGS 14A Lecture 01 Slides.pdf#page=28|S28]]).
- The final is cumulative because of the nature of the material, but emphasizes the later material ([[COGS 14A Lecture 01 Slides.pdf#page=28|S28]]).
- Questions are multiple choice, fill-in and short answer, a mix of conceptual and applied problems ([[COGS 14A Lecture 01 Slides.pdf#page=28|S28]]).

### Academic integrity and GenAI

The following count as violations ([[COGS 14A Lecture 01 Slides.pdf#page=29|S29]]):

1. Presenting somebody else's work as your own, even if modified.
2. Accepting help to gain unearned credit on any course element, including unauthorized outside resources such as generative AI. ([[COGS 14A Lecture 01 Slides.pdf#page=29|S29]])
3. Falsifying data in any way, that is, making things up.
4. Using deception to extend a deadline or gain some other advantage.
5. Helping other people to do any of these.

The list is incomplete, and suspected violations must be reported to the AIO ([[COGS 14A Lecture 01 Slides.pdf#page=29|S29]]).

The goal of using GenAI is to get an "acceptable" answer in the shortest time possible. That may be okay at times, but the question is what a student's goal is ([[COGS 14A Lecture 01 Slides.pdf#page=30|S30]]). A student's goal differs: to gain four skills and apply them in novel situations, which lets you innovate and solve new problems ([[COGS 14A Lecture 01 Slides.pdf#page=31|S31]]).

```mermaid
flowchart LR
    ST[Student]
    P[Problem] --> D[Domain knowledge]
    P --> C[Critical thinking]
    P --> I[Intellectual stamina]
    P --> M[Metacognition]
    D --> S[Solutions]
    C --> S
    I --> S
    M --> S
```

([[COGS 14A Lecture 01 Slides.pdf#page=31|S31]])

### Study tips and support

Study tips: don't fall behind, check exam and due dates for all your classes in advance, treat lecture and section as your locked-in study times, space your studying, ask right away when you don't understand, and use office hours for one-on-one discussion ([[COGS 14A Lecture 01 Slides.pdf#page=32|S32]]).

Support: Canvas holds the course materials and should be checked often. An advisor or college Dean of Student Affairs can help with managing everything. CAPS (Counseling and Psychological Services) is available for talking to someone, and students facing housing, food or other basic-needs problems are encouraged to contact the campus basic-needs resources listed in the course materials ([[COGS 14A Lecture 01 Slides.pdf#page=33|S33]]).

For next time: read chapter 1 and the course documents on Canvas ([[COGS 14A Lecture 01 Slides.pdf#page=34|S34]]).

## Know for the exam

- [ ] Understand and express how science works; read a journal article and follow the logic of its design; construct a simple experiment; understand scientific data in the media ([[COGS 14A Lecture 01 Slides.pdf#page=15|S15]]).
- [ ] Define scientific research and list its six systematic components ([[COGS 14A Lecture 01 Slides.pdf#page=11|S11]]).
- [ ] Put the steps in scientific research in order, from identifying a topic to communicating results ([[COGS 14A Lecture 01 Slides.pdf#page=11|S11]]).
- [ ] Distinguish basic from applied research ([[COGS 14A Lecture 01 Slides.pdf#page=7|S7]], [[COGS 14A Lecture 01 Slides.pdf#page=23|S23]]).
- [ ] Describe the Lady Tasting Tea problem and Fisher's contribution: randomization, probability, designs and tests that became the basis of regression and ANOVA ([[COGS 14A Lecture 01 Slides.pdf#page=9|S9]]).
- [ ] Describe how early 20th-century research changed ([[COGS 14A Lecture 01 Slides.pdf#page=10|S10]]).
- [ ] State the 14A goals: scientific method, competing hypotheses, confounds, experimental vs. observational, between vs. within groups, ethics ([[COGS 14A Lecture 01 Slides.pdf#page=13|S13]]).
- [ ] Know the exam format: in person during class, multiple choice, fill-in and short answer, cumulative final emphasizing later material ([[COGS 14A Lecture 01 Slides.pdf#page=28|S28]]).
- [ ] Know the grading weights and the higher-of-two rule ([[COGS 14A Lecture 01 Slides.pdf#page=25|S25]]).
