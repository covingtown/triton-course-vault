# COGS 108 Lecture 04: Data Ethics

## What this lecture is about

This topic starts with four general ethical principles and the professional oaths built on them ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=3|S3]], [[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=4|S4]]). It then walks through an 11-point checklist, from the question to AI dangers ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=14|S14]]), with case studies such as the face-labelling papers, Strava and predictive policing ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=17|S17]], [[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=26|S26]], [[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=34|S34]]). It closes with a data science oath and ethics checklists ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=43|S43]], [[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=45|S45]]).

## What counts as "ethics"

Ethics is the set of moral principles that govern a person's behaviour or the conducting of an activity ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=2|S2]]). 
Ethics is a separate question from what can be done legally, technically, or what an organisation would like to do ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=5|S5]]).

> [!figure] Diagram: four overlapping regions around "Ethical Position?"
> Four overlapping ovals for what can be done technically, what can be done legally, what an organisation would like to do, and "Ethical Position?". The red Ethical Position oval lies inside the technical and organisation ovals and partly outside the legal one. ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=5|S5]])

### Four principles that have survived a lot of argument

People agree to disagree about universal ethical principles, but four modern ones have stood up to lots of arguments ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=3|S3]]):

| Principle | Meaning |
| --- | --- |
| Autonomy | respect other's self determination |
| Beneficence | do good for others when possible |
| Non-malfeasance | do not harm others |
| Justice | treat people equitably / equally / fairly |

Two cautions go with them. Intent is not required for malfeasance: you can do harm without meaning to. And harms, benefits and equity are subjective rather than objective, so reasonable people will disagree about many things ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=3|S3]]).

### Professional ethics

Professions turn principles into oaths. The Hippocratic Oath for medicine boils down to four commitments: first do no harm, preserve patient privacy, do not be afraid to admit when you do not know, and recognize obligations to all human beings ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=4|S4]]). Later sections ask whether data science needs an equivalent (see the oath section below).

## Ethical data science and why it goes wrong

> [!definition] Ethical data science
> Data science pursued in a manner so that it is equitable, with respect for privacy and consent, so as to ensure that it does not cause undue harm. ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=8|S8]])

Three problems make this hard in practice ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=8|S8]]):

1. Companies and people care about other things more than ethics.
2. Harms can arise through bad data or bad analysis.
3. Harms can arise through unintended consequences and evolve over time.

Long lists of real incidents back this up. Examples include the Ashley Madison hack, the OKCupid data publication, the Equifax hack, Cambridge Analytica, and Amazon scrapping a secret AI recruiting tool that was biased against women ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=10|S10]]). More recent ones include Pasco County algorithmic bias, Google firing its AI ethics founder, and Air Canada being ordered to pay a customer who was misled by the airline's chatbot ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=11|S11]], [[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=12|S12]]). Others involve data breaches: 23andMe lost the genetic and ancestry data on close to 7 million customers, and the largest-ever health care record breach affected 100 million people ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=12|S12]]). You do not need to memorize these; use them as your stock of examples.

> [!figure] Collage: news headlines about biased algorithms
> A collage of headlines about bias in software, including a racist soap dispenser, facial recognition biased towards white men, machines taught by photos learning a sexist view of women, and gender problems in machine translation. It illustrates how bias seeps into software. ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=9|S9]])

## The 11 things to consider

The main framework is a list of 11 things to consider so as not to ruin people's lives with data science ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=13|S13]]). In order:

```mermaid
flowchart TD
    A["1. THE QUESTION"] --> B["2. THE IMPLICATIONS"]
    B --> C["3. THE DATA"]
    C --> D["4. INFORMED CONSENT"]
    D --> E["5. PRIVACY"]
    E --> F["6. EVALUATION"]
    F --> G["7. ANALYSIS"]
    G --> H["8. TRANSPARENCY & APPEAL"]
    H --> I["9. CONTINUOUS MONITORING"]
    I --> J["10. REPRODUCIBILITY"]
    J --> K["11. AI DANGERS"]
```

([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=14|S14]])

### 1. The question

Before touching data, ask whether you are asking the right question and whether it is well-posed. Do you know the context and background, or are you flying blind? What is the scope of your investigation? What correlates might you inadvertently track? ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=15|S15]])

The case study is labelling faces: papers claiming to detect criminality from faces, and sexual orientation from faces with computer vision ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=17|S17]]). A preceding image shows historical skull and face photographs from a site on race sciences of the 18th and 19th centuries ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=16|S16]]).

> [!figure] Photos: two face-labelling studies
> Left: sample ID photos from a "criminal" set and a "non-criminal" set. Right: composite "heterosexual" and "gay" faces for men and women. The point is that ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=17|S17]])

### 2. The implications

Identify the stakeholders and how the work affects them. Could the information you gain, or the tool you build, be co-opted for nefarious purposes? If so, can the stakeholders be protected? Have you considered unintended consequences? ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=18|S18]])

Case study: Facebook has been co-opted by military personnel to spread misinformation and hate speech and to promote ethnic cleansing ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=19|S19]]).

### 3. The data

Ask whether data is available, and whether it relates directly to your question or only through proxies. Who do you have data from? Do you have enough to make reliable inferences? What biases does it have? If you cannot get enough good, appropriate data, you may just have to stop ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=20|S20]]).

Case study: biomedical research has often excluded female subjects, based on a faulty assumption that females would be more variable. The resulting findings do not generalize as well ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=21|S21]]).

### 4. Informed consent

> [!definition] Informed consent
> The voluntary agreement to participate in research, in which the subject has an understanding of the research and its risks. It can be withdrawn at any point in time. ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=22|S22]])

Egregiously unethical medical research was conducted by Nazis, but also by Americans (the Tuskegee Syphilis Study, Chester Southam injecting people with cancer) and by other nations. This led to the Belmont report and the current system of IRBs (institutional ethics review boards) for research involving human subjects ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=23|S23]]).

The Belmont report requires three principles for research on humans ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=23|S23]]):

| Principle | What it means |
| --- | --- |
| Respect for persons | respect for the autonomy of human subjects and the importance of protecting vulnerable individuals |
| Beneficence | more than promoting well-being: research must maximize the benefit-to-harm ratio for individual subjects and for the research program as a whole |
| Justice | assign the burdens and benefits of research fairly |

Case study: the Facebook emotional contagion study made people sadder on purpose, yet faced no IRB before experimenting on 700k people. The same slide notes that companies continuously predict what you will do, use those predictions to influence behaviour, and update their models from the results, and that models optimizing for engagement and sharing can spread misinformation ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=24|S24]]).

### 5. Privacy

Can you guarantee privacy? What is the level of risk to your data and how will you mitigate it? Are all subjects equally vulnerable? ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=25|S25]])

> [!definition] Anonymization
> The process of removing personally identifiable information (PII) from datasets. ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=25|S25]])

Also use secure data storage with appropriate access rights ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=25|S25]]).

Case study: Strava, a company that made an app, released running data geotagged from around the world ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=26|S26]]).

> [!figure] Heat map: soldiers' running routes at a base
> A news image of Strava's released running data. The glowing lines trace routes taken by joggers at a military base in Helmand Province, Afghanistan, so shared exercise data can pinpoint overseas facilities. ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=26|S26]])

On the legal side, the California Consumer Privacy Act (CCPA) lets you ask companies to access, delete and stop selling your data, even if you do not live in California. It is described as "our version of Europe's GDPR law" ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=27|S27]]).

### 6. Evaluation

How will you evaluate the project? Do you have a verifiable metric of success? ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=28|S28]])

> [!definition] Goodhart's Law
> When a measure becomes a target, it ceases to be a good measure. ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=28|S28]])

Case study: the Washington, DC school district used an algorithm to rate teachers based on test scores, and fired "low performers" on those scores. It had no independent measure of whether the score was correlated with improved teaching ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=29|S29]]).

### 7. Analysis

Do your analyses reflect spurious correlations, and can you tease apart causation? What covariates might you be tracking? Are you inferring latent variables from proxies, and did you do it well? ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=30|S30]])

> [!figure] Scatterplot: chocolate consumption against Nobel laureates
> Each point is a country, with annual per capita chocolate consumption (kg/yr/capita) on the x axis and Nobel laureates per 10 million population on the y axis. The plot prints r=0.791 and P<0.0001:  ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=31|S31]])

> [!figure] Line charts: two spurious correlations
> Two time-series pairs from a spurious-correlations site, each plotted on two y axes over 1999 to 2009: US spending on science, space, and technology against suicides by hanging, strangulation and suffocation (printed correlation 99.79%, r=0.99789126), and the number of people who drowned by falling into a pool against films Nicolas Cage appeared in (66.6%, r=0.666004). Unrelated series can track each other closely. ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=32|S32]])

### 8. Transparency and appeal

Is your model a black box, or is it interpretable as to how it came to any particular decision? Is there a way to appeal a model decision, and what evidence would you need to refute it? ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=33|S33]])

Case study: predictive policing uses algorithms to predict crime and recidivism. Input data can be highly correlated with race and SES, reflecting spurious correlations and leading to discriminatory decisions, and the algorithms and decisions are often opaque and un-appealable ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=34|S34]]).

### 9. Continuous monitoring

Healthy models maintain a back and forth with the things in the world they are trying to understand. Track changes in your data, assumptions and evaluation metrics, look proactively for unintended side effects or harmful outputs, and have a mechanism to fix and update your algorithm ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=35|S35]]).

Case study: YouTube rabbit holes may radicalize people toward more extreme political views, although algorithmic changes in recent years may mean this no longer happens very often, or only happens for users who are seeking out extreme content on their own ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=36|S36]]).

### 10. Reproducibility and replicability

Research is hard: you can be wrong because you messed up innocently, or knowingly, because everyone wants "good results" ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=37|S37]]).

| Term | Question it answers |
| --- | --- |
| Reproducible | Can you get the same answers that I did when you analyze my data? |
| Replication | Can you get the same answers that I did when you do my experiment and collect your own data? |

Knowing that a result is real demands both reproducible and replicable methods. Many fields have faced reproducibility and replication crises, notably medicine and psychology ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=37|S37]]).

### 11. AI dangers

Yoshua Bengio (most cited computer scientist globally, 2018 Turing Award), Stuart Russell (author of "Artificial Intelligence: A Modern Approach") and Geoffrey Hinton (2024 Nobel Prize in Physics for AI work) are the researchers named on AI dangers ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=38|S38]]).

AI also has an environmental cost. Training GPT-3 175B (in 2020) used about 1287 MWh of electricity, equivalent to about 130 US homes for one year. It emitted ~500 metric tons of CO2, equivalent to driving about 112 cars for 1 year, and used 700,000 liters of clean freshwater for cooling, equivalent to running 620 US homes for one day. Using it for search produces 10 to 100x more CO2 than a regular Google search, and this is just one of thousands of similar models ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=39|S39]]).

> [!figure] Line chart: electricity demand from data centres, AI and crypto, 2019 to 2026
> An International Energy Agency chart of global electricity demand (TWh) with three projected scenarios (low, base, high) fanning out after 2022, and a horizontal line marking Japan's consumption in 2023. Only the high case rises above that line by 2026. The chart prints no data values, so none are given here. ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=40|S40]])

## Systems and incentive structures

Why do these harms keep happening? The closing argument is structural ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=41|S41]]):

- Data and algorithms exist to accomplish a task at scale, and cheaply.
- The incentive structure pushes companies and large organizations toward conflicts of interest with customers and the general public.
- Algorithmic systems are created by humans, from data about humans, and therefore will have human biases.
- These systems are not, de facto, equalizers; they tend toward propagating existing inequalities.
- The combination of damage, scale and opacity can be incredibly destructive, and can introduce feedback that enacts self-fulfilling prophecies.

The "current AI world" case study is a set of headlines on generative AI and intellectual property and on AI replacing engineers ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=42|S42]]).

## A data science oath and checklists

The oath mirrors the Hippocratic one: first do no harm, preserve privacy, do not be afraid to admit when you do not know, and recognize obligations to all human beings ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=43|S43]]). The full Data Science Oath comes from a 2018 National Academies report. It commits you to avoid misrepresenting data and analysis results, to put consistency, candor and compassion ahead of the algorithm's precision, to respect the privacy of data subjects, and to remember that data "represent real people and situations" and that your work may lead to unintended societal consequences such as inequality, poverty and disparities due to algorithmic bias ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=44|S44]]).

Ethics checklists work like a pilot's preflight checklist: they help make sure you do not forget something important and crash. But checklists cannot cover every eventuality, and different checklists give different perspectives. The course projects will require you to use the DEON checklist ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=45|S45]]).

## Practice case studies

Two discussion cases come last. No answers are given; work them with the 11 points above ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=47|S47]], [[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=48|S48]]).

- **De-identifying a food-logging app dataset.** An app logs what users eat and when, with latitude and longitude if location services are on, optional food photos, non-food items such as medications and cholesterol measurements, and first-login personal information (name, age, income and education levels, gender, racial/ethnic identity). You must deidentify it to post the raw data online for researchers outside your lab. How will you do it, and what problems may arise? ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=47|S47]])
- **FAFSA school order.** The order in which students list schools on the FAFSA carries information: the earlier a school appears, the more likely the student is to attend. Some universities used that running order in models to allocate grant aid, and the more likely a student was deemed to accept, the lower the grant aid they were likely to receive. Is this ethical? ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=48|S48]])

## Know for the exam

- [ ] Name the four ethical principles (autonomy, beneficence, non-malfeasance, justice) and explain why intent is not required for malfeasance ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=3|S3]]).
- [ ] Define ethical data science and give the three problems that make it hard ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=8|S8]]).
- [ ] List the 11 things to consider, in order, and give the key questions for each ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=15|S15]] to [[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=41|S41]]).
- [ ] Define informed consent, state the Belmont report's three principles, and say what IRBs are ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=22|S22]], [[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=23|S23]]).
- [ ] Define anonymization (removing PII) and state Goodhart's Law ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=25|S25]], [[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=28|S28]]).
- [ ] Distinguish reproducibility (same data, same analysis) from replication (new experiment, new data) ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=37|S37]]).
- [ ] Match each case study to its checklist point (faces to the question ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=17|S17]]), Facebook emotional contagion to consent ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=24|S24]]), Strava to privacy ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=26|S26]]), DC teacher rating to evaluation ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=29|S29]]), predictive policing to transparency and appeal ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=34|S34]]), YouTube to continuous monitoring ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=36|S36]])).
- [ ] Explain the incentive-structure argument for why algorithmic systems tend to propagate inequality ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=41|S41]]).
- [ ] Argue both sides of the de-identification and FAFSA cases using the checklist ([[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=47|S47]], [[COGS 108 Lecture 04 Slides - Data Ethics.pdf#page=48|S48]]).
