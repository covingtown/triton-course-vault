# COGS 118A Lecture 13: Logistic Regression Classifier

## What this lecture is about

Logistic regression is a classifier that is still linear: its decision boundary is the same hyperplane $\mathbf{w} \cdot \mathbf{x} + b = 0$ as before ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]). What changes is that the raw score $\mathbf{w} \cdot \mathbf{x} + b$ (the logit) is turned into a probability, so that it reads as a confidence ([[COGS 118A Lecture 13 Slides.pdf#page=3|S3]], [[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]). You then train the model by making the probability of every training point's true label as large as possible, which becomes minimizing a convex "soft" loss ([[COGS 118A Lecture 12 Slides.pdf#page=37|L12 S37]], [[COGS 118A Lecture 13 Slides.pdf#page=5|S5]], [[COGS 118A Lecture 13 Slides.pdf#page=7|S7]]). That loss has no closed-form minimizer ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]), so you minimize it with gradient descent, using a gradient that has a very readable form ([[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]], [[COGS 118A Lecture 12 Slides.pdf#page=47|L12 S47]]).

## Midterm II logistics

Midterm II is on 11/19/2026 (Thursday), 3:30PM-4:50PM, in Center Hall Room 115 (or arrangement) ([[COGS 118A Lecture 13 Slides.pdf#page=2|S2]]). It is open-book: you may bring as many pages of printouts and cheat sheets as you want, but LLM-powered or AI-assisted Q&A systems such as ChatGPT are not allowed ([[COGS 118A Lecture 13 Slides.pdf#page=2|S2]]). It covers material up to Tuesday's (11/17/2026) lecture ([[COGS 118A Lecture 13 Slides.pdf#page=2|S2]]), mostly support vector machines %%T 0:37%% %%T 0:41%%. Laptops and smartphones are not allowed for completing it, and a study guide and practice exam will be provided ([[COGS 118A Lecture 13 Slides.pdf#page=2|S2]]).

## Logistic regression is still a linear classifier

The setup is the one you already know ([[COGS 118A Lecture 13 Slides.pdf#page=3|S3]]):

- $\mathbf{x} \in \mathbb{R}^m$ is a data sample ([[COGS 118A Lecture 13 Slides.pdf#page=3|S3]]).
- $\mathbf{w} \in \mathbb{R}^m, b \in \mathbb{R}$ are the model parameters ([[COGS 118A Lecture 13 Slides.pdf#page=3|S3]]).
- $y \in \{-1, +1\}$ is the label prediction, with $y = \begin{cases} +1 & if\ \mathbf{w} \cdot \mathbf{x} + b \geq 0 \\ -1 & otherwise \end{cases}$ ([[COGS 118A Lecture 13 Slides.pdf#page=3|S3]])

The decision boundary is $\mathbf{x} \cdot \mathbf{w} + b = 0$, and $\mathbf{w} \cdot \mathbf{x} + b$ is called the **logit** ([[COGS 118A Lecture 13 Slides.pdf#page=3|S3]]). The classifier can be written $predict(\mathbf{x}; \mathbf{w}, b) = +1$ if the logit is $\geq 0$ and $-1$ otherwise, which is $sign(\mathbf{w} \cdot \mathbf{x} + b)$ ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]).

Everything above is a linear classifier: in 2D the boundary is a line, and in higher dimensions it is a hyperplane %%T 3:21%% %%T 3:26%%. Logistic regression adds a probability on top of this score but does not change the boundary, so it is still a linear classifier with a linear decision boundary ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]). This is very important **(instructor emphasis)** %%T 3:51%% %%T 4:18%%.

> [!warning] Common confusion
> The probability is a nonlinear function of $\mathbf{w} \cdot \mathbf{x} + b$ ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]), but that does not make the classifier nonlinear. The decision boundary is still where the linear logit equals 0 ([[COGS 118A Lecture 13 Slides.pdf#page=3|S3]], [[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]).

## From logit to probability

The logit measures your confidence in a prediction ([[COGS 118A Lecture 13 Slides.pdf#page=3|S3]]). Take UCSD admission: a high score suggests acceptance (positive) and a low score suggests rejection (negative), and what you want to know is how strongly %%T 6:15%% %%T 7:03%%. Two ways to report that, compared ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]):

| | Pros | Cons |
| --- | --- | --- |
| a. Logit $\mathbf{w} \cdot \mathbf{x} + b$ ([[COGS 118A Lecture 13 Slides.pdf#page=4\|S4]]) | direct | not comparable, not interpretable |
| b. Probability measure | explainable | non-linear |

A raw logit value tells you which side you are on but not how sure you are, because you do not know the scale behind that number. A probability fixes this: a 95% chance of admission can be compared with someone else's 60% [[COGS 118A Lecture 13 Slides.pdf#page=4|S4]] %%T 8:35%% %%T 8:56%% %%T 11:26%% %%T 11:38%%. This is why the logit gets turned into a probability.

The probability model for a data point $\mathbf{x}$ is ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]):

$$p(y=+1|\mathbf{x};\mathbf{w},b) = \frac{1}{1+e^{-(\mathbf{w}\cdot\mathbf{x}+b)}} \qquad p(y=-1|\mathbf{x};\mathbf{w},b) = \frac{1}{1+e^{(\mathbf{w}\cdot\mathbf{x}+b)}}$$ ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]])

$\mathbf{w}$, $b$ and $\mathbf{x}$ are as above, and $y \in \{-1,+1\}$ is the class ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]). The minus sign in the first exponent matters: a large positive logit makes $e^{-(\mathbf{w}\cdot\mathbf{x}+b)}$ small, so the denominator approaches 1 and the probability approaches 1. Without that minus sign a high score could not become probability 1 %%T 54:10%% %%T 54:17%%.

The same pair of formulas is also written with the exponentials in the numerator for the scalar case ([[COGS 118A Lecture 12 Slides.pdf#page=22|L12 S22]]):

$$p(y=+1|x) = \frac{e^{w \times x+b}}{1+e^{w \times x+b}} \qquad p(y=-1|x) = \frac{1}{1+e^{w \times x+b}}$$ ([[COGS 118A Lecture 12 Slides.pdf#page=22|L12 S22]])

Here $x, w, b \in \mathbb{R}$ ([[COGS 118A Lecture 12 Slides.pdf#page=22|L12 S22]]). The 2D version names the sigmoid function $\sigma(v) = \frac{1}{1+e^{(-v)}}$ and writes $p(y=+1|\mathbf{x}) = \sigma(\mathbf{w}^T\mathbf{x}+b)$ and $p(y=-1|\mathbf{x}) = \sigma(-(\mathbf{w}^T\mathbf{x}+b))$ ([[COGS 118A Lecture 12 Slides.pdf#page=29|L12 S29]]).

### Check that the two probabilities sum to one

A probability model for two labels needs $p(y=+1|\mathbf{x}) + p(y=-1|\mathbf{x}) = 1$ ([[COGS 118A Lecture 12 Slides.pdf#page=24|L12 S24]]). The check, in steps ([[COGS 118A Lecture 12 Slides.pdf#page=24|L12 S24]], [[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]):

1. Start from $\frac{1}{1+e^{-(w \times x+b)}} + \frac{1}{1+e^{(w \times x+b)}}$ ([[COGS 118A Lecture 12 Slides.pdf#page=24|L12 S24]]).
2. Multiply the top and bottom of the first term by $e^{(w \times x+b)}$ ([[COGS 118A Lecture 12 Slides.pdf#page=24|L12 S24]]). This gives $\frac{e^{(w \times x+b)}}{e^{(w \times x+b)}+1}$, since the two exponentials with opposite signs multiply to 1 %%T 13:48%% %%T 15:38%%.
3. Add the two fractions, which now share the denominator: $\frac{e^{(w \times x+b)}+1}{1+e^{(w \times x+b)}} = 1$ ([[COGS 118A Lecture 12 Slides.pdf#page=24|L12 S24]]).

Both formulas are used with $w \times x + b$ in the 1-D case and $\mathbf{w}^T\mathbf{x}+b$ in the vector case ([[COGS 118A Lecture 12 Slides.pdf#page=24|L12 S24]], [[COGS 118A Lecture 12 Slides.pdf#page=26|L12 S26]]).

### Reading the numbers

The logit values $5.5$ and $-0.5$ show how probabilities track the logit ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]):

> [!example] Worked example: two points
> - $\mathbf{x}_4$ has logit $\mathbf{w}\cdot\mathbf{x}_4+b = 5.5$. Then $p(y=+1|\mathbf{x}_4) = \frac{1}{1+e^{-5.5}} \approx 1$ and $p(y=-1|\mathbf{x}_4) = \frac{1}{1+e^{5.5}} \approx 0$. The exponential $e^{-5.5}$ is near 0, so the first probability is near 1. $e^{5.5}$ is a large number, and 1 over a large number is near 0 ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]) %%T 17:38%% %%T 18:20%% %%T 18:26%%.
> - $\mathbf{x}_5$ has logit $\mathbf{w}\cdot\mathbf{x}_5+b = -0.5$. Then $p(y=+1|\mathbf{x}_5) = \frac{1}{1+e^{0.5}} < 0.5$ and $p(y=-1|\mathbf{x}_5) = \frac{1}{1+e^{-0.5}} > 0.5$. A slightly negative logit therefore makes rejection more likely than acceptance, but only mildly. A logit of $-100$ would be an almost certain rejection ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]) %%T 19:56%% %%T 20:43%% %%T 21:04%% %%T 21:15%%.

The rule: the more positive the logit, the higher the probability of the positive label, and the more negative the logit, the higher the probability of the negative label %%T 18:37%% %%T 18:49%%. At a logit of exactly 0 both probabilities are 0.5, which is where the two curves cross at $x = -\frac{b}{w}$ in the 1-D plot ([[COGS 118A Lecture 12 Slides.pdf#page=22|L12 S22]], [[COGS 118A Lecture 12 Slides.pdf#page=24|L12 S24]]).

Far from the boundary the curves flatten: a large positive logit saturates toward probability 1, and a large negative logit toward 0 for the positive label %%T 58:45%% %%T 58:56%%. In terms of training, that is where the gradient fades, so the learning happens near the boundary %%T 59:03%% %%T 59:49%%.

### One formula for both labels

The two formulas collapse into one that does not depend on the value of $y$ ([[COGS 118A Lecture 12 Slides.pdf#page=26|L12 S26]], [[COGS 118A Lecture 12 Slides.pdf#page=32|L12 S32]]):

$$p(y|\mathbf{x}) = \frac{1}{1+e^{-y(\mathbf{w}^T\mathbf{x}+b)}}$$ ([[COGS 118A Lecture 12 Slides.pdf#page=26|L12 S26]])

$y \in \{-1,+1\}$ is the label, $\mathbf{x}, \mathbf{w} \in \mathbb{R}^m$ and $b \in \mathbb{R}$ ([[COGS 118A Lecture 12 Slides.pdf#page=26|L12 S26]], [[COGS 118A Lecture 12 Slides.pdf#page=33|L12 S33]]). Put $y = +1$ and you get the first formula, put $y = -1$ and you get the second. This is the main mathematical convenience of the logistic regression function ([[COGS 118A Lecture 12 Slides.pdf#page=26|L12 S26]]). For training points, it is written $p(y_i|\mathbf{x}_i) = \frac{1}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}$ ([[COGS 118A Lecture 12 Slides.pdf#page=33|L12 S33]]). It is worth knowing because it is what you plug into the training objective below %%T 23:03%% %%T 24:17%%.

### The decision boundary

The classifier labels a point $+1$ when its probability of being positive is at least $0.5$ ([[COGS 118A Lecture 12 Slides.pdf#page=27|L12 S27]]):

$$f(\mathbf{x};\mathbf{w},b) = \begin{cases} +1 & if\ \frac{1}{1+e^{-y(\mathbf{w}^T\mathbf{x}+b)}} \geq 0.5 \\ -1 & otherwise \end{cases}$$ ([[COGS 118A Lecture 12 Slides.pdf#page=27|L12 S27]])

and this is identical to the linear rule $f(\mathbf{x};\mathbf{w},b) = +1$ if $\mathbf{w}^T\mathbf{x}+b \geq 0$, $-1$ otherwise ([[COGS 118A Lecture 12 Slides.pdf#page=27|L12 S27]]). Here $\mathbf{x} = \begin{pmatrix} x_1 \\ x_2 \end{pmatrix}$ in the 2D picture and $\mathbf{w}$ and $b$ are the parameters ([[COGS 118A Lecture 12 Slides.pdf#page=27|L12 S27]]). The 2D plot of $y = sigmoid(w_1x_1+w_2x_2)$ is an S-shaped surface, and the decision boundary is the straight line where it crosses the 0.5 level ([[COGS 118A Lecture 12 Slides.pdf#page=31|L12 S31]]). The weights are named $w_1, w_2$ in some places and $w_0, w_1$ in others ([[COGS 118A Lecture 12 Slides.pdf#page=27|L12 S27]], [[COGS 118A Lecture 12 Slides.pdf#page=28|L12 S28]]); they are the two components of $\mathbf{w}$.

Practice question (poll-style): "Decision boundary for a logistic regression classifier?" with options A (a straight line), B (a step function), C (an S-shaped curve) and D (none of above) ([[COGS 118A Lecture 12 Slides.pdf#page=25|L12 S25]]). The marked answer is **A**, the straight line ([[COGS 118A Lecture 12 Slides.pdf#page=28|L12 S28]]), because the rule above is the linear rule in disguise ([[COGS 118A Lecture 12 Slides.pdf#page=27|L12 S27]]).

## Training: make every training point "happy"

The training set is $S_{training} = \{(\mathbf{x}_i, y_i), i = 1..n\}$, with $\mathbf{x}_i \in \mathbb{R}^m$, $y_i \in \{-1,+1\}$, and model parameters $\mathbf{w} \in \mathbb{R}^m$, $b \in \mathbb{R}$ ([[COGS 118A Lecture 12 Slides.pdf#page=33|L12 S33]]). The goal is to find the optimal $(\mathbf{w}, b)^*$ ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]).

**Intuition.** Find the best parameters $(\mathbf{w},b)^*$ to maximize the probabilities of fitting the ground-truth label $y_i$ for each $\mathbf{x}_i$ ([[COGS 118A Lecture 12 Slides.pdf#page=37|L12 S37]]). A good model makes the training samples "happy" ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]). Happy means: for each training point, the probability the model gives to that point's ground-truth label is as high as possible, near 1 %%T 37:54%% %%T 38:36%% %%T 39:34%%. An acceptance should get a high acceptance probability, and a rejection should get a high rejection probability, so each point only needs its own true label to be likely %%T 38:42%% %%T 51:54%% %%T 52:09%%.

If a trained model instead gave every admitted student a probability of acceptance of 0.001, you would conclude the parameters are doing the opposite of what you want ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]) %%T 36:09%% %%T 36:39%%.

You only track the ground-truth label's probability, because the other label's probability follows by subtraction from 1 %%T 52:15%% %%T 52:21%%.

### From a product to a loss

The three steps of the math, in order ([[COGS 118A Lecture 12 Slides.pdf#page=37|L12 S37]]):

$$(\mathbf{w},b)^* = \arg\max_{(\mathbf{w},b)} \prod_{i=1}^{n} \frac{1}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}$$ ([[COGS 118A Lecture 12 Slides.pdf#page=37|L12 S37]])

$$= \arg\max_{(\mathbf{w},b)} \ln\left(\prod_{i=1}^{n} \frac{1}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}\right)$$ ([[COGS 118A Lecture 12 Slides.pdf#page=37|L12 S37]])

$$= \arg\min_{(\mathbf{w},b)} \sum_{i=1}^{n} -\ln\left(\frac{1}{1+e^{-y_i \times (\mathbf{w}^T\mathbf{x}_i+b)}}\right)$$ ([[COGS 118A Lecture 12 Slides.pdf#page=37|L12 S37]])

$n$ is the number of training points, and $\mathbf{x}_i$ and $y_i$ are the $i$th point and its label ([[COGS 118A Lecture 12 Slides.pdf#page=33|L12 S33]]). Why each step ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]):

1. **Product, maximized.** Multiplying the per-point probabilities scores all points at once ([[COGS 118A Lecture 12 Slides.pdf#page=37|L12 S37]]).
2. **Take the log.** The log is monotonically increasing, so maximizing the product and maximizing its log pick the same parameters. The product itself is unpleasant: its derivative is much harder, since you would have to differentiate it part by part. The log turns it into a sum %%T 40:09%% %%T 40:19%% %%T 40:51%% %%T 41:48%%.
3. **Negate.** Minus is monotonically decreasing, so the maximizer becomes a minimizer, which is the usual machine learning form %%T 41:58%% %%T 40:04%%.

Writing this objective as $\mathcal{L}(\mathbf{w},b)$ ([[COGS 118A Lecture 12 Slides.pdf#page=42|L12 S42]], [[COGS 118A Lecture 12 Slides.pdf#page=44|L12 S44]]):

$$(\mathbf{w},b)^* = \arg\min_{(\mathbf{w},b)} \sum_{i=1}^{n} -\ln\left(\frac{1}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}\right) = \arg\min_{\mathbf{w},b} \mathcal{L}(\mathbf{w},b)$$ ([[COGS 118A Lecture 12 Slides.pdf#page=44|L12 S44]])

Since $-\ln\frac{1}{1+e^{-y(\mathbf{w}\cdot\mathbf{x}+b)}} = \ln(1+e^{-y(\mathbf{w}\cdot\mathbf{x}+b)})$, each term is ([[COGS 118A Lecture 12 Slides.pdf#page=40|L12 S40]], [[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]]):

$$\mathcal{L}(\mathbf{w},b) = \sum_{i=1}^n \ln(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})$$ ([[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]])

($y_i$, $\mathbf{x}_i$, $\mathbf{w}$, $b$ as above; [[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]].)

Practice question (poll-style): "which is the correct answer for the optimal solution?" ([[COGS 118A Lecture 12 Slides.pdf#page=34|L12 S34]]). The options are A: $\arg\min \sum_{i=1}^{n} -\ln(\frac{1}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}})$; B: the same sum with $\arg\max$; C: $\arg\min -\ln(\sum_{i=1}^{n} \frac{1}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}})$, the sum inside the log ([[COGS 118A Lecture 12 Slides.pdf#page=34|L12 S34]]). The marked answer is **A** ([[COGS 118A Lecture 12 Slides.pdf#page=36|L12 S36]]). B is wrong because the final step is a minimization, and C is wrong because the log is of a product turned into a sum of logs, not a log of a sum ([[COGS 118A Lecture 12 Slides.pdf#page=37|L12 S37]]).

### Worked example: a four-point training set

The handwritten training set is $S = \{(\mathbf{x}_i, y_i), i = 1..n\}$ with $\mathbf{x}_1 = (0.5, 2.5), y_1 = +1$; $\mathbf{x}_2 = (0.1, 2.0), y_2 = +1$; $\mathbf{x}_3 = (2.2, -3.0), y_3 = -1$; $\mathbf{x}_4 = (3.5, -2.0), y_4 = +1$, and $\mathbf{w} = (w_1, w_2)$ ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]). Plug each point into $-\log\frac{1}{1+e^{-y(\ldots)}}$, carrying its own label $y_i$ ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]) %%T 44:57%% %%T 45:08%%:

- Point 1 contributes $-\log\frac{1}{1+e^{-1(0.5w_1+2.5w_2+b)}}$ ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]).
- Point 2 contributes $-\log\frac{1}{1+e^{-1(0.1w_1+2.0w_2+b)}}$ ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]).
- Point 3 has label $-1$, so its term is $-\log\frac{1}{1+e^{-(-1)(2.2w_1-3.0w_2+b)}}$ ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]).
- Point 4 contributes $-\log\frac{1}{1+e^{-1(3.5w_1-2.0w_2+b)}}$ ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]).

Watch the label: it sits inside the exponent, so a negative point flips the sign of the logit in its term %%T 45:08%% %%T 46:16%%. The total is the objective to minimize over $\mathbf{w}$ and $b$ ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]) %%T 47:39%% %%T 47:46%% %%T 47:52%%.

A 1-D version uses $S_{training} = \{(-1.1,-1), (3.2,+1), (2.5,-1), (5.0,+1), (4.3,+1)\}$ ([[COGS 118A Lecture 12 Slides.pdf#page=40|L12 S40]]). Its expanded objective is

$$(w,b)^* = \arg\min_{(w,b)} \left[\ln(1+e^{(-1.1w+b)}) + \ln(1+e^{-(3.2w+b)}) + \ln(1+e^{(2.5w+b)}) + \ln(1+e^{-(5.0w+b)}) + \ln(1+e^{-(4.3w+b)})\right]$$ ([[COGS 118A Lecture 12 Slides.pdf#page=40|L12 S40]])

Each term is $\ln(1+e^{-y_i \times (w \times x_i+b)})$ for one training pair, so the two $-1$ points have a positive exponent and the three $+1$ points a negative one ([[COGS 118A Lecture 12 Slides.pdf#page=40|L12 S40]]).

### The objective is convex, with no closed form

Each term $-\log p(y|\mathbf{x}) = \log[1+e^{-y(\mathbf{w}\cdot\mathbf{x}+b)}]$ is convex, and a sum of convex functions is always convex, so the whole objective is convex ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]) %%T 48:59%% %%T 51:22%% %%T 51:28%%. There is no closed-form solution ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]), but because the objective is convex you can solve it with gradient descent and be guaranteed the global optimum %%T 49:57%% %%T 50:04%% %%T 51:31%%. The check for convexity: draw a line segment between any two points of the curve, and the segment stays above the curve %%T 1:01:18%% %%T 1:01:27%%.

> [!warning] Common confusion
> The loss function is convex. Its gradient is not described as convex (the loss function is convex, but its gradient is not) %%T 1:01:31%% %%T 1:01:38%%. Convex also does not mean closed form: here it is convex and there is no closed-form solution ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]).

## Why this loss is "soft"

The motivation is a move from a hard error to a soft one ([[COGS 118A Lecture 13 Slides.pdf#page=7|S7]]). The soft loss has three properties ([[COGS 118A Lecture 13 Slides.pdf#page=7|S7]]):

- Every data point receives a loss (there is a gradient everywhere).
- It is a loss based on the distance to the decision boundary for wrong classification, which has a gradient ([[COGS 118A Lecture 13 Slides.pdf#page=7|S7]]).
- It is the loss used in the logistic regression classifier.

The training objective is: minimize $\mathcal{L}(\mathbf{w},b) = \sum_{i=1}^{n} \ln(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})$, plotted as a smooth curve of $\ln(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})$ against $y_i(\mathbf{w}^T\mathbf{x}_i+b)$ ([[COGS 118A Lecture 13 Slides.pdf#page=7|S7]]). The label $y_i$ and the logit $\mathbf{w}^T\mathbf{x}_i+b$ are as defined above. The same motivation appears with the progression "Hard->Half-hard->Soft" ([[COGS 118A Lecture 12 Slides.pdf#page=46|L12 S46]]). A handwritten note by the curve reads "homework" and "midterm" ([[COGS 118A Lecture 13 Slides.pdf#page=7|S7]]).

## The gradient

To minimize $\mathcal{L}$ you need its derivative. Two helper rules (chain rule) are written beside the derivation: $\frac{\partial \log f(w)}{\partial w} = \frac{\partial f(w)/\partial w}{f(w)}$ and $\frac{\partial e^{-f(w)}}{\partial w} = e^{-f(w)}\frac{\partial(-f(w))}{\partial w}$ ([[COGS 118A Lecture 13 Slides.pdf#page=6|S6]]).

Starting from $\mathcal{L}(\mathbf{w},b) = \sum_{i=1}^{n}\ln(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})$ and $p(y_i|\mathbf{x}_i) = \frac{1}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}$ ([[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]]), the steps are:

1. $\frac{\partial\mathcal{L}(\mathbf{w},b)}{\partial\mathbf{w}} = \sum_{i=1}^{n}\frac{\partial\ln(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})}{\partial\mathbf{w}}$ ([[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]])
2. $= \sum_{i=1}^{n}\frac{\partial(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})/\partial\mathbf{w}}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}$ ([[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]]; derivative of a log: derivative of the inside over the inside)
3. $= \sum_{i=1}^{n}\frac{e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}(-y_i\mathbf{x}_i)}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}$ ([[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]]; the chain rule on the exponent gives $-y_i\mathbf{x}_i$)
4. $= \sum_{i=1}^{n}\frac{(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}-1)(-y_i\mathbf{x}_i)}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}$ ([[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]]; add 1 and subtract 1 in the numerator)
5. $= \sum_{i=1}^{n}\left(1-\frac{1}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}\right)(-y_i\mathbf{x}_i)$ ([[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]])
6. $= \sum_i -y_i\mathbf{x}_i(1-p(y_i|\mathbf{x}_i))$ ([[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]])

Steps 1 to 6 are copied from ([[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]]); the reasons in parentheses were worked aloud %%T 1:11:33%% %%T 1:11:52%% %%T 1:12:14%% %%T 1:14:36%%. The same result appears in handwriting with a note marking probability 1 as happy and 0 as unhappy next to $p(y_i|\mathbf{x}_i)$ ([[COGS 118A Lecture 13 Slides.pdf#page=6|S6]]). (The handwritten line there that begins with a product sign in front of the log should be a sum; the derivation uses the sum %%T 1:13:07%% %%T 1:13:15%%.)

The gradient for $b$ is the same, except the input multiplying $b$ is the constant 1 ([[COGS 118A Lecture 12 Slides.pdf#page=47|L12 S47]]) %%T 1:10:38%% %%T 1:10:47%%:

$$\nabla_b\mathcal{L}(w,b) = \sum_i -y_i \times (1-p(y_i|x_i)) \times 1 \qquad \nabla_w\mathcal{L}(w,b) = \sum_i -y_i \times (1-p(y_i|x_i)) \times x_i$$ ([[COGS 118A Lecture 12 Slides.pdf#page=47|L12 S47]])

$\nabla_b$ and $\nabla_w$ are the gradients with respect to $b$ and $w$, and $p(y_i|x_i)$ is the model's probability of the true label ([[COGS 118A Lecture 12 Slides.pdf#page=47|L12 S47]]). The multivariate forms also keep the exponential before simplifying: $\nabla_{\mathbf{w}}\mathcal{L}(\mathbf{w},b) = \sum_i\frac{-y_i\mathbf{x}_ie^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}} = \sum_i -y_i\mathbf{x}_i(1-p(y_i|\mathbf{x}_i))$ and $\nabla_b\mathcal{L}(\mathbf{w},b) = \sum_i\frac{-y_ie^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}} = \sum_i -y_i(1-p(y_i|\mathbf{x}_i))$ ([[COGS 118A Lecture 12 Slides.pdf#page=49|L12 S49]], [[COGS 118A Lecture 12 Slides.pdf#page=53|L12 S53]]).

### Reading the gradient: happy points barely move the model

Look at the factor $(1-p(y_i|\mathbf{x}_i))$ ([[COGS 118A Lecture 13 Slides.pdf#page=6|S6]]):

- If the model already gives point $i$'s true label a probability near 1 (the point is "happy"), the factor is near $1-1 = 0$ ([[COGS 118A Lecture 13 Slides.pdf#page=6|S6]]) and the point contributes almost nothing to the change %%T 1:16:26%% %%T 1:16:33%%.
- If the probability of the true label is near 0 (the point is "unhappy"), the factor is near 1 and the point pulls the parameters toward itself through the term $-y_i\mathbf{x}_i$ ([[COGS 118A Lecture 13 Slides.pdf#page=6|S6]]) %%T 1:16:48%% %%T 1:17:04%% %%T 1:17:14%%.

> [!definition] Gradient: a rule of thumb
> For a linear model $\mathbf{w}^T\mathbf{x}+b$ and a general loss $\mathcal{L}(\mathbf{w},b) = \sum_{i=1}^{n}cost(y_i, \mathbf{w}^T\mathbf{x}_i+b)$, the gradient to update $\mathbf{w}$ is nearly always a weighted combination of the inputs: $\nabla_{\mathbf{w}}\mathcal{L}(\mathbf{w},b) = \sum_i difference(y_i, \mathbf{w}^T\mathbf{x}_i+b)\mathbf{x}_i$. The larger the difference between the ground-truth label $y_i$ and the prediction, the higher the weight ([[COGS 118A Lecture 12 Slides.pdf#page=51|L12 S51]]). A point the current $(\mathbf{w},b)$ predicts well makes a small contribution (it is happy and wants no change). A point it predicts badly makes a large contribution (it is unhappy and wants the parameters to change) ([[COGS 118A Lecture 12 Slides.pdf#page=52|L12 S52]]).

Here "happy" means the model matches the point's ground-truth label. It does not mean a rejected point is moved to the accepted class %%T 1:02:17%% %%T 1:02:28%%. Not every point can be made happy: points near the boundary end up with probabilities like 0.6, and some points stay misclassified, so no algorithm makes every point in a large dataset happy %%T 1:03:42%% %%T 1:04:01%% %%T 1:05:48%% %%T 1:06:10%%.

## Gradient descent

The update for the parameters, for logistic regression ([[COGS 118A Lecture 12 Slides.pdf#page=47|L12 S47]]):

$$b_{t+1} = b_t - \lambda_t \times \nabla_b\mathcal{L}(w,b) \qquad w_{t+1} = w_t - \lambda_t \times \nabla_w\mathcal{L}(w,b)$$ ([[COGS 118A Lecture 12 Slides.pdf#page=47|L12 S47]])

$b_t$ and $w_t$ are the parameters at step $t$, and $\lambda_t$ is the step size ([[COGS 118A Lecture 12 Slides.pdf#page=47|L12 S47]], [[COGS 118A Lecture 12 Slides.pdf#page=50|L12 S50]]). Both updates use the gradients above, evaluated at the current $(\mathbf{w}_t, b_t)$ ([[COGS 118A Lecture 12 Slides.pdf#page=53|L12 S53]]).

The general procedure ([[COGS 118A Lecture 12 Slides.pdf#page=48|L12 S48]]):

1. Pick a direction $\nabla\mathcal{L}(w_t)$ ([[COGS 118A Lecture 12 Slides.pdf#page=48|L12 S48]]).
2. Pick a step size $\lambda_t$ ([[COGS 118A Lecture 12 Slides.pdf#page=48|L12 S48]]).
3. $w_{t+1} = w_t - \lambda_t \times \nabla\mathcal{L}(w_t)$, such that the function decreases ([[COGS 118A Lecture 12 Slides.pdf#page=48|L12 S48]]).
4. Repeat.

The update is written $W_{t+1} \leftarrow W_t - \lambda_t\nabla L(W_t)$, with $\lambda_t$ the step size and $L(W)$ the loss as a surface over $W$ ([[COGS 118A Lecture 12 Slides.pdf#page=50|L12 S50]]). You iterate, computing the gradient of $\mathbf{w}$ and $b$ at the current parameters, until convergence %%T 1:02:35%% %%T 1:02:47%%.

The learning rate is the stride you take. Think of someone parachuted onto a mountain at night with only a flashlight: a big stride is fast while you are far from the bottom, but near the bottom a stride that is too big can step over the optimum %%T 55:58%% %%T 56:14%% %%T 56:24%%. Facts about the algorithm ([[COGS 118A Lecture 12 Slides.pdf#page=54|L12 S54]]):

1. Gradient descent is one of the most widely used optimization methods in machine learning. ([[COGS 118A Lecture 12 Slides.pdf#page=54|L12 S54]])
2. It can be applied to both convex and non-convex functions.
3. For non-convex functions there is no guarantee of finding the globally optimal solution, but local optimums are ok in practice. ([[COGS 118A Lecture 12 Slides.pdf#page=54|L12 S54]])
4. Finding the proper learning rates (not always fixed) is an important research topic. ([[COGS 118A Lecture 12 Slides.pdf#page=54|L12 S54]])
5. Typically, you can start with a small fixed learning rate when understanding the algorithm and your problem. ([[COGS 118A Lecture 12 Slides.pdf#page=54|L12 S54]])

Because the logistic regression loss is convex, a small enough learning rate leads to the same final point no matter where you start or which learning rate you began with. This is not true for training large language models, which are not convex %%T 1:05:03%% %%T 1:05:33%% %%T 1:05:44%%.

## The fundamental assumptions about estimation in ML

Three assumptions underlie this kind of optimization ([[COGS 118A Lecture 12 Slides.pdf#page=55|L12 S55]], [[COGS 118A Lecture 12 Slides.pdf#page=56|L12 S56]]):

1. Given a $w$ (model parameter), we can always evaluate the loss $L(w)$ ([[COGS 118A Lecture 12 Slides.pdf#page=55|L12 S55]]).
2. We do not know a priori the entire shape of $L(w)$ (no access to the entire map) ([[COGS 118A Lecture 12 Slides.pdf#page=55|L12 S55]]).
3. The estimation process finds, hopefully, the "optimal" $w$ that produces the smallest $L(w)$ (the lowest point on the map) ([[COGS 118A Lecture 12 Slides.pdf#page=55|L12 S55]]).

The picture is a hiker with a flashlight who sees only the local patch of terrain. The five steps drawn: start at $w_0$, look locally, compute the gradient, take an update step $w \leftarrow w - \eta\nabla L(w)$, and repeat until convergence at a (local) minimum or basin ([[COGS 118A Lecture 12 Slides.pdf#page=56|L12 S56]]). The symbol $\eta$ there plays the role of the step size, which the other slides call $\lambda_t$ ([[COGS 118A Lecture 12 Slides.pdf#page=50|L12 S50]]).

## Know for the exam

- [ ] State the Midterm II date, time and rules (open-book, no LLM assistants, no laptops or phones) and that it covers up to the 11/17 lecture ([[COGS 118A Lecture 13 Slides.pdf#page=2|S2]]).
- [ ] Explain why logistic regression is still a linear classifier with a linear decision boundary, and say what the logit $\mathbf{w}\cdot\mathbf{x}+b$ is ([[COGS 118A Lecture 13 Slides.pdf#page=3|S3]], [[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]) **(instructor emphasis)** %%T 3:51%% %%T 4:18%%.
- [ ] Know $\mathbf{w}\cdot\mathbf{x}+b$ as the single equation to carry through the course, central to almost every modern ML method **(instructor emphasis)** ([[COGS 118A Lecture 13 Slides.pdf#page=3|S3]]) %%T 21:47%% %%T 21:56%%.
- [ ] Compare logit and probability as measures of confidence (pros and cons) ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]]).
- [ ] Write $p(y=+1|\mathbf{x})$ and $p(y=-1|\mathbf{x})$, show they sum to 1, and write the single form $p(y|\mathbf{x}) = \frac{1}{1+e^{-y(\mathbf{w}^T\mathbf{x}+b)}}$ ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]], [[COGS 118A Lecture 12 Slides.pdf#page=26|L12 S26]]).
- [ ] Say what happens to both probabilities for a logit of $5.5$, of $-0.5$, and of 0 ([[COGS 118A Lecture 13 Slides.pdf#page=4|S4]], [[COGS 118A Lecture 12 Slides.pdf#page=22|L12 S22]]).
- [ ] State the training intuition (maximize the probability of each ground-truth label) and go from the product to $\arg\min\sum -\ln p(y_i|\mathbf{x}_i)$, justifying the log and the minus ([[COGS 118A Lecture 12 Slides.pdf#page=37|L12 S37]], [[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]).
- [ ] Write the loss term for a given training point, paying attention to the sign of $y_i$ ([[COGS 118A Lecture 12 Slides.pdf#page=40|L12 S40]]).
- [ ] Say the objective is convex (sum of convex terms) with no closed-form solution, and how to check convexity with a line segment ([[COGS 118A Lecture 13 Slides.pdf#page=5|S5]]) **(instructor emphasis)** %%T 1:01:08%% %%T 1:01:27%%.
- [ ] Derive, or at least explain, $\nabla_{\mathbf{w}}\mathcal{L} = \sum_i -y_i\mathbf{x}_i(1-p(y_i|\mathbf{x}_i))$ and interpret happy versus unhappy points ([[COGS 118A Lecture 12 Slides.pdf#page=45|L12 S45]], [[COGS 118A Lecture 12 Slides.pdf#page=52|L12 S52]]). Derive it rather than memorize it %%T 43:07%% %%T 43:13%%.
- [ ] Write the gradient descent update for $\mathbf{w}$ and $b$ and say what $\lambda_t$ does ([[COGS 118A Lecture 12 Slides.pdf#page=47|L12 S47]], [[COGS 118A Lecture 12 Slides.pdf#page=54|L12 S54]]).
- [ ] Explain what convexity buys you (global optimum from gradient descent) and what is lost for non-convex functions ([[COGS 118A Lecture 12 Slides.pdf#page=54|L12 S54]]) %%T 49:57%% %%T 1:05:11%%.
- [ ] State the three fundamental assumptions about estimation ([[COGS 118A Lecture 12 Slides.pdf#page=55|L12 S55]]).
