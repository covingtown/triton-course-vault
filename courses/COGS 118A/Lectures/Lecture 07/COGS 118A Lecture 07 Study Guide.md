# COGS 118A Lecture 07: Convexity

## What this lecture is about

Training a model means searching for the parameters $w$ that give the smallest loss $L(w)$, and the shape of $L(w)$ decides how hard that search is ([[COGS 118A Lecture 07 Slides.pdf#page=4|S4]]). For a convex loss, an optimal solution is always the global optimum ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]]). %%T 37:36%% If the loss is also differentiable, you can sometimes skip the search entirely by setting the derivative to zero and solving ([[COGS 118A Lecture 07 Slides.pdf#page=25|S25]]). Convexity is defined with a line-segment test, applied to curves, and then connects convexity and derivatives to finding $w^*$. It also covers the logistics of Midterm I.

## Midterm I logistics

Midterm I is on 10/22/2026 (Thursday), 3:30PM-4:50PM, in Center Hall Room 115 (or by arrangement). It is open-book, but LLM-powered or AI-assisted Q&A systems such as ChatGPT are not allowed. The material covered is everything up to the 10/20/2026 (Tuesday) lecture. A study guide and a practice exam are to be provided later that week ([[COGS 118A Lecture 07 Slides.pdf#page=2|S2]]). Students who requested special arrangements already have a reservation entry created for them ([[COGS 118A Lecture 07 Slides.pdf#page=2|S2]]). %%T 0:21%%

## Why convexity: the search problem

Convexity matters because it gives you a good understanding of the shape of the loss function. It answers two questions: does an optimal solution exist, and how do you find it ([[COGS 118A Lecture 07 Slides.pdf#page=4|S4]])? Knowing whether an optimum exists tells you how good a solution you have found, and knowing how to find one matters because training large models is extremely expensive ([[COGS 118A Lecture 07 Slides.pdf#page=4|S4]]). %%T 1:16%% %%T 1:39%%

The picture to hold in mind is being dropped into mountains and asked to find the lowest point ([[COGS 118A Lecture 07 Slides.pdf#page=5|S5]]). Three assumptions describe estimation in machine learning ([[COGS 118A Lecture 07 Slides.pdf#page=9|S9]]):

1. Given a $w$ (model parameter), you can always evaluate the loss $L(w)$. This is the elevation meter: it tells you the height where you stand. ([[COGS 118A Lecture 07 Slides.pdf#page=9|S9]])
2. You do not know the entire shape of $L(w)$ in advance (no access to the entire map). If you had the map, you could pinpoint the lowest point and training would not be difficult. %%T 7:05%% ([[COGS 118A Lecture 07 Slides.pdf#page=9|S9]])
3. Estimation finds, hopefully, the "optimal" $w$ that produces the smallest $L(w)$ (the lowest point on the map). ([[COGS 118A Lecture 07 Slides.pdf#page=9|S9]])

These assumptions hold whether you train a small linear model or a very large one, and only the loss function and the search strategy vary ([[COGS 118A Lecture 07 Slides.pdf#page=6|S6]]). %%T 10:19%%

Most modern training searches by gradient descent, which is a ball rolling downhill ([[COGS 118A Lecture 07 Slides.pdf#page=8|S8]]). You start somewhere, check the elevation, and use the gradient (the "flashlight") to see which direction goes down steepest. You take a step and repeat until you are in a basin. The flashlight only shows the terrain under your feet, so you can get caught in a local basin. %%T 12:56%%

Two balls dropped at different starting points can follow different descent paths and end up in different local minima ([[COGS 118A Lecture 07 Slides.pdf#page=8|S8]]). %%T 9:47%%

> [!warning] Common confusion
> A local basin is not necessarily the lowest point. Because you cannot see the whole map, stopping the descent does not prove you found the global optimum. Convexity is what removes this worry. %%T 38:03%% ([[COGS 118A Lecture 07 Slides.pdf#page=9|S9]])

## Convex functions

### The definition

A loss $L$ is convex when, for any two points $w_0$ and $w_1$ and any $a$ between 0 and 1, the value of the loss at the blend of the points is at most the blend of the losses ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]]):

$$\forall w_0, w_1, a \in [0,1]$$
([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]])
$$aL(w_0) + (1-a)L(w_1) \geq L(aw_0 + (1-a)w_1)$$
([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]])

- $w_0, w_1$: two points chosen anywhere in the space of solutions. ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]])
- $a$: a constant in $[0,1]$. ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]])
- $L(w)$: the loss at $w$. ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]])
- $aw_0 + (1-a)w_1$: a point on the line between $w_0$ and $w_1$ (a linear combination of the coordinates). ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]])
- $aL(w_0) + (1-a)L(w_1)$: the height of the line segment connecting the two points on the curve (a linear combination of the values). ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]])

These symbols are labelled in the figure ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]]). The goal is written $w^* = \arg\min_w L(w)$ ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]]).

In words: draw a line segment between any two points on the curve. If the segment is never below the curve, the function is convex. The test has to hold for every choice of $w_0$ and $w_1$, so a single violation makes the function non-convex. %%T 24:38%% ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]])

> [!example] Worked example
> Three curves are drawn. $L_a(w)$ is a smooth bowl, and the segment between $w_0$ and $w_1$ lies above it: the red dot at $aL(w_0)+(1-a)L(w_1)$ sits above the blue dot at $L(aw_0+(1-a)w_1)$ ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]]). $L_b(w)$ has a bump between two dips, and a segment drawn across the bump falls below the curve, which violates the inequality, so $L_b$ is non-convex ([[COGS 118A Lecture 07 Slides.pdf#page=15|S15]]). $L_c(w)$ is a V shape, and its segment stays above it, so it is convex ([[COGS 118A Lecture 07 Slides.pdf#page=15|S15]]). %%T 22:23%%

The equal sign matters. It is acceptable for the segment to coincide exactly with the curve, so a flat or straight stretch does not break convexity. %%T 23:15%%

You can apply the test without working out the algebra: practice drawing segments on the curve. If you find no violation it is convex, and one violation is enough to call it non-convex. %%T 24:24%%

The examples are drawn in one dimension, but the idea is the same for any two points in a multi-dimensional solution space. %%T 27:42%%

### Strictly convex

Replace $\geq$ in the definition ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]]) with a strict inequality and you get strict convexity ([[COGS 118A Lecture 07 Slides.pdf#page=19|S19]]):

$$aL(w_0) + (1-a)L(w_1) > L(aw_0 + (1-a)w_1)$$
([[COGS 118A Lecture 07 Slides.pdf#page=19|S19]])

A function with a flat bottom is convex but not strictly convex, because on the flat piece the segment lies exactly on the curve ([[COGS 118A Lecture 07 Slides.pdf#page=19|S19]]). %%T 44:17%%

### What convexity does and does not guarantee

A convex function guarantees that any optimal solution you find is a global optimum. It does not guarantee a unique one: a flat bottom gives infinitely many global optima, all with the same value. %%T 37:20%%

> [!warning] Common confusion
> The implication runs one way only. Convex implies that a local optimum is global, but a function with a unique global optimum is not necessarily convex ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]]). %%T 38:16%%

For a non-convex function, where you start matters. Landing in one basin can leave you worse off than another basin. For a convex function, you do not need to care where you are dropped in. %%T 39:18%%

### Concave functions

A function that bends the other way is concave, not convex ([[COGS 118A Lecture 07 Slides.pdf#page=24|S24]]). For a concave function $L(w)$, $-L(w)$ is convex, and vice versa ([[COGS 118A Lecture 07 Slides.pdf#page=24|S24]]). Concave and convex functions are treated equally, because sometimes the goal is to maximize a gain instead of minimize a loss. %%T 47:22%%

### Practice with curves

Apply the test to each curve in turn ([[COGS 118A Lecture 07 Slides.pdf#page=17|S17]]):

| Curve | Verdict | Why |
| --- | --- | --- |
| Bowl with a tiny wiggle at the top right | Non-convex | A segment across the wiggle falls below the curve ([[COGS 118A Lecture 07 Slides.pdf#page=18\|S18]]). Even a tiny violation makes it non-convex. %%T 45:34%% |
| Bowl with a flat bottom | Convex, but not strictly convex | The flat stretch is allowed by the equal sign in $\geq$ ([[COGS 118A Lecture 07 Slides.pdf#page=12\|S12]], [[COGS 118A Lecture 07 Slides.pdf#page=19\|S19]]). %%T 23:15%% |
| Bowl whose right side flattens and bends over | Non-convex | A segment near the right end lies below the curve ([[COGS 118A Lecture 07 Slides.pdf#page=22\|S22]]). |
| Upside-down bowl (hill) | Not convex: it is concave | Its negative is convex ([[COGS 118A Lecture 07 Slides.pdf#page=24\|S24]]). |

### A second definition (tangent lines)

A function is also convex if, at every point, the tangent line there lies below the curve. %%T 40:56%% For a non-convex function, some parts of the curve fall below a tangent line. %%T 41:09%% This second definition is not drawn on a slide; the line-segment definition is the one written out ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]]). For checking convexity, the line-segment test is easier to apply; the derivative-based test is equally valid if you prefer it. %%T 42:38%% %%T 50:14%%

## Why we study convex functions

Three payoffs ([[COGS 118A Lecture 07 Slides.pdf#page=25|S25]]):

1. A convex function has a globally optimal solution, so you can learn the best model ([[COGS 118A Lecture 07 Slides.pdf#page=25|S25]]).
2. It might have a closed-form solution if it is everywhere differentiable and has an analytic form, so learning is accomplished in one shot ([[COGS 118A Lecture 07 Slides.pdf#page=25|S25]]).
3. Gradient descent or ascent can be directly applied (iterative steps).

You rarely know the exact shape of a model's loss, but you can often know from how the loss is defined whether it is convex, and a prior that it is convex significantly helps training. %%T 26:07%% For a convex objective, most optimization methods give the global optimum, and non-convex objectives do not enjoy this guarantee. %%T 53:50%%

## Why we study derivatives

Derivatives are the flashlight. They tell you which way is downhill from where you stand ([[COGS 118A Lecture 07 Slides.pdf#page=28|S28]]). %%T 1:06:08%%

**Case 1: convex and everywhere differentiable.** The global optimum can be found by an analytical (closed) form ([[COGS 118A Lecture 07 Slides.pdf#page=27|S27]]). A closed form is a direct solution

$$w^* = q(X, Y)$$
([[COGS 118A Lecture 07 Slides.pdf#page=27|S27]])

where $X$ and $Y$ consist of your training data with the corresponding ground-truth labels ([[COGS 118A Lecture 07 Slides.pdf#page=27|S27]]). You obtain the model in one shot, with no iterations needed ([[COGS 118A Lecture 07 Slides.pdf#page=27|S27]]). What $q$ is, is not explained in the materials. Not every convex differentiable function has a closed form, but certain families do. %%T 1:04:41%%

**Case 2: not convex, or not everywhere differentiable.** An analytical (closed) form no longer exists, so you fall back on step-by-step search ([[COGS 118A Lecture 07 Slides.pdf#page=28|S28]]). %%T 1:07:28%%

### The one-shot recipe

For a convex, differentiable $L(w)$, the global optimum is achieved at $w^*$ when ([[COGS 118A Lecture 07 Slides.pdf#page=26|S26]])

$$\frac{\partial L(w)}{\partial w}\Big|_{w^*} = 0$$
([[COGS 118A Lecture 07 Slides.pdf#page=26|S26]])

and to find $w^*$ you solve $\frac{\partial L(w)}{\partial w} = 0$ ([[COGS 118A Lecture 07 Slides.pdf#page=26|S26]]). Here $L(w)$ is the loss, $w$ the model parameter, and $w^*$ the optimal parameter value ([[COGS 118A Lecture 07 Slides.pdf#page=26|S26]]).

Steps ([[COGS 118A Lecture 07 Slides.pdf#page=29|S29]]):

1. Start with the (convex) function.
2. Set the derivative to 0.
3. Solve for $w$. ([[COGS 118A Lecture 07 Slides.pdf#page=29|S29]])

> [!example] Worked example
> The loss is $L(w) = (w-3)^2 + 4$. Its derivative is $\frac{dL(w)}{dw} = 2 \times (w-3)$. Setting $\frac{dL(w)}{dw} = 0$ gives $2 \times (w-3) = 0 \rightarrow w = 3$, so the minimum is at $w = 3$ ([[COGS 118A Lecture 07 Slides.pdf#page=29|S29]]). Here $L$ is a bowl with a single point where the gradient is zero, so that point is the answer, found without any parachuting. %%T 1:08:55%%

Notation: $w^* = \arg\min_\theta L(w)$ uses $\theta$ in the subscript where the rest uses $w$; the notation is not explained ([[COGS 118A Lecture 07 Slides.pdf#page=29|S29]]).

### Where this shows up in the reading

The same recipe appears in linear regression: set the gradient of the log likelihood to zero and solve for $w$ ([[Bishop (2006) - Pattern Recognition and Machine Learning.pdf#page=162&selection=4,0,4,35|Bishop p. 142]] %%q: Setting this gradient to zero gives%%). The result is known as the normal equations for the least squares problem ([[Bishop (2006) - Pattern Recognition and Machine Learning.pdf#page=162&selection=77,0,81,29|Bishop p. 142]] %%q: which are known as the normal equations for the least squares problem%%). The worked solution of this case is left for a later lecture ([[COGS 118A Lecture 07 Slides.pdf#page=27|S27]]). %%T 1:05:24%%

## Know for the exam

- [ ] State the three assumptions of estimation: you can evaluate $L(w)$ at any $w$, you do not know the whole shape of $L(w)$, and the goal is a $w$ with the smallest $L(w)$ ([[COGS 118A Lecture 07 Slides.pdf#page=9|S9]]).
- [ ] Explain why convexity matters: it tells you whether an optimum exists and how to find it ([[COGS 118A Lecture 07 Slides.pdf#page=4|S4]]).
- [ ] Write the definition of a convex function, $aL(w_0) + (1-a)L(w_1) \geq L(aw_0 + (1-a)w_1)$ for all $w_0, w_1, a \in [0,1]$, and define every symbol ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]]).
- [ ] Decide whether a drawn curve is convex by looking for a violating line segment; know that one violation means non-convex **(instructor emphasis)** ([[COGS 118A Lecture 07 Slides.pdf#page=15|S15]]). %%T 24:38%%
- [ ] Distinguish convex from strictly convex, and know that a flat bottom is convex but not strictly convex ([[COGS 118A Lecture 07 Slides.pdf#page=19|S19]]).
- [ ] Know that convex gives a global optimum but not necessarily a unique one, and that a unique global optimum does not imply convexity **(instructor emphasis)** ([[COGS 118A Lecture 07 Slides.pdf#page=12|S12]]). %%T 38:16%%
- [ ] Identify a concave function and state that $-L(w)$ is convex when $L(w)$ is concave ([[COGS 118A Lecture 07 Slides.pdf#page=24|S24]]).
- [ ] List why we study convex functions: global optimum, possible closed form, gradient descent/ascent applies ([[COGS 118A Lecture 07 Slides.pdf#page=25|S25]]).
- [ ] Explain what a closed-form (analytical) solution is and when one can exist ([[COGS 118A Lecture 07 Slides.pdf#page=27|S27]]).
- [ ] Solve a convex differentiable loss by setting its derivative to 0, for example $L(w) = (w-3)^2 + 4$ gives $w = 3$ ([[COGS 118A Lecture 07 Slides.pdf#page=29|S29]]).
- [ ] Midterm I (exam scope): 10/22/2026, 3:30PM-4:50PM, open-book, no LLM/AI Q&A tools, covers lectures through 10/20/2026 ([[COGS 118A Lecture 07 Slides.pdf#page=2|S2]]).
