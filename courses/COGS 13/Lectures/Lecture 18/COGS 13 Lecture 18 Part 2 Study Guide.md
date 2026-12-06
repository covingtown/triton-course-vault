# COGS 13 Lecture 18 Part 2: Survey Design

## What this lecture is about

A survey is a tool for estimating how common something is, how variables relate, and how subpopulations differ ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=2|S2.2]]). A well-designed probability sample lets you collect data from a sample and generalize to the whole population ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=3|S2.3]]). The main design goal is to shrink survey error, which comes from four sources: the sampling frame, the sample draw, who responds, and the questions themselves ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=4|S2.4]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=5|S2.5]]). Each error, how to get people to respond, the biases that distort answers, how to write open and closed questions, and how to judge Likert scales are covered below.

## Survey error and its four types

Survey error is the difference between an estimate produced from survey data and the true value of the variable in the population you want to describe ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=4|S2.4]]). Each step of running a survey invites a different error ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=5|S2.5]]):

| Survey step | Question to ask | Error to minimize |
| --- | --- | --- |
| Sampling frame | How to construct it? | Coverage error |
| Draw sample | Probability sampling? | Sampling error |
| Administer survey | Who responded? | Nonresponse error |
| Questions as measures | Valid and reliable? | Measurement error |

### Coverage error

In a landline random-digit-dial telephone survey, people with landlines differ from those without on important characteristics, such as higher socioeconomic status ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=6|S2.6]]). Context matters: an internet survey could work for CMU students but not for the US population ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=6|S2.6]]).

### Sampling error

You need surprisingly few people to get acceptable precision ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=7|S2.7]]). The examples, all at 95% confidence:

| Population | Margin of error | Random sample needed |
| --- | --- | --- |
| CMU: 14k students | +/- 2% | 2050 students |
| US population: 328 million | +/- 2% | 2384 people |
| US population: 328 million | +/- 10% | 96 people |

([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=7|S2.7]])

The sample size grows only slightly when the population grows from 14 thousand to 328 million, and a looser margin of error shrinks the sample dramatically ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=7|S2.7]]). Online sample size calculators take a confidence level, a confidence interval and a population (left blank if very large or unknown) and return the sample size needed ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=7|S2.7]]).

> [!definition] Confidence interval and confidence level
> The confidence interval (also called the "margin of error") is the plus-or-minus figure usually reported; lower is better. If the interval is 4 and 47% of the sample answer X, you can be "sure" that between 43% (47-4) and 51% (47+4) of the entire relevant population would have answered X. The confidence level says how often the true population percentage lies within the interval; higher is better, and 95% or 99% are common. ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=8|S2.8]])

### Nonresponse error

Nonresponse error is the question of whether respondents differ from those who chose not to respond in a way that matters for the study results ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=9|S2.9]]). Higher response rates reduce the likelihood of nonresponse error, but it can occur at both higher and lower response rates (Groves & Peytcheva, 2008) ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=9|S2.9]]).

### Measurement error

Measurement error is about asking good questions: does the question adequately measure the concept of interest, which is construct validity ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=10|S2.10]])? For example, household income for the previous year is a poor measure of household wealth, because annual income decreases after retirement but wealth may not ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=10|S2.10]]).

## Getting people to respond

The running example is a survey of 600 PhD students at Washington State University about their dissertation work and graduate training ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=11|S2.11]]).

> [!figure] Area chart: cumulative response rate by day for the WSU Doctoral Student Experience Survey
> The horizontal axis is the date, from 29-Mar to 26-May, and the vertical axis is response rate from 0% to 100%. Web survey responses form the large blue area and mail survey responses a thin red band on top. Vertical lines mark the contacts: a postal invite with $2 and a URL, e-mails at 2:00 p.m., 9:30 a.m. and 1:00 p.m., and a paper questionnaire. Printed running totals read 8%, 49%, 63%, 66%, 73%, 76%, 76% and a final 77%, so each contact adds to the final response rate. ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=12|S2.12]])

### An incentive example

Avdeyeva and Matland (2013) tested the social reward value of modest incentives with the survey request ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=13|S2.13]]). A control group got no incentive, a second group got 50 rubles (about $1.65) with the request, and a third group was promised 300 rubles if the questionnaire was returned ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=13|S2.13]]).

| Condition | Response rate |
| --- | --- |
| No incentive | 10% |
| 50 rubles pre pay | 37% |
| 300 rubles post pay | 24% |
| Combined pre and post pay | 48% |

([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=13|S2.13]])

The small prepaid incentive beat the larger promised one ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=13|S2.13]]).

### Social exchange: benefits, costs, trust

Social exchange theory explains why people respond: people are more likely to comply with a request if they believe and trust that the rewards for complying will eventually exceed the costs ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=14|S2.14]]). So you raise benefits, lower costs and build trust ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=18|S2.18]]).

| Increase benefits ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=15\|S2.15]]) | Decrease costs ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=16\|S2.16]]) | Establish trust ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=17\|S2.17]]) |
| --- | --- | --- |
| Make it seem valuable, important; say how results will be useful | Make it easy: keep it short, simple, clear and convenient | Worry about malware and fake surveys, so give ways to assess trustworthiness (contact info) |
| Ask for help or advice | Giving people a choice of modes may reduce response rates | Sponsorship |
| Make it interesting; gamification | Be likable and show respect | Assure confidentiality |
| Scarcity: only some people get asked | Don't use subordinate language | Minimize requests for personal information |
| Others have responded | | |
| Pay (a little bit) forward | | |

The summary figure groups the same ideas as two weights on a scale plus a base:

> [!figure] Diagram: scale balancing decreased costs against increased benefits, resting on established trust
> A red weight, "Decrease Costs", lists: reduce length and complexity; use good visual design; avoid subordinating people; make responding convenient; avoid uncomfortable modes; avoid offering choice of mode; minimize requests for sensitive info; show similarity to other things one does. A green weight, "Increase Benefits", lists: tell how results will be used; ask for help; ask interesting questions; stress that opportunities are limited; convey that others have responded; provide an advance incentive; do not deny benefits; use a legitimate and trusted sponsor. The base, "Establish Trust", lists: show authenticity and legitimacy of request; sponsorship by legitimate authority; build on past relationships and friendships; provide a token of appreciation in advance; assure confidentiality and data protection; use professional design. ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=18|S2.18]])

## Biases that distort answers

Respondents do not always answer the question the researcher thinks they asked. Four patterns recur.

> [!definition] Social desirability bias
> Wanting to make a good impression. ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=20|S2.20]])

- Asked how often they drive after drinking, 63% said "never" in an interviewer-administered telephone survey, against 52% in a self-administered paper survey (Dillman & Tarnai, 1991) ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=20|S2.20]]).
- Fewer respondents choose "excellent" for current health in self-administered surveys than in interviews ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=20|S2.20]]). The conventional greeting "How are you?" always gets "Fine" ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=20|S2.20]]).
- 20% of web survey respondents denied ever receiving a D or F in college when they had received one of these grades (Kreuter et al., 2008) ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=21|S2.21]]).
- Men and women were more likely to report extramarital sex to a same-sex interviewer than to an opposite-sex interviewer (Catania et al., 1996) ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=21|S2.21]]).

> [!definition] Acquiescence
> The tendency to agree with someone rather than disagree. ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=22|S2.22]])

Schuman and Presser (1981): 60% agreed that individuals are more to blame than social conditions for crime and lawlessness in this country, and 57% of a control group agreed with the exact reverse statement ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=22|S2.22]]).

> [!definition] Primacy and recency
> The tendency to choose more frequently from among the first or last categories offered, regardless of their content. ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=23|S2.23]])

> [!definition] Anchoring
> Occurs when an early response option forms a standard of comparison for later response options. ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=24|S2.24]])

In Noelle-Neumann (1970), "Which food is more typically German?" produced 30% "potatoes" when the options were "potatoes" and "rice", and 48% "potatoes" when the order was "rice" and "potatoes" ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=24|S2.24]]).

## Writing survey questions

### Question anatomy and types

A question has a stem and either an answer space or answer choices ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=26|S2.26]]). Examples from a Nebraska survey:

| Type | Question stem | Answer format |
| --- | --- | --- |
| Open-ended | What is the most important problem facing Nebraska today? | Blank answer space |
| Open-ended, with verbal and numeric instructions | How many years have you lived in Nebraska? Please report only whole numbers. For example, if you have lived in Nebraska 20 months, please round to 2 years. | Answer space with verbal and symbolic instruction: "Years lived in Nebraska" |
| Closed-ended ordinal | Overall, how satisfied are you with living in Nebraska? | Completely satisfied; Very satisfied; Somewhat satisfied; Not too satisfied; Not at all satisfied |
| Closed-ended nominal | What is your current marital status? | Married; Living with a partner; Divorced; Separated; Widowed; Never married |
| Partially closed-ended | What are your favorite women's sports at the University of Nebraska? | Basketball; Cross Country; Gymnastics; Soccer; Softball; Swimming and Diving; Tennis; Volleyball; Other: Please specify |

([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=26\|S2.26]])

A partially closed-ended question adds an "Other: Please specify" box to its answer choices ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=26|S2.26]]).

### Guidelines for forming questions

Questions that are factual may be fine, but interesting ones usually involve concepts, so name the concepts with specific, concrete words and use previously validated scales where possible ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=27|S2.27]]). The full list of guidelines ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=28|S2.28]]):

1. Choose the appropriate question format.
2. Make sure the question applies to the respondent.
3. Ask one question at a time.
4. Make sure the question is technically accurate.
5. Use simple and familiar words.
6. Use specific and concrete words to specify the concepts clearly.
7. Use as few words as possible to pose the question.
8. Use complete sentences that take a question form, and use simple sentence structures.
9. Make sure "yes" means yes and "no" means no.
10. Organize questions to make it easier for respondents to comprehend the response task.

### Open-ended questions

**Wording specificity.** The more specific the wording, the more respondents give the answer format you want. Telephone respondents were asked when they began their studies at Washington State University ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=30\|S2.30]]):

| Question wording (telephone) | % reporting month and year | % reporting season/semester |
| --- | --- | --- |
| When did you begin your studies at Washington State University? | 13.4 | 57.3 |
| What date did you begin your studies at Washington State University? | 49.5 | 32.3 |
| What month and year did you begin your studies at Washington State University? | 83.7 | 11.0 |

([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=30\|S2.30]])

**Extra motivation.** Prefacing "In your own words, how would you describe your adviser(s)?" with a note that the question is very important to understanding the Washington State University student experience and asking respondents to take their time is a way to motivate a fuller answer ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=31|S2.31]]).

**Nondirective probes.** In Smyth et al. (2007b), a random half of students asked what businesses they would most like to see in the Pullman and Moscow area received a follow-up probe, "Are there any others?" ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=32|S2.32]]). Without the probe the average was 1.8 businesses, with it 2.4 ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=32|S2.32]]).

**The type of probe matters.** In Smyth et al. (2006), the probe "Is there anything else?" got 18% responding, and most said "no". The probe "Can you tell me more about that?" got 82% responding with additional information, including new ideas or themes and elaboration on earlier themes ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=33|S2.33]]).

### Closed-ended questions

**Acquiescence: state both sides.** A yes/no or agree/disagree stem that names only one side invites agreement. The fix is to state both the positive and negative sides in the question stem ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=35|S2.35]]):

| Poor design | Improved design |
| --- | --- |
| Do you favor congressional term limits of four years? (Favor / Oppose) | Do you favor or oppose congressional term limits of four years? (Favor / Oppose) |
| How satisfied are you with the overall service you have received from your financial consultant? (Very satisfied / Somewhat satisfied / Somewhat dissatisfied / Very dissatisfied) | How satisfied or dissatisfied are you with the overall service you have received from your financial consultant? (same four options) |

([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=34|S2.34]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=35|S2.35]])

**Primacy: option order.** In a check-all-that-apply question on which resources students used at WSU, the same list was shown in original and reverse order ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=36|S2.36]]):

| Resource | Original order, % endorsing | Reverse order, % endorsing |
| --- | --- | --- |
| Libraries | 95 | 93 |
| Library Instruction | 20 | 52 |

([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=36|S2.36]])

Only the printed percentages are listed. Library Instruction sat near the bottom of the original list and near the top of the reversed list, and endorsement rose from 20 to 52 ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=36|S2.36]]).

**Forced choice.** A check-all-that-apply question about which items you have (desktop computer, laptop computer, cell phone, e-reader, tablet computer, iPod or MP3 player) can be rewritten as a forced-choice question that asks about each item and offers a Yes and a No option beside every item ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=37|S2.37]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=38|S2.38]]).

## Likert scales

A Likert item is a single statement with agree-to-disagree response points; a Likert scale is the set of items taken together ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=40|S2.40]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=41|S2.41]]). The pronunciation is "Lick-Ert" ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=40|S2.40]]). In the website-user survey example the five items are: the website has a user friendly interface; is easy to navigate; its pages generally have good images; allows users to upload pictures easily; has a pleasing color scheme. Each is answered on points labeled strongly agree, agree, neutral, disagree, strongly disagree ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=41|S2.41]]). Responses are scored numerically, with "strongly disagree" = 1 up to "strongly agree" = 5 ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=41|S2.41]]).

> [!figure] Annotated form: five Likert items on a website user survey
> Each item is a horizontal line with five circles, labeled from strongly agree on the left to strongly disagree on the right, with a red X marking the chosen response. One item is boxed and labeled "Likert item" and the whole set of five is boxed and labeled "Likert Scale". ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=41|S2.41]])

### Two reliability concerns and two validity checks

Reliability asks whether whatever is being measured is reliably found ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=42|S2.42]]).

- **Statistical or internal reliability ("consistency")**: the extent to which the items of a scale are consistent with each other, typically evaluated with Cronbach's alpha ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=42|S2.42]]). A good scale has a good split-half correlation, and Cronbach's alpha is effectively the average of all the possible split-half correlations ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=42|S2.42]]).
- **Reliability over time ("stability")**: over time, people should answer the same items the same way, especially for stable attributes like attitude or personality ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=42|S2.42]]).

Validity asks whether what is measured corresponds to the concept we say it does ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=43|S2.43]]). Two checks: do scales with different response formats agree with each other (for example, similar mean values with different items), and do items correlate with reference criteria of what the concept means ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=43|S2.43]])?

### Should items have a midpoint?

Three formats for "I like massively multiplayer online role-playing games (MMORPG)" ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=44|S2.44]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=45|S2.45]]):

| Format | Response options |
| --- | --- |
| 1. With midpoint | Strongly Disagree; Disagree; Neither; Agree; Strongly Agree |
| 2. No midpoint | Strongly Disagree; Disagree; Agree; Strongly Agree |
| 3. No midpoint but option to have no opinion | Strongly Disagree; Disagree; Agree; Strongly Agree; No Opinion |

([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=45|S2.45]])

A midpoint is ambiguous: a respondent may be really ambivalent or simply have no opinion ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=45|S2.45]]).

**Case for no midpoint.** A neutral option lets respondents comfortably avoid disagreeing even when they do disagree, which is acquiescence bias ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=46|S2.46]]). In a Garland (1991) experiment comparing 4-point (no midpoint) and 5-point items, scale scores were higher for the 5-point items, but Nadler et al. (2015) found no statistically significant differences ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=46|S2.46]]).

**Case for a midpoint.** Bias could go the opposite way: with a 4-point item, forcing people to respond in a way they did not truly feel introduces an element of randomness into the answers ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=47|S2.47]]).

> [!warning] Common confusion
> A midpoint can mean a neutral view or no view at all, and the two are different. A "No opinion" option (format 3) separates them. ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=45|S2.45]])

### Likert design summary

Likert items are pretty robust to variations in response format ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=48|S2.48]]):

- Midpoint or not.
- 5 or 7 options (the 7-option version is strongly, moderately and slightly disagree, neither, slightly, moderately and strongly agree).
- All points labeled, or just the end points labeled.

Use larger scales over single items ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=48|S2.48]]).

## Know for the exam

- [ ] State what surveys are good for: prevalence (sort of), relations between variables, differences among subpopulations ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=2|S2.2]]).
- [ ] Define survey error and name the four types with the step each belongs to: coverage, sampling, nonresponse, measurement ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=4|S2.4]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=5|S2.5]]).
- [ ] Give the coverage-error example (landline random digit dial) and explain why context matters ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=6|S2.6]]).
- [ ] Explain why a small random sample can give acceptable precision, using the 2050, 2384 and 96 examples ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=7|S2.7]]).
- [ ] Distinguish confidence interval from confidence level and work the 47% plus or minus 4 example ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=8|S2.8]]).
- [ ] Explain nonresponse error and why a high response rate does not guarantee its absence ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=9|S2.9]]).
- [ ] Explain measurement error and construct validity with the income-versus-wealth example ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=10|S2.10]]).
- [ ] Recount the incentive results: 10%, 37%, 24%, 48% ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=13|S2.13]]).
- [ ] Use social exchange to list ways to increase benefits, decrease costs and establish trust ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=14|S2.14]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=15|S2.15]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=16|S2.16]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=17|S2.17]]).
- [ ] Define social desirability bias, acquiescence, primacy and recency, and anchoring, with an example of each ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=20|S2.20]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=22|S2.22]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=23|S2.23]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=24|S2.24]]).
- [ ] Classify a question as open-ended, closed-ended ordinal, closed-ended nominal or partially closed-ended ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=26|S2.26]]).
- [ ] Apply the ten guidelines for forming questions ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=28|S2.28]]).
- [ ] Explain how wording specificity, extra motivation and probe type change answers to open-ended questions ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=30|S2.30]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=31|S2.31]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=32|S2.32]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=33|S2.33]]).
- [ ] Fix acquiescence by stating both sides, and describe the order effect and the forced-choice rewrite for closed-ended questions ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=35|S2.35]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=36|S2.36]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=38|S2.38]]).
- [ ] Distinguish a Likert item from a Likert scale and describe the 1-to-5 scoring ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=41|S2.41]]).
- [ ] Define internal reliability (Cronbach's alpha), stability and validity ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=42|S2.42]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=43|S2.43]]).
- [ ] Argue for and against a Likert midpoint, and summarize how robust Likert items are to format changes ([[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=45|S2.45]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=46|S2.46]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=47|S2.47]], [[COGS 13 Lecture 18 Slides (Part 2 - Kross Surveys).pdf#page=48|S2.48]]).
