# COGS 14A Lecture 25: Single-subject designs

## What this lecture is about

Some research studies one individual in depth instead of comparing groups. Single-subject research separates group-based (nomothetic) research from single-individual (idiographic) research ([[COGS 14A Lecture 25 Slides.pdf#page=4|S4]]), then separates case studies from single-subject experiments ([[COGS 14A Lecture 25 Slides.pdf#page=5|S5]]). Researchers choose these designs for ethical, logistic and methodological reasons ([[COGS 14A Lecture 25 Slides.pdf#page=6|S6]]). The designs covered are withdrawal ([[COGS 14A Lecture 25 Slides.pdf#page=10|S10]]), placebo ([[COGS 14A Lecture 25 Slides.pdf#page=12|S12]]), reversal ([[COGS 14A Lecture 25 Slides.pdf#page=13|S13]]), alternating-treatments ([[COGS 14A Lecture 25 Slides.pdf#page=15|S15]]) and multiple-baselines ([[COGS 14A Lecture 25 Slides.pdf#page=18|S18]]).

## Nomothetic versus idiographic research

The size of your sample can serve particular experimental goals. ([[COGS 14A Lecture 25 Slides.pdf#page=4|S4]])

| | Nomothetic research | Idiographic research |
| --- | --- | --- |
| Sample | Comparison of groups of participants ([[COGS 14A Lecture 25 Slides.pdf#page=4\|S4]]) | A single individual ([[COGS 14A Lecture 25 Slides.pdf#page=4\|S4]]) |
| Aim | Identify general laws and behavioral principles ([[COGS 14A Lecture 25 Slides.pdf#page=4\|S4]]) | Focus on the behavior and processes of a specific individual ([[COGS 14A Lecture 25 Slides.pdf#page=4\|S4]]) |
| Analysis | Typically calculates some (estimated) population parameter, with many statistical tests available to compare groups ([[COGS 14A Lecture 25 Slides.pdf#page=4\|S4]]) | Sometimes relies on visual analysis of data ([[COGS 14A Lecture 25 Slides.pdf#page=4\|S4]]) |
| Generalizing | Built for general laws | Harder to generalize from one participant to a group; sometimes a precursor to nomothetic research ([[COGS 14A Lecture 25 Slides.pdf#page=4\|S4]]) |

## Two ways to study a single subject

Single subjects are typically studied in one of two ways. ([[COGS 14A Lecture 25 Slides.pdf#page=5|S5]])

> [!definition] Case study
> A qualitative, descriptive account of a specific individual that can illuminate a specific disorder or condition. It is not as systematic or experimental as a single-subject design. ([[COGS 14A Lecture 25 Slides.pdf#page=5|S5]])

Examples: Phineas Gage (brain basis of personality), Paul Broca and Leborgne ("Tan") (localization of language ability), and Patient H. M. (Henry Molaison) (memory function in the brain). ([[COGS 14A Lecture 25 Slides.pdf#page=5|S5]])

> [!definition] Single-subject research design
> An experimental study in which an independent variable is manipulated in a specific participant. ([[COGS 14A Lecture 25 Slides.pdf#page=5|S5]])

Examples: Ivan Pavlov used a single test subject (a dog) to investigate classical conditioning; B. F. Skinner originally ran operant-conditioning experiments on specific animals (e.g., a rat or pigeon); and experiments were also done with Patient H. M. ([[COGS 14A Lecture 25 Slides.pdf#page=5|S5]])

A case study is a descriptive account; a single-subject experiment manipulates an independent variable in the individual ([[COGS 14A Lecture 25 Slides.pdf#page=5|S5]]).

## Why use these designs

Three kinds of reasons make a single-subject design appropriate. ([[COGS 14A Lecture 25 Slides.pdf#page=6|S6]])

1. **Ethical.** You may want to start with a single subject (or a very small sample) rather than an entire clinical test. Ask whom you would deny treatment to be in the control group. ([[COGS 14A Lecture 25 Slides.pdf#page=6|S6]])
2. **Logistic.** It may be very difficult or impossible to find a group of individuals with a particular condition (e.g., a specific syndrome or injury). You may also want a lot of data from one individual (stroke recovery, language development, or yourself). ([[COGS 14A Lecture 25 Slides.pdf#page=6|S6]])
3. **Methodological.** Averaging over many individuals is a destructive transformation of data and may hide important findings. In fMRI data, average activation in the brain doesn't represent any one person. ([[COGS 14A Lecture 25 Slides.pdf#page=6|S6]])

## Check your understanding: which design is it?

Suppose you measure the memory scores of someone at high risk of dementia many times over the years and find a steep decline starting at age 62. The options are nomothetic experiment, pre-experiment, quasi-experiment, case study and single-subject experiment. ([[COGS 14A Lecture 25 Slides.pdf#page=7|S7]])

The answer is most likely **case study (D)**, because no independent variable is manipulated. The others fail for these reasons ([[COGS 14A Lecture 25 Slides.pdf#page=8|S8]]):

- Nomothetic experiment: this is only for groups.
- Pre-experiment: it doesn't allow multiple measurements.
- Quasi-experiment: no manipulation of an independent variable.
- Single-subject experiment: no manipulation of an independent variable.

## The baseline

In a typical single-subject design, a **baseline** of behavior is established before treatment is applied. Multiple measurements of the dependent variable are taken to make sure the baseline is stable, meaning a flat slope and low variability. A variable baseline makes treatment evaluation difficult. ([[COGS 14A Lecture 25 Slides.pdf#page=9|S9]])

> [!figure] Line graph: baseline, then start of treatment
> Dependent variable plotted across a run of baseline measurements, then a dashed vertical line marking "Start treatment," then a run of treatment measurements. The baseline points stay roughly level and the treatment points trend downward. ([[COGS 14A Lecture 25 Slides.pdf#page=9|S9]])

## Withdrawal (ABAB) design

The baseline period (A) is followed by treatment (B). Treatment is then withdrawn and a new baseline (A) is established, then treatment is applied again (B). Withdrawing the treatment lets you examine whether the treatment is causal. ([[COGS 14A Lecture 25 Slides.pdf#page=10|S10]], [[COGS 14A Lecture 25 Slides.pdf#page=11|S11]])

> [!figure] Line graph: withdrawal (ABAB) design
> Four labeled phases separated by dashed vertical lines: Baseline A, Treatment B, Baseline A, Treatment B, with a callout marking where the treatment is withdrawn. The dependent variable drifts down during the first treatment phase, rises back up after withdrawal, and falls again in the second treatment phase. ([[COGS 14A Lecture 25 Slides.pdf#page=11|S11]])



## Placebo (ABCB) design

This is a variant of the ABAB design. The second baseline condition is replaced with a placebo treatment (C). If the placebo shows no effect, the data should return to the earlier baseline. If the treatment is effective, the final treatment should look different from the placebo. ([[COGS 14A Lecture 25 Slides.pdf#page=12|S12]])

> [!figure] Line graph: placebo (ABCB) design
> Four labeled phases: Baseline A, Treatment B, Placebo C, Treatment B. The layout matches the ABAB graph, with the third phase labeled Placebo C instead of a second baseline. ([[COGS 14A Lecture 25 Slides.pdf#page=12|S12]])

## Reversal design

An intervention (e.g., a neurotransmitter reuptake inhibitor) is replaced with something that should theoretically have the opposite effect (e.g., a neurotransmitter reuptake enhancer/activator). If the first treatment was causally effective, the reversal should look very different. The original intervention is then used again for comparison with the reversal. ([[COGS 14A Lecture 25 Slides.pdf#page=13|S13]], [[COGS 14A Lecture 25 Slides.pdf#page=14|S14]])

> [!figure] Line graph: reversal design
> Four labeled phases: Baseline, Intervention +, Opposite intervention -, Intervention +. The dependent variable rises during the first intervention, falls during the opposite intervention, and rises again when the original intervention returns. ([[COGS 14A Lecture 25 Slides.pdf#page=14|S14]])

> [!warning] Common confusion
> Withdrawal (ABAB) removes the treatment and goes back to baseline. A reversal design replaces the treatment with its theoretical opposite. Placebo (ABCB) replaces the second baseline with a placebo. ([[COGS 14A Lecture 25 Slides.pdf#page=10|S10]], [[COGS 14A Lecture 25 Slides.pdf#page=12|S12]], [[COGS 14A Lecture 25 Slides.pdf#page=13|S13]])

## Alternating-treatments design

After an initial baseline period, treatments are alternated. The relative effectiveness of the two treatments is compared with each other and with the baseline; this can be called a between-series design. The example uses DV = anxiety, T1 = meditation and T2 = drinking water. ([[COGS 14A Lecture 25 Slides.pdf#page=15|S15]])

> [!figure] Line graph: alternating treatments (T1 meditation, T2 drinking water)
> After a baseline phase, the phases alternate T1, T2, T1, T2, T2, T1, T2, T1 with dashed lines between them. Anxiety drops during the T1 phases (circled) and stays fairly flat during T2, so T1 is more effective. ([[COGS 14A Lecture 25 Slides.pdf#page=15|S15]])

## Check your understanding: the most causal design

Which design gives the most causal understanding of the clinical intervention: ABAB, ABCB, reversal, alternating treatments, or none because there is no randomization? ([[COGS 14A Lecture 25 Slides.pdf#page=16|S16]])

The answer is **reversal design (C)**, which will likely be best. It is a quasi-experiment using a single-subject reversal design. It lets you identify the specific causal mechanism and attempt to reverse it. It is not as good as a true experiment, but the manipulation gives some causal information. ([[COGS 14A Lecture 25 Slides.pdf#page=17|S17]])

## Multiple-baselines design

This design examines more than one behavior (dependent variable), or the same behavior in different situations, and is often used for longer-lasting effects. It avoids withdrawing treatment. ([[COGS 14A Lecture 25 Slides.pdf#page=18|S18]])

The example is a smoking cessation intervention (e.g., nicotine gum) in three settings (home, work, social gatherings), with the intervention introduced at different times in each. The DV is the number of cigarettes. ([[COGS 14A Lecture 25 Slides.pdf#page=18|S18]])

> [!figure] Line graphs: multiple baselines across three settings
> Three stacked graphs, one per setting (DV Setting 1 home, Setting 2 work, Setting 3 social gatherings), each with a baseline phase followed by an intervention phase. The intervention begins at a different point in each graph, and in each the dependent variable falls after its own intervention starts. ([[COGS 14A Lecture 25 Slides.pdf#page=18|S18]])

## Know for the exam

- [ ] Distinguish nomothetic from idiographic research. ([[COGS 14A Lecture 25 Slides.pdf#page=4|S4]])
- [ ] Distinguish a case study from a single-subject experiment, with examples of each. ([[COGS 14A Lecture 25 Slides.pdf#page=5|S5]])
- [ ] Give the ethical, logistic and methodological reasons for single-subject designs. ([[COGS 14A Lecture 25 Slides.pdf#page=6|S6]])
- [ ] Explain what a stable baseline looks like and why it matters. ([[COGS 14A Lecture 25 Slides.pdf#page=9|S9]])
- [ ] Describe the withdrawal (ABAB), placebo (ABCB), reversal, alternating-treatments and multiple-baselines designs and what each one shows. ([[COGS 14A Lecture 25 Slides.pdf#page=10|S10]], [[COGS 14A Lecture 25 Slides.pdf#page=12|S12]], [[COGS 14A Lecture 25 Slides.pdf#page=13|S13]], [[COGS 14A Lecture 25 Slides.pdf#page=15|S15]], [[COGS 14A Lecture 25 Slides.pdf#page=18|S18]])
