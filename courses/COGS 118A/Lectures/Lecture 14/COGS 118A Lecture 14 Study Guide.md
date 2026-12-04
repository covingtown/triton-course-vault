# COGS 118A Lecture 14: Support Vector Machine

## What this lecture is about

Logistic regression turns a linear classifier's score into a probability and is trained by minimizing a soft loss with gradient descent [[COGS 118A Lecture 14 Slides.pdf#page=3|S3]][[COGS 118A Lecture 14 Slides.pdf#page=35|S35]]. The first part re-teaches that story: the probability model, the decision boundary, the loss, the gradient and the gradient descent algorithm [[COGS 118A Lecture 14 Slides.pdf#page=36|S36]][[COGS 118A Lecture 14 Slides.pdf#page=37|S37]]. The second part starts the support vector machine (SVM), which is still a linear classifier, $sign(\mathbf{w} \cdot \mathbf{x} + b)$, but also asks for a large margin around the decision boundary [[COGS 118A Lecture 14 Slides.pdf#page=38|S38]][[COGS 118A Lecture 14 Slides.pdf#page=40|S40]]. You will learn how to compute the margin width, why it ties to $\|\mathbf{w}\|$, and how the margin plus the hinge loss gives a trainable objective [[COGS 118A Lecture 14 Slides.pdf#page=45|S45]][[COGS 118A Lecture 14 Slides.pdf#page=55|S55]][[COGS 118A Lecture 14 Slides.pdf#page=59|S59]].

This guide covers S1-S60, what was taught in class; the last thing shown was the SVM gradient on [[COGS 118A Lecture 14 Slides.pdf#page=60|S60]] %%T 1:17:02%%. Slides S61-S68 (the non-separable case restated, gradient descent, convexity and logistic-regression-vs-SVM polls, and a loss comparison) were not covered in class and are not part of this guide.

## Midterm II logistics

Midterm II is on 11/19/2026 (Thursday), 3:30PM-4:50PM, in Center Hall Room 115 (or arrangement) [[COGS 118A Lecture 14 Slides.pdf#page=2|S2]]. It is open-book: you may bring as many pages of printouts and cheat sheets as you want, but LLM-powered or AI-assisted Q&A systems such as ChatGPT are not allowed [[COGS 118A Lecture 14 Slides.pdf#page=2|S2]]. Laptops and smartphones are not allowed for completing the exam [[COGS 118A Lecture 14 Slides.pdf#page=2|S2]]. It covers material up to Tuesday's (11/17/2026) lecture [[COGS 118A Lecture 14 Slides.pdf#page=2|S2]]. A study guide with a practice exam is provided [[COGS 118A Lecture 14 Slides.pdf#page=2|S2]]; the study guide is already posted and the practice exam is coming soon %%T 0:26%%. The setting is much the same as Midterm I %%T 0:19%%.

## Part 1: Logistic regression (recap)

### The model and its decision boundary

Logistic regression turns the hard classification error (0 or 1) into a soft measure with the sigmoid function $\sigma(v) = \frac{1}{1+e^{-v}}$ [[COGS 118A Lecture 14 Slides.pdf#page=36|S36]]. Three properties make it appealing: it maps any value in $(-\infty, \infty)$ to a normalized value in $(0,1)$, it has a nice gradient form, and its training objective is convex [[COGS 118A Lecture 14 Slides.pdf#page=36|S36]].

For a label $y \in \{-1,+1\}$ [[COGS 118A Lecture 14 Slides.pdf#page=8|S8]] and input $\mathbf{x}$, the probabilities are:

$$p(y=+1|\mathbf{x}) = \frac{1}{1+e^{-(\mathbf{w}^T\mathbf{x}+b)}} \qquad p(y=-1|\mathbf{x}) = \frac{1}{1+e^{(\mathbf{w}^T\mathbf{x}+b)}}$$ [[COGS 118A Lecture 14 Slides.pdf#page=8|S8]]

Here $\mathbf{w}$ is the weight vector, $b$ the bias and $\mathbf{x}$ the input [[COGS 118A Lecture 14 Slides.pdf#page=8|S8]]. The two probabilities add to 1 [[COGS 118A Lecture 14 Slides.pdf#page=8|S8]]. Both fit into one formula that does not depend on the value of $y$, which is the main mathematical convenience of the model [[COGS 118A Lecture 14 Slides.pdf#page=8|S8]]:

$$p(y|\mathbf{x}) = \frac{1}{1+e^{-y(\mathbf{w}^T\mathbf{x}+b)}}$$ [[COGS 118A Lecture 14 Slides.pdf#page=8|S8]]

In one dimension ($x, w, b \in \mathbb{R}$) the two probability curves cross at $x = -\frac{b}{w}$, where $p(y=+1|x) = p(y=-1|x) = 0.5$; that point is the decision boundary [[COGS 118A Lecture 14 Slides.pdf#page=5|S5]]. Left of it one class is more probable, right of it the other %%T 11:08%%.

The classifier labels a point $+1$ when $\frac{1}{1+e^{-(\mathbf{w}^T\mathbf{x}+b)}} \geq 0.5$ and $-1$ otherwise [[COGS 118A Lecture 14 Slides.pdf#page=7|S7]]. This is identical to labeling it $+1$ when $\mathbf{w}^T\mathbf{x}+b \geq 0$ [[COGS 118A Lecture 14 Slides.pdf#page=7|S7]][[COGS 118A Lecture 14 Slides.pdf#page=9|S9]]. The reason: $e^{-0}=1$, so the probability is exactly 0.5 at a score of 0, and a positive score makes $e^{-\text{score}} < 1$, so $1+e^{-\text{score}} < 2$ and the probability exceeds 0.5 [[COGS 118A Lecture 14 Slides.pdf#page=7|S7]] %%T 16:48%%. So the decision boundary is linear (a line in 2D, a hyperplane in higher dimensions) [[COGS 118A Lecture 14 Slides.pdf#page=7|S7]] %%T 19:45%%. This is very important **(instructor emphasis)** [[COGS 118A Lecture 14 Slides.pdf#page=7|S7]] %%T 19:13%%.

> [!warning] Common confusion
> The probability curve is nonlinear (an S shape), but the decision boundary is not. A probability formulation does not make the classifier nonlinear. Thresholding the probability at 0.5 is the same as thresholding the linear score at 0 [[COGS 118A Lecture 14 Slides.pdf#page=7|S7]] %%T 15:14%% %%T 22:04%%. The probability is there to express confidence, like an admissions office telling you "90% chance" instead of "score 0.9" %%T 18:17%%.

Because the boundary is linear, logistic regression cannot solve the XOR problem (positives and negatives arranged in opposite corners); a nonlinear classifier is needed [[COGS 118A Lecture 14 Slides.pdf#page=9|S9]] %%T 21:04%% %%T 21:36%%.

In the 2D case, the same probability is written with the sigmoid, $p(y=+1|\mathbf{x}) = \sigma(\mathbf{w}^T\mathbf{x}+b)$ and $p(y=-1|\mathbf{x}) = \sigma(-(\mathbf{w}^T\mathbf{x}+b))$ [[COGS 118A Lecture 14 Slides.pdf#page=11|S11]]. The sigmoid is covered in more depth in a later course (COGS 181) [[COGS 118A Lecture 14 Slides.pdf#page=11|S11]].

### Why it is called "regression"

Logistic regression is a classifier. The word "regression" refers to fitting the discriminative probabilities, not to solving a regression problem on the label itself [[COGS 118A Lecture 14 Slides.pdf#page=35|S35]] %%T 51:44%%.

### Training: from probability to loss

The training set is $S_{training} = \{(\mathbf{x}_i, y_i), i = 1..n\}$ with $\mathbf{x}_i \in \mathbb{R}^m$ and $y_i \in \{-1,+1\}$. The model parameters are $\mathbf{w} \in \mathbb{R}^m$ and $b \in \mathbb{R}$ [[COGS 118A Lecture 14 Slides.pdf#page=14|S14]]. The intuition is to find the parameters $(\mathbf{w},b)^*$ that maximize the probability of fitting the ground-truth label $y_i$ for each $\mathbf{x}_i$ [[COGS 118A Lecture 14 Slides.pdf#page=17|S17]].

Converting that maximization into the loss takes three steps [[COGS 118A Lecture 14 Slides.pdf#page=17|S17]]:

1. Maximize the product over samples: $(\mathbf{w},b)^* = \arg\max_{(\mathbf{w},b)} \prod_{i=1}^n \frac{1}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}$ [[COGS 118A Lecture 14 Slides.pdf#page=17|S17]].
2. Take the log, which does not change the maximizer because the log is monotonically increasing [[COGS 118A Lecture 14 Slides.pdf#page=17|S17]] %%T 25:37%%: $\arg\max_{(\mathbf{w},b)} \ln(\prod_{i=1}^n \frac{1}{1+e^{-y_i(\mathbf{w}^T x_i+b)}})$.
3. Put a minus sign in front and minimize instead (a minus sign is monotonically decreasing, so it flips max to min) [[COGS 118A Lecture 14 Slides.pdf#page=17|S17]] %%T 25:48%%. The log of a product becomes a sum of logs [[COGS 118A Lecture 14 Slides.pdf#page=17|S17]] %%T 27:26%%: $\arg\min_{(\mathbf{w},b)} \sum_{i=1}^n -\ln(\frac{1}{1+e^{-y_i\times(\mathbf{w}^T\mathbf{x}_i+b)}})$.

Written without the fraction, this is the loss [[COGS 118A Lecture 14 Slides.pdf#page=19|S19]]

$$\mathcal{L}(\mathbf{w},b) = \sum_{i=1}^n \ln(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})$$ [[COGS 118A Lecture 14 Slides.pdf#page=3|S3]][[COGS 118A Lecture 14 Slides.pdf#page=19|S19]]

where $n$ is the number of training samples, $y_i$ the label and $\mathbf{x}_i$ the input of sample $i$ [[COGS 118A Lecture 14 Slides.pdf#page=3|S3]][[COGS 118A Lecture 14 Slides.pdf#page=19|S19]]. Minimizing it is the same as $(\mathbf{w},b)^* = \arg\min_{(\mathbf{w},b)} \mathcal{L}(\mathbf{w},b)$ [[COGS 118A Lecture 14 Slides.pdf#page=20|S20]].

> [!warning] Common confusion
> Given the three candidate answers, the correct one is $\arg\min \sum_{i=1}^n -\ln(\ldots)$: minimize, with the log inside the summation [[COGS 118A Lecture 14 Slides.pdf#page=15|S15]]. Wrong versions use $\arg\max$ with the minus sign (the sign must flip the max to a min), or put the log outside a summation, $-\ln(\sum_i \ldots)$ [[COGS 118A Lecture 14 Slides.pdf#page=15|S15]][[COGS 118A Lecture 14 Slides.pdf#page=16|S16]]. A log of a sum is not a sum of logs, and only a log of a product is [[COGS 118A Lecture 14 Slides.pdf#page=16|S16]] %%T 26:38%%. This max-to-min transformation is a common process for nearly every machine learning model you will meet [[COGS 118A Lecture 14 Slides.pdf#page=15|S15]], so keep the details straight (min versus max, log inside versus outside) **(instructor emphasis)** %%T 31:08%%.

> [!example] Worked example
> Training set $S_{training} = \{(-1.1,-1), (3.2,+1), (2.5,-1), (5.0,+1), (4.3,+1)\}$, written as pairs $(x_i, y_i)$ [[COGS 118A Lecture 14 Slides.pdf#page=18|S18]]. Plugging each pair into the loss gives
> $$(w,b)^* = \arg\min_{(w,b)}[\ln(1+e^{(-1.1w+b)}) + \ln(1+e^{-(3.2w+b)}) + \ln(1+e^{(2.5w+b)}) + \ln(1+e^{-(5.0w+b)}) + \ln(1+e^{-(4.3w+b)})]$$
> This is the loss function you minimize for this training set [[COGS 118A Lecture 14 Slides.pdf#page=19|S19]]. Each term has the sign of its label built in: the negative samples (labels $-1$) give $e^{+(\ldots)}$ and the positive ones $e^{-(\ldots)}$ [[COGS 118A Lecture 14 Slides.pdf#page=19|S19]].

### What the loss rewards

Each term $\ln(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})$ takes values in $[0,+\infty)$ [[COGS 118A Lecture 14 Slides.pdf#page=3|S3]]. It is smallest when $y_i(\mathbf{w}\cdot\mathbf{x}_i+b)$ is very positive [[COGS 118A Lecture 14 Slides.pdf#page=3|S3]]: for $y_i=+1$ that means $\mathbf{w}\cdot\mathbf{x}_i+b$ is very positive (for example 10), and for $y_i=-1$ it means $\mathbf{w}\cdot\mathbf{x}_i+b$ is very negative (for example $-10$) [[COGS 118A Lecture 14 Slides.pdf#page=3|S3]]. Then $e^{-10} \approx 0$, so the term is about $\ln(1+0) = 0$ [[COGS 118A Lecture 14 Slides.pdf#page=3|S3]]. A sample in that state is "happy" [[COGS 118A Lecture 14 Slides.pdf#page=3|S3]]. The value does not have to reach infinity: the exponential is already near zero at about 10 %%T 5:07%%.

Every data point gets a loss, and the loss grows with the distance to the decision boundary on the wrong side, so there is a gradient everywhere [[COGS 118A Lecture 14 Slides.pdf#page=3|S3]][[COGS 118A Lecture 14 Slides.pdf#page=23|S23]]. This is the move from a hard error to a soft error [[COGS 118A Lecture 14 Slides.pdf#page=3|S3]]. The curve of the loss against $y_i(\mathbf{w}^T\mathbf{x}_i+b)$ is convex, and a sum of convex functions is convex, so gradient descent can be used on it with confidence [[COGS 118A Lecture 14 Slides.pdf#page=3|S3]] %%T 8:50%% %%T 8:55%%. The loss is worth studying closely because the SVM changes the loss next %%T 9:12%% %%T 9:37%%. Not every sample can be made happy at once; the aim is to make as many as possible as happy as possible, not necessarily to reach zero loss %%T 33:12%% %%T 34:07%%.

### The gradient and the "unhappiness" rule of thumb

Differentiating the loss with respect to $\mathbf{w}$ [[COGS 118A Lecture 14 Slides.pdf#page=22|S22]]:

1. $\frac{\partial \mathcal{L}(\mathbf{w},b)}{\partial \mathbf{w}} = \sum_{i=1}^n \frac{\partial \ln(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})}{\partial \mathbf{w}}$ [[COGS 118A Lecture 14 Slides.pdf#page=22|S22]].
2. Chain rule: $= \sum_{i=1}^n \frac{e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}(-y_i\mathbf{x}_i)}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}}$ [[COGS 118A Lecture 14 Slides.pdf#page=22|S22]].
3. Rewrite the numerator with $e^{-y_i(\ldots)} = (1+e^{-y_i(\ldots)}) - 1$, which gives $\sum_{i=1}^n (1 - \frac{1}{1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)}})(-y_i\mathbf{x}_i)$ [[COGS 118A Lecture 14 Slides.pdf#page=22|S22]].
4. Recognize the probability: $= \sum_i -y_i\mathbf{x}_i(1-p(y_i|\mathbf{x}_i))$ [[COGS 118A Lecture 14 Slides.pdf#page=22|S22]].

The result, for both parameters [[COGS 118A Lecture 14 Slides.pdf#page=26|S26]][[COGS 118A Lecture 14 Slides.pdf#page=30|S30]]:

$$\nabla_{\mathbf{w}}\mathcal{L}(\mathbf{w},b) = \sum_i -y_i\mathbf{x}_i(1-p(y_i|\mathbf{x}_i)) \qquad \nabla_b\mathcal{L}(\mathbf{w},b) = \sum_i -y_i(1-p(y_i|\mathbf{x}_i))$$ [[COGS 118A Lecture 14 Slides.pdf#page=26|S26]][[COGS 118A Lecture 14 Slides.pdf#page=30|S30]]

Here $\nabla_{\mathbf{w}}$ and $\nabla_b$ are the gradients of $\mathcal{L}$ with respect to $\mathbf{w}$ and $b$ [[COGS 118A Lecture 14 Slides.pdf#page=26|S26]]. The bias $b$ can be treated as a special weight by multiplying it with a constant feature value of 1 (write $\mathbf{w}\cdot\mathbf{x}+b$ as $(\mathbf{w},b)\cdot(\mathbf{x},1)$), which is why the $b$ gradient is the $\mathbf{w}$ gradient with $\mathbf{x}_i$ replaced by 1 [[COGS 118A Lecture 14 Slides.pdf#page=24|S24]] %%T 45:25%% %%T 46:12%%.

Each term in the sum has three parts [[COGS 118A Lecture 14 Slides.pdf#page=22|S22]][[COGS 118A Lecture 14 Slides.pdf#page=24|S24]]:

- $-y_i$: the ground-truth label [[COGS 118A Lecture 14 Slides.pdf#page=22|S22]].
- $(1-p(y_i|\mathbf{x}_i))$: the "unhappiness" of sample $i$. It is near 0 when the model gives the true label high probability and large when it does not [[COGS 118A Lecture 14 Slides.pdf#page=22|S22]][[COGS 118A Lecture 14 Slides.pdf#page=24|S24]].
- $\mathbf{x}_i$: the data [[COGS 118A Lecture 14 Slides.pdf#page=22|S22]].

The sum is the amount of change to make at every training step [[COGS 118A Lecture 14 Slides.pdf#page=22|S22]]. Only unhappy samples contribute much; a happy sample, where $1-p$ is near 0, contributes almost nothing, and the more unhappy a sample is, the more it pulls on the change [[COGS 118A Lecture 14 Slides.pdf#page=22|S22]][[COGS 118A Lecture 14 Slides.pdf#page=29|S29]] %%T 40:19%% %%T 40:45%%.

This is the general rule of thumb for a linear model $\mathbf{w}^T\mathbf{x}+b$ with a general loss $\mathcal{L}(\mathbf{w},b) = \sum_{i=1}^n cost(y_i, \mathbf{w}^T\mathbf{x}_i+b)$: the gradient for $\mathbf{w}$ is nearly always a weighted combination of the inputs, $\nabla_{\mathbf{w}}\mathcal{L}(\mathbf{w},b) = \sum_i difference(y_i, \mathbf{w}^T\mathbf{x}_i+b)\,\mathbf{x}_i$ [[COGS 118A Lecture 14 Slides.pdf#page=28|S28]]. The "difference" (unhappiness) is the weight on $\mathbf{x}_i$: the larger the gap between label and prediction, the higher the weight [[COGS 118A Lecture 14 Slides.pdf#page=28|S28]]. If the current parameters predict $\mathbf{x}_i$ well, it contributes little; if they predict it badly, it makes a large contribution [[COGS 118A Lecture 14 Slides.pdf#page=29|S29]]. This is a guiding principle for nearly every model trained with gradient descent, whatever the loss %%T 39:25%% %%T 48:15%%. Keep it in mind for the SVM gradient below.

### Gradient descent

Gradient descent minimizes $\mathcal{L}$ by repeating these steps [[COGS 118A Lecture 14 Slides.pdf#page=25|S25]][[COGS 118A Lecture 14 Slides.pdf#page=37|S37]]:

1. Pick a direction $\nabla\mathcal{L}(\mathbf{w}_t, b_t)$ [[COGS 118A Lecture 14 Slides.pdf#page=37|S37]].
2. Pick a step size $\lambda_t$ [[COGS 118A Lecture 14 Slides.pdf#page=37|S37]].
3. Update $\mathbf{w}_{t+1} = \mathbf{w}_t - \lambda_t \times \nabla_{\mathbf{w}}\mathcal{L}(\mathbf{w}_t,b_t)$ and $b_{t+1} = b_t - \lambda_t \times \nabla_b\mathcal{L}(\mathbf{w}_t,b_t)$, such that the function decreases [[COGS 118A Lecture 14 Slides.pdf#page=37|S37]].
4. Repeat [[COGS 118A Lecture 14 Slides.pdf#page=25|S25]].

Here $t$ indexes the step, $\mathbf{w}_t, b_t$ are the current parameters and $\lambda_t$ is the step size [[COGS 118A Lecture 14 Slides.pdf#page=27|S27]][[COGS 118A Lecture 14 Slides.pdf#page=30|S30]], also called the learning rate %%T 49:24%%. For logistic regression, substitute the gradients above [[COGS 118A Lecture 14 Slides.pdf#page=30|S30]].

The algorithm rests on three assumptions [[COGS 118A Lecture 14 Slides.pdf#page=32|S32]][[COGS 118A Lecture 14 Slides.pdf#page=33|S33]]:

1. For any $\mathbf{w}$ you can always evaluate the loss $\mathcal{L}(\mathbf{w})$ [[COGS 118A Lecture 14 Slides.pdf#page=32|S32]].
2. You do not know the entire shape of $\mathcal{L}(\mathbf{w})$ in advance (no access to the entire map) [[COGS 118A Lecture 14 Slides.pdf#page=32|S32]].
3. The estimation process hopefully finds the $\mathbf{w}$ with the smallest $\mathcal{L}(\mathbf{w})$ (the lowest point on the map) [[COGS 118A Lecture 14 Slides.pdf#page=32|S32]].

Picture being parachuted onto the loss map at night with a flashlight [[COGS 118A Lecture 14 Slides.pdf#page=32|S32]]: computing the gradient is turning on the flashlight, you move, and how far you move is the learning rate %%T 49:11%% %%T 49:24%%. Whether you land at the global minimum depends on the function being convex %%T 49:36%%.

Key facts about gradient descent [[COGS 118A Lecture 14 Slides.pdf#page=31|S31]]:

- It is one of the most widely used optimization methods in machine learning. [[COGS 118A Lecture 14 Slides.pdf#page=31|S31]]
- It can be applied to convex and non-convex functions. [[COGS 118A Lecture 14 Slides.pdf#page=31|S31]]
- For non-convex functions there is no guarantee of finding the global optimum, but local optima are fine in practice. [[COGS 118A Lecture 14 Slides.pdf#page=31|S31]]
- Finding proper learning rates (not always fixed) is an important research topic. [[COGS 118A Lecture 14 Slides.pdf#page=31|S31]]
- When learning the algorithm, start with a small fixed learning rate. [[COGS 118A Lecture 14 Slides.pdf#page=31|S31]]

### Pros and cons

| Pros | Cons |
| --- | --- |
| It is well-normalized [[COGS 118A Lecture 14 Slides.pdf#page=34\|S34]] | Indirect loss function [[COGS 118A Lecture 14 Slides.pdf#page=34\|S34]] |
| Easy to turn into probability [[COGS 118A Lecture 14 Slides.pdf#page=34\|S34]] | Dependent on a good feature set [[COGS 118A Lecture 14 Slides.pdf#page=34\|S34]] |
| Easy to implement [[COGS 118A Lecture 14 Slides.pdf#page=34\|S34]] | Weak on feature selection [[COGS 118A Lecture 14 Slides.pdf#page=34\|S34]] |

The cons are listed without explanation. One illustration: the sigmoid is flat at its two ends, so a sample in a saturated region barely changes the loss, and only a small active region matters. The analogy given is a billionaire for whom 1,000 dollars more changes nothing, versus a middle-class person for whom it does [[COGS 118A Lecture 14 Slides.pdf#page=34|S34]] %%T 49:57%% %%T 50:46%% %%T 51:09%%. This is described as a major problem of logistic regression, and the SVM is introduced as a fix %%T 51:18%% %%T 51:22%%.

### Take-home message

- Logistic regression is still a linear classifier but with a probability output [[COGS 118A Lecture 14 Slides.pdf#page=35|S35]].
- It can be trained with gradient descent [[COGS 118A Lecture 14 Slides.pdf#page=35|S35]].
- The "regression" refers to fitting the discriminative probabilities [[COGS 118A Lecture 14 Slides.pdf#page=35|S35]].
- It is widely used in practice, especially in modern deep learning [[COGS 118A Lecture 14 Slides.pdf#page=35|S35]].

## Part 2: Support vector machine

### Same linear model, new goal

The SVM uses the same linear model: $f(\mathbf{x};\mathbf{w},b) = \langle\mathbf{w},\mathbf{x}\rangle + b = \mathbf{w}\cdot\mathbf{x}+b = \mathbf{w}^T\mathbf{x}+b$, with $\mathbf{x} \in \mathbb{R}^m$, $\mathbf{w} \in \mathbb{R}^m$ and $b \in \mathbb{R}$ [[COGS 118A Lecture 14 Slides.pdf#page=39|S39]]. The prediction is the sign of the score, $sign(\mathbf{w}\cdot\mathbf{x}+b)$ [[COGS 118A Lecture 14 Slides.pdf#page=38|S38]] %%T 53:03%%. The job is to find the optimal $\mathbf{w}$ and $b$ [[COGS 118A Lecture 14 Slides.pdf#page=39|S39]]. What the SVM adds is the margin, another level of confidence %%T 54:02%% %%T 54:10%%.

### Why a large margin

Take a classifier for infants versus elderly people. Almost nobody confuses the two, so there is a wide band between the groups with no data [[COGS 118A Lecture 14 Slides.pdf#page=40|S40]] %%T 54:57%% %%T 55:45%%. A slightly changed infant still falls on the infant side, so the margin is large [[COGS 118A Lecture 14 Slides.pdf#page=40|S40]] %%T 56:38%%. Telling a high-school senior from a college freshman is much harder because the groups overlap, as the two differ by about a year %%T 54:35%%.

Now suppose the only goal is zero training error. Several boundaries separate the training data equally well, so they have the same training error %%T 57:11%% %%T 57:21%%. But one of them can sit very close to a training point [[COGS 118A Lecture 14 Slides.pdf#page=41|S41]]: the small margin there means a slight change to that sample at test time pushes it across the boundary %%T 57:30%% %%T 57:42%%. The problem is the classifier, not the data %%T 57:45%%. So the goal becomes two things at once: near-zero training error and a good margin, so that a small perturbation of a sample does not flip its label %%T 58:30%% %%T 58:50%%.

### Margin and the size of $\mathbf{w}$

The boundary comes with two parallel lines, $\mathbf{w}^T\mathbf{x}+b = +1$ and $\mathbf{w}^T\mathbf{x}+b = -1$, and the margin is the gap between them [[COGS 118A Lecture 14 Slides.pdf#page=43|S43]][[COGS 118A Lecture 14 Slides.pdf#page=45|S45]]. The same data and the same side of the boundary can come with a large or a small margin, depending on the size of $\mathbf{w}$:

- $\|\mathbf{w}\|_2 = 0.01$ gives widely separated $+1$ and $-1$ lines [[COGS 118A Lecture 14 Slides.pdf#page=43|S43]]. A point with $\mathbf{w}^T\mathbf{x}+b = 0.3$ falls between those two lines, inside the margin [[COGS 118A Lecture 14 Slides.pdf#page=43|S43]].
- $\|\mathbf{w}\|_2 = 10{,}000$ squeezes the two lines almost on top of each other [[COGS 118A Lecture 14 Slides.pdf#page=44|S44]].

So $\mathbf{w}$ is not a unit vector, and its length sets the margin [[COGS 118A Lecture 14 Slides.pdf#page=41|S41]][[COGS 118A Lecture 14 Slides.pdf#page=50|S50]] %%T 1:14:08%%. A small $\|\mathbf{w}\|$ means a large margin [[COGS 118A Lecture 14 Slides.pdf#page=43|S43]][[COGS 118A Lecture 14 Slides.pdf#page=44|S44]].

### Computing the margin width

The steps are [[COGS 118A Lecture 14 Slides.pdf#page=45|S45]][[COGS 118A Lecture 14 Slides.pdf#page=47|S47]][[COGS 118A Lecture 14 Slides.pdf#page=49|S49]]:

1. The positive plane is $\mathbf{w}\cdot\mathbf{x}+b=+1$ and the negative plane is $\mathbf{w}\cdot\mathbf{x}+b=-1$. The shortest distance between them is the margin $M$ [[COGS 118A Lecture 14 Slides.pdf#page=45|S45]].
2. Take any point $\mathbf{x}^-$ on the negative plane, so $\mathbf{w}^T\mathbf{x}^- + b = -1$ [[COGS 118A Lecture 14 Slides.pdf#page=47|S47]].
3. Move from $\mathbf{x}^-$ to the positive plane by the shortest route, which is along $\mathbf{w}$, perpendicular to the planes [[COGS 118A Lecture 14 Slides.pdf#page=45|S45]] %%T 1:05:36%%. The point reached is $\mathbf{x}^+ = \mathbf{x}^- + \lambda\mathbf{w}$, with $\lambda \in \mathbb{R}$ a scalar that is unknown for the moment [[COGS 118A Lecture 14 Slides.pdf#page=47|S47]].
4. $\mathbf{x}^+$ is on the positive plane, so $\mathbf{w}^T\mathbf{x}^+ + b = +1$ [[COGS 118A Lecture 14 Slides.pdf#page=47|S47]].
5. Substitute: $\mathbf{w}^T(\mathbf{x}^-+\lambda\mathbf{w}) + b = +1$, i.e. $\mathbf{w}^T\mathbf{x}^- + \mathbf{w}^T\lambda\mathbf{w} + b = +1$ [[COGS 118A Lecture 14 Slides.pdf#page=49|S49]].
6. Subtract $\mathbf{w}^T\mathbf{x}^-+b=-1$ from it: $\lambda\mathbf{w}^T\mathbf{w} = 2$, so $\lambda = \frac{2}{\mathbf{w}^T\mathbf{w}}$ (written $\frac{2}{\langle\mathbf{w},\mathbf{w}\rangle}$ in the original notation) [[COGS 118A Lecture 14 Slides.pdf#page=49|S49]].
7. The margin is the length of the step: $M = \|\mathbf{x}^+-\mathbf{x}^-\|_2 = \|\lambda\mathbf{w}\|_2$ [[COGS 118A Lecture 14 Slides.pdf#page=47|S47]]. With $\|\mathbf{w}\|_2 = \sqrt{\mathbf{w}^T\mathbf{w}}$, this gives $M = \|\lambda\mathbf{w}\|_2 = \frac{2\sqrt{\mathbf{w}^T\mathbf{w}}}{\mathbf{w}^T\mathbf{w}} = \frac{2}{\sqrt{\mathbf{w}^T\mathbf{w}}}$ [[COGS 118A Lecture 14 Slides.pdf#page=47|S47]].

$$M = \frac{2}{\sqrt{\mathbf{w}^T\mathbf{w}}}, \qquad \mathbf{w}^T\mathbf{w} = \|\mathbf{w}\|^2$$ [[COGS 118A Lecture 14 Slides.pdf#page=46|S46]][[COGS 118A Lecture 14 Slides.pdf#page=47|S47]]

Here $\mathbf{x}^+$ and $\mathbf{x}^-$ are points on the $+1$ and $-1$ planes, $\lambda$ is the scalar step along $\mathbf{w}$, and $M$ is the margin width [[COGS 118A Lecture 14 Slides.pdf#page=46|S46]][[COGS 118A Lecture 14 Slides.pdf#page=47|S47]]. The $\lambda$ here has nothing to do with an eigenvalue at this point %%T 1:07:30%%.

Why does maximizing the margin mean shrinking $\mathbf{w}$? Because $M = \frac{2}{\sqrt{\mathbf{w}^T\mathbf{w}}}$ grows as $\|\mathbf{w}\|$ falls [[COGS 118A Lecture 14 Slides.pdf#page=47|S47]]. If you only wanted a larger margin, $\mathbf{w}$ would have infinitely small magnitude (not a unit vector, not a large one) [[COGS 118A Lecture 14 Slides.pdf#page=50|S50]]. The margin alone is not the goal, though: the training error must stay low too [[COGS 118A Lecture 14 Slides.pdf#page=45|S45]].

### Why margin: regularization

A margin is the way researchers "regularize" a classifier, and regularization is used to prevent overfitting [[COGS 118A Lecture 14 Slides.pdf#page=46|S46]]. Margin is tied to generalization through the bound $e_{testing} \leq e_{training} + \sqrt{\frac{h(\log(2n/h+1))-\log(\eta/4)}{n}}$, and poses the question of why the square-root term is related to $\|\mathbf{w}\|^2$ [[COGS 118A Lecture 14 Slides.pdf#page=46|S46]]. The symbols $h$, $n$ and $\eta$ are not defined, and the question is not answered. Not explained in lecture.

### The separable SVM objective

In the separable case all positive and negative points are perfectly separable [[COGS 118A Lecture 14 Slides.pdf#page=52|S52]]. Maximizing $\frac{2}{\sqrt{\mathbf{w}^T\mathbf{w}}}$ is equivalent to minimizing $\mathbf{w}^T\mathbf{w} = \|\mathbf{w}\|^2$ [[COGS 118A Lecture 14 Slides.pdf#page=52|S52]]. The SVM problem is

$$\arg\min_{\mathbf{w}} \tfrac{1}{2}\|\mathbf{w}\|^2 \quad \text{subject to } y_i(\mathbf{w}^T\mathbf{x}+b) - 1 \geq 0$$ [[COGS 118A Lecture 14 Slides.pdf#page=52|S52]]

where $y_i$ is the label of sample $i$ and the constraint requires every sample to be on its correct side of its plane [[COGS 118A Lecture 14 Slides.pdf#page=52|S52]].

### Hinge loss and the combined objective

The hinge function is $(1-v)_+ = \max(0, 1-v)$ [[COGS 118A Lecture 14 Slides.pdf#page=55|S55]]. It is zero for $v \geq 1$ and grows linearly as $v$ falls below 1 [[COGS 118A Lecture 14 Slides.pdf#page=55|S55]][[COGS 118A Lecture 14 Slides.pdf#page=56|S56]]. Using it as the training loss, with the margin term, gives

$$\arg\min_{\mathbf{w}} \tfrac{1}{2}\|\mathbf{w}\|^2 + C \times \sum_{i=1}^n (1-y_i\times(\mathbf{w}^T\mathbf{x}_i+b))_+$$ [[COGS 118A Lecture 14 Slides.pdf#page=55|S55]]

Here $C$ weights the hinge loss against the margin term [[COGS 118A Lecture 14 Slides.pdf#page=55|S55]][[COGS 118A Lecture 14 Slides.pdf#page=58|S58]]. The hinge sum is the training error, $\tfrac12\|\mathbf{w}\|^2$ is the inverse of the margin, and the whole objective is convex [[COGS 118A Lecture 14 Slides.pdf#page=55|S55]] %%T 1:16:20%% %%T 1:16:36%%. The hinge loss is not smooth everywhere but it is convex, and a sum of convex functions is convex, so gradient descent applies %%T 1:16:41%% %%T 1:16:52%%.

### The non-separable case

When the classes are not separable, the first idea is to find the minimum $\mathbf{w}\cdot\mathbf{w}$ while minimizing the number of misclassified samples [[COGS 118A Lecture 14 Slides.pdf#page=58|S58]]. The objective is $\arg\min_{\mathbf{w}} C\times(\#training\ errors) + \tfrac12\|\mathbf{w}\|^2$, where $C$ is the tradeoff parameter, $\#training\ errors$ is the training-error term and $\tfrac12\|\mathbf{w}\|^2$ stands for the generalization-error term [[COGS 118A Lecture 14 Slides.pdf#page=58|S58]]. It is doable but not ideal: minimizing two things at once makes the task problematic [[COGS 118A Lecture 14 Slides.pdf#page=58|S58]].

The fix is slack variables $\varepsilon_i \geq 0$, one per sample, measuring how far sample $i$ is on the wrong side of its margin plane [[COGS 118A Lecture 14 Slides.pdf#page=59|S59]]:

$$\arg\min_{\mathbf{w}} \tfrac12\|\mathbf{w}\|^2 + C\times\sum_{i=1}^n\varepsilon_i \quad \text{subject to } y_i\times(\mathbf{w}^T\mathbf{x}_i+b) \geq 1-\varepsilon_i,\ \varepsilon_i \geq 0\ \forall i$$ [[COGS 118A Lecture 14 Slides.pdf#page=59|S59]]

The slack form is rewritten as the hinge form [[COGS 118A Lecture 14 Slides.pdf#page=59|S59]]:

$$\arg\min_{\mathbf{w},b}\tfrac12\|\mathbf{w}\|^2 + C\times\sum_{i=1}^n \max(0, 1-y_i(\mathbf{w}^T\mathbf{x}_i+b)) = \arg\min_{\mathbf{w},b}\tfrac12\|\mathbf{w}\|^2 + C\times\sum_{i=1}^n(1-y_i(\mathbf{w}^T\mathbf{x}_i+b))_+$$ [[COGS 118A Lecture 14 Slides.pdf#page=59|S59]]

The detailed derivation of this step is not worked out in lecture; some details were skipped for time %%T 1:15:38%%. Not explained in lecture.

### Training the SVM with gradient descent

Minimize [[COGS 118A Lecture 14 Slides.pdf#page=60|S60]]:

$$\mathcal{L}(\mathbf{w},b) = \tfrac12\|\mathbf{w}\|^2 + C\sum_{i=1}^n(1-y_i(\mathbf{w}^T\mathbf{x}_i+b))_+$$ [[COGS 118A Lecture 14 Slides.pdf#page=60|S60]]

Its gradients are [[COGS 118A Lecture 14 Slides.pdf#page=60|S60]]:

$$\frac{\partial\mathcal{L}(\mathbf{w},b)}{\partial\mathbf{w}} = \mathbf{w} + C\sum_{i=1}^n\begin{cases}0 & \text{if } y_i(\mathbf{w}^T\mathbf{x}_i+b)\geq 1\\ -y_i\mathbf{x}_i & \text{otherwise}\end{cases}$$ [[COGS 118A Lecture 14 Slides.pdf#page=60|S60]]

$$\frac{\partial\mathcal{L}(\mathbf{w},b)}{\partial b} = C\sum_{i=1}^n\begin{cases}0 & \text{if } y_i(\mathbf{w}^T\mathbf{x}_i+b)\geq 1\\ -y_i & \text{otherwise}\end{cases}$$ [[COGS 118A Lecture 14 Slides.pdf#page=60|S60]]

Here $C$ is the tradeoff parameter and the case split follows the hinge: a sample with $y_i(\mathbf{w}^T\mathbf{x}_i+b)\geq 1$ contributes nothing ("happy"), and any other sample contributes $-y_i\mathbf{x}_i$ for $\mathbf{w}$ and $-y_i$ for $b$ [[COGS 118A Lecture 14 Slides.pdf#page=60|S60]]. This is the same rule of thumb as for logistic regression: samples the model already handles contribute nothing, and unhappy ones drive the update [[COGS 118A Lecture 14 Slides.pdf#page=29|S29]][[COGS 118A Lecture 14 Slides.pdf#page=60|S60]]. Use these in the gradient descent updates, as for logistic regression %%T 1:17:42%% %%T 1:17:56%%. How the $\mathbf{w}$ term arises from $\tfrac12\|\mathbf{w}\|^2$ is not shown.

The SVM is one of the most celebrated supervised learning algorithms %%T 52:39%%. A summary of how SVM and logistic regression differ is still to come, possibly next lecture, and it is included in Midterm II %%T 53:41%%. Demo code for training an SVM (with visualization) is posted online %%T 1:18:16%% %%T 1:18:21%%.

## Know for the exam

- [ ] State Midterm II's date, time and rules (open-book, no LLM assistants, no laptops or phones) and that it covers material up to the 11/17 lecture [[COGS 118A Lecture 14 Slides.pdf#page=2|S2]].
- [ ] Write the logistic regression probability $p(y|\mathbf{x}) = \frac{1}{1+e^{-y(\mathbf{w}^T\mathbf{x}+b)}}$ and show the two class probabilities sum to 1 [[COGS 118A Lecture 14 Slides.pdf#page=8|S8]].
- [ ] Explain why the logistic regression decision boundary is linear: probability $\geq 0.5$ is identical to $\mathbf{w}^T\mathbf{x}+b \geq 0$ **(instructor emphasis)** [[COGS 118A Lecture 14 Slides.pdf#page=7|S7]] %%T 19:13%%.
- [ ] Explain why logistic regression cannot solve XOR [[COGS 118A Lecture 14 Slides.pdf#page=9|S9]].
- [ ] Derive the loss $\sum_i\ln(1+e^{-y_i(\mathbf{w}^T\mathbf{x}_i+b)})$ from maximizing the product of probabilities (log, then minus sign, log inside the sum) **(instructor emphasis)** [[COGS 118A Lecture 14 Slides.pdf#page=15|S15]][[COGS 118A Lecture 14 Slides.pdf#page=17|S17]][[COGS 118A Lecture 14 Slides.pdf#page=19|S19]] %%T 31:08%%.
- [ ] Write the logistic regression gradients for $\mathbf{w}$ and $b$ and interpret them as label, unhappiness and data [[COGS 118A Lecture 14 Slides.pdf#page=22|S22]][[COGS 118A Lecture 14 Slides.pdf#page=26|S26]].
- [ ] State the rule of thumb: well-predicted points contribute little, badly predicted points contribute a lot [[COGS 118A Lecture 14 Slides.pdf#page=29|S29]] %%T 48:15%%.
- [ ] Carry out a gradient descent update and name the step size [[COGS 118A Lecture 14 Slides.pdf#page=25|S25]][[COGS 118A Lecture 14 Slides.pdf#page=37|S37]].
- [ ] List the pros and cons of logistic regression [[COGS 118A Lecture 14 Slides.pdf#page=34|S34]].
- [ ] Explain what the margin is, why the SVM wants a large one, and derive $M = \frac{2}{\sqrt{\mathbf{w}^T\mathbf{w}}}$ [[COGS 118A Lecture 14 Slides.pdf#page=40|S40]][[COGS 118A Lecture 14 Slides.pdf#page=47|S47]][[COGS 118A Lecture 14 Slides.pdf#page=49|S49]].
- [ ] Explain why maximizing the margin means minimizing $\|\mathbf{w}\|^2$ [[COGS 118A Lecture 14 Slides.pdf#page=52|S52]].
- [ ] Write the hinge loss $(1-v)_+ = \max(0,1-v)$ and the SVM objective with slack or hinge loss, and say what $C$ does [[COGS 118A Lecture 14 Slides.pdf#page=55|S55]][[COGS 118A Lecture 14 Slides.pdf#page=58|S58]][[COGS 118A Lecture 14 Slides.pdf#page=59|S59]].
- [ ] Write the SVM gradient with respect to $\mathbf{w}$ and $b$ [[COGS 118A Lecture 14 Slides.pdf#page=60|S60]].
- [ ] Be ready to compare SVM and logistic regression **(instructor emphasis)**, a summary still to come (possibly next lecture) that is included in Midterm II [[COGS 118A Lecture 14 Slides.pdf#page=60|S60]] %%T 53:41%%.
