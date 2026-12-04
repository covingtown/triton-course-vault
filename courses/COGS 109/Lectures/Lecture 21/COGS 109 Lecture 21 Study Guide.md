# COGS 109 Lecture 21: Principal Components Analysis

## What this lecture is about

Principal components analysis (PCA) takes a dataset with many correlated variables and re-describes it with a few new directions along which the data vary the most ([[COGS 109 Lecture 21 Slides.pdf#page=7|S7]]). It is unsupervised: there is no outcome $Y$ to predict, only the features $X$ ([[COGS 109 Lecture 21 Slides.pdf#page=6|S6]]). You learn what a principal component is in two equivalent ways, how a component is built from loadings, how to compute a score by hand, how to read a biplot, and why you must standardize first ([[COGS 109 Lecture 21 Slides.pdf#page=3|S3]]). %%T 2:03%%

## Supervised versus unsupervised learning

In supervised learning you observe $X$ and an outcome $Y$, and the goal is to predict $Y$ and check the prediction with test error. In unsupervised learning you observe only $X$; the goal is to discover structure by grouping similar data together, and there is no test error ([[COGS 109 Lecture 21 Slides.pdf#page=6|S6]]). The two families you meet are dimensionality reduction (PCA) and clustering ([[COGS 109 Lecture 21 Slides.pdf#page=6|S6]]). [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=510&selection=34,46,35,42|ISLP p. 504]] %%q: there is no way to check our work because we don’t know the true answer%%

Because nothing is being predicted, $X$ is called the **features** rather than the predictors. %%T 6:40%% Machine learning has three branches: learning from data to predict or generalize to unseen data, discovering patterns in data, and learning from trial-and-error interactions with the environment ([[COGS 109 Lecture 21 Slides.pdf#page=5|S5]]). This course has mostly covered the first; PCA belongs to the second. %%T 5:04%%

> [!warning] Common confusion
> Do not mix up predicting labels with finding groups: predicting a disease from diagnoses, predicting reaction time from age, and classifying digits from labeled examples all have an outcome. Finding groups of neurons with similar firing patterns does not, so it is unsupervised ([[COGS 109 Lecture 21 Slides.pdf#page=4|S4]]). %%T 4:38%%

<!-- poll -->
> [!question] Practice: lecture poll (S4)
> Which of these is an unsupervised learning problem? (A) Predict whether a patient has a disease from blood tests and diagnoses (B) Predict reaction time from age (C) Find groups of neurons with similar firing patterns (D) Classify images of handwritten digits as 0–9 from labeled examples

> [!note]- Answer
> **C**, given aloud %%T 4:36%%. A, B and D predict or label an outcome; only C is grouping with no outcome, which is unsupervised ([[COGS 109 Lecture 21 Slides.pdf#page=6|S6]]).
<!-- /poll -->

## Why reduce dimensions

PCA finds a low-dimensional representation of the data, or lets you visualize it ([[COGS 109 Lecture 21 Slides.pdf#page=7|S7]]). You can only picture three dimensions, so a dataset with many variables cannot be plotted directly. %%T 8:53%% [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=511&selection=95,25,97,74|ISLP p. 505]] %%q: we would like to find a low-dimensional representation of the data that captures as much of%%

The motivating example is a dataset of UCSD applicants with household income, SAT score and GPA ([[COGS 109 Lecture 21 Slides.pdf#page=7|S7]]). If GPA and SAT score are correlated, they share information, so the three variables can be re-described by two new ones. %%T 9:53%% PCA's goal is to find the directions in feature space (the PCs) with the most variance, and summarizing the data along them reveals how the data vary the most ([[COGS 109 Lecture 21 Slides.pdf#page=7|S7]]).

## When PCA applies

Start with a data matrix $D$ with $n$ data points and $p$ features ([[COGS 109 Lecture 21 Slides.pdf#page=8|S8]]). The assumptions are:

1. There is potential redundancy in the data (in the College data, accept and enroll are correlated), so the data can be explained with fewer dimensions ([[COGS 109 Lecture 21 Slides.pdf#page=8|S8]]).
2. The data must be quantitative (continuous values). The College data's qualitative variable Private and the outcome Grad.Rate are left out of PCA ([[COGS 109 Lecture 21 Slides.pdf#page=8|S8]]). %%T 13:12%%
3. $n > p$, or else PCA is unstable ([[COGS 109 Lecture 21 Slides.pdf#page=8|S8]]). %%T 13:27%%
4. Linear structure: relationships between features can be expressed as linear combinations ([[COGS 109 Lecture 21 Slides.pdf#page=8|S8]]).

## Preparing the data

Standardize before PCA ([[COGS 109 Lecture 21 Slides.pdf#page=9|S9]]):

- Mean-subtract each column of the data matrix so it is centered around 0 ([[COGS 109 Lecture 21 Slides.pdf#page=9|S9]]).
- Make each feature's variance comparable: standardize predictors (mean = 0, std = 1).
- No missing observations (remove or use imputation).
- Remove outliers.

$$x_j = \frac{x_j - \mu_j}{\sigma_j}$$ [[COGS 109 Lecture 21 Slides.pdf#page=9|S9]]

This is the standardization formula ([[COGS 109 Lecture 21 Slides.pdf#page=9|S9]]): $x_j$ is feature $j$, $\mu_j$ is its mean and $\sigma_j$ its standard deviation (not labeled; the result has mean 0 and std 1). [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=511&selection=270,50,276,35|ISLP p. 505]] %%q: we assume that each of the variables in X has been centered to have mean zero%%

## What a principal component is

A **principal component (PC)** is a direction in predictor space along which the data vary the most ([[COGS 109 Lecture 21 Slides.pdf#page=10|S10]]). Picture projecting each point onto a line and turning the line until the spread of the projected points is largest; that line is PC1 ([[COGS 109 Lecture 21 Slides.pdf#page=10|S10]]). %%T 18:09%%

The running example plots Top10perc against Top25perc (the percent of students in the top 10% and 25% of their high school class) for 60 random colleges, standardized ([[COGS 109 Lecture 21 Slides.pdf#page=10|S10]]). The two variables are correlated, so the points lie along a line. Variance is highest at 45 degrees, and that line is PC1; it is lowest at 135 degrees ([[COGS 109 Lecture 21 Slides.pdf#page=11|S11]]). %%T 19:22%%

PC2 is the direction perpendicular (orthogonal) to PC1, and it captures the variance PC1 missed ([[COGS 109 Lecture 21 Slides.pdf#page=11|S11]]). %%T 20:50%% The perpendicular relation is the same one as 45 and 135 degrees differing by 90. %%T 20:03%% With $p$ features you can have as many PCs as features; here there are two features and so two PCs. %%T 21:21%% Each later PC is perpendicular to the one before it. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=512&selection=284,4,284,42|ISLP p. 506]] %%q: second principal component is the linear combination of X1 , . . . , Xp that has maximal%%

> [!definition]
> **PC1** is the direction of maximum variance in the data ([[COGS 109 Lecture 21 Slides.pdf#page=11|S11]]).

### Two views of the same line

The first PC can be understood two ways ([[COGS 109 Lecture 21 Slides.pdf#page=12|S12]]):

| View | What it says |
|---|---|
| Maximum spread | PC1 is the direction along which the projected points have the most variance ([[COGS 109 Lecture 21 Slides.pdf#page=12\|S12]]) |
| Closest line | PC1 is the line that minimizes the perpendicular distance from the points to it ([[COGS 109 Lecture 21 Slides.pdf#page=12\|S12]]) |

They are the same line. For a data point, the figure draws ([[COGS 109 Lecture 21 Slides.pdf#page=12|S12]]) three lengths: $D_3$ from the origin to the point, $D_1$ from the origin to its projection on the component, and $D_2$ from the point to the projection, at a right angle to the component. They obey

$$D_3^2 = D_1^2 + D_2^2$$ [[COGS 109 Lecture 21 Slides.pdf#page=12|S12]]

which reads as initial variance = remaining variance + lost variance ([[COGS 109 Lecture 21 Slides.pdf#page=12|S12]]). $D_1$ is the part kept by the component and $D_2$ the part lost, so keeping as much as possible (maximizing $D_1$) is the same as losing as little as possible (minimizing $D_2$). %%T 22:39%% [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=512&selection=219,50,224,6|ISLP p. 506]] %%q: If we project the n data points x1 , . . . , xn onto this direction%%

> [!warning] Common confusion
> PC1 is not a linear regression line. No $Y$ is involved, and regression error is a vertical distance to the line while PCA's error is a perpendicular distance ([[COGS 109 Lecture 21 Slides.pdf#page=12|S12]]). %%T 22:48%%

## Building a PC: loadings and scores

Each principal component $Z$ is a weighted sum of the variables $X$ ([[COGS 109 Lecture 21 Slides.pdf#page=13|S13]]):

$$Z_1 = \phi_{11}X_1 + \phi_{21}X_2 + \cdots + \phi_{p1}X_p$$ [[COGS 109 Lecture 21 Slides.pdf#page=13|S13]]

Here $Z_1$ is the first PC, $X_1,\dots,X_p$ are the original variables (examples: enrollment, applications, PhD faculty), and $\phi_{j1}$ are the **loadings**: how much each variable contributed to the PC ([[COGS 109 Lecture 21 Slides.pdf#page=13|S13]]). [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=511&selection=213,0,223,22|ISLP p. 505]] %%q: We refer to the elements φ11 , . . . , φp1 as the loadings of the first principal%%

The **score** of data point $i$ on PC1 ([[COGS 109 Lecture 21 Slides.pdf#page=13|S13]]) is

$$z_{i1} = \sum_j \phi_{j1}x_{ij}$$ [[COGS 109 Lecture 21 Slides.pdf#page=13|S13]]

where $x_{ij}$ is data point $i$'s value on variable $j$ and the sum runs over the variables ([[COGS 109 Lecture 21 Slides.pdf#page=13|S13]]; the indices are not defined further). The score is where the point lands when projected onto the component, which is $D_1$ in the figure ([[COGS 109 Lecture 21 Slides.pdf#page=13|S13]]). %%T 26:17%% [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=512&selection=234,21,234,49|ISLP p. 506]] %%q: the projected values are the principal component scores%%

The point of all this: PCA lets you re-describe the data in a lower dimension using PCs ($Z$) instead of the original variables ($X$) ([[COGS 109 Lecture 21 Slides.pdf#page=13|S13]]). One college with many variables becomes one college with a few PC scores. %%T 27:00%% Geometrically, PCA creates new axes: you rotate the data from the original axes to PC1 and PC2 ([[COGS 109 Lecture 21 Slides.pdf#page=14|S14]]). %%T 28:40%%

> [!definition]
> **Loadings** weight the features; **scores** place each observation on the PCs ([[COGS 109 Lecture 21 Slides.pdf#page=21|S21]]).

### Worked example: computing scores

PC1 loadings $\phi_1 = (0.71, 0.71)$, PC2 loadings $\phi_2 = (-0.71, 0.71)$, and a standardized college with $x = (1.0, 2.0)$, where $X_1$ is the % of students in the Top10perc and $X_2$ the % in the Top25perc of their HS class ([[COGS 109 Lecture 21 Slides.pdf#page=15|S15]]).

> [!example] Worked example
> $z_1 = 0.71(1.0) + 0.71(2.0) = 2.13$
>
> $z_2 = -0.71(1.0) + 0.71(2.0) = 0.71$
>
> ([[COGS 109 Lecture 21 Slides.pdf#page=15|S15]]) Plug the point's values into each PC's weighted sum. The pair $(2.13, 0.71)$ are this college's new coordinates in PC space. %%T 30:27%%

Reading the loadings gives the meaning ([[COGS 109 Lecture 21 Slides.pdf#page=15|S15]]):

- PC1 has two positive loadings of equal size, so both variables contribute equally, and a high PC1 score means the college has an overall strong incoming class. %%T 33:04%%
- PC2 has a negative loading on $X_1$ and a positive one on $X_2$, so a high PC2 score means many good students (top 25%) but few who are excellent (top 10%) ([[COGS 109 Lecture 21 Slides.pdf#page=15|S15]]). %%T 32:10%%

How the loadings are estimated is left for the next lecture ([[COGS 109 Lecture 21 Slides.pdf#page=21|S21]]). %%T 29:01%%

## Interpreting PCs on the College data

Loadings on all the College variables show what a PC stands for ([[COGS 109 Lecture 21 Slides.pdf#page=16|S16]]):

- **PC1:** almost all loadings are positive, largest for class strength, PhD faculty and spending. Meaning: a strong, well-resourced college ([[COGS 109 Lecture 21 Slides.pdf#page=16|S16]]).
- **PC2:** positive for size and students per faculty, negative for tuition, spending and alumni giving. Meaning: big public versus small, expensive private ([[COGS 109 Lecture 21 Slides.pdf#page=16|S16]]).

> [!warning] Common confusion
> There is no ground truth to the meaning of a PC. These names are our best guess of what the PCs are describing ([[COGS 109 Lecture 21 Slides.pdf#page=16|S16]]); what a PC really captures is the dimension along which the data vary the most. %%T 39:08%% That is why PCs are ambiguous: you say a school is high on PC1 and low on PC2, not high on one named variable. %%T 36:00%%

### Biplots

A **biplot** shows scores and loadings on the same axes ([[COGS 109 Lecture 21 Slides.pdf#page=17|S17]]; [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=513&selection=199,3,199,47|ISLP p. 507]] %%q: This figure is known as a biplot, because it%%). Points are colleges' PC scores $(z_{i1}, z_{i2})$; arrows are loadings $(\phi_{j1}, \phi_{j2})$ (6 of 16 shown). Reading the axes ([[COGS 109 Lecture 21 Slides.pdf#page=17|S17]]):

| Direction | Meaning | Examples |
|---|---|---|
| Right | stronger, richer | Harvard, Berkeley |
| Up | bigger, more students per faculty | Rutgers, SDSU |
| Down | small, expensive, private | Williams ([[COGS 109 Lecture 21 Slides.pdf#page=17\|S17]]) |

<!-- poll -->
> [!question] Practice: lecture poll (S18)
> If the PC loadings are $\phi_1 = (0.6, 0.8)$ and your centered features is $x = (1, -2)$. What is its PC1 score? (A) -1.0 (B) 2.2 (C) 0.2 (D) -0.2

> [!note]- Answer
> **A**, given aloud %%T 45:44%%. Multiply each loading by its feature and add: $0.6(1) + 0.8(-2) = 0.6 - 1.6 = -1.0$ %%T 46:00%% ([[COGS 109 Lecture 21 Slides.pdf#page=13|S13]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S19)
> In the biplot, Williams College's scores are (4.6, -4.2). Which description fits Williams best? (A) Strong and well-resourced; small and expensive (B) Strong and well-resourced; large, many students per faculty (C) Weak resources; small and expensive (D) Weak resources; large, many students per faculty

> [!note]- Answer
> **A**, given aloud %%T 47:06%%. A positive PC1 score is right on the biplot (stronger, richer) and a negative PC2 score is down (small, expensive, private), where Williams is labeled ([[COGS 109 Lecture 21 Slides.pdf#page=17|S17]]).
<!-- /poll -->

The arrows tell you which variables drive which PC: PhD points far along PC1, so faculty with PhDs contribute a lot to it. %%T 42:21%% Coloring the points by public or private shows that PC2 already separates the two, even though that label was never used. %%T 43:03%%

## Why standardizing matters

PCA only cares about variance, and variance depends on the predictors' units. Unstandardized, the variables in dollars and headcounts dominate because their scale is far larger ([[COGS 109 Lecture 21 Slides.pdf#page=20|S20]]). %%T 47:49%% Standardizing puts every feature on a comparable scale ([[COGS 109 Lecture 21 Slides.pdf#page=9|S9]]).

<!-- poll -->
> [!question] Practice: lecture poll (S22)
> If one variable in a dataset is $\in [0,1]$ and another $\in [0,100]$, and you perform PCA without standardizing, what will likely happen? (A) The variable with the larger numeric scale will dominate the first principal component (B) The smaller-scale variable will dominate because of low variance (C) PCA will automatically rescale variables (D) The results will be identical after standardization.

> [!note]- Answer
> **A.** The poll was not taken in class, but its point was made just before it: PCA only cares about variance, which depends on units, so the variables on the larger scale dominate when unstandardized %%T 47:42%% ([[COGS 109 Lecture 21 Slides.pdf#page=20|S20]]). B is wrong for that reason, and C and D contradict the need to standardize first ([[COGS 109 Lecture 21 Slides.pdf#page=9|S9]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S23)
> I will be out of town next Monday (Nov 30). Exam 3 is on Wed, Dec 2. Would you rather… (A) Have a prerecorded lecture released over the weekend (B) Have me give the lecture over Zoom on Monday at 9am (normal class time)

> [!note]- Answer
> A scheduling vote, not course content. Most students chose A %%T 49:57%%. Either way, Lecture 24 material will be on Exam 3 and the lecture will be recorded ([[COGS 109 Lecture 21 Slides.pdf#page=23|S23]]).
<!-- /poll -->

## Know for the exam

- [ ] Explain how unsupervised learning differs from supervised learning, and why we reduce dimensions ([[COGS 109 Lecture 21 Slides.pdf#page=3|S3]]).
- [ ] Describe the first principal component two ways: the direction of maximum variance and the closest line to the data ([[COGS 109 Lecture 21 Slides.pdf#page=3|S3]], [[COGS 109 Lecture 21 Slides.pdf#page=12|S12]]).
- [ ] Distinguish loadings from scores, and compute a score by hand ([[COGS 109 Lecture 21 Slides.pdf#page=3|S3]], [[COGS 109 Lecture 21 Slides.pdf#page=15|S15]]). **(instructor emphasis)** The score calculation is a homework example. %%T 28:52%%
- [ ] Interpret a biplot, and predict how standardizing changes the PCs ([[COGS 109 Lecture 21 Slides.pdf#page=3|S3]], [[COGS 109 Lecture 21 Slides.pdf#page=17|S17]], [[COGS 109 Lecture 21 Slides.pdf#page=20|S20]]).
- [ ] State the assumptions and the standardizing steps before PCA ([[COGS 109 Lecture 21 Slides.pdf#page=8|S8]], [[COGS 109 Lecture 21 Slides.pdf#page=9|S9]]).
- [ ] Say why PCA is not a regression line ([[COGS 109 Lecture 21 Slides.pdf#page=12|S12]]).
- [ ] (exam scope) Exam 3 is on Wed, Dec 2, and Lecture 24 material will be on it ([[COGS 109 Lecture 21 Slides.pdf#page=23|S23]]). %%T 49:38%%
- [ ] Next lecture covers how eigenvectors relate to PCs, how many PCs to keep, and how PCA is used in modeling ([[COGS 109 Lecture 21 Slides.pdf#page=21|S21]]).
