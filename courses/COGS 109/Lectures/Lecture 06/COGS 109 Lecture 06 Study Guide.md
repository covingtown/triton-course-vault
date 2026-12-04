# COGS 109 Lecture 06: Qualitative Variables in Regression

## What this lecture is about

Every regression so far used quantitative predictors, such as TV, radio and years of education ([[COGS 109 Lecture 06 Slides.pdf#page=7|S7]]). But real datasets also hold qualitative (categorical) variables, such as whether a school is private or public ([[COGS 109 Lecture 06 Slides.pdf#page=8|S8]]). A model cannot take "Yes" or "No" as input, so the categories are turned into 0/1 dummy variables, always one fewer dummy than there are levels ([[COGS 109 Lecture 06 Slides.pdf#page=14|S14]]). Once you have the coding, every coefficient reads as a group mean or as a difference from a baseline group ([[COGS 109 Lecture 06 Slides.pdf#page=10|S10]]), and you can see why using all k dummies breaks the fit ([[COGS 109 Lecture 06 Slides.pdf#page=18|S18]]). This is not a new model: it is something you do inside the linear regression models you already know. %%T 26:25%%

## Terminology

| Term | Meaning |
| --- | --- |
| Factor | Another name for a qualitative/categorical variable, e.g. Private ([[COGS 109 Lecture 06 Slides.pdf#page=9\|S9]]). In everyday use, just say "qualitative" or "categorical" variable. %%T 29:36%% |
| Group / level | The categories of a qualitative variable; Private has 2 levels, "Yes" or "No" ([[COGS 109 Lecture 06 Slides.pdf#page=9\|S9]]) |
| Dummy / indicator variable | How a categorical variable is converted to numbers for regression; it can only be 0 or 1 ([[COGS 109 Lecture 06 Slides.pdf#page=9\|S9]]) |
| Baseline / reference group | The level left out of the dummy coding ([[COGS 109 Lecture 06 Slides.pdf#page=14\|S14]]) |
| One-hot encoding | The machine-learning name for dummy coding ([[COGS 109 Lecture 06 Slides.pdf#page=16\|S16]]); the same name appears in the Credit-data discussion: [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=100&selection=272,0,272,76\|ISLP p. 91]] %%q: In the machine learning community, the creation of dummy variables to handle%% |

## A variable with two levels

Start with the College dataset and a very simple question: can a school's enrollment be predicted from whether it is private or public? ([[COGS 109 Lecture 06 Slides.pdf#page=8|S8]]) The model would be $\text{enroll} = \beta_0 + \beta_1 \times \text{private}$, but the values of private are "Yes" and "No", and you cannot put text into an equation. %%T 28:05%% So assign a number to each category ([[COGS 109 Lecture 06 Slides.pdf#page=8|S8]]).

Dummy coding and the model are:

$$\text{private} = \begin{cases} 1 & \text{if "Yes" (school is private)} \\ 0 & \text{if "No" (school is public)} \end{cases}$$ [[COGS 109 Lecture 06 Slides.pdf#page=9|S9]]

$$\text{enroll} = \beta_0 + \beta_1 \times \text{private} = \begin{cases} \beta_0 + \beta_1 & \text{if private} = 1 \\ \beta_0 & \text{if private} = 0 \end{cases}$$ [[COGS 109 Lecture 06 Slides.pdf#page=9|S9]]

Here enroll is the response (enrollment), private is the dummy variable, and $\beta_0$, $\beta_1$ are the model's coefficients ([[COGS 109 Lecture 06 Slides.pdf#page=9|S9]]). Not explained in lecture: any formal definition of the coefficients beyond the interpretations below.

The dummy works like a switch. When private is 0 the $\beta_1$ term vanishes and the model is just $\beta_0$; when private is 1 the model is $\beta_0 + \beta_1$ ([[COGS 109 Lecture 06 Slides.pdf#page=9|S9]]). One model therefore gives the enrollment of both private and public schools. %%T 31:56%%

How to read the coefficients ([[COGS 109 Lecture 06 Slides.pdf#page=10|S10]]):

- $\beta_0$ is the average enrollment (group mean) for public colleges (private = 0). [[COGS 109 Lecture 06 Slides.pdf#page=10|S10]]
- $\beta_0 + \beta_1$ is the average enrollment for private colleges (private = 1). [[COGS 109 Lecture 06 Slides.pdf#page=10|S10]]
- $\beta_1$ is the average difference in enrollment between private and public colleges. [[COGS 109 Lecture 06 Slides.pdf#page=10|S10]]
- If $\beta_1 < 0$, private schools have less enrollment than public schools. [[COGS 109 Lecture 06 Slides.pdf#page=10|S10]]

> [!warning] Common confusion
> With a quantitative predictor, a coefficient means the change in Y for a one-unit increase in X. A dummy coefficient does not mean that ([[COGS 109 Lecture 06 Slides.pdf#page=10|S10]]). It is about which group a school belongs to: plug in 0 or 1 and read off that group's enrollment. %%T 33:14%%

> [!example] Worked example
> The Python output gives $\hat{\beta}_0 = 1614.6038$ (Intercept) and $\hat{\beta}_1 = -1153.0321$ (private) ([[COGS 109 Lecture 06 Slides.pdf#page=12|S12]]). The private-college average is $\hat{\beta}_0 + \hat{\beta}_1 = 1614.60 + (-1153.03) = 461.57$ ([[COGS 109 Lecture 06 Slides.pdf#page=12|S12]]). Because $\hat{\beta}_1$ is negative, private colleges enroll fewer students than public ones, which the instructor notes makes intuitive sense. %%T 36:11%% The output also lists a p-value for each parameter ([[COGS 109 Lecture 06 Slides.pdf#page=12|S12]]); since $\beta_1$ is the difference in enrollment, its p-value tells you whether that difference is significant, and here it is. %%T 36:35%%

### The same idea in the Credit data

The Credit data uses a dummy for house ownership: 1 if the person owns a house, 0 if not ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=100&selection=121,10,121,58|ISLP p. 91]] %%q: we can create a new variable that takes the form%%). Non-owners carry an estimated average of 509.80 dollars in credit card debt, and owners carry 19.73 dollars more ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=100&selection=247,30,248,18|ISLP p. 91]] %%q: The average credit card debt for non-owners is estimated to be%%). The p-value for the dummy is very high, so there is no statistical evidence of a difference in debt by house ownership ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=101&selection=154,49,155,76|ISLP p. 92]] %%q: indicates that there is no statistical evidence of a difference in average credit card%%).

### Choosing the coding

Coding owners as 1 and non-owners as 0 is an arbitrary choice. It changes how you interpret the coefficients, not the fit ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=101&selection=157,0,157,52|ISLP p. 92]] %%q: The decision to code owners as 1 and non-owners as 0%%), and predictions are identical whichever coding you use ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=102&selection=125,58,127,36|ISLP p. 93]] %%q: will be identical regardless of the coding scheme used%%). A -1/1 coding is also possible: the intercept then becomes the overall average and the slope the amount owners and non-owners sit above and below it ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=102&selection=62,0,67,61|ISLP p. 93]] %%q: Now β0 can be interpreted as the overall average credit card balance%%). Lecture examples all use 0/1 coding.

## Doing it in Python

`pd.get_dummies` creates the dummy variables for you. With `drop_first=True` it makes k-1 dummies and drops the baseline ([[COGS 109 Lecture 06 Slides.pdf#page=11|S11]]). Then `sm.add_constant` adds a column of 1s and `sm.OLS(y, X).fit()` fits the model ([[COGS 109 Lecture 06 Slides.pdf#page=11|S11]]). The homework notebook walks through these steps. %%T 34:20%%

A different tool does the same job in the Carseats lab: given a qualitative variable such as ShelveLoc, `ModelSpec()` generates dummy variables automatically ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=135&selection=186,0,188,39|ISLP p. 126]] %%q: ModelSpec() generates dummy variables automatically%%). It drops the first column, ShelveLoc[Bad], because Bad is the first level ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=135&selection=205,0,211,9|ISLP p. 126]] %%q: has been dropped, since Bad is the first level of ShelveLoc%%).

## A variable with more than two levels

Now take a variable location with four levels: East, West, Midwest, South ([[COGS 109 Lecture 06 Slides.pdf#page=13|S13]]).

> [!warning] Common confusion
> The tempting move is to code location as 1, 2, 3, 4 in a single predictor. That is wrong: it treats a qualitative predictor like a quantitative one, and a 1-unit increase in location has no meaning ([[COGS 109 Lecture 06 Slides.pdf#page=13|S13]]). The coding invents a numerical relationship between regions, as if South were four times East, when the regions are only categories. %%T 38:18%%

The right way is k-1 dummy variables with one baseline. Here East is the baseline, and West, Midwest and South each get a dummy equal to 1 if the college is in that region and 0 if not ([[COGS 109 Lecture 06 Slides.pdf#page=14|S14]]). You can choose any level as the baseline; it does not matter which. %%T 39:36%% The model is

$$\text{enroll} = \beta_0 + \beta_1 \times \text{West} + \beta_2 \times \text{Midwest} + \beta_3 \times \text{South}$$ [[COGS 109 Lecture 06 Slides.pdf#page=15|S15]]

This looks like a multiple regression, but it is still only one predictor: location ([[COGS 109 Lecture 06 Slides.pdf#page=15|S15]]). That predictor has four levels, which is why it takes three dummies. %%T 41:03%%

Now interpret the coefficients. East is the baseline, so its dummies are all absent and the predicted average for East is $\beta_0$; for any other region, the model adds that region's coefficient ([[COGS 109 Lecture 06 Slides.pdf#page=16|S16]]). Everything is measured relative to East. %%T 47:56%%

| Quantity | Meaning |
| --- | --- |
| $\beta_0$ | Predicted average enrollment, East (baseline) ([[COGS 109 Lecture 06 Slides.pdf#page=16\|S16]]) |
| $\beta_0 + \beta_1$ | Predicted average enrollment, West ([[COGS 109 Lecture 06 Slides.pdf#page=16\|S16]]) |
| $\beta_0 + \beta_2$ | Predicted average enrollment, Midwest ([[COGS 109 Lecture 06 Slides.pdf#page=16\|S16]]) |
| $\beta_0 + \beta_3$ | Predicted average enrollment, South ([[COGS 109 Lecture 06 Slides.pdf#page=16\|S16]]) |

Each of these answers begins with the phrase predicted average enrollment. %%T 46:23%% The individual coefficients are differences from the baseline: $\beta_1$ is the difference between West and East, $\beta_2$ between Midwest and East, and $\beta_3$ between South and East ([[COGS 109 Lecture 06 Slides.pdf#page=16|S16]]). %%T 47:03%% The same rule holds for any number of levels: the intercept is the baseline average, and each other coefficient is the difference between that level and the baseline ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=102&selection=300,10,302,10|ISLP p. 93]] %%q: There will always be one fewer dummy variable than the number of levels.%%).

> [!example] Worked example
> How do you compare two non-baseline regions, say Midwest and South? None of the coefficients gives that directly, but you can reformulate the model by choosing a different baseline. %%T 43:52%% With West as the baseline, for instance, $\beta_0 + \beta_2$ is the Midwest average and $\beta_2$ is the difference between Midwest and West. %%T 45:18%%

### Matrix form (one-hot)

For 4 sample colleges $n = 1,2,3,4$, one in each region, the model is written as ([[COGS 109 Lecture 06 Slides.pdf#page=16|S16]]):

$$\begin{bmatrix} y_1 \\ y_2 \\ y_3 \\ y_4 \end{bmatrix} = \begin{bmatrix} 1&0&0&0 \\ 1&1&0&0 \\ 1&0&1&0 \\ 1&0&0&1 \end{bmatrix}\begin{bmatrix} \beta_0 \\ \beta_1 \\ \beta_2 \\ \beta_3 \end{bmatrix} + \begin{bmatrix} \epsilon_1 \\ \epsilon_2 \\ \epsilon_3 \\ \epsilon_4 \end{bmatrix}, \qquad \hat{Y} = X\beta = \begin{bmatrix} \beta_0 \\ \beta_0+\beta_1 \\ \beta_0+\beta_2 \\ \beta_0+\beta_3 \end{bmatrix}$$ [[COGS 109 Lecture 06 Slides.pdf#page=16|S16]]

The $y_n$ are the responses, the columns after the column of 1s are labeled West, MW, South, and the $\beta$s are the coefficients. The $\epsilon_n$ are drawn in grey and not defined. $\hat{Y}$ gives the predicted group means (enrollment) for each location. One-hot means vectors of 0s and 1s with a 1 for each dummy variable ([[COGS 109 Lecture 06 Slides.pdf#page=16|S16]]). Each row picks out the right sum of coefficients: the East row has only the 1 in the first column, so it returns $\beta_0$, and the West row adds $\beta_1$.

### Changing the baseline

Pick West as the baseline instead and use dummies East, Midwest and South ([[COGS 109 Lecture 06 Slides.pdf#page=17|S17]]). Only the coefficients change; the predicted average enrollments do not ([[COGS 109 Lecture 06 Slides.pdf#page=17|S17]]), because everything is now measured relative to West instead of East. %%T 49:28%% So $\beta_0$ is the predicted average enrollment for West and $\beta_0 + \beta_1$ is the predicted average for East ([[COGS 109 Lecture 06 Slides.pdf#page=17|S17]]).

### Example from the Credit data

In the Credit data, region has levels East (baseline), South and West. Table 3.8 gives an Intercept of 531.00 dollars, region[South] of -12.50 and region[West] of -18.69, with large p-values for both dummies ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=103&selection=81,14,87,2|ISLP p. 94]] %%q: the estimated balance for the baseline, East, is%%). Gap: the paragraph under the table attaches 18.69 to South and 12.50 to West, the reverse of the table's rows. Trust the table's labeling and flag it if it matters ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=103&selection=92,2,92,51|ISLP p. 94]] %%q: It is estimated that those in the South will have%%).

The coefficients and their p-values depend on which baseline you chose, so the better check is an F-test of whether all the region coefficients are zero at once of $H_0: \beta_1 = \beta_2 = 0$, a test that does not depend on the coding ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=103&selection=151,2,151,36|ISLP p. 94]] %%q: this does not depend on the coding%%). Its p-value is 0.96, so you cannot reject that there is no relationship between balance and region ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=103&selection=165,2,174,1|ISLP p. 94]] %%q: indicating that we cannot reject the null hypothesis that there is no relationship between balance and region.%%). The College output gives only per-coefficient p-values ([[COGS 109 Lecture 06 Slides.pdf#page=12|S12]]).

The Carseats lab shows the same pattern with three levels: a bad shelving location is a zero for both dummies ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=136&selection=137,8,138,16|ISLP p. 127]] %%q: A bad shelving location corresponds to a zero for each of the two dummy variables.%%).

## Why k-1 dummies, not k

Why not give every region its own dummy? Compare the k-1 model (West, Midwest, South) with a model that adds a fourth dummy, $\beta_4 \times \text{East}$, alongside the intercept ([[COGS 109 Lecture 06 Slides.pdf#page=18|S18]]).

> [!definition]
> Dummy variable trap: including all k dummy variables in a regression model together with the intercept $\beta_0$ ([[COGS 109 Lecture 06 Slides.pdf#page=18|S18]]).

Two things go wrong ([[COGS 109 Lecture 06 Slides.pdf#page=18|S18]]):

1. The dummies carry redundant information, so you cannot solve for the $\beta$s: the system is indeterminate [[COGS 109 Lecture 06 Slides.pdf#page=18|S18]].
2. OLS is solved via $\hat{\beta} = (X^T X)^{-1}(X^T Y)$, where $\hat{\beta}$ is the estimated coefficient vector, $X$ is the predictor matrix and $Y$ the response. With k dummies, $(X^T X)$ is not invertible [[COGS 109 Lecture 06 Slides.pdf#page=18|S18]].

<!-- poll -->
> [!question] Practice: lecture poll (S19)
> The slide shows regression output with coefficients Intercept 1377.1667, West −353.1744, Midwest −550.3750, South −259.3748. The average enrollment for colleges in the West is ____, and for colleges in the South is ____. (A) West = 1024.0, South = 1117.8. (B) West = −353.2, South = −259.4. (C) West = 1117.8, South = 1024.0. (D) West = 1730.3, South = 1636.5.

> [!note]- Answer
> (A). East is the baseline, so β₀ is the predicted average for East, the West average is β₀ + β₁ and the South average is β₀ + β₃ ([[COGS 109 Lecture 06 Slides.pdf#page=14|S14]], [[COGS 109 Lecture 06 Slides.pdf#page=16|S16]]). With the table's values ([[COGS 109 Lecture 06 Slides.pdf#page=19|S19]]), West = 1377.1667 + (−353.1744) = 1024.0 and South = 1377.1667 + (−259.3748) = 1117.8. (B) gives the coefficients themselves, which are differences from the baseline, not group averages ([[COGS 109 Lecture 06 Slides.pdf#page=16|S16]]). The poll slide itself marks no answer; this follows from S14 and S16.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S20)
> With the same output table: Is the difference in enrollment between colleges in the West and colleges in the East significant? (A) Yes. (B) No. (C) I’m not sure.

> [!note]- Answer
> The table points to (A) Yes, but the lecture does not fully settle it. East is the baseline, so the West coefficient (−353.1744) is the difference in predicted average enrollment between West and East ([[COGS 109 Lecture 06 Slides.pdf#page=16|S16]]), and the table lists its p-value as 0.000 ([[COGS 109 Lecture 06 Slides.pdf#page=20|S20]]). The slides show the p-value column but give no significance cutoff, and the poll slide itself marks no answer, so (A) rests on reading a p-value of 0.000 as small ([[COGS 109 Lecture 06 Slides.pdf#page=12|S12]]).
<!-- /poll -->

One-hot columns sum to one, so the first column is dropped to avoid collinearity with an intercept ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=135&selection=201,35,203,14|ISLP p. 126]] %%q: Below we see the column ShelveLoc[Bad]%%).

## Know for the exam

- [ ] Construct dummy/indicator variables for a qualitative predictor with k levels, using k−1 dummies and a chosen baseline/reference variable ([[COGS 109 Lecture 06 Slides.pdf#page=6|S6]])
- [ ] Interpret the intercept and each dummy coefficient as a group mean or as a difference from the chosen baseline/reference variable ([[COGS 109 Lecture 06 Slides.pdf#page=6|S6]])
- [ ] Compute the predicted mean response for each group from a fitted model, and explain why changing the baseline changes the coefficients but not the prediction ([[COGS 109 Lecture 06 Slides.pdf#page=6|S6]])
- [ ] Assess whether a qualitative predictor is significantly related to the response ([[COGS 109 Lecture 06 Slides.pdf#page=6|S6]])
- [ ] Explain why coding location as 1, 2, 3, 4 is wrong ([[COGS 109 Lecture 06 Slides.pdf#page=13|S13]])
- [ ] Explain the dummy variable trap and why $(X^T X)$ is not invertible with k dummies ([[COGS 109 Lecture 06 Slides.pdf#page=18|S18]])
- [ ] Learning goals tell you exactly what you will be tested on ([[COGS 109 Lecture 06 Slides.pdf#page=6|S6]])
