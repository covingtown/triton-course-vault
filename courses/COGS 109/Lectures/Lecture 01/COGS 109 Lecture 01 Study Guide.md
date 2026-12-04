# COGS 109 Lecture 01: What is Statistical Learning?

<!-- poll -->
> [!question] Practice: lecture poll (S5)
> How are you feeling about the quarter? (A) crying face (B) grinning face with sweat drop (C) grinning face (D) face with spiral eyes (E) cowboy hat face. The slide adds: I am cowboy hat face + spiral-eyes face.

> [!note]- Answer
> This is a mood poll with no correct answer; the slide marks none.
<!-- /poll -->

## What this lecture is about

Everything in this course starts from one question: how can we model and analyze data to understand and predict the world around us? ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=7|S7]]) To answer it you first need a shared vocabulary: how a dataset is organized, supervised versus unsupervised learning, and regression versus classification. With that in place, the model Y = f(X) + ϵ gives one framework for all of it ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=19|S19]]). From there you separate the two goals of modeling, prediction and inference, and see how parametric and non-parametric models trade flexibility against interpretability ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=21|S21]], [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=24|S24]], [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=28|S28]]).

## Dataset structure and variable types

> [!definition]
> A data set can be organized as an n x p table of values. n is the number of observations (the sample size) and p is the number of features, also called variables ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=8|S8]]).

In the College dataset each row is a university: n = 12 observations, and p = 4 features, labeled X1 to X4 ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=8|S8]]). Each column is either qualitative or quantitative. Private holds categories, so it is qualitative; Apps, Accept and Enroll are measurable numbers, so they are quantitative ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=8|S8]]). In general, quantitative variables take on numerical values, while qualitative (categorical) variables take on values in one of K different classes. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=37&selection=68,35,76,15|ISLP p. 27]] %%q: qualitative variables take on values in one of K different classes, or categories%%

Test yourself on twelve examples ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=10|S10]]):

| Quantitative | Qualitative |
| --- | --- |
| Number of siblings, Height, Temperature, Shoe size, GPA | Favorite music genre, ZIP code, Eye color, Student ID number, Country of birth, Letter grade (A–F), "Agree/Neutral/Disagree" survey response  [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=10\|S10]] |

> [!warning] Common confusion
> Being written with digits does not make a variable quantitative. ZIP code and student ID number are numbers on the page but are qualitative ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=10|S10]]). Likewise, letter grade is qualitative while GPA is quantitative ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=10|S10]]).

## Supervised versus unsupervised learning

Machine learning splits into supervised learning (learning from data to make predictions on unseen data) and unsupervised learning (discovering patterns in data). A third branch, reinforcement learning, is not covered in this course ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=12|S12]]). The dividing question is whether the data come with a correct answer to learn from.

| | Supervised | Unsupervised |
| --- | --- | --- |
| Labels | There is a correct answer or label to be predicted | No labels or correct answers to predict ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=13\|S13]]) |
| Goal | Correctly predict labels for each data point | Find patterns and structure in unlabeled data by grouping or clustering data by similarity ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=13\|S13]]) |
| Types | Regression and classification | Clustering is the example of unsupervised learning ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=12\|S12]]) |

Without a response variable, it is not possible to fit a linear regression model in the unsupervised setting. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=35&selection=93,6,93,38|ISLP p. 25]] %%q: It is not possible to fit a linear regression model%% Cluster analysis asks whether the observations fall into relatively distinct groups. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=35&selection=120,2,121,26|ISLP p. 25]] %%q: whether the observations fall into relatively distinct groups%%

## Regression versus classification

Regression predicts quantitative responses and is written Y = f(X). Classification predicts qualitative (categorical) responses and is written as a probability ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=14|S14]]).

$$Y = f(X)$$ [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=14|S14]]

Y is the output (response, dependent variable), X the predictors (features, independent variable), and f the unknown function we are trying to estimate ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=14|S14]]).

$$P(Y = k \mid X) = f(X)$$ [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=14|S14]]

P is the probability that Y is in category k, given X; Y is the output or response, k is the category or class, and f(X) is as above ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=14|S14]]).

Examples of each ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=15|S15]]):

| Regression (quantitative Y) | Classification (qualitative Y) |
| --- | --- |
| height from weight, gender, etc. | whether someone will pass or fail from grades, attendance, etc.  [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=15\|S15]] |
| income from education level | cancer type from a patient's genes and demographics |
| neural activity from motor movements | image labels from RGB values |

<!-- poll -->
> [!question] Practice: lecture poll (S16)
> Which of the following is a supervised learning problem? (A) Predicting house prices from square footage and location. (B) Grouping people into personality types based on survey responses. (C) Predicting whether someone will pass or fail COGS 109. (D) All of the above. (E) A and C only.

> [!note]- Answer
> (E) A and C only. Supervised learning learns from data to make predictions on unseen data, and its types are regression and classification; A (a quantitative response) is regression and C (pass or fail) is classification ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=12|S12]], [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=14|S14]]). Grouping people is clustering, the slide's example of unsupervised learning, so B is not supervised ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=12|S12]]). The poll slide itself marks no answer; this follows from those slides.
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S17)
> Which of these would be best suited for a classification model? (A) Predicting tomorrow’s temperature. (B) Predicting whether it will rain or not. (C) Predicting your average commute time to campus. (D) Predicting your exam grade (0-100). (E) I’m not sure / I’m confused.

> [!note]- Answer
> (B). Classification predicts a qualitative (categorical) response, here rain or no rain; regression predicts quantitative responses such as a temperature, a commute time or a 0-100 grade ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=14|S14]]). The poll slide itself marks no answer; this follows from S14.
<!-- /poll -->

We tend to pick a method by whether the response is quantitative or qualitative; the type of the predictors matters less. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=37&selection=83,38,88,8|ISLP p. 27]] %%q: We tend to refer to problems with a quantitative response as regression problems%%

## The statistical learning framework

$$Y = f(X) + \epsilon$$ [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=19|S19]]

Y is the output, response or dependent variable; X the predictors, features or independent variables; f some unknown function that we are trying to estimate; ϵ the random or irreducible error, which has mean zero ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=19|S19]]). ϵ is independent of X and has mean zero. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=26&selection=150,2,154,17|ISLP p. 16]] %%q: which is independent of X and has mean zero%%

Because f is unknown, we work with an estimate of it ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=20|S20]]):

$$\hat{Y} = \hat{f}(X)$$ [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=20|S20]]

Here f is the true relationship between income and years of education, and f-hat is our best guess of f, estimated from data. That is the whole point of the subject: statistical learning = estimating what f is ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=20|S20]]). The income example is plotted as observed points, a fitted curve, and vertical lines from points to the curve ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=20|S20]]).

> [!definition]
> Reducible versus irreducible error: f-hat is not a perfect estimate of f, so some error is reducible by choosing a better technique; the error from ϵ cannot be reduced however well f is estimated. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=27&selection=260,7,265,37|ISLP p. 17]] %%q: because no matter how well we estimate f , we cannot reduce the error introduced by%% The irreducible error always provides an upper bound on prediction accuracy. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=28&selection=239,0,243,1|ISLP p. 18]] %%q: irreducible error will always provide an upper bound on the accuracy of our prediction for Y%% Not explained in lecture; this distinction comes from the assigned reading only.

## Two goals: prediction versus inference

| | Prediction | Inference |
| --- | --- | --- |
| Meaning | Estimating f in order to make the best prediction about Y | Estimating f in order to understand the relationship between X and Y ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=21\|S21]]) |
| Cares about | Only accurate predictions about Y; not the exact form of f-hat | Which X's are associated with Y; how much Y changes if X changes; the exact form of f-hat ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=21\|S21]]) |
| Example | Predicting whether a patient will have an allergic reaction to a drug | Which blood tests (X) are most predictive of an allergic reaction (Y) ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=21\|S21]]) |

For prediction, f-hat can be treated as a black box: "don't care how you got the answer…just that it's the right answer" ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=21|S21]]). For inference, f-hat cannot be a black box, because we need to know its exact form. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=28&selection=274,0,276,43|ISLP p. 18]] %%q: cannot be treated as a black box, because we need to know its exact form%%

> [!warning] Common confusion
> A question that predicts an outcome from a predictor is prediction, even if it sounds like it asks about a cause. "Will a student attend class or not if they slept at 3am the night before?" was called inference in class, but it is prediction, because it does not ask whether attendance changes with bedtime. An inference version is "Does sleep time determine whether someone will attend class or not?" ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=23|S23]])

Sorting the five example questions ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=23|S23]]):
- Inference: "Is study time associated with exam scores?", "How much will enrollment change if we increase tuition by 10%?" and "What factors best predict whether a student will go to college or not?" [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=23|S23]]
- Prediction: "What will my final grade in COGS 109 be?" and "Will a student attend class or not if they slept at 3am the night before?" The 3am question is prediction, because it asks for the outcome given the predictor, not whether attendance depends on bedtime. Its inference version would be "Does sleep time determine whether someone will attend class or not?" [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=23|S23]]

## Parametric versus non-parametric models

| | Parametric | Non-parametric |
| --- | --- | --- |
| Assumption | Assume a functional form (shape) of f | No rigid assumption about the form of f  [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=24\|S24]] |
| Examples | linear models, f(X) = β0 + β1X1+β2X2+… | deep neural networks, a "black box", f(X) = ? |
| Advantage | Estimating f is simplified to estimating parameters (β0, β1, β2, …); interpretable | Can fit many shapes of f; flexible  [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=24\|S24]] |
| Disadvantage | Chosen form may not capture data well; not flexible | Requires large n to get accurate estimate of f; not interpretable ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=24\|S24]]) |

In the parametric case, after the model is selected, the data are used to train or fit the model ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=24|S24]]). The linear form is f(X) = β0 + β1X1+β2X2+…, where f is the unknown function, X1, X2 are predictors and β0, β1, β2 are the parameters estimated from data. A linear model only needs the p + 1 coefficients estimated. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=30&selection=326,2,333,12|ISLP p. 20]] %%q: one only needs to estimate the p + 1 coefficients%% The catch is that the chosen model will usually not match the true form of f. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=31&selection=152,41,153,15|ISLP p. 21]] %%q: will usually not match the true unknown form of%% Non-parametric methods pay for their flexibility: a very large number of observations is required. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=32&selection=111,28,112,51|ISLP p. 22]] %%q: a very large number of observations (far more than is typically needed for a parametric approach)%%

A worked contrast on income, education and seniority ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=25|S25]]):

- Parametric: linear model, income = β0 + β1 × education + β2 × seniority; rigid shapes such as lines, planes, simple curves (e.g., quadratic); equation is simple and short. [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=25|S25]]
- Non-parametric: spline; fits the data "as close as possible while being smooth"; no rigid functional form; equation looks very complex and long. [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=25|S25]]

A rougher spline can fit the observed data perfectly yet fail to give accurate estimates on new observations (overfitting). [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=33&selection=43,0,44,12|ISLP p. 23]] %%q: the fit obtained will not yield accurate estimates of the response on new observations%% Not explained in lecture.

## Flexibility versus interpretability

The more flexible a model, the less interpretable it generally is; the choice of model depends on your goal and the data you have ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=26|S26]]). Models line up along this trade-off from Linear Regression (low flexibility, high interpretability) up through Lasso/Ridge Regression, Decision/Regression Trees, k-nearest-neighbor, Support vector machine and Ensemble models (RF, BRT) to Deep Learning ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=26|S26]]). The same trade-off holds in general. [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=34&selection=37,59,38,54|ISLP p. 24]] %%q: In general, as the flexibility of a method increases, its interpretability decreases.%%

Which kind of model to reach for depends on your goal and your data ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=27|S27]]):

| More flexible models | More interpretable models |
| --- | --- |
| Primary goal is accurate prediction | Primary goal is inference (understanding how X impacts Y)  [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=27\|S27]] |
| Large amount of data (large n) compared to the number of predictors (p) | Limited amount of data (low n) compared to p  [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=27\|S27]] |
| Relatively low noise, i.e. Var(ϵ) is small | Very noisy data, i.e. Var(ϵ) is large  [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=27\|S27]] |
| True relationship between X and Y is complex or nonlinear | We care more about inference or interpretability than predictive accuracy  [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=27\|S27]] |

## Putting it all together

Putting the pieces together, the summary is [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=28|S28]]:

| Goal of modeling | Prediction | Inference |
| --- | --- | --- |
| Priority | Predict Y as accurately as possible | Understand how predictors X relate to Y; or understand patterns within your predictors X  [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=28\|S28]] |
| Class of model | Supervised: regression and classification | Supervised, and unsupervised for patterns within X  [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=28\|S28]] |
| Best to use | Non-parametric models | Parametric models |
| Models tend to be | More flexible, less interpretable | More interpretable, less flexible  [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=28\|S28]] |

Practice by working through three scenarios. For each, decide the goal, supervised (regression or classification) or unsupervised, parametric or non-parametric, and low/med/high flexibility and interpretability ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=30|S30]]). The scenarios are: predict whether a patient survives surgery; whether study habits relate to exam score; predict brain activity from muscle movements when the relationship is complex and nonlinear ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=30|S30]]). No answers are given.

## Logistics

Homework 1 is due next Monday; read ISLP Ch 1 and Ch 2.1–2.2 ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=31|S31]], [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=33|S33]]).

## Know for the exam

- [ ] Describe a dataset's structure (observations vs. features) and distinguish quantitative from qualitative data ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=6|S6]])
- [ ] Distinguish supervised (regression vs. classification) from unsupervised learning, and classify scenarios accordingly ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=6|S6]])
- [ ] Explain the statistical learning framework for regression and compare prediction and inference as modeling goals ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=6|S6]])
- [ ] Contrast parametric and non-parametric models in terms of assumptions, flexibility and interpretability, and identify which suits a given goal or dataset ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=6|S6]])
- [ ] Write Y = f(X) + ϵ and Ŷ = f̂(X) and say what each symbol means ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=19|S19]], [[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=20|S20]])
- [ ] Classify a question as prediction or inference ([[COGS 109 Lecture 01 Slides - What is Statistical Learning.pdf#page=23|S23]])
