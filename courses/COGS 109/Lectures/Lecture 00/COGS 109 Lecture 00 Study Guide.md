# COGS 109 Lecture 00: Course Intro

## What this lecture is about

This is Lecture 0 of COGS 109, Modeling and Data Analysis, taught by Lucy Lai in Fall 2026 ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=1|S1]]). You meet the teaching team and learn Dr. Lai's teaching philosophy and the class norms ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=4|S4]]). Then comes the map of the course: what it is about, the schedule, the assignments and exams, and how grading works ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=4|S4]]). The assigned reading, ISLP Chapter 1, introduces statistical learning and the notation used throughout ISLP ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=12&selection=6,0,11,1|ISLP p. 1]] %%q: Statistical learning refers to a vast set of tools for understanding data.%%).

## Teaching team and philosophy

- Instructor: Dr. Lai, an Assistant Teaching Professor in Cognitive Science, addressed as Dr. Lai or Prof. Lai. There are three graduate TAs and three undergraduate PLAs ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=5|S5]]).
- Dr. Lai's research interests are models of learning and decision-making, computational psychiatry (OCD, ADHD), and AI and education ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=6|S6]]).
- She has taught for more than 10 years and designs the course from a student's perspective. Things she disliked as a student: cumulative exams, boring monotone professors, pointless assignments, homework unrelated to what was taught, and unfair exams ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=7|S7]]).
- Her premise is that you will probably forget 90% of what you learn in college. What lasts is specialized hands-on skills, domain-general skills (critical thinking, collaborating, oral presentations, using AI tools effectively without replacing your brain) and relationships ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=8|S8]]).

## What COGS 109 is about

The guiding question is: how can we model and analyze data to understand and predict the world around us? ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=10|S10]]) Not explained in lecture: [[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=11|S11]] is only a collage of everyday products (for example Netflix, Amazon, Spotify, Hinge and a stock ticker).

As modelers, you should understand ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=12|S12]]):
- the mechanics behind the models you use and implement in code
- which models to use for what kinds of data
- what makes a model good or useful
- how to interpret a model and communicate what it means

Modeling helps us simplify big data, interpret trends, predict the future and make data-driven decisions ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=12|S12]]).

### Course learning goals ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=13|S13]])

1. Understand key concepts in data analysis and interpretation.
2. Apply fundamental techniques (regression, classification, clustering, dimensionality reduction) to explore and model data sets.
3. Assess the appropriate models and analyses for given data types and research questions.
4. Evaluate model fit, assumptions and limitations, and compare alternative modeling approaches.
5. Integrate statistical and computational methods to analyze a real-world dataset.

### COGS 108 vs. COGS 109 ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=14|S14]])

COGS 109 is now the required core computation course for the Cognitive Science ML + NC specialization, because more theory and depth better prepares students for the 118 series ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=14|S14]]).

| | COGS 108 | COGS 109 |
|---|---|---|
| Focus | More practical, coding-heavy, "data-science-y" | More theory and concepts (when and why to use specific models, interpretation) |
| Scope | Breadth | Depth |
| Coding | Notebooks are more "tutorial"-like | Students work through textbook coding labs on their own time |
| Unique topics | Version control (git), EDA, pandas wrangling, data visualization, geospatial and text analysis | Bias-variance trade-off, resampling, model evaluation, decision tree models, basic neural networks |
| Project | Report in Jupyter Notebook | Oral presentation (slides) + oral exam |

(All cells: [[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=14\|S14]])

### Types of machine learning

Machine learning splits into three types ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=15|S15]]):

| Type | Description | Examples |
|---|---|---|
| Supervised learning | Learning from data to predict or generalize to unseen data; model training with labelled data | Classification, regression |
| Unsupervised learning | Discovering patterns in data; model training with unlabelled data | Clustering |
| Reinforcement learning | Learning from trial-and-error interactions with the environment; **we will not cover** | (agent, environment, action, state, feedback diagram) |

(All cells: [[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=15\|S15]])

> [!definition]
> ISLP draws the same split this way: supervised statistical learning builds a model for predicting or estimating an output from one or more inputs, while in unsupervised learning there are inputs but no supervising output ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=12&selection=30,15,30,75|ISLP p. 1]] %%q: With unsupervised statistical learning, there are inputs but%%).

Each kind of problem has a standard example. Predicting a continuous or quantitative output (wage from age, education and year) is called a regression problem ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=13&selection=228,0,240,13|ISLP p. 2]] %%q: The Wage data involves predicting a continuous or quantitative output value.%%). Predicting whether the stock index goes Up or Down is a classification problem ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=14&selection=101,8,105,8|ISLP p. 3]] %%q: This is known as a classification problem.%%). Grouping similar customers or cell lines, with no output to predict, is a clustering problem ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=15&selection=37,9,38,30|ISLP p. 4]] %%q: Unlike in the previous examples, here we are not trying to predict an output variable.%%).

## Schedule ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=16|S16]])

| Week | Topics |
|---|---|
| 1 | Intro to Statistical Learning (basic terms of modeling, bias-variance trade-off) |
| 2 | Regression (simple and multiple linear regression) |
| 3 | Extensions of Regression (non-linear and interaction terms, neural networks) |
| 4 | EXAM 1 and Classification (simple and multiple logistic regression) |
| 5 | Classification and Resampling (multinomial regression, cross-validation, bootstrap) |
| 6 | Model Evaluation (model selection, regularization, predictive modeling workflow) |
| 7 | EXAM 2 and Veterans Day Holiday |
| 8 | Tree Methods (decision trees, random forests, bagging, boosting, modern tools) |
| 9 | Unsupervised Learning and Thanksgiving (PCA, clustering) |
| 10 | EXAM 3 and Project Expo |

(All rows: [[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=16\|S16]])

Week 7 has an exam on Monday, then no class for the rest of the week, though section still meets Friday. Around Thanksgiving, Wednesday Nov 25 is an in-class lecture and Monday Nov 30 is a virtual or recorded lecture ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=17|S17]]).

## Class norms

1. **Ask questions and engage.** There is no stupid question; questions tell Dr. Lai when to clarify or slow down. Sometimes you discuss with classmates and appoint a "spokesperson" ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=20|S20]]).
2. **Normalize saying you do not know.** No one has all the answers, saying it can signal that something was explained badly, and guessing with a hedge feels safer ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=21|S21]]).
3. **Device-free classroom.** Three findings back the device-free rule ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=23|S23]]):
   - Exam average 66% falls to 55% when using laptops.
   - Students seated near a laptop user: exam average 73% falls to 56%.
   - People switch screens about every 47 seconds, down from 2.5 minutes in 2004.

   Exceptions and alternatives: pencil and paper, printed slides (under $1 per lecture at 6 slides per page), and a device without needing to explain if needed for accessibility or accommodations. Sit toward the front and aisles, and devices are used for certain in-class activities ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=25|S25]]). Fifty minutes of focus, 3 days a week, saves study time later ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=24|S24]]).

<!-- poll -->
> [!question] Practice: lecture poll (S28)
> Which of the following best describes you? (A) The topics that we’ll learn in COGS 109 are brand new to me. (B) I’m seen these topics before, but I’m looking to brush up or deepen my understanding. (C) I’m quite familiar with these topics.

> [!note]- Answer
> This is a survey of the class, not a question with a correct answer; the slide marks none. Pick the option that is true for you.
<!-- /poll -->

## Logistics, assignments and exams

- Lectures are MWF 9-9:50am in COA 130. Attendance in lecture and section is not mandatory but earns points. Sections are Fridays at 3, 4 and 5pm in RWAC 0103 and start next Friday ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=30|S30]]).
- Your textbook is ISLP, free at statlearning.com. Syllabus, slides, due dates and office hours are on the course website cogs109.github.io or Canvas ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=31|S31]]).
- "Meat" of the course: 8 weekly homeworks, 8 weekly quizzes, 3 in-class exams, and a group project OR final exam ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=32|S32]]). Lectures, section and readings line up directly with the homeworks, which prepare you for the quizzes (10MC + 1FR), which in turn mirror the content and timing of the exams (20MC + 2FR) ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=32|S32]]).

### Group project OR final exam

| | Group project | Final exam |
|---|---|---|
| Purpose / format | Apply what you learned to analyze and model a dataset; groups of 3 | 40 multiple-choice and 3 free-response questions; cumulative |
| Deliverables / timing | 3 checkpoints; 10-minute talk at the expo on the last day; recording submitted; 5-minute individual oral exam with Prof. Lai (Dec 5-7) | Wed, Dec 9, 9-11am in COA 130 (2-hour limit); can take earlier or later by emailing Prof. Lai |

(All cells: [[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=33\|S33]], [[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=34\|S34]])

You must choose by the time project groups form (Week 3). A group member who is not contributing may be removed from the project option and asked to take the final exam ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=34|S34]]).

<!-- poll -->
> [!question] Practice: lecture poll (S38)
> What do you think your final grade in a course should reflect? (A) effort put into the course ONLY. (B) how well you’ve mastered the material ONLY. (C) aura/rizz. (D) a combo of A and B. (E) something else.

> [!note]- Answer
> This is an opinion poll and the slide marks no correct answer. For reference, the course's own grading model combines the two: the final grade is consistent effort plus proving mastery, with Demonstrated progress 34% and Mastery 63% ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=41|S41]]). That matches the wording of option D, but the lecture does not say which option the poll expects.
<!-- /poll -->

## Grading

> [!definition]
> Final letter grade = total points earned. The course uses a "point accumulation" model: everything earns points, 110 are available including 10 built-in extra credit points, and the motto is "Everything is optional" ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=39|S39]]).

Points by component ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=40|S40]]):

| Category | Component | Points |
|---|---|---|
| Misc | Pre-course survey, syllabus quiz, post-course survey, SET evaluations (>80% class completion) | 1pt each |
| Attendance and participation | Lecture participation (24 total) | 0.25pts x 24 = 6pts |
| | Section participation (8 total) | 0.5pts x 8 = 4pts |
| Main assignments | Homeworks (8 total) | 2pts x 8 = 16pts |
| | Quizzes (8 total) | 1pt x 8 = 8pts |
| | Exams (3 total) | 17pts x 3 = 51pts |
| | Exam cheat sheets (handwritten) | 1pt x 3 = 3pts |
| | Course project (all checkpoints) OR Final exam | 18pts |

(All rows: [[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=40\|S40]])

Percentages ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=41|S41]]): Misc 4%, Demonstrated progress 34% (participation, homeworks, quizzes, cheat sheets), Mastery 63% (exams, project or final). Your final grade is consistent effort plus proving mastery ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=41|S41]]).

Letter grades run from A+ down to F, each tied to a range of points. Not transcribed here: the exact cut-offs are in the table on [[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=40|S40]].

## Where to go for what ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=44|S44]])

Course schedule and materials: course website or Canvas. Policies: syllabus. Questions: Piazza. Submit quizzes and assignments: Canvas and Gradescope. Feedback: office hours and discussion section. For sensitive or personal email, put COGS 109 in the subject and CC your section TA. Dr. Lai's office is CSB 244; she stresses relationships over knowledge ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=42|S42]]). Due next Monday at 11:59pm: pre-course survey and syllabus quiz; read ISLP Ch 1 ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=43|S43]]).

## Notation from ISLP Chapter 1

> [!definition]
> n is the number of distinct observations; p is the number of variables available for making predictions. In the Wage data, n = 3,000 and p = 11 ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=19&selection=72,0,76,51|ISLP p. 8]] %%q: We will use n to represent the number of distinct data points, or observations, in our sample.%%).

## Know for the exam

- [ ] Meet the teaching team and describe the teaching philosophy and class norms ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=4|S4]])
- [ ] Describe what the course is about, the topics and the schedule ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=4|S4]], [[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=16|S16]])
- [ ] Know the assignments, exams, grading and policies ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=4|S4]])
- [ ] State the five course learning goals ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=13|S13]])
- [ ] Contrast COGS 108 and COGS 109 ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=14|S14]])
- [ ] Distinguish supervised, unsupervised and reinforcement learning, and which is not covered ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=15|S15]])
- [ ] Explain the point system and the grading breakdown ([[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=39|S39]], [[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=40|S40]], [[COGS 109 Lecture 00 Slides - Course Intro and Modeling Foundations.pdf#page=41|S41]])

