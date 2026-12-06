# COGS 1 Lecture 12: Fear: Neural Circuits (Chiba)

## What this lecture is about

Motivation and emotion are inherently interconnected with action, reasoning and decision making ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=7|S7]]). The topic runs from a clinical problem, post-traumatic stress disorder (PTSD), to the brain circuit that learns fear (centered on the amygdala), and then to the prefrontal region that mediates extinction of fear. The punchline is that PTSD may be a failure of fear regulation as well as an overlearning of fear ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=29|S29]]).

## The clinical problem: PTSD

PTSD is a severe and ongoing emotional reaction to an extreme psychological trauma, such as a threat to someone's life or serious physical injury, severe enough that usual psychological defenses cannot cope ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=5|S5]]). It is distinguished from traumatic stress, a similar condition of less intensity and duration ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=5|S5]]).

The opening example describes a person who, in her dreams, still hears calls for help from people trapped in the offices of a bond firm that lost more than 600 employees ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=4|S4]]).

> [!definition] PTSD symptoms
> Nightmares, flashbacks, emotional detachment or numbing, insomnia, avoidance of reminders and extreme distress when exposed to them ("triggers"), loss of appetite, irritability, hypervigilance, memory loss (which may appear as difficulty paying attention), excessive startle response, clinical depression and anxiety ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=6|S6]]). A person with PTSD may also have comorbid disorders such as clinical depression (or bipolar disorder), general anxiety disorder and a variety of addictions ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=6|S6]]).

Timing matters for the label ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=20|S20]]):

| Time since the trauma | Diagnosis (DSM-IV) |
| --- | --- |
| Symptoms appear within the first month | Acute stress disorder, not PTSD |
| No improvement after a month | PTSD is diagnosed |
| PTSD that subsides within three months | Acute PTSD |
| Symptoms persist | Changed to chronic PTSD |

The question is "How does this happen?" The answer comes from a theoretical perspective, a neural perspective and examples from current research ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=7|S7]]).

## The body's side of fear: the autonomic nervous system

Emotion shows up in the body through the autonomic nervous system (ANS) ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=9|S9]]). The diagram has a sympathetic division and a parasympathetic division, and it labels what each does to an organ. The sympathetic side dilates the pupil, inhibits salivation, relaxes the airways, accelerates the heartbeat, inhibits digestion and stimulates glucose production. The parasympathetic side constricts the pupil, stimulates salivation, constricts the airways, slows the heartbeat and stimulates digestion ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=15|S15]]).

> [!figure] Diagram: autonomic nervous system, sympathetic and parasympathetic divisions
> A body diagram with a brain and spinal column at each outer edge (sympathetic on the left, parasympathetic on the right) and the organs in the middle. Each organ is labeled with the opposite effect each division has on it, such as accelerating versus slowing the heartbeat. It is titled "central control of physiological responses". ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=15|S15]])

## Brain structures important in emotion

The labeled structures on the medial view of the brain are the fornix, thalamus, basal forebrain, prefrontal cortex, mamillary body, amygdala, rhinal cortex and hippocampus ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=10|S10]]). The amygdala sits beside the hippocampus ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=11|S11]]) and can be seen on a coronal MRI at the level of the amygdala ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=13|S13]]).

> [!figure] Diagram: medial view of the brain with emotion-related structures labeled
> The amygdala is drawn as a small red structure tucked in front of the hippocampus, with the thalamus, fornix and prefrontal cortex labeled nearby. ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=10|S10]])

The amygdala is studied in affect through fear conditioning (in rat, monkey and human), enhancement of emotional memories, recognition of emotional facial expressions (human studies), psychopaths, and sex and addictions ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=12|S12]]). The thalamus sends sensory information to other parts of the brain ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=17|S17]]).

### Inputs and outputs of the amygdala

The amygdala is not one block. The sketch shows an ABL complex containing L, Bpc and AB, alongside CeA and M ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=16|S16]]). Its inputs come from the visual, olfactory, gustatory and auditory cortices and the striatum, and the arrow runs both ways. Its outputs go to the neocortex (frontal lobes) and the brainstem (ANS) ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=16|S16]]). The labels L, Bpc, AB, CeA and M are not spelled out.

```mermaid
flowchart LR
    A["Visual, Olfactory, Gustatory, Auditory Cortices, Striatum"] <--> B["Amygdala"]
    B --> C["Neocortex (Frontal Lobes), Brainstem (ANS)"]
```
([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=16|S16]])

## The basic fear circuit and fear conditioning

This is the basic "fear circuitry", drawn for a rat. A tone is the conditioned stimulus (CS) and a footshock is the unconditioned stimulus (US) ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=18|S18]]).

```mermaid
flowchart TD
    CS["CS: Tone"] --> AT["Auditory thalamus"]
    AT --> AC["Auditory cortex"]
    AT --> LA["Amygdala: LA"]
    AC --> LA
    US["US: Footshock"] --> ST["Somatosensory thalamus"]
    ST --> SC["Somatosensory cortex"]
    ST --> LA
    SC --> LA
    LA --> CE["CE"]
    CE --> CG["CG: Freezing"]
    CE --> LH["LH: Blood pressure"]
    CE --> PVN["PVN: Hormones"]
```
([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=18|S18]])

Both the tone pathway and the shock pathway converge on LA in the amygdala. LA connects to CE, and CE drives three outputs: freezing, blood pressure and hormones ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=18|S18]]). The abbreviations LA, CE, CG, LH and PVN are not spelled out.

> [!definition] Fear conditioning
> A tone is paired with a shock, after which the tone alone produces fear responses. The measured responses are blood pressure and cessation of movement ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=19|S19]]).

> [!figure] Panel plots: blood pressure and cessation of movement in three stages
> Three rat-in-a-box panels, each with a blood-pressure plot and a cessation-of-movement plot beneath it. With the sound alone, blood pressure rises only a little and cessation of movement stays low. When the sound is paired with electricity, blood pressure spikes much higher and cessation of movement climbs steeply. When the sound is presented again, the large blood-pressure response and the high cessation of movement remain. ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=19|S19]])

The circuit's outputs are freezing, blood pressure and hormones ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=18|S18]], [[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=19|S19]]).

## Extinction: turning fear down

In extinction, several trials of the tone alone (with no shock) are given. Intact rats show normal blood pressure and movement to the tone after this extinction training ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=21|S21]]).

> [!figure] Line plot: percent freezing across habituation, conditioning, extinction and test
> Freezing is near zero during habituation, rises steeply with conditioning, then falls across extinction on Day 1. On Day 2 (the test, circled), rats that received extinction ("Ext") freeze far less than rats that did not ("No-Ext"). ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=22|S22]])

Extinction is either new learning or a reduction in the salience of old fear memories ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=27|S27]]). Quirk's lab shows it is likely mediated by the infralimbic region of the prefrontal cortex ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=27|S27]]).

### Animal findings

Lesions to rodent infralimbic cortex prevent the retention of extinction memories (Milad & Quirk, 2002) ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=23|S23]]). Rats with reduced prefrontal volume in the infralimbic region fail to extinguish fear memories ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=27|S27]]). Neurons in this region respond differently during learning and during extinction, whereas neurons in the amygdala do not differentiate between the two conditions ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=27|S27]]).

> [!figure] Line plot: freezing to tone in sham versus vmPFC-lesioned rats
> Both groups freeze increasingly during conditioning and decline together during Day 1 extinction. On Day 2, the lesioned group starts with much higher freezing to the tone than the sham group, so it did not retain what extinction taught. A coronal brain drawing marks the lesion site. ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=23|S23]])

### Human findings

Humans are conditioned too (a colored square paired with a shock; LaBar et al., 1998), and brain scans compare early acquisition with early extinction in individual subjects ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=24|S24]]). In humans, ventromedial prefrontal cortex recruitment facilitates retention of extinction memory ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=25|S25]]).

> [!figure] Line plot and brain scan: skin conductance response and vmPFC activity
> The plot of SCR (skin conductance response) is divided into acquisition, Day 1 extinction and Day 2 extinction, with separate lines for CS- and CS+. The CS+ line sits above the CS- line, and the response to CS+ falls over the Day 2 extinction trials. A coronal MRI beside it shows an unlabeled highlighted blob, under a heading that names the ventromedial prefrontal cortex. ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=25|S25]])

## PTSD revisited

Brain imaging of PTSD patients shows changes in three places ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=26|S26]]):

| Region | Changes listed |
| --- | --- |
| Amygdala | Activation up; volume up or down |
| Hippocampus | Volume down; NAA down; activation up or down |
| vmPFC and dACC | Volume down; vmPFC activation down; dACC activation up |

The anatomical relationship between the amygdala and the prefrontal cortex is critical in maintaining appropriate responding to stimuli associated with fearful outcomes; this appears to be true in rodents and in primates ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=28|S28]]).

This changes how PTSD should be studied. Rather than examining only the amygdala and temporal lobe systems, the prefrontal cortex must be examined too ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=29|S29]]).

> [!warning] Common confusion
> PTSD was formerly considered overlearning of fear. That may be correct, but a failure to downregulate the fear response must also be considered ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=29|S29]]). The amygdala-only view is incomplete.

The summary: emotional self-regulation is normally implemented by a neural circuit comprising various prefrontal regions and subcortical limbic structures, and this mirrors the importance of amygdala-prefrontal circuitry in other types of affect or emotion ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=30|S30]]).

One last caution: the brain is in no way obligated to function according to the psychological principles that we impose on it ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=31|S31]]).

## Know for the exam

- [ ] Say why motivation and emotion are described as interconnected with action, reasoning and decision making ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=7|S7]]).
- [ ] Define PTSD, list its symptoms and distinguish it from traumatic stress and from acute stress disorder ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=5|S5]], [[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=6|S6]], [[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=20|S20]]).
- [ ] Name the structures important in emotion and the sensory inputs and outputs of the amygdala ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=10|S10]], [[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=16|S16]]).
- [ ] Trace the fear circuit from tone (CS) and footshock (US) through the thalamus and cortex to the amygdala and out to freezing, blood pressure and hormones ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=18|S18]]).
- [ ] Describe fear conditioning and what is measured ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=19|S19]]).
- [ ] Define extinction and describe the role of the infralimbic and ventromedial prefrontal cortex in rats and humans ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=21|S21]], [[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=23|S23]], [[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=25|S25]], [[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=27|S27]]).
- [ ] Explain what the findings mean for PTSD: overlearning of fear plus a failure to downregulate it ([[COGS 1 Lecture 12 Slides - Fear: Neural Circuits (Chiba).pdf#page=29|S29]]).
