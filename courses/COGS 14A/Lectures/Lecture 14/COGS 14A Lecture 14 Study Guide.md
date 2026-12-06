# COGS 14A Lecture 14: Measurements and the role of statistics in research

## What this lecture is about

Before you can test a hypothesis you have to measure something, and the kind of measurement you make decides which statistical comparisons are valid. The topics are guarding against plagiarism, populations versus samples, and the scales of measurement. ([[COGS 14A Lecture 14 Slides.pdf#page=4|S4]]) Along the way come literature searches and citations, sampling error, the normal curve and discrete versus continuous data.

## Where funding, ethics and writing fit in

Research funding shapes research. Private and charitable funders are driven by specific interests in a topic and sometimes pursue particular outcomes: tobacco companies funded sham research and suppressed studies linking smoking and cancer, and think-tanks can fund research and advocacy without disclosing donors. Most published research now carries a conflict of interest statement naming funding sources and any relevant affiliations. ([[COGS 14A Lecture 14 Slides.pdf#page=5|S5]])

The ethical principles for federally funded research come from the Belmont report. The federal regulations that guide oversight of Institutional Review Boards sit in Title 45 of the Code of Federal Regulations, Part 46, sometimes called the Common Rule, and they build on earlier guidelines such as the Declaration of Helsinki. The APA also issues its Ethical Principles of Psychologists and Code of Conduct. ([[COGS 14A Lecture 14 Slides.pdf#page=6|S6]])

A scientific paper reflects every step of scientific practice, in APA format with references at the end. Each section maps onto steps of the research cycle: ([[COGS 14A Lecture 14 Slides.pdf#page=7|S7]])

| Paper section | Content | Steps |
| --- | --- | --- |
| Abstract | Overview of entire study | 1-7 |
| Introduction | Topic, theoretical background, and hypotheses | 1-3 |
| Methods | Research design and data collection | 4-5 |
| Results | Data analysis, graphs, and tables ("Just the facts") | 6 |
| Discussion | Statement of findings and their theoretical importance | 7 |

## Finding and citing background literature

Learning about a topic usually starts with a literature review built on key-word searches. Use more than one search engine, identify the main authors on the issue, find the existing theories, and check whether your issue has already been answered. ([[COGS 14A Lecture 14 Slides.pdf#page=8|S8]])

- If you are new to a topic, the search box's autocomplete suggestions can point you to specific keywords before you dig into articles. ([[COGS 14A Lecture 14 Slides.pdf#page=9|S9]])
- Search from the campus internet (or log in to the VPN) so that institutional journal subscriptions give you access to the papers. ([[COGS 14A Lecture 14 Slides.pdf#page=10|S10]])

When a search returns hundreds of thousands of results, a boolean search is the efficient way to limit them. Limiting to recent papers or to the highest impact factor can help once the boolean search is done. Asking ChatGPT for references is never a solution, because it makes up references. ([[COGS 14A Lecture 14 Slides.pdf#page=13|S13]])

Boolean operators combine keywords: ([[COGS 14A Lecture 14 Slides.pdf#page=14|S14]])

| Operator | Effect on the search | Example |
| --- | --- | --- |
| AND | Narrows (filters) the search space | articles with both feature conjunctions AND ERP |
| OR | Expands the search space | scientific misconduct OR fabrication of data |
| NOT | Excludes, and narrows the search space | (no example given) |

In Google Scholar's Advanced search, the boxes map onto these ideas: all-of-the-words (AND), at-least-one-of-the-words (OR) and without-the-words (NOT). You can also limit by author, publication, and a range of dates. ([[COGS 14A Lecture 14 Slides.pdf#page=16|S16]])

> [!figure] Screenshot: Google Scholar Advanced search form
> The form is filled in with "visual search" under all of the words, "feature conjunction" under at least one of the words, "brain" under without the words, and a date range of 2000 to 2024. Red, green and arrows mark the NOT and OR fields. ([[COGS 14A Lecture 14 Slides.pdf#page=16|S16]])

Google Scholar results often link a PDF of the article and offer a formatted citation. Use the cite button to copy the formatted citation into your paper; use APA format for most cognitive science papers (MLA is for humanities papers). ([[COGS 14A Lecture 14 Slides.pdf#page=17|S17]]) ([[COGS 14A Lecture 14 Slides.pdf#page=18|S18]])

PubMed works similarly: a selected paper may link to the journal home page, which hopefully has a free PDF. ([[COGS 14A Lecture 14 Slides.pdf#page=19|S19]])

Citations, in the text and in the references, show ties to other research and guard against charges of plagiarism. ([[COGS 14A Lecture 14 Slides.pdf#page=20|S20]])

## Why measurement matters for the research cycle

The research cycle has eight steps: identify a topic, learn about the topic, form a hypothesis, design the study, collect data, analyze data, interpret results, communicate results. Ethics is relevant at all steps, but especially 4 to 8. Measurement concerns steps 4 to 6. ([[COGS 14A Lecture 14 Slides.pdf#page=21|S21]]) ([[COGS 14A Lecture 14 Slides.pdf#page=22|S22]])

```mermaid
flowchart LR
    A["1. Identify a topic"] --> B["2. Learn about the topic"]
    B --> C["3. Form a hypothesis"]
    C --> D["4. Design the study"]
    D --> E["5. Collect Data"]
    E --> F["6. Analyze Data"]
    F --> G["7. Interpret results"]
    G --> H["8. Communicate results"]
    H --> A
```
([[COGS 14A Lecture 14 Slides.pdf#page=22|S22]])

An experiment evaluates a research question with empirical evidence, aiming at an understanding of causal relationships. The question is operationalized into competing statistical hypotheses (null and alternative). You measure the dependent variable in different conditions (manipulations of the independent variable) and run a statistical test to reach a decision about the null hypothesis. The test is often determined by the scale of the data, and some tests are more powerful than others, meaning they are more likely to find a real effect and avoid a type II error. So think carefully about operationalization and measurement before running the experiment. ([[COGS 14A Lecture 14 Slides.pdf#page=23|S23]])

> [!definition] Measurement
> Assigning values (numbers or categories) to observable events. A participant's experiences are sensory qualia, which scientists cannot observe directly. Theoretical (hypothetical) constructs, such as "color experience" or "decision process", describe these qualia but also cannot be observed. An operational definition assigns observable behavior as a proxy for the construct, so you can infer its presence; the behavior you measure is your dependent variable. ([[COGS 14A Lecture 14 Slides.pdf#page=24|S24]])

Measurements must meet four standards: ([[COGS 14A Lecture 14 Slides.pdf#page=25|S25]])

| Standard | Question |
| --- | --- |
| Objectivity | could anyone get the same result? |
| Reliability | do you get the same result consistently using that tool/technique? |
| Validity (internal and external) | are you measuring what you intend and would other experiments get similar results? |
| Sensitivity | does the tool/technique have sufficient resolution to measure the thing of interest? |

## Populations, samples and sampling error

You will eventually compare measurements from different groups (for example drug versus placebo) with a statistical test. Different types of data require different tests, so first ask where the values come from, what kind of values they are, and what form they take. This is the basis for deciding whether experimental manipulation created a rare or a common event. ([[COGS 14A Lecture 14 Slides.pdf#page=26|S26]])

> [!definition] Population and sample
> A **population** is the complete collection of observations (or potential observations) for all individuals or units of interest. The investigator defines it, and it can be very targeted (language ability in a single stroke patient) or very broad (language ability in all young children). A **sample** is a partial set of observations from the population: who is actually in your study, typically much smaller (10 stroke patients, 20 toddlers). A sample drawn from a population you have access to is sometimes called a convenience sample. It should be representative of the population, and many samples from a single population are possible. ([[COGS 14A Lecture 14 Slides.pdf#page=27|S27]])

Measured values vary across a population (resting heart rate, for example), and this is simply the nature of measurement. Values can also vary within one individual. ([[COGS 14A Lecture 14 Slides.pdf#page=28|S28]])

> [!definition] Parameter and statistic
> A **parameter** is a value that reflects something in the entire population of interest (average height of people in San Diego). A **statistic** is a value that reflects something from a sample (average height of 100 UCSD students); it estimates the population parameter. ([[COGS 14A Lecture 14 Slides.pdf#page=29|S29]])

Randomly sampling 100 UCSD students does not give a valid measure of the intelligence of all San Diegans. It estimates something about UCSD students. It is a WEIRD sample that may not represent San Diego, so external validity is in question if San Diego is the population of interest. ([[COGS 14A Lecture 14 Slides.pdf#page=31|S31]])

The population-versus-sample picture uses these values: ([[COGS 14A Lecture 14 Slides.pdf#page=32|S32]])

| | Size | Average IQ | Male / Female |
| --- | --- | --- | --- |
| Population parameters (adults in San Diego) | 2.4 million | 100 | 48% / 52% |
| Sample 1 statistics | 100 people | 103 | 43% / 57% |
| Sample 2 statistics | 100 people | 105 | 48% / 52% |

Because of random sampling error, sample statistics will almost never exactly match the population parameters, and they will almost never match each other. ([[COGS 14A Lecture 14 Slides.pdf#page=32|S32]])

> [!definition] Sampling error
> A difference between the population parameter and the sample statistic due to random chance. It is not an error in the sense of a mistake; it comes from random selection of individuals and the variability inherent in the population. Unless the population is extremely small and very uniform, the sample statistic will almost always differ from the parameter, and different samples will differ from each other. ([[COGS 14A Lecture 14 Slides.pdf#page=33|S33]])

## The normal distribution

In the entire population the average IQ score is 100 (by definition), and about 95% of the population falls between 70 and 130. This is a normal distribution. The idealized curve is made from many individual observations. ([[COGS 14A Lecture 14 Slides.pdf#page=34|S34]])

> [!figure] Normal curve and histogram of IQ scores
> A smooth bell curve is labeled with percentages of the population in each band between the tick marks 55, 70, 85, 100, 115, 130 and 145, next to a green histogram of IQ scores whose bars follow the same bell shape. The point is that the idealized curve summarizes many individual observations. ([[COGS 14A Lecture 14 Slides.pdf#page=34|S34]])

Many natural measurement distributions share properties: they are symmetric with mean, median and mode of roughly equal value, and they resemble bell-shaped curves. Examples are heights and weights of people, physical characteristics of plants and animals, operationalized psychological constructs, and errors in measurement. These approximate an idealized normal curve. ([[COGS 14A Lecture 14 Slides.pdf#page=35|S35]])

The idealized normal curve is a mathematical model specifying the relative frequency of a set of scores in a population. One equation yields infinitely many normal curves. The bell shape and symmetry stay the same, and mean, median and mode are equal within a single curve. Only the location of the mean and the dispersion (standard deviation) change. The curve helps determine how likely or unlikely values are. ([[COGS 14A Lecture 14 Slides.pdf#page=36|S36]])

## Comparing two samples

In many experiments two samples receive different levels of an independent variable (a smart drug or a placebo) to see the effect on a dependent variable (IQ score). With a placebo sample at an average IQ of 103 (44% male, 56% female) and a drug sample at 110 (49% male, 51% female), each of 100 students, an observed difference could be due to (1) the independent variable, (2) random sampling error, or (3) a confounding variable. ([[COGS 14A Lecture 14 Slides.pdf#page=37|S37]])

Deciding whether the observed difference is statistically significant requires a valid statistical test. Significant effects (real or false alarm) exceed the alpha limit. The curve in the figure is only an illustration, since the actual comparison would use a different distribution. ([[COGS 14A Lecture 14 Slides.pdf#page=38|S38]])

## Scales of measurement

The comparisons that are valid depend on the experimental design and on the scale (level) of the measurements: nominal, ordinal, interval or ratio. Nominal and ordinal are qualitative (categorical); interval and ratio have values representing numerical counts. ([[COGS 14A Lecture 14 Slides.pdf#page=39|S39]])

- **Nominal**: labels or categories that classify qualitative data, often names expressing a difference in kind. Examples: place of birth, favorite food, political affiliation, blood type, eye color. ([[COGS 14A Lecture 14 Slides.pdf#page=40|S40]])
- **Ordinal**: qualitative categories in an ordered (ranked) sequence. Differences of magnitude or degree separate the values, but the differences between values may not be directly comparable. Examples: clothing sizes, competition results, letter grades. ([[COGS 14A Lecture 14 Slides.pdf#page=41|S41]])
- **Interval**: ordered categories forming intervals of equal size, so amounts are comparable. The zero point is arbitrary and does not mean absence of the thing measured. Examples: time of day on a 12 hour clock, GPA (marked with a question mark), some standardized tests, temperature in Fahrenheit or Celsius. ([[COGS 14A Lecture 14 Slides.pdf#page=42|S42]])
- **Ratio**: like interval, but with a true zero, which lets you measure the total amount of something present. Examples: distance, weight, income, temperature in Kelvin. ([[COGS 14A Lecture 14 Slides.pdf#page=43|S43]])

| Level | Properties | Observations reflect | Example | Type of data |
| --- | --- | --- | --- | --- |
| Nominal | Classification | Differences in kind | Favorite food | Qualitative |
| Ordinal | Ordered classification | Differences in degree or magnitude | Letter grade | Ranked, qualitative |
| Interval | Ordered classification; Equal intervals | Differences in amount | Temperature in Fahrenheit | Quantitative |
| Ratio | Interval, but with a true zero | Differences in total amount | Distance | Quantitative |

([[COGS 14A Lecture 14 Slides.pdf#page=44|S44]])

### Rating scales, interval versus ratio

A rating scale is generally treated as ordinal. Preferences, depression indices and other ability measures are often rankings compared to an average, and the extremes may not have the same interval value as ratings in the middle. On a 1 to 10 happiness scale there may be a larger difference between 9 and 10 than between 5 and 6. Some standardized tests (IQ, for example) may be treated as interval. Check the relevant literature to see what researchers in the area use. ([[COGS 14A Lecture 14 Slides.pdf#page=51|S51]])

> [!warning] Common confusion
> Is the difference in happiness between 9 and 10 the same as between 5 and 6? Ordinal is the safest answer for a 1 to 10 mood rating; most cognitive science researchers would likely say ordinal unless it was a standardized scale. ([[COGS 14A Lecture 14 Slides.pdf#page=50|S50]])

A true zero is more useful for physical quantities than for psychological constructs (can someone have zero intelligence?). Most statistical tests do not need to distinguish between interval and ratio. ([[COGS 14A Lecture 14 Slides.pdf#page=51|S51]])

> [!example] Worked example: reaction times under three stress conditions
> The dependent variable, reaction time, is ratio.  The independent variable, stress condition (high, medium, low), is ordinal: the categories are ordered, but there is no way to know whether each covers the same range of stress. This matters when comparing with another experiment that also uses "high, medium, and low" stress levels, since the levels may not be equivalent. ([[COGS 14A Lecture 14 Slides.pdf#page=46|S46]]) ([[COGS 14A Lecture 14 Slides.pdf#page=48|S48]])

### Sorting practice

Fifteen items are sorted into the four scales, and each scale is marked with a text style (bold for nominal, underline for ordinal, plain for interval, italic for ratio). ([[COGS 14A Lecture 14 Slides.pdf#page=53|S53]])

| Scale | Items |
| --- | --- |
| Nominal | Cultural Group; Academic Major; Political Preference; Favorite Sport; Gender |
| Ordinal | Olympic medals; Freshman, Sophomore, Junior, Senior; Position in line at a cashier |
| Interval | Temperature in Fahrenheit; Time of day on analog clock; Calendar date |
| Ratio | Age; Cooking Time for Pasta; Reaction time; Car speed |

## Discrete versus continuous data

Discrete data are isolated numbers or categories with no values between neighboring categories (number of siblings, children, vocabulary size, political party). Continuous data have potentially infinite values between any two observed values, and finer measurement could give more precise values (height, weight, reaction time, temperature, interest rates, batting averages). ([[COGS 14A Lecture 14 Slides.pdf#page=54|S54]])

## Know for the exam

- [ ] Use a boolean search (AND, OR, NOT) to narrow a large literature search, and say which operators narrow and which expand. ([[COGS 14A Lecture 14 Slides.pdf#page=14|S14]])
- [ ] Define population, sample, parameter, statistic and sampling error, and explain why sampling error is not a mistake. ([[COGS 14A Lecture 14 Slides.pdf#page=33|S33]])
- [ ] Explain why a random sample of UCSD students does not validly measure all of San Diego (external validity, WEIRD sample). ([[COGS 14A Lecture 14 Slides.pdf#page=31|S31]])
- [ ] Describe the normal curve: symmetric, mean, median and mode equal, and only the mean and standard deviation change. ([[COGS 14A Lecture 14 Slides.pdf#page=36|S36]])
- [ ] Name three possible explanations for an observed difference between two samples. ([[COGS 14A Lecture 14 Slides.pdf#page=37|S37]])
- [ ] Define the four scales of measurement and classify a variable, including the dependent and independent variable in an experiment. ([[COGS 14A Lecture 14 Slides.pdf#page=44|S44]]) ([[COGS 14A Lecture 14 Slides.pdf#page=46|S46]]) ([[COGS 14A Lecture 14 Slides.pdf#page=48|S48]])
- [ ] Explain why rating scales are generally treated as ordinal. ([[COGS 14A Lecture 14 Slides.pdf#page=51|S51]])
- [ ] Distinguish discrete from continuous data. ([[COGS 14A Lecture 14 Slides.pdf#page=54|S54]])
