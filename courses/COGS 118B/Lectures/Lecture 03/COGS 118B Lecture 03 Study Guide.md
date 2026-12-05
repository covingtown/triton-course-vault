# COGS 118B Lecture 03: Linear Algebra

## What this lecture is about

Linear algebra extends ordinary algebra from single numbers on a number line to vectors and matrices in 2D, 3D or d-dimensional space ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=7|S7]]). Ordinary algebra transforms a number (5a, a+3); linear algebra transforms a vector, and a matrix does the transforming ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=11|S11]]). The transformations covered are scalar multiplication ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=12|S12]]), addition ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=13|S13]]), identity ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=15|S15]]) and rotation ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=16|S16]]), followed by eigenvectors ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=23|S23]]), matrix multiplication ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=27|S27]]), the dot product ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=29|S29]]) and projection ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=30|S30]]).

## From numbers to vectors

In high school algebra you work with numbers (1, 2, 3, 0, -42, -7.23, 593), variables (a, b, c, x, y, z) and the operations +, -, x, / ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=3|S3]]). A variable $a$ stands for a real number, and a transformation changes it: 5a, a/3, a+5, a-2, a² ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=4|S4]]). The catch is that $a$ lives on a one-dimensional number line, and that single dimension is the main limit of normal algebra ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=7|S7]]).

> [!figure] Number lines: transformations of a
> Each transformation is an arrow from 0 on a number line. 5a is a much longer arrow than a, and a/2 is a shorter one. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=5|S5]])

> [!figure] Number lines: shifting a by addition and subtraction
> Adding 3 shifts the arrow for a so it ends at a+3, starting from the mark at 3. Subtracting 5 shifts it from -5, giving a-5. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=6|S6]])

Multiplying scales a number; adding or subtracting shifts it ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=6|S6]]). Vectors get scalar multiplication and vector addition ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=12|S12]], [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=13|S13]]).

### Vectors and matrices

A vector is written as a column of numbers, and it can also be written as a row, for example [1,6,3], [3, 0, -2.3, 12] and [4.2, 7] ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=8|S8]]). A vector is the equivalent of a number on a number line, and a transformation can be thought of as a vector transforming a vector, or as a scalar number transforming a vector ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=8|S8]]). A matrix is a rectangular grid of numbers; one example is

$$\begin{bmatrix} 1 & 5.2 & 3 \\ 5 & -2 & 4 \\ 2 & 1 & 1 \end{bmatrix}$$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=8|S8]]

([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=8|S8]]).

> [!figure] Plot: two vectors from the origin
> Two arrows, v and a longer w, start at the origin of a 2D coordinate plane and point in similar upper-right directions. They show that numbers become vectors. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=9|S9]])

Because numbers become vectors, you get many more types of transformations ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=9|S9]]). A given vector can be distorted into any direction, and the transformations use matrices or the algebra operations +, -, x, / ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=10|S10]]).

## Transforming a vector

The core equation is

$$v' = M v$$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=11|S11]]

where $v$ is the vector, $M$ is the transformation matrix and $v'$ is the transformed vector ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=11|S11]]).

> [!figure] Plots: a vector before and after a matrix transformation
> On the left, v is an arrow in the upper right. On the right, a dashed copy of v is moved by M into v', an arrow pointing to the lower right. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=11|S11]])

### Scalar multiplication

Multiplying a vector by a number stretches it along its own direction: $v' = 3v$ is three times as long ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=12|S12]]).

> [!figure] Plots: scalar multiplication
> v on the left and a longer arrow v' = 3v on the right point the same way. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=12|S12]])

### Vector addition

Adding a vector $w$ to $v$ gives $v' = v + w$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=13|S13]]). Geometrically you draw $w$ starting at the tip of $v$, and $v + w$ is the arrow from the origin to the end. Vector addition works like 5 + 3 giving 8 ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=13|S13]]).

> [!figure] Plots: vector addition
> On the left, v and w from the origin and the arrow v+w between them. On the right, w is drawn from the tip of v, and v'=v+w goes from the origin to the end of w. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=13|S13]])

### A matrix transformation, worked

$$v = \begin{bmatrix} 3 \\ 2 \end{bmatrix}, \quad M = \begin{bmatrix} -1 & 2 \\ -3 & 2 \end{bmatrix}, \quad v' = Mv = \begin{bmatrix} 1 \\ -5 \end{bmatrix}$$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=14|S14]]

([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=14|S14]]). Each entry of $v'$ is a row of $M$ times $v$:

1. First entry: $-1 \times 3 + 2 \times 2 = -3 + 4 = 1$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=14|S14]].
2. Second entry: $-3 \times 3 + 2 \times 2 = -9 + 4 = -5$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=14|S14]].

([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=14|S14]]).

> [!figure] Plots: v and Mv
> v = (3, 2) points up and to the right; v' points steeply down, with M marked as the move between them. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=14|S14]])

### The identity transformation

$$I = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \quad v' = Iv = v$$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=15|S15]]

([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=15|S15]]). The identity matrix is the equivalent of the number 1 for transformations: it leaves every vector unchanged ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=15|S15]]). Here $I$ takes $v = [3, 2]^T$ to itself.

### The rotation transformation

For $v = \begin{bmatrix} x \\ y \end{bmatrix}$, the rotation matrix is [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=16|S16]]

$$M = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}, \qquad v' = \begin{bmatrix} x' \\ y' \end{bmatrix} = \begin{bmatrix} x\cos\theta - y\sin\theta \\ x\sin\theta + y\cos\theta \end{bmatrix}$$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=16|S16]]

where $\theta$ is the angle of rotation, $x, y$ are the entries of $v$ and $x', y'$ are the entries of $v'$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=16|S16]]). It rotates the vector by the angle $\theta$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=16|S16]]). Sanity check: at $\theta = 0°$, $\cos 0 = 1$ and $\sin 0 = 0$, so $M$ becomes the identity matrix ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=16|S16]]).

> [!example] Worked example: rotation by 60°
> $v = \begin{bmatrix} 4 \\ 2 \end{bmatrix}$ and $\theta = \frac{\pi}{3}$ (60°). Then $M = \begin{bmatrix} 0.5 & -0.86 \\ 0.86 & 0.5 \end{bmatrix}$ and $v' = Mv = \begin{bmatrix} 0.28 \\ 4.44 \end{bmatrix}$. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=19|S19]])
> Check the first entry: $0.5 \times 4 - 0.86 \times 2 = 0.28$.

A second hand-worked rotation uses $M = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ on $\begin{bmatrix} 3 \\ 2 \end{bmatrix}$: the entries are $0 \times 3 + (-1) \times 2 = -2$ and $1 \times 3 + 0 \times 2 = 3$, giving $\begin{bmatrix} -2 \\ 3 \end{bmatrix}$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=17|S17]]).

> [!figure] Plot: v and Mv after a rotation
> A hand sketch shows v pointing to the upper right and the rotated vector Mv pointing up and to the left, at right angles to v. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=17|S17]])

### Different effects on different vectors

A transformation matrix moves each vector differently ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=20|S20]]). With $M = \begin{bmatrix} 1 & 1 \\ -2 & 4 \end{bmatrix}$:

| Vector | M times the vector | Effect |
| --- | --- | --- |
| $v = \begin{bmatrix} 3 \\ 2 \end{bmatrix}$ | $v' = \begin{bmatrix} 5 \\ 2 \end{bmatrix}$ | rotated slightly and stretched slightly [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=21\|S21]] |
| $w = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$ | $w' = \begin{bmatrix} 0 \\ -6 \end{bmatrix}$ | rotated massively and stretched [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=21\|S21]] |

([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=20\|S20]], [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=21\|S21]])

> [!figure] Plots: the same M applied to v and to w
> v ends up close to where it started, while w swings from lower right to straight down and gets longer. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=21|S21]])

## Eigenvectors and eigenvalues

Since $M$ changes different vectors differently, some special vector may exist that $M$ only scales, without changing its direction. A vector $g$ with $Mg = kg$, where $k$ is a number, is called an eigenvector of $M$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=23|S23]]).

> [!definition] Eigenvector and eigenvalue
> A vector $g$ such that $Mg = kg$, where $k$ is a number, is an eigenvector of $M$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=23|S23]]). The value the transformation scales it by is the eigenvalue ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=26|S26]]).

With the same $M = \begin{bmatrix} 1 & 1 \\ -2 & 4 \end{bmatrix}$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=21|S21]]):

| Eigenvector | Me | Eigenvalue |
| --- | --- | --- |
| $e_1 = \begin{bmatrix} 3 \\ 3 \end{bmatrix}$ | $\begin{bmatrix} 6 \\ 6 \end{bmatrix}$ | 2 [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=24\|S24]] |
| $e_2 = \begin{bmatrix} -1 \\ -2 \end{bmatrix}$ | $\begin{bmatrix} -3 \\ -6 \end{bmatrix}$ | 3 [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=25\|S25]] |

([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=24\|S24]], [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=25\|S25]])

> [!warning] Common confusion
> Not every vector is an eigenvector. For this $M$, $v = [3, 2]^T$ and $w = [1, -1]^T$ are rotated by $M$, so they are not eigenvectors ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=20|S20]], [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=21|S21]]). Only $e_1$ and $e_2$ stay in their own directions.

> [!figure] Plots: M scaling e1 and e2 along their own directions
> The vectors e1 (3, 3) and e2 (-1, -2) are drawn before and after M. Each result lies along its original direction and is longer, while v and w are rotated. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=25|S25]])

## Matrix multiplication

Each entry of the product is a row of the first matrix multiplied element by element with a column of the second, then summed ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=27|S27]]). The worked example multiplies a 4-by-2 matrix by a 2-by-3 matrix, giving a 4-by-3 result:

$$\begin{bmatrix} 7 & 3 \\ 2 & 5 \\ 6 & 8 \\ 9 & 0 \end{bmatrix} \times \begin{bmatrix} 7 & 4 & 9 \\ 8 & 1 & 5 \end{bmatrix} = \begin{bmatrix} 73 & 31 & 78 \\ 54 & 13 & 43 \\ 106 & 32 & 94 \\ 63 & 36 & 81 \end{bmatrix}$$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=27|S27]]

([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=27|S27]]). Entry (1,1) is $7 \times 7 + 3 \times 8 = 73$; entry (1,2) is $7 \times 4 + 3 \times 1 = 31$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=27|S27]]). This is a revision topic ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=27|S27]]).

A 2-by-2 version is worked on the next slide, with the printed result $\begin{bmatrix} 4 & 1 \\ -31 & 34 \end{bmatrix}$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=28|S28]]).

> [!warning] Common confusion
> The printed 2-by-2 example does not follow the row-times-column rule in every entry: row 1 times column 2 gives $2 \times 3 + 0 \times (-5)$, which is not the printed 1 ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=28|S28]]). Use the rule from the 4-by-2 example ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=27|S27]]) rather than copying its numbers.

## The dot product

The dot product multiplies two vectors element by element and adds up the products ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=29|S29]]). For $A = \begin{bmatrix} 1 \\ 3 \\ -5 \end{bmatrix}$ and $B = \begin{bmatrix} 4 \\ -2 \\ -1 \end{bmatrix}$:

$$1 \times 4 + 3 \times -2 + -5 \times -1 = 3$$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=29|S29]]

([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=29|S29]]). It can also be written as $A \bullet B = A * B^T$ when $A$ and $B$ are column vectors, where $B^T$ is $B$ written as a row ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=29|S29]]).

## Projection

The dot product is also a projection:

$$a \bullet b = |a||b|\cos\theta$$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=30|S30]]

where $a$ and $b$ are vectors, $|a|$ and $|b|$ are their lengths and $\theta$ is the angle between them ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=30|S30]]). The quantity $|A|\cos\theta$ is the shadow of $A$ on $B$, and $\frac{a \bullet b}{|b|}$ is the size of the shadow, the projection of $A$ onto $B$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=30|S30]]).

> [!figure] Diagram: projecting A onto B
> Two arrows A and B start at the same point with angle $\theta$ between them. A dotted line drops from the tip of A to B, and the highlighted piece of B is labeled $|A|\cos\theta$. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=30|S30]])

### Vector projection

$$\text{Projection of } a \text{ onto } b = (a \cdot b) * (b / |b|^2)$$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=31|S31]]

([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=31|S31]]). For $B = \begin{bmatrix} x \\ y \\ z \end{bmatrix}$, $|B| = \sqrt{x^2 + y^2 + z^2}$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=31|S31]]). To see why, build the projection in two parts ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=32|S32]]):

1. Its length is $\frac{A \bullet B}{|B|}$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=32|S32]].
2. Its direction is that of $B$, which is obtained using $\frac{B}{|B|}$ [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=32|S32]].
3. Multiply: $\frac{A \bullet B}{|B|} * \frac{B}{|B|}$, which is the formula above ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=32|S32]]).

> [!figure] Plot: projection of A onto B as a vector
> The blue arrow along B, from the origin to where A's perpendicular lands, is the vector projection of A onto B. The green arrow marks its magnitude, $\frac{A \bullet B}{|B|}$. ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=32|S32]])

## Know for the exam

- [ ] Explain how linear algebra extends normal algebra from numbers on a line to vectors and matrices ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=7|S7]], [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=9|S9]]).
- [ ] Compute $v' = Mv$ for a 2x2 matrix and a 2D vector ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=14|S14]]).
- [ ] State what the identity matrix does and what the rotation matrix does, and apply it ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=15|S15]], [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=19|S19]]).
- [ ] Define eigenvector and eigenvalue and verify one from $Mg = kg$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=23|S23]], [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=24|S24]], [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=26|S26]]).
- [ ] Multiply two matrices and compute a dot product ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=27|S27]], [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=29|S29]]).
- [ ] Relate the dot product to $|a||b|\cos\theta$ and compute the projection of $a$ onto $b$ ([[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=30|S30]], [[COGS 118B Lecture 03 Slides - Linear Algebra.pdf#page=31|S31]]).
