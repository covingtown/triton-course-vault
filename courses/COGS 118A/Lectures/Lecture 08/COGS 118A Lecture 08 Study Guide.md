# COGS 118A Lecture 08: Vector Calculus

## What this lecture is about

You finish the convexity story: a convex loss gives you a global optimum, but that does not mean the optimum is unique or that you can write it down in closed form ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]]). %%T 4:30%% %%T 4:47%% Then you build the toolkit for linear regression. The dot product measures similarity between two vectors ([[COGS 118A Lecture 08 Slides.pdf#page=8|S8]]), data become vectors and matrices that you multiply ([[COGS 118A Lecture 08 Slides.pdf#page=13|S13]]), and derivatives extend from scalars to vectors and matrices ([[COGS 118A Lecture 08 Slides.pdf#page=22|S22]]) ([[COGS 118A Lecture 08 Slides.pdf#page=28|S28]]). The payoff is the derivative of the quadratic form $\mathbf{x}^T A\mathbf{x}$ ([[COGS 118A Lecture 08 Slides.pdf#page=29|S29]]), which linear regression uses in the next lecture. %%T 1:17:38%%

## Midterm I logistics

Midterm I is on 10/22/2026 (Thursday), 3:30PM-4:50PM, in Center Hall Room 115 (or by arrangement) ([[COGS 118A Lecture 08 Slides.pdf#page=2|S2]]). It is open-book: you can bring as many pages of printouts and cheat sheets as you want ([[COGS 118A Lecture 08 Slides.pdf#page=2|S2]]). %%T 0:49%% Large language model (LLM) powered or AI-assisted Q&A systems such as ChatGPT are not allowed ([[COGS 118A Lecture 08 Slides.pdf#page=2|S2]]). Laptops and smartphones are not allowed for completing the exam; you may use them only to message the course staff through Piazza or Zoom to ask for clarification on a question ([[COGS 118A Lecture 08 Slides.pdf#page=2|S2]]). %%T 1:29%% A calculator is allowed but is not expected to be needed. %%T 1:36%%

The exam is on paper, with a bubble sheet for the multiple-choice questions and scratch paper for working problems. %%T 3:41%% %%T 3:48%% It has roughly 18 or 19 questions (the exact count was not remembered in class), and if you understand the content, time is not a big issue. %%T 2:01%% %%T 2:11%%

A study guide and a practice exam are provided ([[COGS 118A Lecture 08 Slides.pdf#page=2|S2]]). %%T 1:12%% Material is covered up to Tuesday's (10/20/2026) lecture ([[COGS 118A Lecture 08 Slides.pdf#page=2|S2]]). Today's material beyond what the posted study guide contains will not get explicit exam questions, though everything is connected, so it still helps you prepare. %%T 2:52%% %%T 3:12%%

## Convexity recap

### What convexity gives you

A convex loss gives you a global optimum, which is why convexity is worth studying. %%T 4:13%% %%T 13:07%% The curves to recognize are the smooth bowl (convex), the V shape (convex), the curve with a bump between two dips (non-convex) and the upside-down bowl (concave) ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]]). Knowing the convexity of the estimation function helps you design learning algorithms and judge whether the model you learned sits at a global or only a local optimum ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]]).

Convexity is defined in two equivalent ways ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]]):

$$\forall w_0, w_1, a \in [0,1]$$
([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]])
$$aL(w_0) + (1-a)L(w_1) \geq L(aw_0 + (1-a)w_1)$$
([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]])

or, for a differentiable function,

$$L(w_1) \geq L(w_0)+ < \nabla L(w_0), w_1 - w_0 >$$
([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]])

- $L(w)$: the loss at parameter $w$. ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]])
- $w_0, w_1$: two points anywhere in the space of parameters. ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]])
- $a$: a number in $[0,1]$. ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]])
- $\nabla L(w_0)$ and $< \cdot, \cdot >$: used in the formula without a definition of the symbols. ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]])

The first form says the chord between two points on the curve lies above the curve. The second says the tangent lies below the curve. Either test works, but the chord (line-segment) version is easier to apply. %%T 24:46%% %%T 25:08%%

### Solving by setting the derivative to zero

For a differentiable convex loss, you minimize in three steps ([[COGS 118A Lecture 08 Slides.pdf#page=3|S3]]):

1. Write the (convex) function.
2. Set the derivative to 0.
3. Solve for $w$. ([[COGS 118A Lecture 08 Slides.pdf#page=3|S3]])

> [!example] Worked example
> Minimize $L(w) = (w-3)^2 + 4$, with goal $w^* = \arg\min_\theta L(w)$ (the subscript is printed as $\theta$). The derivative is $\frac{dL(w)}{dw} = 2 \times (w-3)$. Setting $\frac{dL(w)}{dw} = 0$ gives $2 \times (w-3) = 0 \rightarrow w = 3$ ([[COGS 118A Lecture 08 Slides.pdf#page=3|S3]]).

A quadratic loss is convex and everywhere differentiable, so its analytic (closed-form) solution exists, is unique and is reachable in one shot. %%T 14:28%% %%T 14:44%% %%T 14:50%% Linear regression is probably the only topic in this course with a closed-form solution; everything else will not have one. %%T 38:19%% %%T 38:30%%

### Three separate questions

Convex, unique and closed-form are three different properties, so keep them apart. %%T 12:52%%

| Question | Answer for a convex loss |
| --- | --- |
| Is there a global optimum? | Yes, a convex function gives you the global optimum ([[COGS 118A Lecture 08 Slides.pdf#page=7\|S7]]). %%T 13:07%% |
| Is it unique? | Not necessarily: a convex function can bottom out over a whole stretch, with the global optimum equally good everywhere along it. %%T 4:30%% %%T 4:39%% |
| Is there a closed-form solution? | Not necessarily: being convex does not guarantee an analytic solution. %%T 4:47%% |

An analytic solution means you solve for the optimum in closed form. If $L$ is convex and everywhere differentiable, you can set the derivative to 0, but you may not be able to solve the resulting equation. %%T 13:22%% %%T 13:46%% You can still find the best solution by searching, for example with gradient descent, even when no closed form exists. %%T 5:07%% %%T 17:11%% ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]])

> [!example] Worked example
> A V-shaped loss with its minimum at $w=3$ (the absolute value of $w-3$) is convex ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]]). Its lowest point is at 3, but it has no closed-form solution by this method. Its derivative is 1 for $w$ above 3 and $-1$ for $w$ below 3, so the derivative is never 0 and there is no equation to solve. At the point 3 itself the derivative depends on whether you approach from the left or the right. %%T 7:56%% %%T 8:28%% %%T 8:55%% %%T 9:14%% %%T 9:42%% %%T 10:19%% %%T 10:30%%

> [!warning] Common confusion
> Convex does not mean a unique minimum and does not mean a closed-form solution. It means a global optimum exists ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]]). %%T 4:30%% %%T 4:47%% %%T 13:07%%

### Non-convex functions

A non-convex but differentiable $L(w)$ reaches an optimum, global or local, wherever the derivative is zero. The curve has two dips, at $w^*$ and $w^\star$, and the derivative is zero at both ([[COGS 118A Lecture 08 Slides.pdf#page=6|S6]]):

$$\frac{\partial L(w)}{\partial w}|_{w^*} = 0 \qquad \frac{\partial L(w)}{\partial w}|_{w^\star} = 0$$
([[COGS 118A Lecture 08 Slides.pdf#page=6|S6]])

To find $w^\star$ you solve $\frac{\partial L(w)}{\partial w} = 0$ ([[COGS 118A Lecture 08 Slides.pdf#page=6|S6]]). Setting the derivative to zero finds either dip, so a zero derivative alone does not tell you which one is global. ([[COGS 118A Lecture 08 Slides.pdf#page=6|S6]])

Modern AI models are almost all non-convex, and a local optimum is still a usable solution. Before deep learning people were obsessed with reaching the exact global optimum; with billions of parameters, which exact optimum you land on matters little. %%T 19:04%% %%T 20:22%% %%T 21:20%% %%T 21:31%% Training recipes (pre-training, fine-tuning, reinforcement learning, and the schedule of the search) are designed so that the local optimum you reach is a good one. %%T 23:28%% %%T 23:33%% %%T 23:40%%

## The dot product as similarity

### Definition and meaning

The dot product of two vectors is a scalar and is arguably the most important mathematical operation in machine learning ([[COGS 118A Lecture 08 Slides.pdf#page=8|S8]]). It is written in several equivalent ways, shown here for 3-vectors:

$$< \mathbf{a}, \mathbf{b} > \equiv \mathbf{a} \cdot \mathbf{b} \equiv \mathbf{a}^T\mathbf{b} \equiv a_1b_1 + a_2b_2 + a_3b_3$$
([[COGS 118A Lecture 08 Slides.pdf#page=8|S8]])

- $\mathbf{a}, \mathbf{b}$: vectors with entries $a_1, a_2, a_3$ and $b_1, b_2, b_3$. ([[COGS 118A Lecture 08 Slides.pdf#page=12|S12]])
- The result is a scalar. ([[COGS 118A Lecture 08 Slides.pdf#page=12|S12]])

The dot product gives the magnitude of the projection of one vector onto the other, so it measures similarity ([[COGS 118A Lecture 08 Slides.pdf#page=8|S8]]). For two unit vectors (L2 norm 1), it takes its largest value, 1, when they are well aligned (same) and 0 when they are orthogonal (different) ([[COGS 118A Lecture 08 Slides.pdf#page=8|S8]]). Other words for the same idea are similarity, affinity, compatibility or alignment. %%T 28:08%% %%T 28:17%% Without normalization, a larger value means more similar and a smaller value means less similar, and the value can range from minus infinity (opposite) to plus infinity (alike). %%T 28:37%% %%T 28:48%%

### Worked example: animals as feature vectors

Each animal is one-hot encoded, with the weight (in lb) kept as a number ([[COGS 118A Lecture 08 Slides.pdf#page=10|S10]]).

| | fly? | laying eggs? | weight (lb) |
| --- | --- | --- | --- |
| sparrow | yes | yes | 0.087 |
| chipmunk | no | no | 0.19 |
| bat | yes | no | 0.09 |

This gives $\text{sparrow} = (1, 0, 1, 0, 0.087)$, $\text{chipmunk} = (0, 1, 0, 1, 0.19)$ and $\text{bat} = (1, 0, 0, 1, 0.09)$ ([[COGS 118A Lecture 08 Slides.pdf#page=10|S10]]). The dot products are ([[COGS 118A Lecture 08 Slides.pdf#page=10|S10]]):

- sparrow $\cdot$ chipmunk $= 0.01653$ (marked "very different!") ([[COGS 118A Lecture 08 Slides.pdf#page=10|S10]])
- sparrow $\cdot$ bat $= 1.00783$ ([[COGS 118A Lecture 08 Slides.pdf#page=10|S10]])
- chipmunk $\cdot$ bat $= 1.0171$ ([[COGS 118A Lecture 08 Slides.pdf#page=10|S10]])

Chipmunk and bat score as the most similar even though one flies and one does not, because both are mammals. Sparrow and chipmunk are the least alike, because one is a bird and one is a mammal. %%T 32:38%% %%T 32:47%%

### Cosine similarity

The angle $\theta$ between two vectors gives the cosine similarity ([[COGS 118A Lecture 08 Slides.pdf#page=12|S12]]):

$$cos(\theta) = \frac{< \mathbf{a}, \mathbf{b} >}{||\mathbf{a}||_2 \times ||\mathbf{b}||_2}$$
([[COGS 118A Lecture 08 Slides.pdf#page=12|S12]])

- $\theta$: the angle between $\mathbf{a}$ and $\mathbf{b}$. ([[COGS 118A Lecture 08 Slides.pdf#page=12|S12]])
- $||\mathbf{a}||_2$, $||\mathbf{b}||_2$: the L2 norms of the vectors (their lengths). ([[COGS 118A Lecture 08 Slides.pdf#page=12|S12]]) %%T 33:10%%

Cosine similarity measures similarity between vectors (data samples) that are not normalized (non-unit) ([[COGS 118A Lecture 08 Slides.pdf#page=12|S12]]). The raw dot product favors long vectors: multiplying $\mathbf{a}$ by 100 multiplies its dot product with $\mathbf{b}$ by 100. %%T 29:23%% Dividing by the lengths removes that effect. Stretching or shrinking a vector by any positive constant leaves the cosine similarity unchanged, but a negative constant flips the sign. %%T 34:47%% %%T 35:11%%

> [!warning] Common confusion
> Using cosine similarity throws away the vectors' lengths, which sounds like losing information. In two dimensions that is a real loss, but in high-dimensional embeddings the position on the (high-dimensional) sphere is already rich enough, so cosine similarity is widely used. %%T 36:05%% %%T 37:29%% %%T 37:32%% %%T 37:39%%

### Why this matters for AI

One-hot features for a categorical variable become huge (50,000 dimensions for 50,000 possible words), and under one-hot every word is equally different from every other. %%T 26:56%% %%T 27:06%% %%T 39:13%% Learned embeddings such as word-to-vector place words in a lower-dimensional semantic space, so that related words are similar and you can compute dot products comfortably. %%T 27:12%% %%T 39:19%% %%T 39:27%% Dot products make up most of the computation in modern AI, including convolutions and transformers. %%T 27:40%% %%T 27:52%% %%T 31:27%% ([[COGS 118A Lecture 08 Slides.pdf#page=8|S8]])

## Data as vectors and matrices

### From a table to $X$, $Y$ and $\hat{Y}$

A dataset is $S = \{(\mathbf{x}_i, y_i), i = 1..n\}$ with $y_i \in \{-1, +1\}$ ([[COGS 118A Lecture 08 Slides.pdf#page=13|S13]]). The example has three samples with features age, male or female, weight (lb) and height (cm) ([[COGS 118A Lecture 08 Slides.pdf#page=13|S13]]):

| | age | male or female | weight (lb) | height (cm) |
| --- | --- | --- | --- | --- |
| $y_1 = -1$ (negative) | 22 | M | 160 | 180 ([[COGS 118A Lecture 08 Slides.pdf#page=13\|S13]]) |
| $y_2 = +1$ (positive) | 51 | M | 190 | 175 ([[COGS 118A Lecture 08 Slides.pdf#page=13\|S13]]) |
| $y_3 = +1$ (positive) | 43 | F | 120 | 165 ([[COGS 118A Lecture 08 Slides.pdf#page=13\|S13]]) |

The table becomes a matrix $X$ with one row per sample. Male or female turns into two columns (M is $1\ 0$, F is $0\ 1$). With a given weight vector $W$, the predictions are $\hat{Y} = XW$ ([[COGS 118A Lecture 08 Slides.pdf#page=13|S13]]):

$$X = \begin{pmatrix} 22 & 1 & 0 & 160 & 180 \\ 51 & 1 & 0 & 190 & 175 \\ 43 & 0 & 1 & 120 & 165 \end{pmatrix}, \quad Y = \begin{pmatrix} -1 \\ +1 \\ +1 \end{pmatrix}$$
([[COGS 118A Lecture 08 Slides.pdf#page=13|S13]])

$$W = \begin{pmatrix} 0.075 \\ 0 \\ 0 \\ -0.007 \\ -0.008 \end{pmatrix}, \quad \hat{Y} = XW = \begin{pmatrix} -0.91 \\ 1.095 \\ 1.065 \end{pmatrix}$$
([[COGS 118A Lecture 08 Slides.pdf#page=13|S13]])

- $X$: the data matrix, one row per sample. ([[COGS 118A Lecture 08 Slides.pdf#page=13|S13]])
- $Y$: the vector of true labels. ([[COGS 118A Lecture 08 Slides.pdf#page=13|S13]])
- $W$: the weights (the parameters), assumed given here. ([[COGS 118A Lecture 08 Slides.pdf#page=13|S13]])
- $\hat{Y}$: the predictions. ([[COGS 118A Lecture 08 Slides.pdf#page=13|S13]])

Each entry of $\hat{Y}$ is the dot product of one sample row with $W$, so a row and $W$ must have the same size (here five entries each). %%T 43:32%% %%T 44:29%% Taking the sign of each prediction matches $Y$ in this example, but for most weights it does not. %%T 45:38%% %%T 46:15%% ([[COGS 118A Lecture 08 Slides.pdf#page=13|S13]])

GPUs compute many of these dot products at once as matrix multiplications, which is why parallel matrix hardware matters in AI. %%T 44:45%% %%T 45:11%%

### Matrix multiplication

Matrix multiplication is not commutative: $AB \neq BA$ ([[COGS 118A Lecture 08 Slides.pdf#page=14|S14]]). %%T 48:21%% For a row $A$ and a column $B$ of three entries ([[COGS 118A Lecture 08 Slides.pdf#page=14|S14]]):

$$AB = \begin{pmatrix} a_1 & a_2 & a_3 \end{pmatrix}\begin{pmatrix} b_1 \\ b_2 \\ b_3 \end{pmatrix} = a_1b_1 + a_2b_2 + a_3b_3$$
([[COGS 118A Lecture 08 Slides.pdf#page=14|S14]])

$$BA = \begin{pmatrix} b_1 \\ b_2 \\ b_3 \end{pmatrix}\begin{pmatrix} a_1 & a_2 & a_3 \end{pmatrix} = \begin{pmatrix} b_1a_1 & b_1a_2 & b_1a_3 \\ b_2a_1 & b_2a_2 & b_2a_3 \\ b_3a_1 & b_3a_2 & b_3a_3 \end{pmatrix}$$
([[COGS 118A Lecture 08 Slides.pdf#page=14|S14]])

- $A$: a row vector (1 by 3), $B$: a column vector (3 by 1). ([[COGS 118A Lecture 08 Slides.pdf#page=14|S14]]) %%T 48:51%%
- $AB$ is a scalar (1 by 1) and $BA$ is a 3 by 3 matrix. ([[COGS 118A Lecture 08 Slides.pdf#page=14|S14]]) %%T 49:04%%

For matrices, a 2 by 3 matrix times a 3 by 2 matrix gives a 2 by 2 matrix; the inner sizes match and cancel. %%T 49:42%% Each entry is a row of $A$ times a column of $B$, for example the first entry is $a_{11}b_{11} + a_{12}b_{21} + a_{13}b_{31}$ ([[COGS 118A Lecture 08 Slides.pdf#page=15|S15]]). %%T 50:00%%

> [!warning] Common confusion
> Check the dimensions before multiplying. The inner sizes must agree, and the outer sizes give the shape of the result. A row times a column is a scalar, a column times a row is a matrix. **(instructor emphasis)** ([[COGS 118A Lecture 08 Slides.pdf#page=14|S14]]) %%T 1:04:19%%

## Why calculus

In machine learning, learning means updating a model so that it predicts the data better. The updating is done by an optimization procedure such as gradient descent, and gradient descent needs derivatives ([[COGS 118A Lecture 08 Slides.pdf#page=18|S18]]). The derivative gives the local slope, like a flashlight on the terrain that tells you which direction goes lower, so you can step toward a minimum (or toward a maximum if that is the goal). %%T 52:12%% %%T 52:26%% %%T 52:59%% Even when a closed-form solution exists, the derivative is how you find it. %%T 52:43%%

Scalar derivatives are the template for everything that follows ([[COGS 118A Lecture 08 Slides.pdf#page=17|S17]]):

- $y = ax + b$ has $\frac{dy}{dx} = a$. ([[COGS 118A Lecture 08 Slides.pdf#page=17|S17]])
- $y = ax^2 + bx + c$ has $\frac{dy}{dx} = 2ax + b$. ([[COGS 118A Lecture 08 Slides.pdf#page=17|S17]])

## Vector and matrix derivatives

The working method: understand each rule in the scalar case, then extend it, paying attention to dimensions and to whether a transpose appears. %%T 1:12:43%% %%T 1:12:51%% %%T 1:13:37%% %%T 1:13:40%%

### Which shape does the derivative have?

| Derivative of | with respect to | Result |
| --- | --- | --- |
| a vector | a scalar | a vector: differentiate each element ([[COGS 118A Lecture 08 Slides.pdf#page=22\|S22]]) %%T 54:03%% |
| a vector | a vector | a matrix ([[COGS 118A Lecture 08 Slides.pdf#page=22\|S22]]) %%T 56:52%% |
| a matrix | a scalar | a matrix of the same size: differentiate each entry ([[COGS 118A Lecture 08 Slides.pdf#page=28\|S28]]) %%T 1:14:23%% |
| a scalar | a vector | a vector %%T 56:09%% %%T 1:19:00%% |

**Vector by scalar.** For $\mathbf{y}(x) = \begin{pmatrix} y_1(x) & y_2(x) & y_3(x) \end{pmatrix}$ ([[COGS 118A Lecture 08 Slides.pdf#page=22|S22]]):

$$\frac{d\mathbf{y}(x)}{dx} = \begin{pmatrix} \frac{dy_1(x)}{dx} & \frac{dy_2(x)}{dx} & \frac{dy_3(x)}{dx} \end{pmatrix}$$
([[COGS 118A Lecture 08 Slides.pdf#page=22|S22]])

**Vector by vector.** With $\mathbf{y}(\mathbf{x}) = \begin{pmatrix} y_1(\mathbf{x}) & ,..., & y_m(\mathbf{x}) \end{pmatrix}$ and $\mathbf{x} = \begin{pmatrix} x_1 & ,..., & x_n \end{pmatrix}$, the derivative $\frac{d\mathbf{y}(\mathbf{x})}{d\mathbf{x}}$ is an array of all the partial derivatives $\frac{dy_j(\mathbf{x})}{dx_i}$ ([[COGS 118A Lecture 08 Slides.pdf#page=22|S22]]). It is a Jacobian-type matrix. %%T 54:58%% It is printed with the $x_i$ index running down the rows, and does not say which layout (numerator or denominator, below) it follows. Use the layout labels on the identity tables ([[COGS 118A Lecture 08 Slides.pdf#page=26|S26]]) when you need a specific form.

**Matrix by scalar.** For $Y(x)$ with entries $y_{ij}(x)$, $\frac{dY(x)}{dx}$ is the matrix of entries $\frac{dy_{ij}(x)}{dx}$ ([[COGS 118A Lecture 08 Slides.pdf#page=28|S28]]).

### The key vector-by-vector derivative

Let $A$ be an $n \times m$ matrix and $\mathbf{x}$ an $m \times 1$ vector, with $A$ not a function of $\mathbf{x}$ ([[COGS 118A Lecture 08 Slides.pdf#page=24|S24]]). Then:

$$\frac{\partial A\mathbf{x}}{\partial \mathbf{x}} = A \quad \text{(numerator form)} \qquad \frac{\partial \mathbf{x}^T A^T}{\partial \mathbf{x}} = A \quad \text{(denominator form)}$$
([[COGS 118A Lecture 08 Slides.pdf#page=24|S24]])

- With $A$ of size $n \times m$ and $\mathbf{x}$ of size $m \times 1$, $A\mathbf{x}$ is an $n \times 1$ vector, and $\mathbf{x}^T A^T$ is its transpose (1 by $n$). ([[COGS 118A Lecture 08 Slides.pdf#page=24|S24]]) %%T 58:12%% %%T 58:27%% %%T 1:08:30%%
- The scalar analogue: for $y = ax + b$, $\frac{dy}{dx} = a$. %%T 1:01:40%% %%T 1:01:47%% ([[COGS 118A Lecture 08 Slides.pdf#page=17|S17]])

The two forms are two ways of laying out the same derivative, differing by a transpose. Pick one form and stick to it. **(instructor emphasis)** ([[COGS 118A Lecture 08 Slides.pdf#page=24|S24]]) %%T 1:05:56%% %%T 1:06:28%% In the numerator form $\mathbf{x}$ appears on the right; in the denominator form it appears on the left. %%T 1:06:59%% The derivative of $A\mathbf{x}$ is a plain vector-by-vector derivative and the operations stay linear, so it is not a tensor. %%T 1:03:00%% %%T 1:03:14%%

### Identity table: vector by vector

The lookup table has two layout columns ([[COGS 118A Lecture 08 Slides.pdf#page=26|S26]]). Here $\mathbf{a}$, $a$ and $A$ do not depend on $\mathbf{x}$ unless a row says so; $\mathbf{u} = \mathbf{u}(\mathbf{x})$ and $\mathbf{v} = \mathbf{v}(\mathbf{x})$ are functions of $\mathbf{x}$.

| Expression | Numerator layout | Denominator layout |
| --- | --- | --- |
| $\frac{\partial \mathbf{a}}{\partial \mathbf{x}}$ | $\mathbf{0}$ | $\mathbf{0}$ ([[COGS 118A Lecture 08 Slides.pdf#page=26\|S26]]) |
| $\frac{\partial \mathbf{x}}{\partial \mathbf{x}}$ | $\mathbf{I}$ | $\mathbf{I}$ ([[COGS 118A Lecture 08 Slides.pdf#page=26\|S26]]) |
| $\frac{\partial \mathbf{A}\mathbf{x}}{\partial \mathbf{x}}$ | $\mathbf{A}$ | $\mathbf{A}^\top$ ([[COGS 118A Lecture 08 Slides.pdf#page=26\|S26]]) |
| $\frac{\partial \mathbf{x}^\top \mathbf{A}}{\partial \mathbf{x}}$ | $\mathbf{A}^\top$ | $\mathbf{A}$ ([[COGS 118A Lecture 08 Slides.pdf#page=26\|S26]]) |
| $\frac{\partial a\mathbf{u}}{\partial \mathbf{x}}$ ($a$ not a function of $\mathbf{x}$) | $a\frac{\partial \mathbf{u}}{\partial \mathbf{x}}$ | $a\frac{\partial \mathbf{u}}{\partial \mathbf{x}}$ ([[COGS 118A Lecture 08 Slides.pdf#page=26\|S26]]) |
| $\frac{\partial a\mathbf{u}}{\partial \mathbf{x}}$ ($a = a(\mathbf{x})$) | $a\frac{\partial \mathbf{u}}{\partial \mathbf{x}} + \mathbf{u}\frac{\partial a}{\partial \mathbf{x}}$ | $a\frac{\partial \mathbf{u}}{\partial \mathbf{x}} + \frac{\partial a}{\partial \mathbf{x}}\mathbf{u}^\top$ ([[COGS 118A Lecture 08 Slides.pdf#page=26\|S26]]) |
| $\frac{\partial \mathbf{A}\mathbf{u}}{\partial \mathbf{x}}$ | $\mathbf{A}\frac{\partial \mathbf{u}}{\partial \mathbf{x}}$ | $\frac{\partial \mathbf{u}}{\partial \mathbf{x}}\mathbf{A}^\top$ ([[COGS 118A Lecture 08 Slides.pdf#page=26\|S26]]) |
| $\frac{\partial (\mathbf{u}+\mathbf{v})}{\partial \mathbf{x}}$ | $\frac{\partial \mathbf{u}}{\partial \mathbf{x}} + \frac{\partial \mathbf{v}}{\partial \mathbf{x}}$ | $\frac{\partial \mathbf{u}}{\partial \mathbf{x}} + \frac{\partial \mathbf{v}}{\partial \mathbf{x}}$ ([[COGS 118A Lecture 08 Slides.pdf#page=26\|S26]]) |
| $\frac{\partial g(\mathbf{u})}{\partial \mathbf{x}}$ | $\frac{\partial g(\mathbf{u})}{\partial \mathbf{u}}\frac{\partial \mathbf{u}}{\partial \mathbf{x}}$ | $\frac{\partial \mathbf{u}}{\partial \mathbf{x}}\frac{\partial g(\mathbf{u})}{\partial \mathbf{u}}$ ([[COGS 118A Lecture 08 Slides.pdf#page=26\|S26]]) |

([[COGS 118A Lecture 08 Slides.pdf#page=26|S26]])

Read the table by analogy with scalars. A constant has derivative 0; $\mathbf{x}$ with respect to itself gives the identity matrix $\mathbf{I}$ (the matrix version of 1); a constant factor comes out front; a derivative of a sum splits into two; and when both factors depend on $\mathbf{x}$ you differentiate by parts. %%T 1:11:59%% %%T 1:12:24%% %%T 1:12:36%% The table is a lookup table, so you do not derive these on the spot. %%T 1:06:59%% The only extra care is the layout and the transposes. %%T 1:12:57%% ([[COGS 118A Lecture 08 Slides.pdf#page=26|S26]])

### Scalar by vector: the quadratic form

Let $A$ be an $n \times n$ matrix and $\mathbf{x}$ an $n \times 1$ vector ([[COGS 118A Lecture 08 Slides.pdf#page=29|S29]]):

$$\frac{\partial \mathbf{x}^T A\mathbf{x}}{\partial \mathbf{x}} = 2\mathbf{x}^T A$$
([[COGS 118A Lecture 08 Slides.pdf#page=29|S29]])

- $\mathbf{x}^T A\mathbf{x}$ is $1 \times n$ times $n \times n$ times $n \times 1$, a $1 \times 1$ scalar, called a quadratic form of $\mathbf{x}$. %%T 1:16:27%% %%T 1:16:32%% %%T 1:17:50%% ([[COGS 118A Lecture 08 Slides.pdf#page=29|S29]])
- The result is a vector (a derivative of a scalar with respect to a vector). %%T 1:19:00%%
- The scalar analogue is $ax^2$, whose derivative is $2ax$. %%T 1:17:09%% ([[COGS 118A Lecture 08 Slides.pdf#page=17|S17]])

This formula is the secret behind solving linear regression in a couple of lines, which comes next lecture. %%T 1:17:33%% %%T 1:17:42%%

The extended table lists the cases ([[COGS 118A Lecture 08 Slides.pdf#page=31|S31]]). $\frac{\partial \mathbf{x}^\top \mathbf{A}\mathbf{x}}{\partial \mathbf{x}} = 2\mathbf{x}^\top \mathbf{A}$ appears there with $\mathbf{A}$ not a function of $\mathbf{x}$ and $\mathbf{A}$ symmetric. For $\mathbf{A}$ not a function of $\mathbf{x}$ without symmetry, the entry is $\mathbf{x}^\top(\mathbf{A} + \mathbf{A}^\top)$ in the numerator layout and $(\mathbf{A} + \mathbf{A}^\top)\mathbf{x}$ in the denominator layout ([[COGS 118A Lecture 08 Slides.pdf#page=31|S31]]).

| Condition | Expression | Numerator layout (by $\mathbf{x}^T$; row vector) | Denominator layout (by $\mathbf{x}$; column vector) ([[COGS 118A Lecture 08 Slides.pdf#page=31\|S31]]) |
| --- | --- | --- | --- |
| $\mathbf{a}$ not a function of $\mathbf{x}$ | $\frac{\partial (\mathbf{a}\cdot\mathbf{x})}{\partial \mathbf{x}} = \frac{\partial (\mathbf{x}\cdot\mathbf{a})}{\partial \mathbf{x}} = \frac{\partial \mathbf{a}^\top\mathbf{x}}{\partial \mathbf{x}} = \frac{\partial \mathbf{x}^\top\mathbf{a}}{\partial \mathbf{x}}$ | $\mathbf{a}^\top$ | $\mathbf{a}$ ([[COGS 118A Lecture 08 Slides.pdf#page=31\|S31]]) |
| $\mathbf{A}$, $\mathbf{b}$ not functions of $\mathbf{x}$ | $\frac{\partial \mathbf{b}^\top\mathbf{A}\mathbf{x}}{\partial \mathbf{x}}$ | $\mathbf{b}^\top\mathbf{A}$ | $\mathbf{A}^\top\mathbf{b}$ ([[COGS 118A Lecture 08 Slides.pdf#page=31\|S31]]) |
| $\mathbf{A}$ not a function of $\mathbf{x}$ | $\frac{\partial \mathbf{x}^\top\mathbf{A}\mathbf{x}}{\partial \mathbf{x}}$ | $\mathbf{x}^\top(\mathbf{A}+\mathbf{A}^\top)$ | $(\mathbf{A}+\mathbf{A}^\top)\mathbf{x}$ ([[COGS 118A Lecture 08 Slides.pdf#page=31\|S31]]) |
| $\mathbf{A}$ not a function of $\mathbf{x}$, $\mathbf{A}$ symmetric | $\frac{\partial \mathbf{x}^\top\mathbf{A}\mathbf{x}}{\partial \mathbf{x}}$ | $2\mathbf{x}^\top\mathbf{A}$ | $2\mathbf{A}\mathbf{x}$ ([[COGS 118A Lecture 08 Slides.pdf#page=31\|S31]]) |
| $\mathbf{A}$ not a function of $\mathbf{x}$ | $\frac{\partial^2 \mathbf{x}^\top\mathbf{A}\mathbf{x}}{\partial \mathbf{x}^2}$ | $\mathbf{A}+\mathbf{A}^\top$ (both layouts) | $\mathbf{A}+\mathbf{A}^\top$ (both layouts) ([[COGS 118A Lecture 08 Slides.pdf#page=31\|S31]]) |
| $\mathbf{A}$ not a function of $\mathbf{x}$, $\mathbf{A}$ symmetric | $\frac{\partial^2 \mathbf{x}^\top\mathbf{A}\mathbf{x}}{\partial \mathbf{x}^2}$ | $2\mathbf{A}$ (both layouts) | $2\mathbf{A}$ (both layouts) ([[COGS 118A Lecture 08 Slides.pdf#page=31\|S31]]) |

([[COGS 118A Lecture 08 Slides.pdf#page=31|S31]])

Not explained in lecture: the rows for $\mathbf{b}^\top\mathbf{A}\mathbf{x}$ and the second derivatives, and whether the $2\mathbf{x}^T A$ formula on S29 assumes $A$ is symmetric. ([[COGS 118A Lecture 08 Slides.pdf#page=31|S31]])

## Know for the exam

- [ ] Know the Midterm I format: open-book with unlimited printouts and cheat sheets, no LLM or AI Q&A tools, no laptops or smartphones for answering, on paper with a bubble sheet and scratch paper, about 18 or 19 questions, covering material up to the 10/20/2026 lecture. **(exam scope)** ([[COGS 118A Lecture 08 Slides.pdf#page=2|S2]]) %%T 0:49%% %%T 3:41%% %%T 3:48%% %%T 2:01%%
- [ ] Today's material has no explicit exam questions beyond what the posted study guide contains, but it connects to the rest. **(exam scope)** ([[COGS 118A Lecture 08 Slides.pdf#page=2|S2]]) %%T 2:52%% %%T 3:12%%
- [ ] Tell convex, convex with a unique minimum, and convex with a closed-form solution apart; give an example of each failing (an optimum spread over a flat stretch, the V shape). **(instructor emphasis)** ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]]) %%T 12:52%% %%T 4:47%%
- [ ] State both forms of the convexity definition and recognize convex, non-convex and concave curves. ([[COGS 118A Lecture 08 Slides.pdf#page=7|S7]])
- [ ] Minimize a convex differentiable loss by setting the derivative to 0, as in $L(w) = (w-3)^2 + 4$ giving $w = 3$. ([[COGS 118A Lecture 08 Slides.pdf#page=3|S3]])
- [ ] Explain that a non-convex differentiable loss has a zero derivative at both local and global optima. ([[COGS 118A Lecture 08 Slides.pdf#page=6|S6]])
- [ ] Compute a dot product and explain it as projection and similarity; for unit vectors, 1 when aligned and 0 when orthogonal. ([[COGS 118A Lecture 08 Slides.pdf#page=8|S8]])
- [ ] Write the cosine similarity and say why it removes the effect of vector length. ([[COGS 118A Lecture 08 Slides.pdf#page=12|S12]]) %%T 35:38%%
- [ ] Compute $\hat{Y} = XW$ for a small $X$ and $W$ and check that the dimensions match. ([[COGS 118A Lecture 08 Slides.pdf#page=13|S13]]) **(instructor emphasis)** %%T 1:04:19%%
- [ ] Multiply a row by a column and a column by a row, and state that $AB \neq BA$. ([[COGS 118A Lecture 08 Slides.pdf#page=14|S14]])
- [ ] Say what shape each derivative has (vector by scalar, vector by vector, matrix by scalar, scalar by vector). ([[COGS 118A Lecture 08 Slides.pdf#page=22|S22]]) ([[COGS 118A Lecture 08 Slides.pdf#page=28|S28]]) ([[COGS 118A Lecture 08 Slides.pdf#page=29|S29]])
- [ ] Give $\frac{\partial A\mathbf{x}}{\partial \mathbf{x}}$ in the numerator and denominator forms, and stay with one form. **(instructor emphasis)** ([[COGS 118A Lecture 08 Slides.pdf#page=24|S24]]) %%T 1:05:56%%
- [ ] Use the identity tables as lookups. ([[COGS 118A Lecture 08 Slides.pdf#page=26|S26]])
- [ ] Give $\frac{\partial \mathbf{x}^T A\mathbf{x}}{\partial \mathbf{x}} = 2\mathbf{x}^T A$ and its scalar analogue. ([[COGS 118A Lecture 08 Slides.pdf#page=29|S29]]) ([[COGS 118A Lecture 08 Slides.pdf#page=17|S17]])
