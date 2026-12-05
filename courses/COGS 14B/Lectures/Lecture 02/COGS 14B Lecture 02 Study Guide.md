# COGS 14B Lecture 02: Frequency Distributions; Visual Displays

## What this lecture is about

A frequency distribution organizes raw scores by counting how often each value occurs, and it can be shown as a table or as a graph ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=3|S1.3]]). When there are many different values, you group them into class intervals first ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=4|S1.4]]). The second half covers how to choose a chart: bar charts, line charts, scatter plots and box plots each suit particular levels of measurement ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=100|S2.100]]). It closes with the ways graphs mislead, so you can avoid them in your own work and spot them in other people's ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=93|S2.93]]).

## Frequency distributions

A frequency distribution is a graphical or tabular display of how often particular outcomes occur ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=3|S1.3]]). When the display is a graph, it is often called a histogram, especially for continuous data ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=3|S1.3]]). There are four versions to know: the frequency distribution table, the frequency distribution graph, the grouped frequency distribution table and the grouped frequency distribution graph ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=4|S1.4]]).

### Frequency distribution table

Start with the raw scores. The running example is cups of coffee consumed each day by N = 10 individuals: 2, 4, 3, 4, 2, 3, 1, 0, 2, 1 ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=6|S1.6]]).

1. Add every value found in the data, including values whose frequency is 0 ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=8|S1.8]]).
2. Enter the frequency (f) of each value ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=11|S1.11]]).
3. If proportions are wanted, divide each frequency by the total sample size: p = f/N ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=14|S1.14]]). Here f is the frequency of a value, N is the total sample size, and p is the proportion ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=14|S1.14]]).

| Cups | f | p = f/N |
| --- | --- | --- |
| 4 | 2 | 2/10 = .20 |
| 3 | 2 | 2/10 = .20 |
| 2 | 3 | 3/10 = .30 |
| 1 | 2 | 2/10 = .20 |
| 0 | 1 | 1/10 = .10 |

([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=15|S1.15]])

The table lists values from highest to lowest ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=16|S1.16]]).

### Frequency distribution graph (histogram)

To draw it, label the x and y axes (x is Cups of Coffee, y is f), then draw a bar for each value whose height equals its frequency ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=20|S1.20]], [[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=22|S1.22]]). A bar's height is a head count: the bar at 0 cups holds one person (Tom), and the bar at 2 cups stacks three people (Mike is one of them) ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=24|S1.24]]).

```mermaid
xychart-beta
    title "Cups of coffee per day (N = 10)"
    x-axis "Cups of Coffee" [0, 1, 2, 3, 4]
    y-axis "f" 0 --> 3
    bar [1, 2, 3, 2, 2]
```

Bar heights are the frequencies from the table ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=24|S1.24]]).

A **frequency distribution polygon** plots the same information as a line. Its y-axis is the proportion p, and it has one point per value (p = .10, .20, .30, .20, .20 for 0 through 4 cups) ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=25|S1.25]], [[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=16|S1.16]]).

```mermaid
xychart-beta
    title "Frequency distribution polygon: coffee"
    x-axis "Cups of Coffee" [0, 1, 2, 3, 4]
    y-axis "p" 0 --> 0.4
    line [0.10, 0.20, 0.30, 0.20, 0.20]
```

Values are the p column of the table; the polygon's line also runs down to 0 at each end ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=25|S1.25]]).

### Raw scores and frequencies

Raw scores are the individual values of each observation. Frequency is how many cases have that value ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=26|S1.26]]). In the heights example, 15 students have heights from 62 to 72, and the table counts the students at each height ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=26|S1.26]]).

| Height | Frequency |
| --- | --- |
| 72 | 1 |
| 71 | 0 |
| 70 | 1 |
| 69 | 0 |
| 68 | 2 |
| 67 | 2 |
| 66 | 3 |
| 65 | 3 |
| 64 | 2 |
| 63 | 0 |
| 62 | 1 |

([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=26|S1.26]])

> [!figure] Histogram: heights of 15 students
> One thin bar per height from 62 to 72, with the tallest bars (count 3) at 65 and 66, and gaps at 63, 69 and 71 where the frequency is 0. ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=27|S1.27]])

## Grouped frequency distributions

When there are too many distinct values for one row each, group them into intervals. The table then shows the frequency of values in each interval rather than the frequency of specific values ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=32|S1.32]]). The running example is the population of cities in thousands, N = 100 cities ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=29|S1.29]]), with raw values running from a minimum of 0.4 to a maximum of 4100 ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=36|S1.36]]).

### Choosing class intervals

Four rules govern the intervals ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=33|S1.33]]):

1. The table should have about 10 intervals ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=33|S1.33]]).
2. The class interval width should be a simple number ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=33|S1.33]]).
3. The bottom score in each class interval should be a multiple of the width ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=33|S1.33]]).
4. All intervals should be the same width ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=33|S1.33]]).

Balance rules 1 and 2. The steps are ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=36|S1.36]]):

1. Find the range: 4100 – 0.4 = 4099.6 (max - min).
2. Split into about 10 intervals (the desired number): 4099.6/10 = 409.96 per interval.
3. Balance rules 1 and 2: a width of 400 means 11 intervals will contain all values.

A width of 400 is a simple number close to 409.96, and each interval's bottom score is a multiple of 400 ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=36|S1.36]], [[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=33|S1.33]]).

> [!example] Worked example
> Group the city populations ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=40|S1.40]]). Start the lowest interval at 0 and use width 400, so intervals begin at 0, 400, 800 and so on up to 4000. Then count how many cities fall in each interval:
>
> | Pop. | f |
> | --- | --- |
> | 4000-4399 | 1 |
> | 3600-3999 | 0 |
> | 3200-3599 | 1 |
> | 2800-3199 | 0 |
> | 2400-2799 | 0 |
> | 2000-2399 | 2 |
> | 1600-1999 | 6 |
> | 1200-1599 | 16 |
> | 800-1199 | 41 |
> | 400-799 | 19 |
> | 0 - 399 | 14 |
>
> ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=40|S1.40]]) N = 100 cities ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=29|S1.29]]). Intervals with no cities stay in the table with f = 0 ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=40|S1.40]]).

### The grouped graph and polygon

The grouped graph puts the intervals on the x-axis (Population of City, in thousands) and f on the y-axis, with one bar per interval ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=55|S1.55]]).

```mermaid
xychart-beta
    title "Grouped frequency distribution graph: city populations"
    x-axis "Population of City (thousands)" ["0-399", "400-799", "800-1199", "1200-1599", "1600-1999", "2000-2399", "2400-2799", "2800-3199", "3200-3599", "3600-3999", "4000-4399"]
    y-axis "f" 0 --> 45
    bar [14, 19, 41, 16, 6, 2, 0, 0, 1, 0, 1]
```

Bar heights are the table's frequencies ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=55|S1.55]]).

> [!figure] Line graph: grouped frequency distribution polygon of city populations
> A single line rising to a peak at the 800-1199 interval, then falling steeply to the right and running near zero through the high-population intervals. The y-axis is p. The shape shows most cities are small, with a few very large ones. ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=57|S1.57]])

### Grouping throws information away

Binning original values into larger ranges is a destructive transformation: you cannot recover the original values from the grouped table ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=58|S1.58]]). For the 15 heights, the binned table is:

| Height (binned) | Frequency |
| --- | --- |
| 72-73 | 1 |
| 70-71 | 1 |
| 68-69 | 2 |
| 66-67 | 5 |
| 64-65 | 5 |
| 62-63 | 1 |

([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=58|S1.58]])

> [!figure] Histograms: ungrouped and grouped heights side by side
> The ungrouped histogram has thin bars at individual heights with a maximum count of 3. The grouped histogram has wide bars with a maximum count of 5, so its shape looks smoother and hides the gaps. ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=59|S1.59]])

## Reading a graph: axes

Every graph has an X axis and a Y axis ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=7|S2.7]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=8|S2.8]]), each with a scale ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=9|S2.9]]) and an axis label ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=12|S2.12]]).

## Measurement review

Chart choice depends on the type of variable, reviewed from earlier in the course ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=3|S2.3]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=4|S2.4]]).

- A **discrete** variable consists of separate categories with no values between neighboring categories (gender, number of children, whole-number age in years) ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=3|S2.3]]).
- A **continuous** variable has a theoretically infinite number of values between any two observed values (actual age in years, distance, time, speed) ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=3|S2.3]]).

| Scale | What it is | Examples |
| --- | --- | --- |
| Nominal | Categories with different names but no intrinsic ordering [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=4\|S2.4]] | gender, political ideology, brand of shirt, major in college |
| Ordinal | Categories that can be justifiably organized in an ordered sequence [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=4\|S2.4]] | finishing place in race, clothing sizes (S, M, L), Olympic medals, letter grades in school |
| Interval and ratio | Ordered categories that form intervals of the same size; ratio scales also have a meaningful zero point [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=4\|S2.4]] | distance, weight, temperature |

([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=4|S2.4]])

## Choosing a chart

Four chart types are covered: bar charts, line charts, scatter plots and box plots ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=16|S2.16]]). Many different charts can display the same dataset, but each is best suited to particular levels of measurement ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=100|S2.100]]).

| Chart | Best used when | Often |
| --- | --- | --- |
| Bar chart | x-axis variable is discrete and nominal (qualitative); y-axis variable is quantitative ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=20\|S2.20]]) | Bar length is proportional to the measured quantity, such as a mean ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=20\|S2.20]]) |
| Line chart | x-axis variable is continuous and interval/ratio (quantitative); y-axis variable is quantitative ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=29\|S2.29]]) | x-axis variable represents time ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=29\|S2.29]]) |
| Scatter plot | x-axis and y-axis variables are both continuous and interval/ratio; you want to visualize all your bivariate data ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=76\|S2.76]]) | Used to identify patterns in data ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=80\|S2.80]]) |
| Box plot | Shows the y-axis variable in quartiles ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=82\|S2.82]]) | Like a bar plot, but shows more information about the distribution of the data ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=82\|S2.82]]) |

### Bar charts

In a bar chart, the lengths of the bars are proportional to the values they represent ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=18|S2.18]]).

The real example is a metaphor experiment. People read the same short report about crime in a fictional city, except for one word in the first sentence: crime was described as a beast or as a virus ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=19|S2.19]]). That one-word swap reliably shifted which solutions people judged best: beast led to enforcement and punishment (police, prisons), virus led to reform and root-cause solutions (education, poverty) ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=20|S2.20]]).

> [!figure] Bar chart with error bars: p(entorce) after "beast" vs. "virus"
> Two bars on a nominal x-axis (beast, virus) with the y-axis p(entorce) (spelled so on the axis) from 0.0 to 1.0. The beast bar is much higher than the virus bar, which shows the one-word change shifted people's choices. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=20|S2.20]])

A bar chart can also color each bar to mark levels of a nominal variable, as when beast and virus bars are placed side by side within each experiment ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=21|S2.21]]).

> [!figure] Grouped bar chart: beast vs. virus across Exp 2, Exp 3 and Exp 4
> Experiments sit along the x-axis, with a gray bar for beast and a white bar for virus in each. In every experiment the beast bar is higher than the virus bar. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=21|S2.21]])

Gross Domestic Product by Country (2004), in trillions of dollars, is another bar-chart example, with the USA far above the other countries ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=22|S2.22]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=35|S2.35]]). A hand-drawn bar graph of toe lengths uses one bar for each toe ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=27|S2.27]]).

### Line charts

In a line chart, the height of the line is proportional to the value at that point ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=30|S2.30]]). Line charts are often used when the x-axis variable represents time ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=29|S2.29]]).

```mermaid
xychart-beta
    title "Sea temperature - San Diego, CA (deg F)"
    x-axis [Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec]
    y-axis "Sea temperature (F)" 58 --> 68
    line [59.2, 58.7, 59.4, 60.6, 62.7, 64.7, 67, 67.9, 66.7, 65.1, 62.9, 60.4]
```

Every value is printed on the chart ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=29|S2.29]]); the x-axis is the twelve months ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=29|S2.29]]).

> [!figure] Line chart: average temperature range, San Diego, California
> Two lines across Jan-Dec on a Fahrenheit y-axis from 45 to 80: red for the monthly high and blue for the monthly low. Both rise to a peak around Aug and then fall. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=31|S2.31]])

> [!figure] Line chart: share of the married US population by age group, 1950-2016
> Several lines, one per age group (15-19, 20-24, 25-29, 30-34), run from 1950 to 2016. Each line falls over time, and older age groups sit higher than younger ones. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=33|S2.33]])

> [!warning] Common confusion
> A line chart is for a continuous interval/ratio x-axis such as time ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=29|S2.29]]). The GDP-by-country data is shown both as a bar chart and as a line chart through the country names; countries are a nominal x-axis, so the bar chart is the fit ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=35|S2.35]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=36|S2.36]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=20|S2.20]]). Line charts are also described as most appropriate for discrete data with an interval or ratio scale ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=30|S2.30]]). Not explained in lecture: how that fits the continuous x-axis rule.

### Which chart? Check your understanding

> [!example] Worked example
> **Fruit ratings.** A researcher collected people's liking for apples, oranges and pineapples and wants to graph the average rating for each fruit. The answer is a bar chart: fruit is a nominal x-axis, the average rating is quantitative ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=39|S2.39]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=20|S2.20]]).
>
> **Fruit ratings over months.** The same researcher now graphs the change in each fruit's average rating across different months. The answer is a line chart, because the x-axis is time ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=42|S2.42]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=29|S2.29]]).

> [!figure] Bar chart: average ratings for fruits
> One bar for each of apples, oranges and pineapples on a y-axis labeled Average Rating (0 to 100), with apples highest and pineapples lowest. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=40|S2.40]])

> [!figure] Line chart: average fruit ratings over time
> One line per fruit (Apples, Oranges, Pineapples) across Jan, Feb, March, April and May on a y-axis labeled Average Rating. Apples stay highest and pineapples lowest throughout. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=43|S2.43]])

### Scatter plots

A scatter plot is a plot in which the locations of points in X and Y space represent the values for those points measured on two different variables ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=45|S2.45]]). Each case is one point whose x position is its value on one variable and whose y position is its value on the other ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=76|S2.76]]).

The example: study hours per week and final grade for six students ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=46|S2.46]]).

| Student | Study Hours/Week | Final Grade |
| --- | --- | --- |
| Tom | 11 | 91 |
| Joe | 3 | 77 |
| Meg | 9 | 90 |
| Daphne | 5 | 80 |
| Gloria | 1 | 75 |
| Jeff | 7 | 85 |

([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=46|S2.46]])

Plotting goes one student at a time: the x-axis holds Study Hours and the y-axis holds Exam Score, and each row of the table becomes one point ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=47|S2.47]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=73|S2.73]]).

> [!figure] Scatter plot: study hours against exam score for six students
> Six points that climb from the lower left (1 hour, 75) to the upper right (11 hours, 91). More study hours go with higher grades in this sample. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=73|S2.73]])

> [!figure] Scatter plot: relationship of parent and child heights
> A dense cloud of several hundred points with parent height on the x-axis and child height on the y-axis. The cloud is centered around 68 on both axes and tilts upward to the right. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=75|S2.75]])

A scatter plot is best when both variables are continuous interval/ratio and you want to show all of your bivariate data ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=76|S2.76]]). It can also encode more variables ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=77|S2.77]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=78|S2.78]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=79|S2.79]]):

- color each point by the levels of a nominal factor,
- alter the size of each point according to a quantitative factor,
- change the shape of each point according to a nominal factor.

> [!figure] Scatter plot: weight against miles per gallon, colored by engine
> Points for weight (x) and miles per gallon (y), colored by engine (0 or 1). Heavier cars get fewer miles per gallon, and the two engine colors fall in different parts of the cloud. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=77|S2.77]])

### Box plots

A box plot displays the y-axis variable in quartiles, with the box covering the middle 50% ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=82|S2.82]]). It is like a bar plot but shows more about the distribution ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=82|S2.82]]).

Parts of the box plot ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=88|S2.88]]):

| Part | Meaning |
| --- | --- |
| Lower quartile Q1 | 25th percentile; the bottom of the box |
| Median | the line inside the box |
| Upper quartile Q3 | 75th percentile; the top of the box |
| Interquartile range (IQR) | middle 50%; the length of the box |
| Whisker | the lines extending out from each end of the box |

([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=88|S2.88]])

> [!figure] Box plots: miles per gallon by transmission
> Two boxes, one for each value of Transmission (0 and 1), with miles per gallon on the y-axis. Each box has a median line and whiskers. The labels mark the median miles per gallon for automatic cars (left box) and for manual cars (right box), and the right box sits higher. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=82|S2.82]])

The "Best used when" lines read x-axis variable continuous and y-axis variable nominal. The example plots a category (Transmission) on x and a quantity (miles per gallon) on y. Not explained in lecture: how the two fit ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=82|S2.82]]).

## Misleading graphs

Graphs can mislead, intentionally or not. Some argue data can't lie, but any visualization requires decisions: which data to include or exclude, a bar plot versus a box plot, the mean versus the median ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=93|S2.93]]). There are also tricks in the visualization itself ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=93|S2.93]]).

- **Volume tricks.** Adding visual volume, such as width, to a bar plot exaggerates differences. The fix: bars should always be of equal width ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=94|S2.94]]).
- **Axis tricks.** Reducing the lower end of an axis (0) exaggerates differences. The fix: start the axis at 0, or clearly indicate a break in the axis ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=96|S2.96]]). Not starting at 0 can be appropriate to highlight fluctuations (for example in the stock market), but this should be clearly indicated ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=96|S2.96]]).

> [!figure] Bar charts: unequal bar widths vs. equal bar widths (Yes/No replies)
> The misleading chart marks a very wide Yes bar and a narrow No bar with a red X. The corrected chart shows two equal-width bars with y-axis ticks at 20, 40 and 60. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=94|S2.94]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=95|S2.95]])

> [!figure] Bar charts: the same data with a truncated axis and with a full axis
> Two charts of groups A to E. The top has a y-axis from 9100 to 9800 and the differences look large. The bottom starts at 0 and shows five nearly equal bars. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=96|S2.96]])

> [!figure] Screenshot: a television bar chart of the top tax rate, now vs. Jan. 1, 2013
> Two bars, 35% (now) and 39.6% (Jan. 1, 2013), on a y-axis whose labeled ticks run from 34 to 42%. The caption: it exaggerates differences by omitting the lower end of the y-axis. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=99|S2.99]])

> [!figure] Screenshots: stock price charts at two time scales
> Two stock-market charts for NVIDIA Corp. The left shows one day with a y-axis from about 134 to 140; the right shows the full history with a y-axis from 0 to about 150. Not explained in lecture: how these relate to the axis rule. ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=97|S2.97]])

## Know for the exam

- [ ] Build a frequency distribution table, including values with f = 0, and compute proportions with p = f/N ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=14|S1.14]]).
- [ ] Draw a frequency distribution graph (histogram) with bar height equal to frequency, and tell a histogram from a polygon ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=22|S1.22]], [[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=25|S1.25]]).
- [ ] Choose class intervals using the four rules: about 10 intervals, a simple width, bottoms that are multiples of the width, equal widths ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=33|S1.33]]).
- [ ] Find the range, divide by the desired number of intervals, and balance the rules ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=36|S1.36]]).
- [ ] Explain why grouping is a destructive transformation ([[COGS 14B Lecture 02 Slides - Frequency Distributions.pdf#page=58|S1.58]]).
- [ ] Classify variables as discrete or continuous and as nominal, ordinal, interval or ratio ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=3|S2.3]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=4|S2.4]]).
- [ ] Pick bar, line, scatter or box plot for a given pair of variables ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=20|S2.20]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=29|S2.29]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=76|S2.76]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=82|S2.82]]).
- [ ] Identify the parts of a box plot: Q1, median, Q3, IQR and whiskers ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=88|S2.88]]).
- [ ] Spot volume tricks and axis tricks and state the fix for each ([[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=94|S2.94]], [[COGS 14B Lecture 02 Slides - Visual Displays.pdf#page=96|S2.96]]).
