# COGS 108 Lecture 15: Measurement Errors and Bias

## What this lecture is about

A data project can go wrong in at least five ways: errors of measurement, of analysis, of broken tools, of human cognition and of communication ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=2|S2]]).

## Errors of measurement

### Accurate versus precise

Accuracy and precision are different properties of a measurement. A set of measurements can be accurate and precise, accurate but not precise, or precise but not accurate ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=5|S5]]).

> [!figure] Diagram: three targets with dart hits
> Three bullseye targets. Accurate and precise: the hits are tightly clustered in the center. Accurate but not precise: the hits are scattered widely around the center. Precise but not accurate: the hits are tightly clustered but sit off to one side of the center. ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=5|S5]])

### Proxy measurements

Often you cannot measure directly what you care about, but you can measure something related. That related quantity is a proxy ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=7|S7]]). Each pair below is a proxy and the thing it stands in for ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=8|S8]]).

| Proxy measured | What it stands in for |
| --- | --- |
| Unemployment rate | Our general economy |
| Gross domestic product | Standard of living |
| BMI | Health |
| Grades | Learning |

Two questions are posed about measurements: do we understand what we are measuring ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=9|S9]]), and are we measuring what is relevant ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=11|S11]])?

> [!figure] Maps: top and worst cities for BBQ
> Two U.S. maps, labeled as an analysis of TripAdvisor restaurant reviews by chefspencil.com. "Top Cities" ranks New Orleans, LA first at 4.31 stars; "Worst Cities" ranks Anchorage, AK first at 3.60 stars. The worst list includes several Texas cities (Plano, San Antonio, Houston, Fort Worth). No point is stated for it. ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=6|S6]])

### Survivorship bias

> [!figure] Diagram: bomber outline covered with red dots
> An airplane outline with red dots scattered over the wings, the middle of the fuselage and the tail. It is labeled "Abraham Wald" and "Survivorship bias". No explanation of the figure is given. ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=10|S10]])

Survivorship bias is named and attributed to Abraham Wald. Not explained in lecture beyond the figure ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=10|S10]]).

### Measuring what is relevant: class size

The U.S. News & World Report rankings page for UC San Diego reports a student-faculty ratio of 19:1, a 4-year graduation rate of 65%, and a class-size breakdown. Its text says 47.4% of classes have fewer than 20 students ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=11|S11]]).

```mermaid
xychart-beta
    title "Class Sizes (share of classes)"
    x-axis ["Fewer than 20 students", "20-49", "50 or more"]
    y-axis "Percent" 0 --> 60
    bar [47.4, 25.8, 26.8]
```

([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=11|S11]])

That number counts classes. A student's experience is counted in students. A large class holds many students, so most students can sit in large classes even when most classes are small. The next table works this out of UCSD class sizes ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=12|S12]]).

| Class size | % of classes with this many students | Cumulative % | Fraction of classes with this many students * min number of students in that class type | % of students in these classes (normalized version of column to the left) |
| --- | --- | --- | --- | --- |
| 2-9 students | 12% | 12% | 0.24 | 0.67% |
| 10-19 students | 32% | 44% | 3.2 | 8.95% |
| 20-29 students | 14% | 58% | 2.8 | 7.83% |
| 30-39 students | 8% | 66% | 2.4 | 6.72% |
| 40-49 students | 4% | 70% | 1.6 | 4.48% |
| 50-99 students | 11% | 81% | 5.5 | 15.39% |
| Over 100 students | 20% | 101% | 20 | 55.96% |
| Sum | | | 35.74 | |

([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=12|S12]], data from collegedata.com)

How to read it ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=12|S12]]):

1. **Median class size as experienced by faculty.** Walk down the cumulative column until it passes 50%. It does so in the 20-29 students row, at 58%, so the median class has 20-29 students ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=12|S12]]).
2. **Median class size as experienced by students.** Weight each class type by how many students it holds: multiply the fraction of classes by the minimum number of students in that class type (for example 0.20 \* 100 = 20 for the largest type), then divide each product by the sum, 35.74, to get the percent of students. The largest type holds 55.96% of students, so the median student is in a class of over 100 ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=12|S12]]).
3. The same school has a typical class of 20-29 from the faculty's side and over 100 from the students' side.

The cumulative column ends at 101% ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=12|S12]]). Not explained in lecture.

> [!warning] Common confusion
> Percent of classes and percent of students are different denominators. The ranking statistic counts classes. ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=12|S12]])

### Maps that are just population maps

> [!figure] Comic: three geographic profile maps
> An xkcd comic. Three U.S. heat maps, labeled as a site's users, subscribers to a magazine, and consumers of a niche genre of content, all show the same pattern, with hot spots in the same population centers. The caption calls geographic profile maps that are basically just population maps a pet peeve. ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=13|S13]])

When a measure mostly tracks how many people live somewhere, every group looks alike on the map ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=13|S13]]). No further commentary is given.

### The lamppost problem

The lamppost problem has three names: the streetlight effect, the drunkard's search, and picking a poor proxy ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=14|S14]]). The image is a man near a street lamp at night. The quoted claim is that many, and possibly most, scientists spend their careers looking for answers where the light is better rather than where the truth is more likely to lie ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=15|S15]]).

### Goodhart's law

Goodhart's law: once a metric becomes a goal, it stops serving you ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=16|S16]]). Two examples are shown as encyclopedia articles:

- **Volkswagen emissions scandal.** Volkswagen programmed diesel engines to activate emissions controls only during laboratory testing. In real-world driving the vehicles emitted up to 40 times more NOx. The software was deployed in about 11 million cars worldwide ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=16|S16]]).
- **Search engine optimization.** SEO is the process of improving the quality and quantity of website traffic to a website or web page from search engines ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=16|S16]]).


## Errors of analysis

### Statistical versus practical significance

> [!figure] Two-by-two grid: statistically significant vs. practically relevant
> The horizontal axis is "Statistically Significant" and the vertical axis is "Practically Relevant". The corner faces are labeled "Really?" (top left), "Huh?" (bottom left), and the right-hand cells are labeled "Yay!" (top right, two distributions labeled d=3 that are well separated) and "Whatever" (bottom right, two distributions labeled d=0.5 that overlap almost entirely). A red arrow beside the bottom-right cell marks it as the current position. The symbol d is not defined here. ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=18|S18]])

A result can pass a significance test and still be too small to matter. Only the top-right cell, significant and practically relevant, earns the "Yay!" ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=18|S18]]).

### Simpson's paradox

Simpson's paradox: answers change when you include subgroups in your analysis ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=19|S19]]).

> [!figure] Scatterplot: penguin bill depth against bill length by species
> Points for three species (Adelie, Chinstrap, Gentoo), with bill_length_mm on the x axis (tick labels 35 to 60) and bill_depth_mm on the y axis (tick labels 14 to 20). Each species has its own fitted line with a confidence band, and each line slopes upward. The three species form separate clusters at different heights. ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=19|S19]])

The lesson is to check whether grouping the data changes the relationship you see ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=19|S19]]). Only the per-species lines are drawn; the pooled fit is not.

### Confounders, colliders and mediators

Three variable roles matter when you ask what X does to Y, where Z is a third variable ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=21|S21]]).

| Role | Structure | Gloss | Adjust for it to estimate the total effect of X on Y? |
| --- | --- | --- | --- |
| Confounder | X ← Z → Y (common cause of X and Y) | You made the wrong model the first time | DO adjust |
| Collider | X → Z ← Y (common effect of X and Y) | Selection bias | DO NOT adjust; be aware of colliders and avoid them in your study design |
| Mediator | X → Z → Y (on the causal pathway) | Science is hard and advances in small steps | DO NOT adjust |

([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=21|S21]])

A mediator example is shown with exposure and outcome boxes ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=20|S20]]):

```mermaid
flowchart LR
    A["Exposure: Depression"] --> M["Mediators: Sleep, Inflammation"] --> B["Outcome: Health status"]
```

([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=20|S20]])

> [!warning] Common confusion
> Adjusting for a confounder removes bias, but adjusting for a collider or a mediator is the wrong move when you want the total effect of X on Y. ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=21|S21]])

### Adjusting for a confound: a worked example

A simulated dataset has age as a confounder, smoking as the exposure (0 = No, 1 = Yes), and lung capacity as the outcome. Age affects both smoking and lung capacity. Older people smoke more, and lung capacity is built as 100 − (0.5 × age) − (10 × smoking) plus noise ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=22|S22]]).

> [!example] Worked example
> 1. **Unadjusted model** ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=22|S22]]): `lung_capacity ~ smoking`. The smoking coefficient is -20.252.
> 2. **Adjusted model** ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=22|S22]]): `lung_capacity ~ smoking + age`. Holding age constant, the smoking coefficient is -10.442.
> 3. The adjusted model's table gives:
>
> | | coef | std err | t | P>\|t\| | [0.025 | 0.975] |
> | --- | --- | --- | --- | --- | --- | --- |
> | Intercept | 98.4348 | 1.452 | 67.795 | 0.000 | 95.553 | 101.317 |
> | smoking | -10.4423 | 1.265 | -8.257 | 0.000 | -12.952 | -7.932 |
> | age | -0.4665 | 0.033 | -14.188 | 0.000 | -0.532 | -0.401 |
>
> It has 100 observations, R-squared 0.854 and adjusted R-squared 0.851. ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=22|S22]])

Leaving out the confounder roughly doubled the apparent smoking effect (-20.25 against -10.44). The adjusted estimate is close to the -10 built into the simulation ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=22|S22]]).

## Bad methods

### The Texas sharpshooter and HARKing

The Texas sharpshooter fallacy is characterized by a lack of a specific hypothesis before gathering data, or forming the hypothesis only after the data have already been gathered and examined ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=24|S24]]). The related practice, HARKing, is the next slide's topic, and the best protection is to separate exploration from testing ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=25|S25]]):

- Best possible: do exploratory data analysis (EDA) on a separate dataset from the one you use for your NHST study.
- Build up knowledge in multiple studies that do the same thing.
- In many data science contexts, that separation is impossible. Then state plainly that p-values are suggestive, not definitive.

Not explained in lecture: the expansion of the acronym HARKing.

## Know for the exam

- [ ] Name the five categories of error ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=2|S2]]).
- [ ] Distinguish accurate from precise using the three-target picture ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=5|S5]]).
- [ ] Define a proxy measurement and give examples such as GDP for standard of living and grades for learning ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=8|S8]]).
- [ ] Explain why median class size experienced by faculty and by students differ, and compute the student-experience column from the table ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=12|S12]]).
- [ ] State the lamppost problem (streetlight effect, drunkard's search) and Goodhart's law with an example of each ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=14|S14]], [[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=16|S16]]).
- [ ] Separate statistical significance from practical relevance ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=18|S18]]).
- [ ] Explain Simpson's paradox ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=19|S19]]).
- [ ] Draw confounder, collider and mediator structures and say which to adjust for ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=21|S21]]).
- [ ] Interpret the unadjusted and adjusted smoking coefficients (-20.252 and -10.442) ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=22|S22]]).
- [ ] Describe the Texas sharpshooter fallacy and how to avoid HARKing ([[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=24|S24]], [[COGS 108 Lecture 15 Slides - Measurement Errors and Bias.pdf#page=25|S25]]).
