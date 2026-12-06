# COGS 14A Lecture 10: Research methods and measures in Cognitive Science

## What this lecture is about

Every research method records data in its own way, and every one comes with built-in assumptions, strengths and weaknesses. The topics are non-experimental methods (field studies, surveys, case studies) and experimental recording techniques (reaction times, eye tracking, EEG/ERP, MEG, CT, PET, fMRI, DTI). For each technique you need to know what it measures, what it assumes, its pros and cons, and when it fits an experiment. ([[COGS 14A Lecture 10 Slides.pdf#page=4|S4]], [[COGS 14A Lecture 10 Slides.pdf#page=8|S8]], [[COGS 14A Lecture 10 Slides.pdf#page=13|S13]], [[COGS 14A Lecture 10 Slides.pdf#page=15|S15]], [[COGS 14A Lecture 10 Slides.pdf#page=19|S19]], [[COGS 14A Lecture 10 Slides.pdf#page=25|S25]], [[COGS 14A Lecture 10 Slides.pdf#page=27|S27]], [[COGS 14A Lecture 10 Slides.pdf#page=29|S29]])

## Fields, units of analysis and methods

Cognitive Science is an integrative discipline: it tries to answer questions about the nature of "cognition" using the tools and frameworks of several fields. Each field has its own **unit of analysis**, the entity (the "what" or "who") being analyzed, and its own methods for uncovering evidence and reaching conclusions. ([[COGS 14A Lecture 10 Slides.pdf#page=5|S5]], [[COGS 14A Lecture 10 Slides.pdf#page=6|S6]])

| Field | Unit of analysis | Method |
| --- | --- | --- |
| Philosophy | Ideas, hypotheses, theories | Rational analysis |
| Anthropology | Cultures, societies | Ethnography (Descriptive) |
| Linguistics | Languages, concepts | Rational analysis and experimentation |
| Psychology | Individuals, groups | Experimentation |
| Neuroscience | Molecules, neurons, neural circuits | Experimentation and "natural experiments" |
| Artificial Intelligence | Algorithms, networks, users | Computational modeling (and possibly experimentation*) |

Fields and units are paired by list order ([[COGS 14A Lecture 10 Slides.pdf#page=5|S5]]); methods are from [[COGS 14A Lecture 10 Slides.pdf#page=6|S6]].

### Choosing a recording method

Once the dependent variable is operationalized, you choose a method or technique to record its values. There is no "best" method: the choice depends on which aspect of your research hypothesis matters most. ([[COGS 14A Lecture 10 Slides.pdf#page=7|S7]])

- Each method has advantages and disadvantages.
- Each method constrains the design of your experiment.
- Each method is embedded in its own theory of how it works.
- Each method has its own unit of analysis.

Even without manipulating an independent variable (that is, without a traditional experiment), the work is still science if it rigorously follows the steps of the Scientific Method and aims at the goals of science. ([[COGS 14A Lecture 10 Slides.pdf#page=7|S7]])

## Non-experimental methods

Use non-experimental methods when you can't (or shouldn't) manipulate something in your unit of analysis, for example social structure. You might also care about ecological validity, or the phenomenon might not be reproducible in a laboratory. ([[COGS 14A Lecture 10 Slides.pdf#page=8|S8]])

- **Field studies** observe people or animals in their natural state.
- **Surveys and interviews** gather qualitative and quantitative data.
- **Longitudinal studies** track changes in an individual or groups of people over time.
- **Case studies or "natural experiments"** examine and characterize the abilities or deficits of individuals with rare conditions (for example hyperthymesia) or disease states (for example a brain tumor).

([[COGS 14A Lecture 10 Slides.pdf#page=8|S8]])

> [!definition]
> A case study (or natural experiment) takes detailed observational data of a person affected by some condition. It fits the **method of description** as a way of knowing. It may be the only way to study the issue, and it can generate a great deal of data that may lead to interesting hypotheses testable with other groups. ([[COGS 14A Lecture 10 Slides.pdf#page=9|S9]], [[COGS 14A Lecture 10 Slides.pdf#page=10|S10]])

Features these methods tend to share, wherever they are used ([[COGS 14A Lecture 10 Slides.pdf#page=11|S11]]):

| Advantages | Disadvantages |
| --- | --- |
| High ecological validity | Lack of control can allow many confounds |
| Lack of control allows for completely unexpected observations | Open to observer bias |
| | With no manipulation of an independent variable, no basis for making causal inferences |
| | May have ethical concerns |
| | May not replicate |

> [!warning] Common confusion
> Field studies are usually descriptive, because the independent variable has not been directly manipulated by the experimenter. They may suggest causal relationships, but establishing causation usually requires a follow-up experimental study. Field experiments are different from field studies. ([[COGS 14A Lecture 10 Slides.pdf#page=12|S12]])

## Experimental methods and measures

Experimental research methods and their recording techniques are typically used when the independent variable has been directly manipulated by the experimenter. ([[COGS 14A Lecture 10 Slides.pdf#page=12|S12]]) For each technique below, learn what it quantifies, its theoretical assumption, and its trade-offs. ([[COGS 14A Lecture 10 Slides.pdf#page=4|S4]])

### Reaction times (RTs)

Reaction time studies often attempt to quantify the onset or duration of some cognitive operation, sometimes called **mental chronometry**. Example: present a participant with a stimulus and have them press a button when they recognize the item. ([[COGS 14A Lecture 10 Slides.pdf#page=13|S13]])

The theoretical assumption is that RT is a sum of stages:

```mermaid
flowchart LR
    A[Stimuli] --> B[Sensory]
    B --> C[Cortical]
    C --> D[Motor]
```

RT = sensory processing time + object recognition + decision + motor response. ([[COGS 14A Lecture 10 Slides.pdf#page=13|S13]]) The stages are stimuli, sensory, cortical and motor.

RT is the most widely used method in cognitive psychology. It can test sensory systems (psychophysics), motor function, memory, cognitive load (task difficulty), attention and more. ([[COGS 14A Lecture 10 Slides.pdf#page=13|S13]])

Because RT studies are well characterized, you know what to expect in a number of tasks. ([[COGS 14A Lecture 10 Slides.pdf#page=14|S14]])

- Advantages: cheap and non-invasive; accepted in a variety of disciplines; good objectivity, reliability and sensitivity if used correctly. ([[COGS 14A Lecture 10 Slides.pdf#page=14|S14]])
- Disadvantages: very simple, so internal validity may be limited because the measure may not capture the process you intend; by itself it doesn't specifically indicate brain responses, which is often important in Cognitive Science. ([[COGS 14A Lecture 10 Slides.pdf#page=14|S14]])

> [!warning] Common confusion
> Questioning whether an RT measures what it is supposed to measure is a question about **internal validity**, not objectivity, reliability, external validity or sensitivity. You may think you are timing one process (for example object recognition) while the time also includes other processes such as indecision, confusion or fatigue. ([[COGS 14A Lecture 10 Slides.pdf#page=17|S17]], [[COGS 14A Lecture 10 Slides.pdf#page=18|S18]])

### Eye tracking

Infrared cameras detect eye fixations and microsaccades (tiny movements), giving measures of where the eye is focused and for how long. A typical design shows a picture or text and tracks movement and duration of fixation. ([[COGS 14A Lecture 10 Slides.pdf#page=15|S15]])

- Theoretical assumptions: longer fixation indicates more attention and/or interest, and some movements are more optimal. ([[COGS 14A Lecture 10 Slides.pdf#page=15|S15]])
- Very useful in reading studies, natural scene exploration, advertising, brain damage assessment and more. ([[COGS 14A Lecture 10 Slides.pdf#page=15|S15]])
- **Pupillometry** is the measurement of changes in pupil diameter in response to physiological and psychological state changes. ([[COGS 14A Lecture 10 Slides.pdf#page=15|S15]])

Eye tracking is increasingly used in developmental studies, because infants and kids may not be able to fully report their activity. ([[COGS 14A Lecture 10 Slides.pdf#page=16|S16]])

- Advantages: non-invasive (but may affect behavior); good objectivity, reliability and sensitivity; usable with non-responsive participants in a variety of tasks. ([[COGS 14A Lecture 10 Slides.pdf#page=16|S16]])
- Disadvantages: mildly expensive and technically challenging; open to specific confounds (for example peripheral vision or inhibited movement); limited to visual tasks (typically in the lab). ([[COGS 14A Lecture 10 Slides.pdf#page=16|S16]])

### EEG and ERPs

**Electroencephalography (EEG)** records electrical activity (fields) at the scalp, resulting from ionic currents within similarly oriented neurons in the brain. It can be used with a wide variety of stimuli to show how brain activity responds to external events. ([[COGS 14A Lecture 10 Slides.pdf#page=19|S19]])

- Theoretical assumption: post-synaptic potentials (EPSPs and IPSPs) are appropriate measures of internal cognitive states. ([[COGS 14A Lecture 10 Slides.pdf#page=19|S19]])
- Used clinically for epilepsy and basic neurological functions, and widely in research. ([[COGS 14A Lecture 10 Slides.pdf#page=19|S19]])

**Event-related potentials (ERPs)** take the raw EEG data and average it over many trials, which filters out "noise" and allows better analysis of specific components. How many trials are needed depends on what you are studying. ([[COGS 14A Lecture 10 Slides.pdf#page=20|S20]])

- Different components (for example P1, P3, N400) are thought to reflect different types of activity (for example sensory, motor, target detection, syntactic anomalies, semantic regularity). ([[COGS 14A Lecture 10 Slides.pdf#page=20|S20]])
- ERPs work in a very large number of tasks: sensory processing, decision making, memory, language comprehension and more. ([[COGS 14A Lecture 10 Slides.pdf#page=20|S20]])

EEG and ERP have a long track record (1924) and allow comparison across many tasks, ages and populations. ([[COGS 14A Lecture 10 Slides.pdf#page=21|S21]])

- Advantages: fantastic temporal resolution (milliseconds) of actual brain activity; rich data sets; non-invasive and safe. ([[COGS 14A Lecture 10 Slides.pdf#page=21|S21]])
- Disadvantages: very poor spatial resolution of activity inside the head, because of the inverse problem (an infinite number of ways to model the activity recorded at the scalp); must be tightly controlled (no movement); hard to do outside the lab, limiting ecological validity. ([[COGS 14A Lecture 10 Slides.pdf#page=21|S21]])

### Magnetoencephalography (MEG)

MEG detects magnetic fields produced by the synchronized activity of neurons in the brain. The signal is very small, so recording must be done in a strongly shielded room. This lets you track neural activity near the scalp. ([[COGS 14A Lecture 10 Slides.pdf#page=22|S22]])

- Advantages: excellent temporal resolution and better spatial resolution than EEG; non-invasive and safe. ([[COGS 14A Lecture 10 Slides.pdf#page=23|S23]])
- Disadvantages: very limited in tasks (mainly sensory and decision studies); all studies are done in a shielded chamber, so ecological validity is poor; very expensive (only about 29 centers in the country). ([[COGS 14A Lecture 10 Slides.pdf#page=23|S23]])

### Computed tomography (CT)

CT is mostly used as a diagnostic (descriptive) tool. It uses many different x-ray images to reconstruct a 3-dimensional image of a living brain. ([[COGS 14A Lecture 10 Slides.pdf#page=24|S24]])

- Not used much for research; mildly invasive (potentially damaging to the patient). ([[COGS 14A Lecture 10 Slides.pdf#page=24|S24]])
- Mainly highlights structural damage (for example tumors or hemorrhages) in brain tissue. ([[COGS 14A Lecture 10 Slides.pdf#page=24|S24]])
- Sometimes used to provide a static image of the brain in combination with positron emission tomography. ([[COGS 14A Lecture 10 Slides.pdf#page=24|S24]])

### Positron emission tomography (PET)

PET was the first technology to provide a 3-dimensional image of a functional brain process. ([[COGS 14A Lecture 10 Slides.pdf#page=25|S25]])

1. A positron-emitting tracer is injected into the bloodstream.
2. More metabolically active parts of the brain take up more of the tracer.
3. Different tracers (radiopharmaceuticals) can be used depending on the function of interest.
4. As you perform certain tasks (for example memory or sensory tests), certain areas become more active and require more blood flow.

([[COGS 14A Lecture 10 Slides.pdf#page=25|S25]])

Theoretical assumption: metabolic activity is a good proxy for cognitive activity. ([[COGS 14A Lecture 10 Slides.pdf#page=25|S25]])

PET is most used in clinical research (for example drug studies) and patient diagnostics (for example cancer monitoring). ([[COGS 14A Lecture 10 Slides.pdf#page=26|S26]])

- Advantages: can track brain function and metabolic processes (for example uptake of drugs); reasonable spatial resolution. ([[COGS 14A Lecture 10 Slides.pdf#page=26|S26]])
- Disadvantages: poor temporal resolution; mildly invasive, with some risk more acceptable in clinical groups; poor ecological validity for real tasks; expensive to maintain. ([[COGS 14A Lecture 10 Slides.pdf#page=26|S26]])

### Functional magnetic resonance imaging (fMRI)

fMRI tracks the flow of blood within the brain using the **blood oxygenation level dependent (BOLD)** signal. Any neural activity triggers increased blood flow to replace the glucose and oxygen used. ([[COGS 14A Lecture 10 Slides.pdf#page=27|S27]])

- A large magnet aligns protons within the brain, and brief radio pulses change the protons' orientation.
- Protons within different tissue types (brain, bone, blood) return to their original orientation at different rates.
- Deoxygenated hemoglobin (used up) is more magnetic than oxygenated hemoglobin (going to the active region).

([[COGS 14A Lecture 10 Slides.pdf#page=27|S27]])

Theoretical assumption: blood flow is a good proxy of cognitive activity. ([[COGS 14A Lecture 10 Slides.pdf#page=27|S27]])

fMRI is widely used in cognitive neuroscience because of its spatial resolution (approximately 3 x 3 x 3 mm). ([[COGS 14A Lecture 10 Slides.pdf#page=28|S28]])

- Advantages: excellent spatial resolution; considered safe and non-invasive. ([[COGS 14A Lecture 10 Slides.pdf#page=28|S28]])
- Disadvantages: poor temporal resolution; noisy and confined, so ecological validity is poor; very expensive. ([[COGS 14A Lecture 10 Slides.pdf#page=28|S28]])

### Diffusion tensor imaging (DTI)

MRI can also track the diffusion of water in brain tissue, which provides images of white matter (the myelin sheaths covering axons). This is called **Diffusion Tensor Imaging (DTI)**. ([[COGS 14A Lecture 10 Slides.pdf#page=29|S29]])

- The resulting image is a "connectivity map" of regions across the entire brain. ([[COGS 14A Lecture 10 Slides.pdf#page=29|S29]])
- Useful for finding growth patterns, lesions, atrophy and more. ([[COGS 14A Lecture 10 Slides.pdf#page=29|S29]])
- Other structural imaging of grey matter is also very useful. ([[COGS 14A Lecture 10 Slides.pdf#page=29|S29]])

## Temporal versus spatial resolution at a glance

The pros and cons above compare the brain-recording techniques on temporal and spatial resolution:

| Technique | Temporal resolution | Spatial resolution |
| --- | --- | --- |
| EEG/ERP | Fantastic (milliseconds) ([[COGS 14A Lecture 10 Slides.pdf#page=21\|S21]]) | Very poor ([[COGS 14A Lecture 10 Slides.pdf#page=21\|S21]]) |
| MEG | Excellent ([[COGS 14A Lecture 10 Slides.pdf#page=23\|S23]]) | Better than EEG ([[COGS 14A Lecture 10 Slides.pdf#page=23\|S23]]) |
| PET | Poor ([[COGS 14A Lecture 10 Slides.pdf#page=26\|S26]]) | Reasonable ([[COGS 14A Lecture 10 Slides.pdf#page=26\|S26]]) |
| fMRI | Poor ([[COGS 14A Lecture 10 Slides.pdf#page=28\|S28]]) | Excellent ([[COGS 14A Lecture 10 Slides.pdf#page=28\|S28]]) |

## Know for the exam

- [ ] Know how each method is used and what it is trying to quantify. ([[COGS 14A Lecture 10 Slides.pdf#page=4|S4]])
- [ ] Understand the theoretical assumptions made by each measure (for example RT as a sum of stages, longer fixation as more attention, metabolic activity or blood flow as a proxy for cognitive activity). ([[COGS 14A Lecture 10 Slides.pdf#page=4|S4]], [[COGS 14A Lecture 10 Slides.pdf#page=13|S13]], [[COGS 14A Lecture 10 Slides.pdf#page=15|S15]], [[COGS 14A Lecture 10 Slides.pdf#page=25|S25]], [[COGS 14A Lecture 10 Slides.pdf#page=27|S27]])
- [ ] State the advantages and disadvantages of each recording method, and identify when it would be appropriate for a particular experiment. ([[COGS 14A Lecture 10 Slides.pdf#page=4|S4]])
- [ ] Match each field to its unit of analysis and method. ([[COGS 14A Lecture 10 Slides.pdf#page=5|S5]], [[COGS 14A Lecture 10 Slides.pdf#page=6|S6]])
- [ ] Explain why there is no "best" method and how a method constrains design. ([[COGS 14A Lecture 10 Slides.pdf#page=7|S7]])
- [ ] Describe non-experimental methods, their advantages and disadvantages, and why they can't support causal inference. ([[COGS 14A Lecture 10 Slides.pdf#page=8|S8]], [[COGS 14A Lecture 10 Slides.pdf#page=11|S11]])
- [ ] Identify reaction-time limits as an internal validity issue. ([[COGS 14A Lecture 10 Slides.pdf#page=18|S18]])
- [ ] Compare EEG/ERP, MEG, PET and fMRI on temporal and spatial resolution. ([[COGS 14A Lecture 10 Slides.pdf#page=21|S21]], [[COGS 14A Lecture 10 Slides.pdf#page=23|S23]], [[COGS 14A Lecture 10 Slides.pdf#page=26|S26]], [[COGS 14A Lecture 10 Slides.pdf#page=28|S28]])
