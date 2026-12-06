# COGS 14A Lecture 11: More Measures & Ethics in Research

## What this lecture is about

Recording methods differ in what they measure, how precisely they locate it in space and time, and what they cost. Brain-recording methods covered are EEG/ERP, MEG, CT, PET, fMRI, DTI and TMS ([[COGS 14A Lecture 11 Slides.pdf#page=4|S4]]). Research ethics guidelines center on informed consent, absence of coercion and benefit to society ([[COGS 14A Lecture 11 Slides.pdf#page=30|S30]]), and famous studies that harmed participants show why they are needed ([[COGS 14A Lecture 11 Slides.pdf#page=29|S29]]).

## Experimental versus field methods

Experimental methods and their recording techniques are typically used when the experimenter directly manipulates the independent variable. Field studies usually don't do this, so they are often purely descriptive. They may suggest causal relationships, but establishing one usually takes a follow-up experimental study. (Field experiments are different.) ([[COGS 14A Lecture 11 Slides.pdf#page=5|S5]])

Three questions guide any choice of method: what is the unit of analysis, what questions are we asking, and how are we quantifying the answer? ([[COGS 14A Lecture 11 Slides.pdf#page=5|S5]])

## Electrical and magnetic recording

### EEG and ERP

EEG records electrical activity (fields) at the scalp, produced by ionic currents within similarly oriented neurons. It is used with many kinds of stimuli to show how brain activity responds to external events. It rests on the assumption that post-synaptic potentials (EPSPs and IPSPs) are appropriate measures of internal cognitive states. It is used clinically for epilepsy and basic neurological functions, and widely in research. ([[COGS 14A Lecture 11 Slides.pdf#page=6|S6]])

EEG has a long track record (1924), which allows comparison across many tasks, ages and populations. ([[COGS 14A Lecture 11 Slides.pdf#page=7|S7]])

| Advantages | Disadvantages |
| --- | --- |
| Fantastic temporal resolution (milliseconds) of actual brain activity | Very poor spatial resolution of activity inside the head |
| Rich data sets: lots of information | Must be tightly controlled (no movement) |
| Non-invasive and safe | Hard to do outside the lab, limiting ecological validity |

([[COGS 14A Lecture 11 Slides.pdf#page=7\|S7]])

> [!definition] Inverse problem
> The reason EEG's spatial resolution is poor: there are an infinite number of ways to model the activity recorded at the scalp. ([[COGS 14A Lecture 11 Slides.pdf#page=7|S7]])

### MEG

MEG detects the magnetic fields produced by the synchronized activity of neurons. The signal is very small, so recording must take place in a strongly shielded room. It tracks neural activity near the scalp. ([[COGS 14A Lecture 11 Slides.pdf#page=8|S8]])

| Advantages | Disadvantages |
| --- | --- |
| Excellent temporal resolution and better spatial resolution than EEG | More limited in tasks (mainly sensory and decision studies) |
| Non-invasive and safe | All studies done in the shielded chamber, so poor ecological validity |
| | Very expensive (only about 30 centers in the country) |

([[COGS 14A Lecture 11 Slides.pdf#page=9\|S9]])

MEG is increasingly used for a number of sensory studies. ([[COGS 14A Lecture 11 Slides.pdf#page=9|S9]])

## Imaging the structure and metabolism of the brain

### CT

CT is mostly a diagnostic (descriptive) tool. It uses many x-ray images to reconstruct a 3-dimensional image of a living brain. It is not used much for research and is mildly invasive (potentially damaging to the patient). It mainly highlights structural damage, such as tumors or hemorrhages, and is sometimes used to give a static image of the brain alongside PET. ([[COGS 14A Lecture 11 Slides.pdf#page=10|S10]])

### PET

PET was the first technology to provide a 3-dimensional image of a functional brain process. ([[COGS 14A Lecture 11 Slides.pdf#page=11|S11]])

1. A positron-emitting tracer is injected into the blood stream.
2. More metabolically active parts of the brain take up more of the tracer.
3. Different tracers (radiopharmaceuticals) can be chosen depending on the function of interest.
4. During tasks such as memory or sensory tests, active areas need more blood flow.

([[COGS 14A Lecture 11 Slides.pdf#page=11|S11]])

The theoretical assumption is that metabolic activity is a good proxy for cognitive activity. ([[COGS 14A Lecture 11 Slides.pdf#page=11|S11]])

PET is mostly used in clinical research (for example drug studies) and patient diagnostics (for example cancer monitoring). ([[COGS 14A Lecture 11 Slides.pdf#page=12|S12]])

| Advantages | Disadvantages |
| --- | --- |
| Can track brain function and metabolic processes (e.g. uptake of specific drugs/molecules) | Poor temporal resolution |
| Reasonable spatial resolution | Mildly invasive; some risk more acceptable in clinical groups |
| | Poor ecological validity for real tasks |
| | Expensive to maintain |

([[COGS 14A Lecture 11 Slides.pdf#page=12\|S12]])

### fMRI

fMRI tracks the flow of blood in the brain using the blood oxygenation level dependent (BOLD) signal. Any neural activity triggers increased blood flow to replace the glucose and oxygen used. ([[COGS 14A Lecture 11 Slides.pdf#page=13|S13]])

How the signal arises:

1. A large magnet aligns protons within the brain, and brief radio pulses change their orientation.
2. Protons in different tissue types (brain, bone, blood) return to their original orientation at different rates.
3. Deoxygenated hemoglobin (used up) is more magnetic than oxygenated hemoglobin (going to the active region).

([[COGS 14A Lecture 11 Slides.pdf#page=13|S13]])

The theoretical assumption is that blood flow is a good proxy of cognitive activity. ([[COGS 14A Lecture 11 Slides.pdf#page=13|S13]])

fMRI is widely used in cognitive neuroscience because of its spatial resolution, with voxels of approximately 3 x 3 x 3 mm. ([[COGS 14A Lecture 11 Slides.pdf#page=14|S14]])

| Advantages | Disadvantages |
| --- | --- |
| Excellent spatial resolution | Poor temporal resolution |
| Considered safe, non-invasive | Noisy and confined; poor ecological validity |
| | Reliability and objectivity have been questioned (e.g. the statistical tests used) |
| | Very expensive |

([[COGS 14A Lecture 11 Slides.pdf#page=14\|S14]])

### DTI

MRI can also track the diffusion of water in brain tissue, which gives images of white matter (the myelin sheaths covering axons). This is Diffusion Tensor Imaging (DTI). The image is a "connectivity map" of regions across the entire brain, useful for finding growth patterns, lesions, atrophy and so on. Structural imaging of grey matter (structural MRI) is also very useful. ([[COGS 14A Lecture 11 Slides.pdf#page=15|S15]])

## Choosing a method

> [!example] Worked example: matching method to question
> Each case below pairs a research question with the method it calls for. The research question, the operationalization of the dependent variable and the recording method all interact. ([[COGS 14A Lecture 11 Slides.pdf#page=17|S17]])
>
> 1. **Which brain areas are most activated when attending to visual stimuli?** Options were reaction time, eye tracking, EEG, fMRI and PET. The answer is fMRI, which has the best spatial resolution. ([[COGS 14A Lecture 11 Slides.pdf#page=17|S17]])
> 2. **A developmental study of how long infants attend to objects as they are named, plus the associated brain activity.** The answer is a combination of methods: eye tracking with EEG. ([[COGS 14A Lecture 11 Slides.pdf#page=19|S19]])
> 3. **How brain development and connectivity change with a year of piano lessons, compared with children without training.** The answer is DTI, because the study looks specifically for changing patterns of connectivity in the brain. ([[COGS 14A Lecture 11 Slides.pdf#page=21|S21]])

The method depends on the temporal and spatial requirements of the research question, and on your resources ($). ([[COGS 14A Lecture 11 Slides.pdf#page=22|S22]])

> [!figure] Chart: cognitive neuroscience methods by spatial and temporal scale
> A chart with log time (milliseconds to a day) on the horizontal axis and log size in mm (synapse up to brain) on the vertical axis. Each method (MEG & ERP, optical imaging, TMS, functional MRI, PET, naturally-occurring lesions, induced lesions, multi-unit recording, single unit, patch clamp, light microscopy) is drawn as a blob covering the range of sizes and durations it can address. No method in the chart spans the full range of sizes and durations. ([[COGS 14A Lecture 11 Slides.pdf#page=22|S22]])

> [!figure] Chart: methods placed by timescale and spatial scale
> A second chart with timescale (millisecond to year) on the horizontal axis and spatial scale (molecule, synapse, neuron, circuit, system, brain, organism, environment) on the vertical axis. Regions are labeled with what they study, for example whole-brain functional networks (EEG, MEG, fMRI, fNIRS, ECOG), diffusion MR imaging and histological tract tracing, circuit dynamics, optical imaging, EM imaging, social networks, and perception-action coupling. One open question sits beside the chart: "What is the unit of analysis?" No answer is given. ([[COGS 14A Lecture 11 Slides.pdf#page=23|S23]])

## Transcranial Magnetic Stimulation (TMS)

TMS induces an electric current in the neurons of the cortex. It can stimulate activity in a region or cause temporary inactivity (a "virtual lesion"). This makes it useful for determining whether a brain area is causally necessary for a particular behavioral function. It is considered non-invasive, though there are some concerns about inducing seizures depending on the protocol. ([[COGS 14A Lecture 11 Slides.pdf#page=24|S24]])

> [!warning] Common confusion
> TMS is considered an independent variable. ([[COGS 14A Lecture 11 Slides.pdf#page=24|S24]])

## Why we need ethics guidelines

Institutions must protect the interests of the participants involved in research. The following cases show what happens otherwise. ([[COGS 14A Lecture 11 Slides.pdf#page=29|S29]])

### Tuskegee syphilis experiment

- A longitudinal study of approximately 600 poor African American sharecroppers, 399 of whom had syphilis but didn't know. ([[COGS 14A Lecture 11 Slides.pdf#page=26|S26]])
- It began in 1932, providing basic medical care, food and burial insurance, and studied the progression of the disease. ([[COGS 14A Lecture 11 Slides.pdf#page=26|S26]])
- There was no cure at first. Penicillin became a standardized cure in 1945-1947, but treatment was withheld to study the disease's progression and full effects. ([[COGS 14A Lecture 11 Slides.pdf#page=26|S26]])
- The study ended in 1972, when a whistleblower leaked information to the press. ([[COGS 14A Lecture 11 Slides.pdf#page=26|S26]])
- The director of the U.S. Public Health Service defended continuing on the grounds that a longer study would yield better information. ([[COGS 14A Lecture 11 Slides.pdf#page=26|S26]])

### Henrietta Lacks and the HeLa cell line

- She was treated for cervical cancer at Johns Hopkins Hospital in 1951 and died that year. ([[COGS 14A Lecture 11 Slides.pdf#page=27|S27]])
- Her tumor cells were biopsied without her knowledge or permission. A researcher noted that the cells could be induced to multiply continuously and indefinitely. ([[COGS 14A Lecture 11 Slides.pdf#page=27|S27]])
- The cell line was used for the polio vaccine and cancer research, is still used today, and has been cited in more than 75,000 scientific articles. ([[COGS 14A Lecture 11 Slides.pdf#page=27|S27]])
- Her family was unaware until 1975. An agreement about use of the cells and related genetic data was reached in August 2013. ([[COGS 14A Lecture 11 Slides.pdf#page=27|S27]])

### Project MKUltra

- CIA-sponsored research on human behavior modification through clandestine means, begun in the 1950s and halted in 1973. It was formally investigated in 1975, but most files had been destroyed. ([[COGS 14A Lecture 11 Slides.pdf#page=28|S28]])
- Drugs (e.g. LSD) and behavioral control techniques were surreptitiously given to individuals at 44 universities, 3 prisons and 12 hospitals. Subjects often "participated" without consent or knowledge. ([[COGS 14A Lecture 11 Slides.pdf#page=28|S28]])

### Milgram obedience experiments (1963)

- A series of experiments on willingness to obey authority figures. ([[COGS 14A Lecture 11 Slides.pdf#page=31|S31]])
- Participants were "teachers" told to give increasing levels of electric shock to "learners" (confederates who were part of the experiment) for mistakes on a memory task. ([[COGS 14A Lecture 11 Slides.pdf#page=31|S31]])
- Deception was critical to the experiment. If a teacher protested, they were told they needed to continue. 25 of 40 participants complied up to the final 450 volt shock. ([[COGS 14A Lecture 11 Slides.pdf#page=31|S31]])

### Stanford prison experiment (1971)

- It studied how people act in a simulated prison when randomly assigned to different roles: do roles and situational factors drive behavior? ([[COGS 14A Lecture 11 Slides.pdf#page=33|S33]])
- 11 participants were randomly assigned as guards and 10 as prisoners. A 14-day experiment was planned. ([[COGS 14A Lecture 11 Slides.pdf#page=33|S33]])
- Guards began mistreating prisoners with humiliation, threats and isolation. 5 participants had to be released early because of "extreme emotional depression, crying, rage, and acute anxiety." The whole experiment was terminated within 6 days. ([[COGS 14A Lecture 11 Slides.pdf#page=33|S33]])

### Long-term effects of violations

- Government projects like MKUltra were cited as examples of potential "mind control," which led to resistance to public health initiatives such as water fluoridation. ([[COGS 14A Lecture 11 Slides.pdf#page=29|S29]])
- Some vaccine concerns mention worries about experimentation on the public. ([[COGS 14A Lecture 11 Slides.pdf#page=29|S29]])
- Citing Tuskegee, African-Americans in the U.S. are less likely to seek medical care or volunteer for medical research. ([[COGS 14A Lecture 11 Slides.pdf#page=29|S29]])
- In general, violations hurt people, damage trust in science and hinder its ability to serve the public. ([[COGS 14A Lecture 11 Slides.pdf#page=29|S29]])

## Early ethical guidelines

After World War II (1947), the Nuremberg Code established the first protocols for working with human subjects, in response to horrific tests run by Nazis in concentration camps. It has 10 principles, centered on informed consent, absence of coercion and benefit to society. ([[COGS 14A Lecture 11 Slides.pdf#page=30|S30]])

The Declaration of Helsinki (1964) refined the elements of the Nuremberg Code and is used as the basis for "human subjects" treatment in European countries (and the US). ([[COGS 14A Lecture 11 Slides.pdf#page=30|S30]])

## Know for the exam

- [ ] Say when a method is experimental versus descriptive, and state the three questions to ask about any method: unit of analysis, question, quantification ([[COGS 14A Lecture 11 Slides.pdf#page=5|S5]]).
- [ ] For EEG/ERP, MEG, CT, PET, fMRI and DTI, state what each measures, its theoretical assumption where given, and its advantages and disadvantages ([[COGS 14A Lecture 11 Slides.pdf#page=7|S7]], [[COGS 14A Lecture 11 Slides.pdf#page=9|S9]], [[COGS 14A Lecture 11 Slides.pdf#page=10|S10]], [[COGS 14A Lecture 11 Slides.pdf#page=12|S12]], [[COGS 14A Lecture 11 Slides.pdf#page=14|S14]], [[COGS 14A Lecture 11 Slides.pdf#page=15|S15]]).
- [ ] Explain the inverse problem ([[COGS 14A Lecture 11 Slides.pdf#page=7|S7]]).
- [ ] Choose a method for a research question based on temporal and spatial needs and cost ([[COGS 14A Lecture 11 Slides.pdf#page=17|S17]], [[COGS 14A Lecture 11 Slides.pdf#page=19|S19]], [[COGS 14A Lecture 11 Slides.pdf#page=21|S21]], [[COGS 14A Lecture 11 Slides.pdf#page=22|S22]]).
- [ ] Explain what TMS does and why it counts as an independent variable ([[COGS 14A Lecture 11 Slides.pdf#page=24|S24]]).
- [ ] Describe Tuskegee, HeLa, MKUltra, Milgram and the Stanford prison experiment, and the ethical problem in each ([[COGS 14A Lecture 11 Slides.pdf#page=26|S26]], [[COGS 14A Lecture 11 Slides.pdf#page=27|S27]], [[COGS 14A Lecture 11 Slides.pdf#page=28|S28]], [[COGS 14A Lecture 11 Slides.pdf#page=31|S31]], [[COGS 14A Lecture 11 Slides.pdf#page=33|S33]]).
- [ ] Describe the long-term effects of ethics violations ([[COGS 14A Lecture 11 Slides.pdf#page=29|S29]]).
- [ ] State the Nuremberg Code's main components and what the Declaration of Helsinki did ([[COGS 14A Lecture 11 Slides.pdf#page=30|S30]]).
