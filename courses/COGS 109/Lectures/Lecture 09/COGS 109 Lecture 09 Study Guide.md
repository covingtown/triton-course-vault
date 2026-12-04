# COGS 109 Lecture 09: Regression Neural Networks

## What this lecture is about

A neural network is a flexible model for non-linear data that learns structure from the data automatically ([[COGS 109 Lecture 09 Slides.pdf#page=5|S5]]). A regression neural network is just stacked linear regressions with a few extra ingredients ([[COGS 109 Lecture 09 Slides.pdf#page=5|S5]]). You will learn its layered structure, how to compute a forward pass by hand, and the five steps by which the weights are trained. Flexibility is high and interpretability is low ([[COGS 109 Lecture 09 Slides.pdf#page=9|S9]]). The one idea to carry away: a feedforward regression network is linear combinations plus non-linear activations of the units in the previous layer, nothing more ([[COGS 109 Lecture 09 Slides.pdf#page=17|S17]]). %%T 32:40%%

Exam 1 is next Monday at 9am ([[COGS 109 Lecture 09 Slides.pdf#page=1|S1]]).

<!-- poll -->
> [!question] Practice: lecture poll (S2)
> You make a Q-Q plot of your residuals and you see that the data points are falling off the 45 degree diagonal line. What is the most likely conclusion? (A) violation of linearity (B) violation of independence (C) violation of homoscedasticity (D) violation of normality

> [!note]- Answer
> A review question, answered in the previous lecture's quiz ([[COGS 109 Lecture 09 Slides.pdf#page=2|S2]]).
<!-- /poll -->

<!-- poll -->
> [!question] Practice: lecture poll (S3)
> Which of the following are ways to properly diagnose multicollinearity? Select all that apply. (A) compute VIF (B) Q-Q plot (C) histogram of residuals (D) correlation matrix

> [!note]- Answer
> A review question, answered in the previous lecture's quiz ([[COGS 109 Lecture 09 Slides.pdf#page=3|S3]]).
<!-- /poll -->

## The model

The model is $Y = f(X) + \epsilon$. Here $Y$ is the output (response), $X$ the inputs (predictors, features), $f$ the neural network (an unknown non-linear function), and $\epsilon$ the irreducible error ([[COGS 109 Lecture 09 Slides.pdf#page=9|S9]]). It is a supervised model for regression or classification, aimed at prediction rather than inference ([[COGS 109 Lecture 09 Slides.pdf#page=9|S9]]). Its coefficients are far too many to interpret, which is why it is used for prediction. It counts as non-parametric: it has parameters, but no fixed shape, so it can take on almost any shape ([[COGS 109 Lecture 09 Slides.pdf#page=9|S9]]). %%T 12:25%% %%T 13:15%%

A neural network takes an input vector of $p$ variables and builds a non-linear function $f(X)$ to predict the response ([[COGS 109 Lecture 09 Slides.pdf#page=5|S5]], [[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=407&selection=134,0,138,9|ISLP p. 400]] %%q: A neural network takes an input vector of p variables%%). What sets it apart from trees, boosting and generalized additive models is the particular structure of the model ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=407&selection=171,33,176,13|ISLP p. 400]] %%q: What distinguishes neural networks from these methods is the particular structure of the model.%%).

### Layers and weights

The goal is to estimate the weights $W$ that relate the inputs $X$ to the outputs $Y$ ([[COGS 109 Lecture 09 Slides.pdf#page=10|S10]]). The example network has three kinds of layer ([[COGS 109 Lecture 09 Slides.pdf#page=11|S11]]):

- the **input layer** $X$ ($\ell = 0$), here 4 inputs, for example zip code, square feet, number of rooms and year built when predicting a house price ([[COGS 109 Lecture 09 Slides.pdf#page=10|S10]], [[COGS 109 Lecture 09 Slides.pdf#page=11|S11]]);
- the **hidden layer** $A$ ($\ell = 1$), here 5 units $A_1, \dots, A_5$ ([[COGS 109 Lecture 09 Slides.pdf#page=11|S11]]);
- the **output layer** $Y$ ($\ell = 2$), here 1 output $f(X)$ ([[COGS 109 Lecture 09 Slides.pdf#page=11|S11]]).

A regression network predicts one number per data point ([[COGS 109 Lecture 09 Slides.pdf#page=10|S10]]). %%T 14:47%% %%T 16:16%% You can add more hidden layers between input and output. Deeper layers capture more complicated non-linear patterns, and they also raise the risk of overfitting ([[COGS 109 Lecture 09 Slides.pdf#page=10|S10]]). %%T 15:55%% %%T 17:16%% %%T 18:13%% This network is **feed-forward** (information flows only from one layer to the next) and **fully connected** (every unit connects to every unit in the next layer), so every line between two units is one weight ([[COGS 109 Lecture 09 Slides.pdf#page=11|S11]]). %%T 18:42%% %%T 19:15%%

"Weights" ($W$) is the machine-learning word for the coefficients or parameters ($\beta$) of a linear model ([[COGS 109 Lecture 09 Slides.pdf#page=10|S10]]). Likewise the bias ($w_0$) is the intercept ($\beta_0$) ([[COGS 109 Lecture 09 Slides.pdf#page=15|S15]]).

> [!definition]
> The number of weights in a network is
> $$\#\text{ weights} = \sum_{\ell=1}^{L} (n_{\ell-1} + 1)\, n_\ell$$
> where $n_\ell$ is the number of units in layer $\ell$ ([[COGS 109 Lecture 09 Slides.pdf#page=11|S11]]). The "+1" counts each unit's bias. $L$ is not defined separately; in the example it runs over the two weight layers, $\ell = 1$ and $\ell = 2$ ([[COGS 109 Lecture 09 Slides.pdf#page=11|S11]]).

> [!example] Worked example
> 4 inputs, 5 hidden units, 1 output ([[COGS 109 Lecture 09 Slides.pdf#page=11|S11]]):
> 1. $\ell = 1$: $(4 + 1)(5) = 25$ weights.
> 2. $\ell = 2$: $(5 + 1)(1) = 6$ weights.
> 3. Total: $(5)(5) + (6)(1) = 31$.

Counting weights is homework practice, not an Exam 1 skill ([[COGS 109 Lecture 09 Slides.pdf#page=11|S11]]). %%T 19:45%%

## Training: the five steps

Training follows five steps ([[COGS 109 Lecture 09 Slides.pdf#page=12|S12]]):

1. Initialize the weights $W$ with random values ([[COGS 109 Lecture 09 Slides.pdf#page=12|S12]]).
2. Forward pass (forward propagation).
3. Calculate the loss (predicted versus actual).
4. Backward pass (backpropagation).
5. Update the weights.

```mermaid
flowchart LR
  A[1. Initialize weights] --> B[2. Forward pass]
  B --> C[3. Calculate loss]
  C --> D[4. Backward pass]
  D --> E[5. Update weights]
```

### Step 1: initialize the weights

Set the starting values of $W$ to random small values ([[COGS 109 Lecture 09 Slides.pdf#page=13|S13]]). Setting them all to zero instead keeps the network from training properly ([[COGS 109 Lecture 09 Slides.pdf#page=13|S13]]). %%T 21:41%%

### Step 2: the forward pass

The forward pass takes the inputs $X$ and calculates the hidden layer $A$ and then the output ([[COGS 109 Lecture 09 Slides.pdf#page=15|S15]]). It is how the network makes a prediction, and it is the step to be able to compute by hand: each unit is the same prediction you make in linear regression, done many times ([[COGS 109 Lecture 09 Slides.pdf#page=7|S7]]). %%T 22:10%% %%T 22:37%%

**Hidden units.** For the first hidden unit of the 4-input network ([[COGS 109 Lecture 09 Slides.pdf#page=15|S15]]):

$$A_1 = g(w_0 + w_1X_1 + w_2X_2 + w_3X_3 + w_4X_4)$$ ([[COGS 109 Lecture 09 Slides.pdf#page=15|S15]])

and in general

$$A_k = g\Big(w^{(1)}_{0k} + \sum_{j=1}^{p} w^{(1)}_{kj} X_j\Big)$$ ([[COGS 109 Lecture 09 Slides.pdf#page=15|S15]])

Here $g$ is an activation function that defines the non-linear relationship between the inputs $X$ and the hidden layer $A$, $w_0$ (or $w^{(1)}_{0k}$) is the bias, and $p$ is the number of inputs ([[COGS 109 Lecture 09 Slides.pdf#page=15|S15]]). The superscript $(1)$ marks the layer and $k$ indexes the hidden unit ([[COGS 109 Lecture 09 Slides.pdf#page=15|S15]]). Each hidden unit is a different linear combination of the same inputs, passed through $g$ ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=408&selection=229,47,232,1|ISLP p. 401]] %%q: derives five new features by computing five different linear combinations of X%%).

**Output.** The output layer uses a linear activation ([[COGS 109 Lecture 09 Slides.pdf#page=16|S16]], [[COGS 109 Lecture 09 Slides.pdf#page=22|S22]]):

$$f(X) = w_0 + w_1A_1 + w_2A_2 + w_3A_3 + w_4A_4 + w_5A_5$$ ([[COGS 109 Lecture 09 Slides.pdf#page=16|S16]])

or, written generally,

$$f(X) = w^{(2)}_0 + \sum_{k=1}^{K} w^{(2)}_k A_k$$ ([[COGS 109 Lecture 09 Slides.pdf#page=16|S16]])

where $K$ is the number of hidden units and $w^{(2)}_k$ are the output-layer weights ([[COGS 109 Lecture 09 Slides.pdf#page=16|S16]]). The output layer is therefore an ordinary linear regression on the activations ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=408&selection=110,0,116,12|ISLP p. 401]] %%q: a linear regression model in the K = 5 activations.%%). That is why a regression network is "stacked linear regressions" ([[COGS 109 Lecture 09 Slides.pdf#page=5|S5]]).

**More hidden layers.** With two hidden layers of $K_1$ and $K_2$ units and 10 outputs, the forward pass has three steps ([[COGS 109 Lecture 09 Slides.pdf#page=17|S17]]):

1. $A^{(1)}_k = g\Big(w^{(1)}_{0k} + \sum_{j=1}^{p} w^{(1)}_{kj} X_j\Big)$ ([[COGS 109 Lecture 09 Slides.pdf#page=17|S17]])
2. $A^{(2)}_k = g\Big(w^{(2)}_{0k} + \sum_{j=1}^{K_1} w^{(2)}_{kj} A^{(1)}_j\Big)$ ([[COGS 109 Lecture 09 Slides.pdf#page=17|S17]])
3. $f_k(X) = w^{(3)}_{0k} + \sum_{j=1}^{K_2} w^{(3)}_{kj} A^{(2)}_j$ ([[COGS 109 Lecture 09 Slides.pdf#page=17|S17]])

Each layer is a linear combination of the previous layer's units, followed by a non-linear activation (except at the output layer) ([[COGS 109 Lecture 09 Slides.pdf#page=17|S17]]). The output layer is the only one with no non-linear activation; you can also say it uses the linear activation ([[COGS 109 Lecture 09 Slides.pdf#page=16|S16]]). %%T 29:37%%

### Activation functions

The activation function $g(\cdot)$ defines the non-linear relationship between layers. Its input $z$ is the whole linear combination for the unit, $z = w_0 + w_1X_1 + w_2X_2 + \dots$ ([[COGS 109 Lecture 09 Slides.pdf#page=15|S15]]). %%T 26:13%% Its purpose is what you need to know: it is why a neural network can model non-linear data. Without $g$, each unit would be only a linear combination, which is just linear regression ([[COGS 109 Lecture 09 Slides.pdf#page=15|S15]]). %%T 25:11%% %%T 27:27%% Three forms appear ([[COGS 109 Lecture 09 Slides.pdf#page=18|S18]]):

| Name | $g(z)$ (from [[COGS 109 Lecture 09 Slides.pdf#page=18\|S18]]) | Shape (from the graphs) |
| --- | --- | --- |
| Sigmoid | $\dfrac{1}{1 + e^{-z}}$ | S-curve between 0 and 1, equal to 1/2 at $z = 0$ ([[COGS 109 Lecture 09 Slides.pdf#page=18\|S18]]) |
| Tanh | $\dfrac{e^{z} - e^{-z}}{e^{z} + e^{-z}}$ | S-curve between -1 and 1, equal to 0 at $z = 0$ ([[COGS 109 Lecture 09 Slides.pdf#page=18\|S18]]) |
| ReLU | $\max(0, z)$ | 0 for negative $z$, then a straight line of slope 1 ([[COGS 109 Lecture 09 Slides.pdf#page=18\|S18]]) |

([[COGS 109 Lecture 09 Slides.pdf#page=18|S18]]) The sigmoid is the same function logistic regression uses, and early networks favored it; modern networks prefer ReLU ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=408&selection=176,68,182,9|ISLP p. 401]] %%q: The preferred choice in modern neural networks is the ReLU (rectified%%). In a network the sigmoid transforms a hidden layer, which can be transformed again at the next layer; it is not doing logistic regression there ([[COGS 109 Lecture 09 Slides.pdf#page=18|S18]]). %%T 26:50%% A ReLU is cheaper to compute and store than a sigmoid ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=408&selection=219,0,220,19|ISLP p. 401]] %%q: A ReLU activation can be computed and stored more efficiently than a sigmoid activation.%%).

> [!warning] Common confusion
> The non-linearity is the whole point. Without it, $f(X)$ collapses into a simple linear model in the inputs ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=408&selection=271,0,278,27|ISLP p. 401]] %%q: The nonlinearity in the activation function g(·) is essential, since without%%). With it, the model can capture complex non-linearities and interactions: in a small textbook example with $g(z) = z^2$, a sum of two non-linear transformations of linear functions gives the interaction $X_1X_2$ ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=409&selection=320,0,320,72|ISLP p. 402]] %%q: So the sum of two nonlinear transformations of linear functions can give%%). The output layer, by contrast, is linear ([[COGS 109 Lecture 09 Slides.pdf#page=16|S16]], [[COGS 109 Lecture 09 Slides.pdf#page=22|S22]]).

### Worked forward pass

Network: $X_1 = 2$, $X_2 = 3$; ReLU $g(z) = \max(0, z)$ at the hidden layer; $w^{(1)}_{11} = 2$, $w^{(1)}_{21} = -0.5$, $w^{(1)}_{12} = -1$, $w^{(1)}_{22} = 1.5$; biases $w^{(1)}_{01} = 1$, $w^{(1)}_{02} = 0.5$, $w^{(2)}_0 = 1$; output weights $w^{(2)}_1 = 0.5$, $w^{(2)}_2 = -1$ ([[COGS 109 Lecture 09 Slides.pdf#page=19|S19]]). The notation: $w^{(\ell)}_{ij}$ is the weight from input $j$ to hidden unit $i$ in layer $\ell$, and $w^{(\ell)}_{0i}$ is the bias of unit $i$ in layer $\ell$ ([[COGS 109 Lecture 09 Slides.pdf#page=19|S19]]).

> [!example] Worked example
> 1. $A_1 = g(w^{(1)}_{01} + w^{(1)}_{11}X_1 + w^{(1)}_{12}X_2) = g(1 + 2 \cdot 2 + (-1) \cdot 3) = g(2) = 2$ ([[COGS 109 Lecture 09 Slides.pdf#page=20|S20]]).
> 2. $A_2 = g(w^{(1)}_{02} + w^{(1)}_{21}X_1 + w^{(1)}_{22}X_2) = g(0.5 + (-0.5) \cdot 2 + 1.5 \cdot 3) = g(4) = 4$ ([[COGS 109 Lecture 09 Slides.pdf#page=21|S21]]).
> 3. $f(X) = w^{(2)}_0 + w^{(2)}_1A_1 + w^{(2)}_2A_2 = 1 + 0.5 \cdot 2 + (-1) \cdot 4 = -2$ ([[COGS 109 Lecture 09 Slides.pdf#page=23|S23]]).

Watch the subscripts: $w^{(1)}_{12}$ belongs to $A_1$ and multiplies $X_2$; $w^{(1)}_{21}$ belongs to $A_2$ and multiplies $X_1$ ([[COGS 109 Lecture 09 Slides.pdf#page=19|S19]]). In this example both pre-activation values are positive, so ReLU leaves them unchanged ([[COGS 109 Lecture 09 Slides.pdf#page=18|S18]]).

<!-- poll -->
> [!question] Practice: lecture poll (S22)
> What is the value of $f(X)$? Recall: $A_1 = 2$, $A_2 = 4$. Final layer is a linear activation. (A) 0 (B) -2 (C) 6 (D) -3

> [!note]- Answer
> (B) -2. With a linear output activation, $f(X) = w^{(2)}_0 + w^{(2)}_1A_1 + w^{(2)}_2A_2 = 1 + 0.5 \cdot 2 + (-1) \cdot 4 = -2$ ([[COGS 109 Lecture 09 Slides.pdf#page=23|S23]], [[COGS 109 Lecture 09 Slides.pdf#page=16|S16]]).
<!-- /poll -->

### Step 3: the loss

A loss (cost) function $L$ measures the deviation between predicted and actual outcomes ([[COGS 109 Lecture 09 Slides.pdf#page=25|S25]]). For regression, find the weights that minimize the mean squared error:

$$\min_{w} L(W) = \frac{1}{n}\sum_{i=1}^{n} \big(f_W(x_i) - y_i\big)^2$$ ([[COGS 109 Lecture 09 Slides.pdf#page=25|S25]])

where $n$ is the number of observations, $f_W(x_i)$ is the prediction for observation $i$ under weights $W$, $y_i$ is its actual value, and $f_W(x_i) - y_i$ is the residual ([[COGS 109 Lecture 09 Slides.pdf#page=25|S25]]). ISLP's version is squared-error loss, choosing the parameters that minimize the summed squared differences ([[James et. al (2023) - An Introduction to Statistical Learning with Applications in Python.pdf#page=409&selection=341,8,341,77|ISLP p. 402]] %%q: For a quantitative response, typically squared-error loss is used, so%%).

### Step 4: backpropagation

Backpropagation passes the error signal (the MSE) from the loss function backwards, from the output layer to the input layer ([[COGS 109 Lecture 09 Slides.pdf#page=27|S27]]). It does this by computing the gradients, the partial derivatives of $L$ with respect to every weight $w_{ij}$ in the network, for example $\frac{\partial L}{\partial w^{(2)}_{11}}, \frac{\partial L}{\partial w^{(2)}_{12}}, \frac{\partial L}{\partial w^{(2)}_{21}}, \dots$ ([[COGS 109 Lecture 09 Slides.pdf#page=27|S27]]).

> [!definition]
> A **gradient** $\frac{\partial L}{\partial w_{ij}}$ tells you how much the loss would change if that weight changed, which tells you how to adjust the weight to improve predictions ([[COGS 109 Lecture 09 Slides.pdf#page=27|S27]]).

### Step 5: gradient descent

Gradient descent uses the gradients to update the weights in the direction that lowers the loss. Each step moves opposite (minus) the gradient, "sliding down" the loss function ([[COGS 109 Lecture 09 Slides.pdf#page=29|S29]]). For one weight:

$$w^{(2)}_1 \leftarrow w^{(2)}_1 - \alpha \cdot \frac{\partial L}{\partial w^{(2)}_1}$$ ([[COGS 109 Lecture 09 Slides.pdf#page=29|S29]])

where the left side is the new value of the weight, the first term on the right is its old value, $\alpha$ is the learning rate (how fast the weights update), and $\frac{\partial L}{\partial w^{(2)}_1}$ is the gradient of that weight ([[COGS 109 Lecture 09 Slides.pdf#page=29|S29]]). The picture is a loss curve with a random initial value and a series of learning steps down to the minimum ([[COGS 109 Lecture 09 Slides.pdf#page=29|S29]]).

> [!warning] Common confusion
> The update subtracts the gradient. Adding it would move the weight uphill and raise the loss ([[COGS 109 Lecture 09 Slides.pdf#page=29|S29]]).

The learning rate needs care: set too high, the network doesn't learn well; set too low, it learns too slowly ([[COGS 109 Lecture 09 Slides.pdf#page=29|S29]]). %%T 47:35%% The point to remember is that each update lowers the loss: training slides down the loss function toward the weights with the least error ([[COGS 109 Lecture 09 Slides.pdf#page=29|S29]]). %%T 47:47%% %%T 48:00%%

A real network's loss function is far more complicated than the single curve: a jagged surface, so finding the right weights is a hard optimization problem ([[COGS 109 Lecture 09 Slides.pdf#page=30|S30]]). %%T 48:31%% One remedy is to initialize the weights at many different random values and keep the run that reaches the lowest loss ([[COGS 109 Lecture 09 Slides.pdf#page=30|S30]]). %%T 49:44%%

## Know for the exam

- [ ] Describe the structure of a feedforward regression neural network (input layer, hidden layer(s), output layer, weights) and explain how it extends linear models ([[COGS 109 Lecture 09 Slides.pdf#page=7|S7]]).
- [ ] Compute a forward pass by hand for a small regression network, using the appropriate non-linear activation at the hidden layer and a linear activation at the output layer ([[COGS 109 Lecture 09 Slides.pdf#page=7|S7]]). Expect this by hand on Exam 1, as on the practice exam; remember the bias term at every unit. %%T 5:05%% %%T 22:10%% %%T 42:20%%
- [ ] Explain the major steps of how neural networks are trained ([[COGS 109 Lecture 09 Slides.pdf#page=7|S7]]).
- [ ] Interpret a network's gradients and explain how they are used to update the weights toward a lower loss ([[COGS 109 Lecture 09 Slides.pdf#page=7|S7]]).
- [ ] Count the weights in a network with $\sum_{\ell=1}^{L}(n_{\ell-1}+1)n_\ell$ ([[COGS 109 Lecture 09 Slides.pdf#page=11|S11]]). Homework only: not on Exam 1. %%T 19:45%%
- [ ] Write the sigmoid, tanh and ReLU functions and say why a non-linear activation is needed ([[COGS 109 Lecture 09 Slides.pdf#page=18|S18]]). The purpose of the activation function is the part to know cold. %%T 27:27%%
- [ ] State the MSE loss and the gradient-descent update rule, and say what the learning rate does ([[COGS 109 Lecture 09 Slides.pdf#page=25|S25]], [[COGS 109 Lecture 09 Slides.pdf#page=29|S29]]).
