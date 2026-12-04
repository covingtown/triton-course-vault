# COGS 109 Lecture 07: Non-Linear Features in Regression

## What this lecture is about

Linear regression assumes that Y changes in a straight line with X, and sometimes the data are not like that ([[COGS 109 Lecture 07 Slides.pdf#page=5|S5]]). The fix is to build new features from X (powers of X, or log X) or to transform the outcome (log Y), and then fit the model exactly as before with OLS ([[COGS 109 Lecture 07 Slides.pdf#page=6|S6]]). The skill to build is detective work: read the diagnostic plots, name the violated assumption, pick the matching fix, and interpret the new coefficients correctly ([[COGS 109 Lecture 07 Slides.pdf#page=4|S4]]). This matters beyond the exam, because your project checkpoint asks you to look for exactly these quirks in your own data set. %%T 5:30%%

## Two meanings of "linear"

Until now, "linear" meant a straight-line relationship between X and Y ([[COGS 109 Lecture 07 Slides.pdf#page=6|S6]]):

$$Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \ldots + \beta_p X_p + \epsilon$$ ([[COGS 109 Lecture 07 Slides.pdf#page=6|S6]])

Here Y is the outcome, $X_1,\dots,X_p$ are the predictors, $\beta_0,\dots,\beta_p$ are the coefficients, and $\epsilon$ is the error term ([[COGS 109 Lecture 07 Slides.pdf#page=6|S6]], [[COGS 109 Lecture 07 Slides.pdf#page=11|S11]]).

The new meaning is that Y is linear in the parameters $\beta$, not necessarily in X ([[COGS 109 Lecture 07 Slides.pdf#page=6|S6]]):

$$Y = \beta_0 + \beta_1\, b_1(X) + \beta_2\, b_2(X) + \ldots + \beta_K\, b_K(X) + \epsilon$$ ([[COGS 109 Lecture 07 Slides.pdf#page=6|S6]])

Each $b_k(X)$ is a function of X that you choose, called a basis function; $\beta_k$ is its coefficient and $K$ is the number of such functions ([[COGS 109 Lecture 07 Slides.pdf#page=6|S6]]). %%T 7:55%% The functions are fixed and known ahead of time ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=302&selection=121,0,121,29|ISLP p. 294]] %%q: Note that the basis functions b1 (·), b2 (·), . . . , bK (·) are fixed and known.%%).

Why this is useful: as long as you are still multiplying each feature by a $\beta$ and adding them up, you can treat the model like linear regression, with the same assumptions and the same OLS fitting ([[COGS 109 Lecture 07 Slides.pdf#page=6|S6]]). That includes the same assumption about the residuals. %%T 9:09%% Even though a polynomial in X is a curve, the model is still a linear model ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=107&selection=199,0,199,31|ISLP p. 98]] %%q: But it is still a linear model!%%).

Three choices of $b(X)$ ([[COGS 109 Lecture 07 Slides.pdf#page=7|S7]]):

| Name | Transformation |
| --- | --- |
| Polynomial | $b(X) = X^2$ [[COGS 109 Lecture 07 Slides.pdf#page=7\|S7]] |
| Log X | $b(X) = \log(X)$ [[COGS 109 Lecture 07 Slides.pdf#page=7\|S7]] |
| Log Y | $Y \Rightarrow \log(Y)$ [[COGS 109 Lecture 07 Slides.pdf#page=7\|S7]] |

> [!warning] Common confusion
> Predictors and outcomes do not have to be normally distributed. That is not an assumption of linear regression; the residuals are what must be normally distributed. Students often mix this up. %%T 24:56%% The distribution of X or Y is still a useful hint about which transformation to try ([[COGS 109 Lecture 07 Slides.pdf#page=14|S14]]), but the point of a transformation is to fix the relationship or the spread of the residuals, not to make X or Y look normal. %%T 29:18%%

## Step 1: Diagnose with residual plots

Linearity means that the plot of y against x can be fit by a line, and the residuals ($y-\hat y$) against fitted values ($\hat y$) show no pattern ([[COGS 109 Lecture 07 Slides.pdf#page=8|S8]]). Any shape in the residuals, such as a curve, is a violation of linearity, and non-linear features can fix it ([[COGS 109 Lecture 07 Slides.pdf#page=8|S8]]). %%T 11:35%%

Homoscedasticity means the errors have constant variance: the residuals form a band of constant spread around the 0 line ([[COGS 109 Lecture 07 Slides.pdf#page=16|S16]]). The violation is residuals that "fan" out for higher fitted values ([[COGS 109 Lecture 07 Slides.pdf#page=16|S16]]). The y vs. x plot also fans out, but with several predictors you cannot always plot y against x, which is why you check the residuals. %%T 32:19%%

ISLP makes the same point about linearity: a strong pattern in a residual plot indicates non-linearity, and after adding a quadratic term there is little pattern left ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=109&selection=143,2,145,68|ISLP p. 100]] %%q: A strong pattern in the residuals indicates non-linearity in the data.%%).

## Fix 1: Polynomial terms

**When to use it.** The visual hint is a non-linear y vs. x plot and a curved (arched) residuals plot ([[COGS 109 Lecture 07 Slides.pdf#page=9|S9]]). Polynomial regression raises a predictor to a power, such as $X^2$ or $X^3$ ([[COGS 109 Lecture 07 Slides.pdf#page=9|S9]]).

> [!example] Worked example
> Exam score against caffeine on exam day: too little caffeine gives a poor score, too much also gives a poor score, and the best score is in the middle ([[COGS 109 Lecture 07 Slides.pdf#page=9|S9]]). A straight line cannot follow that arch, so the model adds a squared term ([[COGS 109 Lecture 07 Slides.pdf#page=9|S9]]):
>
> $$\text{exam score} = \beta_0 + \beta_1\,\text{caffeine} + \beta_2\,\text{caffeine}^2 + \epsilon$$ ([[COGS 109 Lecture 07 Slides.pdf#page=9|S9]])
>
> Here caffeine is caffeine intake on exam day and $\beta_0,\beta_1,\beta_2$ are the coefficients ([[COGS 109 Lecture 07 Slides.pdf#page=9|S9]]). %%T 12:46%%

**Keep the lower powers.** Include every power up to the one you want: for a cubic shape, use X, $X^2$ and $X^3$ ([[COGS 109 Lecture 07 Slides.pdf#page=9|S9]]). %%T 13:28%%

**How many bends.** Raising X to the power $d$ gives up to $d-1$ bends in the fitted curve, so a very curvy y vs. x plot calls for a higher degree ([[COGS 109 Lecture 07 Slides.pdf#page=10|S10]]). A seventh-degree polynomial has six bends. %%T 15:22%% You choose $d$ by looking at how the plot bends. %%T 17:45%%

**The model.** Polynomial regression is written ([[COGS 109 Lecture 07 Slides.pdf#page=11|S11]]):

$$Y = \beta_0 + \beta_1 X + \beta_2 X^2 + \beta_3 X^3 + \ldots + \beta_d X^d + \epsilon$$ ([[COGS 109 Lecture 07 Slides.pdf#page=11|S11]])

Y is the output (response), the powers of X are the predictors (features), the $\beta$'s are the unknown parameters to estimate, $d$ is the highest power, and $\epsilon$ is the irreducible error ([[COGS 109 Lecture 07 Slides.pdf#page=11|S11]]). Like simple linear regression, it models the relationship between a single predictor X and an outcome Y ([[COGS 109 Lecture 07 Slides.pdf#page=11|S11]]). The same idea in ISLP is the quadratic fit of mpg on horsepower and horsepower², which is "simply a multiple linear regression model" ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=107&selection=201,0,202,51|ISLP p. 98]] %%q: That is, (3.36) is simply a multiple linear regression model%%).

**How to fit it** ([[COGS 109 Lecture 07 Slides.pdf#page=13|S13]]):

1. Create new variables $X_1 = X$, $X_2 = X^2$, and so on, depending on how many bends the y vs. x plot has. ([[COGS 109 Lecture 07 Slides.pdf#page=13|S13]])
2. The result looks like multiple linear regression even though there is only one predictor X: $Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \ldots + \beta_d X_d + \epsilon$, where $X_j = X^j$. ([[COGS 109 Lecture 07 Slides.pdf#page=13|S13]])
3. Fit it like any multiple linear regression, with OLS.

In practice you create new variables: you raise one predictor to different powers and treat each power as its own column. %%T 22:55%%

**Choosing the degree.** More degrees make the model overly flexible and produce strange behavior near the edges of the data, so the typical choice is $d \in [2,4]$ ([[COGS 109 Lecture 07 Slides.pdf#page=13|S13]]). ISLP agrees that it is unusual to use $d$ greater than 3 or 4 ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=298&selection=205,2,216,1|ISLP p. 290]] %%q: Generally speaking, it is unusual to use d greater than 3 or 4%%). Its mpg example shows the cost: the fifth-degree fit "seems unnecessarily wiggly" ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=108&selection=196,3,198,6|ISLP p. 99]] %%q: The resulting fit seems unnecessarily wiggly%%). You can compare different degrees with model selection, which comes later in the course. %%T 22:04%%

> [!warning] Common confusion
> Polynomial regression is not "non-parametric". It is a parametric model because its function has a fixed form, even though that form is curved. Parametric does not mean linear. %%T 19:40%% On the model attributes in [[COGS 109 Lecture 07 Slides.pdf#page=11|S11]]: supervised regression, parametric, flexibility MID, interpretability MID.

**Prediction, not interpretation.** In polynomial regression you are not really interested in the coefficient values; the goal is prediction, the estimated $\hat y_i$ for a given $x_i$ ([[COGS 109 Lecture 07 Slides.pdf#page=12|S12]]). Reading $\beta_1$ as the change in Y per unit of X stops being meaningful once X also appears squared and cubed, so the coefficients lose their meaning. %%T 19:01%% The wage example makes the point: a degree-4 fit of wage (in thousands of dollars) on age is the ugly equation ([[COGS 109 Lecture 07 Slides.pdf#page=12|S12]])

$$\widehat{\text{Wage}} = -184.1 + 21.24\cdot\text{Age} - 0.56\cdot\text{Age}^2 - 0.0068\cdot\text{Age}^3 - 0.0000032\cdot\text{Age}^4$$ ([[COGS 109 Lecture 07 Slides.pdf#page=12|S12]])

and interpreting the last coefficient is pointless. %%T 21:07%% ISLP makes the same point: the individual coefficients are not of particular interest, and you look at the entire fitted function instead ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=298&selection=244,0,244,59|ISLP p. 290]] %%q: the individual coefficients are not of particular interest.%%).

Beyond reading the bends in the plot, no rule for picking the degree is given. %%T 21:42%%

## Fix 2: Log transform of X

**When to use it.** The visual hint is that Y saturates as X increases, which is a violation of linearity ([[COGS 109 Lecture 07 Slides.pdf#page=14|S14]]). Often X is also not normally distributed, as in the right-skewed histogram of practice hours ([[COGS 109 Lecture 07 Slides.pdf#page=14|S14]]). %%T 27:34%%

> [!example] Worked example
> The first few hours of practice problems help a lot and later hours help less, so exam score rises quickly and then flattens out; the straight-line model $\text{exam score} = \beta_0 + \beta_1\,\text{hours} + \epsilon$ does not fit that curve ([[COGS 109 Lecture 07 Slides.pdf#page=14|S14]]). Replacing hours with log(hours) gives
>
> $$\text{exam score} = \beta_0 + \beta_1\log(\text{hours}) + \epsilon$$ ([[COGS 109 Lecture 07 Slides.pdf#page=15|S15]])
>
> and exam score now looks linear against log(hours) ([[COGS 109 Lecture 07 Slides.pdf#page=15|S15]]). Here hours is weekly hours of practice problems, and $\beta_0,\beta_1$ are the coefficients. The histogram of log(hours) is also roughly normal, but that is a side effect: the real gain is that the relationship becomes linear. %%T 29:18%%

Look for a pattern before you transform. Random outliers with no shape are not a reason to log X; the signal to look for is Y saturating as X increases. %%T 31:10%%

**Natural log.** Every "log" in this course is the natural log, never another base ([[COGS 109 Lecture 07 Slides.pdf#page=20|S20]]). %%T 38:39%%

## Fix 3: Log transform of Y

**When to use it.** The visual hint is residuals that fan out and an outcome Y that is right-skewed ([[COGS 109 Lecture 07 Slides.pdf#page=17|S17]]). The fix is for a violation of homoscedasticity ([[COGS 109 Lecture 07 Slides.pdf#page=17|S17]]).

> [!example] Worked example
> Monthly spending against hours worked per week: with few hours worked, spending is low and varies little; with many hours worked, spending is higher and much more variable (impulse purchases are a possible reason) ([[COGS 109 Lecture 07 Slides.pdf#page=17|S17]]). The model is $\text{spending} = \beta_0 + \beta_1\,\text{hours worked} + \epsilon$ ([[COGS 109 Lecture 07 Slides.pdf#page=17|S17]]), and its residuals fan out ([[COGS 109 Lecture 07 Slides.pdf#page=19|S19]]). Logging only the outcome,
>
> $$\log(\text{spending}) = \beta_0 + \beta_1\,\text{hours worked} + \epsilon$$ ([[COGS 109 Lecture 07 Slides.pdf#page=19|S19]])
>
> gives residuals evenly spread around zero ([[COGS 109 Lecture 07 Slides.pdf#page=19|S19]]). X is untouched. %%T 36:23%% %%T 37:09%%

**How to spot it.** Plot a histogram of the outcome; if it is right-skewed, use $\log(Y)$ ([[COGS 109 Lecture 07 Slides.pdf#page=18|S18]]). A skewed Y is not itself an assumption violation, but it typically leads to problems like fanning residuals. %%T 34:26%% Commonly right-skewed outcomes are income, prices, reaction times, number of siblings and Instagram followers ([[COGS 109 Lecture 07 Slides.pdf#page=18|S18]]). Right-skew means most values sit in a low range and a few are very large. %%T 35:04%% A right-skewed outcome with fanning residuals is the most common problem students ran into in past group projects. %%T 34:51%%

The takeaway table also lists $\sqrt{Y}$ as an alternative fix for fanning residuals ([[COGS 109 Lecture 07 Slides.pdf#page=21|S21]]); its interpretation is not explained in lecture.

## Transform X vs. transform Y

| | Transform X | Transform Y |
| --- | --- | --- |
| Model | $Y = \beta_0 + \beta_1\log(X) + \epsilon$ | $\log(Y) = \beta_0 + \beta_1 X + \epsilon$ [[COGS 109 Lecture 07 Slides.pdf#page=20\|S20]] |
| Fixes | Violations of linearity | Violations of linearity and homoscedasticity (fan residuals) |
| Residual spread | Doesn't change residual spread and distribution | Fixes fanning |
| What the coefficient means | $\beta_1/100$ is the change in Y per 1-percent (%) change in X | $\beta_1\times 100$ is the percent (%) change in Y per 1-unit change in X [[COGS 109 Lecture 07 Slides.pdf#page=20\|S20]] |
| Use when | X is skewed or has diminishing returns | Y is right-skewed, residuals fan out [[COGS 109 Lecture 07 Slides.pdf#page=20\|S20]] |

All cells are from [[COGS 109 Lecture 07 Slides.pdf#page=20\|S20]]. Symbols: Y is the outcome, X the predictor, $\beta_0,\beta_1$ the coefficients, $\epsilon$ the error.

Transforming Y has one more consequence: predictions come out in $\log(Y)$, so you transform back to the original outcome scale ([[COGS 109 Lecture 07 Slides.pdf#page=20|S20]]).

**Memory aid.** If you transform Y, the coefficient becomes a percent change (multiply by 100). If you transform X, you divide by 100 ([[COGS 109 Lecture 07 Slides.pdf#page=20|S20]]) and the change is in Y's own units per 1% change in X. %%T 40:25%% Natural log is what makes the percent reading work. %%T 38:53%%

> [!example] Worked example
> Model: $\log(\hat Y) = 5.85 + 0.059X$, where Y is monthly spending and X is hours worked per week ([[COGS 109 Lecture 07 Slides.pdf#page=25|S25]]). Y is logged, so multiply the slope by 100: $0.059\times 100 = 5.9$, so one more hour worked per week goes with about 5.9% more spending ([[COGS 109 Lecture 07 Slides.pdf#page=20|S20]]). %%T 47:58%%

> [!example] Worked example
> Model: $Y = -3 + 8\log(X)$, where Y is chest circumference in inches and X is lbs bench pressed ([[COGS 109 Lecture 07 Slides.pdf#page=26|S26]]). X is logged, so $\beta_1/100 = 8/100 = 0.08$ inches per 1% increase in bench press ([[COGS 109 Lecture 07 Slides.pdf#page=20|S20]]). A 2% increase adds $2\times 0.08 = 0.16$ inches. The answer is in inches, the units of Y, not in percent. %%T 49:34%%

> [!warning] Common confusion
> The "percent" belongs to whichever variable you logged. Log X: the percent is on X and the answer is in Y's units. Log Y: the percent is on Y and the change in X is per 1 unit. Mixing these up is the most likely mistake when you are asked to interpret $\beta_1$. %%T 39:11%%

## Diagnosis to fix: the cheat sheet

| Residual pattern | Diagnosis | Fix | $\beta$ interpretation [[COGS 109 Lecture 07 Slides.pdf#page=21\|S21]] |
| --- | --- | --- | --- [[COGS 109 Lecture 07 Slides.pdf#page=21\|S21]] |
| Equally distributed around 0 | None, assumptions satisfied | none | Change in Y per 1-unit change in X [[COGS 109 Lecture 07 Slides.pdf#page=21\|S21]] |
| Arch / curve | Linearity violated | add a degree to the predictor, e.g., $X^2$ | Don't usually interpret $\beta$ in this scenario [[COGS 109 Lecture 07 Slides.pdf#page=21\|S21]] |
| Diminishing returns (Y saturates as X increases) | Linearity violated | log X | $\beta/100$ is the change in Y per 1% change in X [[COGS 109 Lecture 07 Slides.pdf#page=21\|S21]] |
| Fan / funnel | Homoscedasticity violated (non-constant variance) | log Y or $\sqrt{Y}$ | $\beta\times 100$ is the % change in Y per 1-unit change in X [[COGS 109 Lecture 07 Slides.pdf#page=21\|S21]] |

Table from [[COGS 109 Lecture 07 Slides.pdf#page=21\|S21]].

Working habits ([[COGS 109 Lecture 07 Slides.pdf#page=21|S21]]):

1. Check the diagnostic plots first: Y vs. X, the residuals, and histograms of Y and X. ([[COGS 109 Lecture 07 Slides.pdf#page=21|S21]])
2. Fix one thing at a time, even if several things look violated. %%T 41:56%%
3. Re-check the diagnostic plots after each transformation. ([[COGS 109 Lecture 07 Slides.pdf#page=21|S21]])

A fix can create a new problem if it is not the best fix or the data are oddly shaped. Data are messy, so it is fine if you do not fix every issue in a project or homework; what matters is identifying the issues, saying what you tried, and noting that the model still fits imperfectly. %%T 42:52%%

## Doing it in Python

Transform X or Y by changing columns of your data frame, then fit with OLS ([[COGS 109 Lecture 07 Slides.pdf#page=22|S22]]):

- squaring: `df['caffeine'] ** 2`, commented "polynomial"
- log Y: `np.log(df['spending'])`
- log X with zeros allowed: `np.log1p(df['practice'])`
- `sm.add_constant(...)` adds a column of 1s, and `sm.OLS(y, X).fit()` fits the model ([[COGS 109 Lecture 07 Slides.pdf#page=22|S22]])

<!-- poll -->
> [!question] Practice: lecture poll (S23)
> Which fix best addresses this y vs. x plot? (A) Add an X² term (B) Log transform the outcome Y (C) Add more data (D) Log transform the predictor X. The plot shows GPA falling with hours worked per week, with a bend.

> [!note]- Answer
> (A) Add an X² term. There is a bend in the data; log X is only for Y saturating as X increases, not for the opposite situation ([[COGS 109 Lecture 07 Slides.pdf#page=21|S21]], [[COGS 109 Lecture 07 Slides.pdf#page=9|S9]]). %%T 45:49%%
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S24)
> Which fix best addresses this residual plot? (A) Add an X² term (B) Log transform the outcome Y (C) Add more data (D) Log transform the predictor X. The plot shows residuals fanning out at higher fitted values.

> [!note]- Answer
> (B) Log transform the outcome Y. Fanned-out residuals are a homoscedasticity violation, fixed by log Y ([[COGS 109 Lecture 07 Slides.pdf#page=21|S21]], [[COGS 109 Lecture 07 Slides.pdf#page=19|S19]]). %%T 46:41%%
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S25)
> In this model of log(spending) as a function of hours worked: $\log(\hat Y) = 5.85 + 0.059X$, one more hour worked per week is associated with... (A) About 5.9% more spending (B) About 59% more spending (C) $0.059 more spending (D) $5.90 more spending (E) I don't know / I'm not sure

> [!note]- Answer
> (A). Y is logged, so $\beta_1\times 100 = 5.9$ is the percent change in Y per 1-unit change in X ([[COGS 109 Lecture 07 Slides.pdf#page=20|S20]]). %%T 48:09%%
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S26)
> In this model of chest circumference (inches) as a function of lbs bench pressed: $Y = -3 + 8\log(X)$, a 2% lb increase to your bench press will add ___ to your chest circumference. (A) 8% inch increase (B) 0.08 inches (C) 0.16 inches (D) 0.16% inch increase (E) I don't know / I'm not sure

> [!note]- Answer
> (C) 0.16 inches. X is logged, so $\beta_1/100 = 0.08$ inches per 1% change in X, and 2% gives $2\times 0.08 = 0.16$ inches, in the units of Y ([[COGS 109 Lecture 07 Slides.pdf#page=20|S20]]). %%T 49:34%%
<!-- /poll -->

`log1p` adds one before taking the log so that zeros do not produce not-a-number values. %%T 43:32%% In a polynomial model the squared column is added next to the original column, because the model keeps all lower powers. %%T 22:48%%

The lab in ISLP does the same with its own tools. `poly()` adds columns of polynomial functions of its first argument to the model matrix ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=134&selection=40,5,41,25|ISLP p. 125]] %%q: columns representing polynomial functions of its first argument are added to the model matrix%%). A near-zero p-value on the quadratic term suggests it leads to an improved model ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=134&selection=134,17,134,60|ISLP p. 125]] %%q: suggests that it leads to an improved model%%).

## Interactions (reading only)

This topic comes from the assigned reading only; no slide covers it. The additive model assumes the effect of one predictor does not depend on the others, and that can be wrong ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=104|ISLP p. 95]]). In marketing this is a synergy effect, and in statistics an interaction effect ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=104&selection=86,16,95,6|ISLP p. 95]] %%q: this is known as a synergy effect, and in statistics it is referred to as an interaction effect%%).

An interaction term is the product of two predictors:

`Y = β0 + β1 X1 + β2 X2 + β3 X1 X2 + ε`

([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=104&selection=202,2,202,50|ISLP p. 95]] %%q: which is constructed by computing the product of%%). Rewriting it as `Y = β0 + (β1 + β3 X2) X1 + β2 X2 + ε` shows that the slope of X1 now depends on X2 ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=104|ISLP p. 95]]). In the Advertising data, β3 is the increase in TV effectiveness for a one-unit increase in radio ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=105&selection=308,3,310,56|ISLP p. 96]] %%q: the increase in the effectiveness of TV advertising associated with a one-unit increase in radio advertising%%).

Hierarchical principle: if you include an interaction, also include the main effects, even when their p-values are not significant ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=106&selection=4,0,8,38|ISLP p. 97]] %%q: should also include the main effects, even if the p-values associated with their coefficients are not significant%%).

An interaction between a dummy variable and a quantitative variable gives two lines with different intercepts and different slopes, whereas without it the two lines are parallel ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=106&selection=206,12,207,33|ISLP p. 97]] %%q: this amounts to fitting two parallel lines to the data, one for students and one for non-students%%). In the Python lab, a tuple such as ("lstat","age") in `ModelSpec()` adds an interaction term ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=133&selection=184,0,192,3|ISLP p. 124]] %%q: tells the model matrix builder to include an interaction term between lstat and age%%).

## Know for the exam

- [ ] Identify violations of linearity and homoscedasticity from diagnostic plots and select a suitable fix ([[COGS 109 Lecture 07 Slides.pdf#page=4|S4]]) **(instructor emphasis)** %%T 10:17%%
- [ ] Construct regression models with polynomial terms and transformed predictors/outcomes ([[COGS 109 Lecture 07 Slides.pdf#page=4|S4]]) **(instructor emphasis)** %%T 10:17%%
- [ ] Interpret coefficients of non-linear regression models ([[COGS 109 Lecture 07 Slides.pdf#page=4|S4]])
- [ ] Determine when to transform predictors vs. outcomes ([[COGS 109 Lecture 07 Slides.pdf#page=4|S4]])
- [ ] Explain the two meanings of "linear", and why $X^2$ or $\log X$ features still count as a linear model ([[COGS 109 Lecture 07 Slides.pdf#page=6|S6]])
- [ ] Say that fanning residuals call for log Y; if you remember only one rule, remember this one **(instructor emphasis)** ([[COGS 109 Lecture 07 Slides.pdf#page=24|S24]]) %%T 46:34%%
- [ ] Log X is for Y saturating as X increases, not the other way around **(instructor emphasis)** ([[COGS 109 Lecture 07 Slides.pdf#page=23|S23]]) %%T 45:49%%
- [ ] Interpret $\beta_1$ in a model with a logged Y ($\beta_1\times 100$ is a percent change in Y per 1-unit change in X) and a logged X ($\beta_1/100$ is the change in Y per 1% change in X) **(instructor emphasis)** ([[COGS 109 Lecture 07 Slides.pdf#page=20|S20]]) %%T 39:11%%
- [ ] **(exam scope)** Interpretation questions will keep it simple: no models with several transformed predictors ([[COGS 109 Lecture 07 Slides.pdf#page=20|S20]]) %%T 39:23%%
- [ ] Remember that the residuals, not the predictors or the outcome, are assumed normal ([[COGS 109 Lecture 07 Slides.pdf#page=14|S14]]) %%T 25:02%%
- [ ] Know that polynomial regression is used for prediction, and its coefficients are usually not interpreted ([[COGS 109 Lecture 07 Slides.pdf#page=12|S12]]); typical degree is 2 to 4 ([[COGS 109 Lecture 07 Slides.pdf#page=13|S13]])
- [ ] Follow the habit: check plots, fix one thing at a time, re-check ([[COGS 109 Lecture 07 Slides.pdf#page=21|S21]])
