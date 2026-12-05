# COGS 14B Lecture 03: Shape and Skew

## What this lecture is about

Once data are in a frequency distribution graph, you can describe the picture in words. Two vocabulary words do most of the work: symmetry and skew ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=14|S14]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=16|S16]]). You learn to tell a symmetric distribution from an asymmetric one, and to name an asymmetric one as positively or negatively skewed ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=26|S26]]).

## Symmetry

> [!definition] Symmetric distribution
> A distribution is symmetric if one side of the distribution can be exactly reflected onto the other, across an axis of symmetry. ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=4|S4]])

So there are two possibilities: a distribution is symmetric or asymmetric ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=15|S15]]).

### Testing a small distribution

A frequency graph of cups of coffee, with the values 0 to 4 on the horizontal axis and frequency (f) on the vertical axis, is used to practice the fold test ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=5|S5]]).

> [!figure] Bar graph: frequency distribution of cups of coffee
> Five touching bars over the values 0, 1, 2, 3 and 4. The bar over 2 is the tallest, the bars over 1, 3 and 4 are lower, and the bar over 0 is the lowest. A vertical line is drawn through the middle of the bar over 2 as a candidate axis of symmetry. ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=5|S5]])

With the axis drawn at 2, the two sides do not match. The bar over 0 is lower than the bar over 4, so reflecting the left side onto the right does not reproduce the right side ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=5|S5]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=6|S6]]). A different axis is tried at 3 and fails too ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=8|S8]]). A graph that fails the fold test at every axis is asymmetric.

### Testing a grouped distribution

The same test applies when values are grouped into intervals. The example is the populations of cities in thousands, grouped in intervals of 400 from 0 - 399 up to 4000-4399 ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=9|S9]]).

> [!figure] Histogram: population of cities (thousands), grouped
> Bars start tall on the left, with the tallest bar at 800-1199, then drop off quickly over 1200-1599 and 1600-1999 and flatten to nearly nothing. A few isolated short bars sit far out on the right, at 3200-3599 and 4000-4399. Vertical lines are drawn at three different positions as candidate axes. ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=9|S9]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=10|S10]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=11|S11]])

None of the three candidate axes works. The right side is a long stretch of low bars with no counterpart on the left, so this distribution is asymmetric ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=11|S11]]).

### A symmetric example

The symmetric picture is a bell-shaped histogram of values from about -4 to 3 and beyond, centered at 0 ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=12|S12]]). A vertical line at 0 splits it into two halves that mirror each other ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=13|S13]]).

> [!figure] Histogram: bell-shaped, with the axis of symmetry at 0
> The bars rise to a single peak at 0 and fall away on both sides at the same rate, from about -4 on the left to about 3 on the right. A vertical line at 0 marks the axis of symmetry, and the left half is the mirror image of the right half. ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=12|S12]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=13|S13]])

## Skew

Skew is the second part of describing shape, alongside symmetry ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=16|S16]]). The two kinds are named for the direction in which the tail is dragged off ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=17|S17]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=21|S21]]).

> [!definition] Positive skew
> A distribution is positively skewed when its "tail" is dragged off to the right. It is also called skewed to the right. ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=17|S17]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=26|S26]])

> [!definition] Negative skew
> A distribution is negatively skewed when its "tail" is dragged off to the left. It is also called skewed to the left. ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=21|S21]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=26|S26]])

| Name | Also called | Tail dragged off to the |
| --- | --- | --- |
| Positive skew | skewed to the right | right |
| Negative skew | skewed to the left | left |

The table summarizes ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=26|S26]]).

> [!warning] Common confusion
> The skew is named for the tail, not for where the bulk of the data sits. A positively skewed distribution has most of its bars on the left and a tail stretching right; a negatively skewed one has most of its bars on the right and a tail stretching left ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=19|S19]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=23|S23]]). The word "dragged" is the cue: the tail is what gets dragged.

### Positive skew

> [!figure] Smooth curve: positive skew
> The curve rises steeply on the left to a single peak, then slopes down gradually and trails off along the horizontal axis to the right. ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=18|S18]])

> [!figure] Histogram: positive skew
> The first bar is tallest, and each bar to its right is shorter, so the bars step down toward the right and the right end is a long, low tail. ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=19|S19]])

### Negative skew

> [!figure] Smooth curve: negative skew
> The mirror image of the positive case. The curve climbs slowly from the left, peaks toward the right, and then falls sharply at the right edge. The long, low tail runs off to the left. ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=22|S22]])

> [!figure] Histogram: negative skew
> Many short bars on the left grow steadily taller toward a peak near the right, then drop at the right edge. The tail is on the left. ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=23|S23]])

## Putting it together

Describing the shape of a distribution has two parts: symmetry (symmetric or asymmetric), and, for an asymmetric one, skew (positive, skewed to the right, or negative, skewed to the left) ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=26|S26]]).

## Check your understanding

The Progress Check asks you to classify an employee salary histogram as positively or negatively skewed ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=27|S27]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=28|S28]]). The printed counts are 46, 10, 23, 15, 8, 2, 2, 0, 0, 0 and 1.

```mermaid
xychart-beta
    title "Employee Salary Histogram"
    x-axis ["2100 - 4290", "4290 - 6480", "6480 - 8670", "8670 - 10860", "10860 - 13050", "13050 - 15240", "15240 - 17430", "17430 - 19620", "19620 - 21810", "21810 - 24000", "24000 - 26190"]
    y-axis "Frequency" 0 --> 50
    bar [46, 10, 23, 15, 8, 2, 2, 0, 0, 0, 1]
```

([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=28|S28]])

Most employees are in the lowest salary interval, and the counts trail off toward high salaries, down to a single employee in the highest interval. The tail is dragged off to the right, so the distribution is positively skewed (skewed to the right), answer A ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=29|S29]]).

## Know for the exam

- [ ] Define a symmetric distribution and use the fold test across an axis of symmetry ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=4|S4]]).
- [ ] Say whether a frequency or grouped frequency graph is symmetric or asymmetric ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=11|S11]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=13|S13]]).
- [ ] Define positive skew as the tail dragged off to the right, also called skewed to the right ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=17|S17]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=26|S26]]).
- [ ] Define negative skew as the tail dragged off to the left, also called skewed to the left ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=21|S21]], [[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=26|S26]]).
- [ ] Classify a histogram's skew from the direction of its tail, as in the salary histogram ([[COGS 14B Lecture 03 Slides - Shape and Skew.pdf#page=29|S29]]).
