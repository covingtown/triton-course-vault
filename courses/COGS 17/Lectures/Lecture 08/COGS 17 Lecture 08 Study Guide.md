# COGS 17 Lecture 08: Arousal & Sleep

## What this lecture is about

The brain does not simply switch between "on" and "off". A set of arousal systems keeps the cortex alert, opposing systems push it toward sleep, and an internal clock plus a light-sensing pathway times the whole thing to the day. This guide follows that order: what wakes the brain (including why caffeine works), how EEG waves define the stages of sleep, what the sleep cycle looks like across a night, what sleep and REM might be for, which neurotransmitters run the cycle, and how the biological clock is set. ([[COGS 17 Lecture 08 Slides.pdf#page=1|S2.1]]; [[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]])

## Arousal systems

Four structures keep the brain awake. The mnemonic for the first is R.A.S., "Rise And Shine" ([[COGS 17 Lecture 08 Slides.pdf#page=2|S2.2]]).

```mermaid
flowchart TD
    S["Sensory input<br/>(visual, auditory, pain, touch, temperature)"] --> RF["Reticular Formation<br/>(Reticular Activating System)"]
    E["Initiated and maintained endogenously"] --> RF
    RF --> C["Projections into cerebral cortex"]
```

([[COGS 17 Lecture 08 Slides.pdf#page=2|S2.2]])

| Structure | Where | What it does |
| --- | --- | --- |
| Reticular Formation | A "net" from the Medulla and Pons throughout the forebrain; central brainstem, lateral to the Raphe | Receives from all sensory systems. Alerts the brain by stimulating the Thalamus and Basal Forebrain (and from there the cortex) with ACh and Glutamate ([[COGS 17 Lecture 08 Notes.pdf#page=1\|S1.1]]; [[COGS 17 Lecture 08 Slides.pdf#page=3\|S2.3]]) |
| Locus Coeruleus ("Dark Blue Place") | Part of the Reticular Formation in the Pons | Releases bursts of norepinephrine (NE) for vigilance and alerts memory. Especially active during a new task and during sustained attention, and can be inactive while awake ([[COGS 17 Lecture 08 Notes.pdf#page=1\|S1.1]]; [[COGS 17 Lecture 08 Slides.pdf#page=3\|S2.3]]) |
| Basal Forebrain | Just anterior and dorsal to the Hypothalamus | Delivers ACh throughout the cortex for arousal, and also releases GABA to inhibit cortex ([[COGS 17 Lecture 08 Notes.pdf#page=1\|S1.1]]; [[COGS 17 Lecture 08 Slides.pdf#page=3\|S2.3]]) |
| Lateral Hypothalamus | Hypothalamus | Releases the excitatory transmitter Orexin, which helps maintain arousal in the other systems based on body conditions ([[COGS 17 Lecture 08 Slides.pdf#page=3\|S2.3]]) |

A few details tie these to other topics. The Locus Coeruleus has widespread connections (Thalamus, Cortex, Hippocampus) and plays a role in establishing memory; amphetamines, which are NE-agonists, likewise increase alertness and activity ([[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]). Damage to the Basal Forebrain is implicated in Alzheimer's Disease, and arousal is critical to memory activation ([[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]). Orexin takes homeostatic conditions into account: hunger, thirst, temperature, sleep needs ([[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).

### How caffeine helps you wake up

The Basal Forebrain holds two opponent systems, an ACh cell and a GABA cell: if one is active, the other is inactive ([[COGS 17 Lecture 08 Slides.pdf#page=4|S2.4]]).

> [!definition] Adenosine
> A metabolic byproduct that builds up in cells during the day. Its release inhibits the ACh cells in the Basal Forebrain, which lets the GABA system dominate, and the result is sleep. ([[COGS 17 Lecture 08 Slides.pdf#page=7|S2.7]]; [[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]])

Caffeine crosses the blood-brain barrier and blocks adenosine receptor sites, but it does not inhibit the ACh cells. So the ACh system stays active and suppresses the GABA system, and you are awake ([[COGS 17 Lecture 08 Slides.pdf#page=8|S2.8]]).

```mermaid
flowchart TD
    A["Adenosine cell<br/>(builds up during the day)"] -->|"inhibits"| ACH["ACh cell (Basal Forebrain)"]
    ACH -.->|"active: suppresses"| G["GABA cell"]
    G -.->|"active: suppresses"| ACH
    CAF["Caffeine"] -->|"BLOCKS"| RS["Adenosine receptor sites"]
    A -->|"acts on"| RS
    RS --> ACH
    X["Other arousal inputs"] -->|"excite"| ACH
```

([[COGS 17 Lecture 08 Slides.pdf#page=8|S2.8]])

> [!warning] Common confusion
> Caffeine blocks adenosine receptor sites but does NOT inhibit ACh cells. The ACh cell is at the same time being excited by other arousal inputs. ([[COGS 17 Lecture 08 Slides.pdf#page=8|S2.8]])

## EEG and the stages of wakefulness and sleep

An **EEG (electro-encephalogram)** is the gross average change in electrical potentials in the area under an electrode, mostly neocortex. Amplitude is voltage, and frequency is cycles per second (Hz) ([[COGS 17 Lecture 08 Slides.pdf#page=9|S2.9]]; [[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).

The key idea is synchrony. Simultaneous changes in potential summate. When neurons are desynchronized, many sources of stimulation produce high-frequency waves with variable voltage: "many pebbles". When neurons are synchronized, one coherent source produces low-frequency, high-voltage waves: "one big rock" ([[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]). The same idea as a pond picture: lob one stone into a pond (synchronized), many stones (desynchronized), or imaginary stones (REM) ([[COGS 17 Lecture 08 Slides.pdf#page=12|S2.12]]).

| State | EEG activity | Frequency | Synchrony |
| --- | --- | --- | --- |
| Awake | Beta | 18-24 Hz | Desynchronized |
| Alert & Relaxed | Alpha | 8-12 Hz | Desynchronized (somewhat) |
| Stage 1 | Theta | 4-7 Hz | More synchronized |
| Stage 2 | Theta with Spindles and K-Complexes | 12-14 Hz (trace caption) | not labeled |
| Stage 3 & 4 ("Slow Wave Sleep") | Delta (Stage 3: 50% or less delta; Stage 4: more than 50%) | < 4 Hz | Synchronized |
| REM | Variable EEG | 12-28 Hz | Desynchronized |

([[COGS 17 Lecture 08 Slides.pdf#page=10|S2.10]]; [[COGS 17 Lecture 08 Slides.pdf#page=11|S2.11]]; [[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]])

Gap: the Stage 2 label reads "Theta w/Spindles and K-Complexes" while its trace caption reads 12 to 14 cps, and the Stage 1 caption reads 3 to 7 cps against the 4-7 Hz label; the conflict is not resolved. No synchrony label is given for Stage 2. ([[COGS 17 Lecture 08 Slides.pdf#page=10|S2.10]])

The trend to remember: as you move into deeper sleep, frequency decreases and voltage increases as brain activity becomes synchronized. Heart rate and breathing rate also decrease, and the brain is less responsive to external stimuli ([[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).

> [!figure] EEG traces: one example trace per state, from Awake to REM
> Each state is shown as a wiggly trace. Awake and Alert & Relaxed traces are fast and small, the Stage 3 & 4 trace has big slow swings, and the REM trace is fast and small again. A red arrow runs from Awake down to Stage 3 & 4, labeled Desynchronized at the top and Synchronized at the bottom, and REM is labeled Desynchronized. ([[COGS 17 Lecture 08 Slides.pdf#page=11|S2.11]])

Two features mark Stage 2. **Spindles** and **K-Complexes** are intermittent bursts of high frequency and/or voltage as the brain settles into deeper sleep. A K-Complex is a brief period of Delta activity, and spindles help gate external stimuli from reaching the cortex ([[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]). Stage 4 is the hardest stage to wake from ([[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).

### REM sleep

REM (Rapid Eye Movement) sleep is also called "paradoxical" sleep, because its conditions contradict each other ([[COGS 17 Lecture 08 Slides.pdf#page=15|S2.15]]; [[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]):

- The EEG is desynchronized: high frequency, low voltage ([[COGS 17 Lecture 08 Slides.pdf#page=15|S2.15]]). Only Stage 1 is lower in voltage ([[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).
- Heart rate and breathing rate are highly variable, and so is blood pressure ([[COGS 17 Lecture 08 Slides.pdf#page=15|S2.15]]; [[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).
- The eyes move and genitals are active, but the postural muscles are paralyzed. This loss of muscle tone is **atonia** ([[COGS 17 Lecture 08 Slides.pdf#page=15|S2.15]]).
- It is highly correlated (though not 100%) with dreaming, that is, with "story" dreams ([[COGS 17 Lecture 08 Slides.pdf#page=15|S2.15]]; [[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).

The mechanism of atonia: the Pons signals the Medulla, which actively inhibits motor neurons in the spinal cord and cranial nerves (for example the Trigeminal). The Tegmentum activates the cranial nerves for the rapid eye movements ([[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).

Outside stimuli are still detected in REM. A meaningful one, such as your name, will wake you; otherwise it may be incorporated into the dream. Higher sensory areas of cortex are often active during REM ([[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]). Some dream imagery occurs in other stages: night terrors (screaming awake, but with no narrative nightmare) occur during Stage 4 ([[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).

## The sleep cycle

A sleep cycle lasts about 90 minutes and runs Stage 1, 2, 3, 4, 3, 2, REM ([[COGS 17 Lecture 08 Slides.pdf#page=13|S2.13]]). Across a night it repeats, with the notes writing it out as Stage 1, 2, 3, 4, 3, 2, REM, 2, 3, 4, 3, 2, REM, 2, 3, 2, REM, 2, REM ([[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).

> [!figure] Step graph (hypnogram): sleep stage over about 7.5 hours
> The vertical axis lists Awake and Stages 1 to 4 (REM is marked as thick black bars at the Stage 1 level); the horizontal axis is Time (hr), from 0 to about 7. Each descent to Stage 4 and return to the REM bars is one cycle, marked as about 90 minutes. Later cycles do not reach Stage 4 or Stage 3 as deeply, while the REM bars get longer. ([[COGS 17 Lecture 08 Slides.pdf#page=13|S2.13]]; [[COGS 17 Lecture 08 Slides.pdf#page=14|S2.14]])

How the cycle changes through the night:

- As the night progresses there is less slow wave sleep. Stage 4 gets shorter, drops out altogether after 2-3 cycles, and then Stage 3 drops out ([[COGS 17 Lecture 08 Slides.pdf#page=14|S2.14]]; [[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).
- The duration of REM increases ([[COGS 17 Lecture 08 Slides.pdf#page=14|S2.14]]).

### Deprivation

**Sleep deprivation** leads to lethargy, poor concentration and irritability, and decreased resistance to infection. The notes add increased temperature, metabolism and appetite ([[COGS 17 Lecture 08 Slides.pdf#page=14|S2.14]]; [[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]). When allowed to sleep again, the subject shows more slow wave sleep (more and longer Stage 4) as well as REM ([[COGS 17 Lecture 08 Slides.pdf#page=14|S2.14]]; [[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).

**REM deprivation** is studied by waking a subject whenever the EEG shows REM. In the classic setup a cat sits on a pedestal in a tank while its EEG is recorded. When it enters REM, atonia makes it fall into the water and wake up, so it is selectively deprived of REM ([[COGS 17 Lecture 08 Slides.pdf#page=16|S2.16]]; [[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]). The REM-deprived cat shows irritability, poor concentration, hallucinations and death ([[COGS 17 Lecture 08 Slides.pdf#page=16|S2.16]]). The system also tries to enter REM more and more frequently, and when allowed to sleep it shows **REM rebound**: REM periods lengthen ([[COGS 17 Lecture 08 Slides.pdf#page=16|S2.16]]; [[COGS 17 Lecture 08 Notes.pdf#page=1|S1.1]]).

> [!warning] Common confusion
> Two different rebounds. After general sleep deprivation, you show more slow wave sleep and REM. After REM deprivation specifically, the rebound is longer REM periods. ([[COGS 17 Lecture 08 Slides.pdf#page=14|S2.14]]; [[COGS 17 Lecture 08 Slides.pdf#page=16|S2.16]])

## Functions of sleep and REM

The functions of sleep and REM are controversial ([[COGS 17 Lecture 08 Slides.pdf#page=17|S2.17]]).

- **Restorative.** Sleep is restorative: the body engages in critical metabolic processes, processes waste, and so on. The puzzle is why some animals (e.g. prey) sleep only a few hours while others (e.g. predators) need so much more ([[COGS 17 Lecture 08 Slides.pdf#page=17|S2.17]]).
- **Cognitive and psychological.** REM-deprived subjects have poorer memory for the previous day's learning, and dreams may help resolve psychological conflicts ([[COGS 17 Lecture 08 Slides.pdf#page=18|S2.18]]).
- **Temperature regulation.** The brain operates within a very narrow range of temperatures. It cools down during slow wave sleep, and REM warms it. This may be why the Hypothalamus triggers the PGO wave ([[COGS 17 Lecture 08 Slides.pdf#page=19|S2.19]]).

## Neural control of the sleep cycle

The stages are controlled by an interaction of different types and sources of neural activity ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]). Hypothalamus nuclei are critical in initiating and regulating sleep ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 08 Slides.pdf#page=20|S2.20]]).

| Structure | Transmitter | Role |
| --- | --- | --- |
| VLPOA (Ventro-Lateral Pre-Optic Area), Hypothalamus | GABA | Inhibits the Brainstem and, via the Basal Forebrain, the Cortex ([[COGS 17 Lecture 08 Notes.pdf#page=2\|S1.2]]; [[COGS 17 Lecture 08 Slides.pdf#page=22\|S2.22]]) |
| Tubero-Mammillary Body, Hypothalamus | H1 (Histamine), excitatory | Released after periods of slow wave sleep ([[COGS 17 Lecture 08 Notes.pdf#page=2\|S1.2]]; [[COGS 17 Lecture 08 Slides.pdf#page=22\|S2.22]]) |
| Pons, via the PGO Wave | ACh | Arouses (desynchronizes) visual and other sensory/motor pathways ([[COGS 17 Lecture 08 Notes.pdf#page=2\|S1.2]]; [[COGS 17 Lecture 08 Slides.pdf#page=22\|S2.22]]) |
| Raphe Nuclei, medial Pons | 5HT (Serotonin) | Damage means no sleep ([[COGS 17 Lecture 08 Notes.pdf#page=2\|S1.2]]; [[COGS 17 Lecture 08 Slides.pdf#page=22\|S2.22]]) |

### The PGO wave starts REM

The **PGO wave** is a sequence of activation that initiates REM: Pons, then the Lateral Geniculate of the Thalamus, then the Occipital (visual) Cortex ([[COGS 17 Lecture 08 Slides.pdf#page=21|S2.21]]; [[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]).

```mermaid
flowchart LR
    P["PONS"] --> G["Lateral Geniculate of THALAMUS"] --> O["OCCIPITAL (Visual) Cortex"]
```

([[COGS 17 Lecture 08 Slides.pdf#page=21|S2.21]])

ACh builds up just before REM, holds steady during it, and then drops radically as REM ends. This arousal enters through the posterior cortex, whereas Basal Forebrain arousal enters through the anterior cortex ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]). The Tubero-Mammillary release of histamine after slow wave sleep indirectly enables the Pons to start releasing ACh and initiate the PGO wave. This may be based on the Pre-Optic Hypothalamus's assessment of a fall in brain temperature; the notes mark this with question marks ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]).

### Serotonin switches REM off

Serotonin from the Raphe Nuclei follows a clear pattern ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]):

1. Decreasing 5HT output makes you sleepy, and irritable if you do not sleep.
2. 5HT is very low during sleep and none during REM.
3. The Raphe then produces a sudden, strong burst of 5HT that shuts REM off.
4. 5HT gradually falls, shifting the system back into slow wave sleep.
5. When 5HT is flat, the Pons again initiates the PGO wave via ACh.

> [!figure] Line graph: release of GABA, histamine, ACh and serotonin across the stages of sleep
> Four curves are plotted against stage of sleep (Awake, Slow Wave, REM, Slow Wave, REM, Slow Wave). GABA (VLPOA) rises through slow wave sleep and falls at REM onset. H1 (histamine) has a brief spike at each REM onset that decays. ACh (PGO wave) is a high plateau only during REM. 5HT (Raphe) starts high awake, falls to near zero through sleep, and shows a sharp burst at the end of each REM period. No numeric values are printed. ([[COGS 17 Lecture 08 Slides.pdf#page=22|S2.22]])

## Biological rhythms

The sleep and arousal systems above are regulated by biological rhythms, produced by an interaction between the SCN and the Pineal Gland ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]).

### The SCN: the circadian clock

The **Suprachiasmatic Nucleus (SCN)** of the Hypothalamus, just anterior to the Optic Chiasm, is the circadian clock ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 08 Slides.pdf#page=23|S2.23]]). It keeps a free-running rhythm of activity and rest of about 24 +/- 1 hours in humans and other land animals ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 08 Slides.pdf#page=23|S2.23]]).

- The rhythm is very robust. It persists even if the animal is blinded, deprived of food, water or oxygen, anesthetized or brain damaged, and even in isolated cells in tissue culture ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 08 Slides.pdf#page=23|S2.23]]).
- It is genetic. Replace the SCN of an adult hamster with fetal SCN cells from a 20-hour-cycle strain, and the hamster adopts a 20-hour cycle ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 08 Slides.pdf#page=23|S2.23]]).
- It releases hormones into the bloodstream and projects to other hypothalamic nuclei, the brainstem and the pituitary glands ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]).

> [!figure] Actogram: sleep and wake across 45 days, with and without day/night cues
> Each row is one day (days 1 to 45 down the side), with the time of day across the bottom (midnight, noon, midnight, noon, midnight); black bars mark when the subject is asleep and grey bars when awake. In days 1 to about 10 and again from about day 35, the subject is entrained to the 24-hour day and sleep starts at the same time each day. In between, with no environmental cues, the sleep bars shift later each day: the rhythm is about 24 hours but drifts. ([[COGS 17 Lecture 08 Slides.pdf#page=24|S2.24]])

The drift is the reason a second system is needed. The flexibility lets a creature adapt to seasonal changes, but in addition to the SCN clock there must be a way to link it to the time of day. That link is the **Zeitgeber** ("Time Giver"), the Pineal Gland and its interaction with the SCN ([[COGS 17 Lecture 08 Slides.pdf#page=24|S2.24]]; [[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]).

### The Pineal Gland and melatonin

The Pineal Gland sits just superior to the midbrain and posterior to the Thalamus ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]). It is called "The Third Eye": in some lizards and birds the Pineal Gland, or specialized visual receptors connected to it, is a third eye. It is not exposed to the outside in humans, but it serves much the same function ([[COGS 17 Lecture 08 Slides.pdf#page=25|S2.25]]).

The Pineal Gland shows a daily cycle of producing the hormone **melatonin**, which promotes sleepiness ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 08 Slides.pdf#page=26|S2.26]]). The SCN has receptor sites for melatonin, so when the Pineal increases melatonin output at the end of the day, it helps regulate the cycle ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]; [[COGS 17 Lecture 08 Slides.pdf#page=27|S2.27]]).

### Light resets the clock: the retino-hypothalamic path

Specialized receptors in the retina, which are not rods or cones but ancient ganglion cells containing the photopigment **melanopsin**, react to ambient light levels. Their axons go not to the LGN but to the SCN, through a collateral of the optic nerve ([[COGS 17 Lecture 08 Slides.pdf#page=27|S2.27]]; [[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]).

```mermaid
flowchart TD
    R["Retina: specialized ganglion cells<br/>(photopigment Melanopsin)"] -->|"axons, not to LGN"| SCN["SCN of Hypothalamus"]
    SCN -->|"informs"| PG["Pineal Gland"]
    PG -->|"releases Melatonin, inhibiting"| SCN
```

([[COGS 17 Lecture 08 Slides.pdf#page=27|S2.27]])

The effect is that daylight decreases, and nightfall increases, the Pineal's release of melatonin. First light of the day reaches the SCN through the retino-hypothalamic path and produces inhibitory output to the Pineal; melatonin production falls, which allows wakefulness ([[COGS 17 Lecture 08 Slides.pdf#page=27|S2.27]]; [[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]).

The clock can be reset by exposure to bright light, strenuous exercise, and seasonal or travel-based changes ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]).

> [!example] Worked example: melatonin for jet lag
> Fly east and take melatonin about 1 hour before bed. It promotes the Pineal's production of melatonin and resets the "clock". Melatonin can also be taken as a sleep aid a few hours before bed. ([[COGS 17 Lecture 08 Slides.pdf#page=27|S2.27]]; [[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]])

Seasonal Affective Disorder (SAD) involves less light in winter, and some people over-produce melatonin; light therapy can help ([[COGS 17 Lecture 08 Notes.pdf#page=2|S1.2]]).

## Know for the exam

- [ ] Name the four arousal structures (Reticular Formation, Locus Coeruleus, Basal Forebrain, Lateral Hypothalamus) with the transmitter each releases (ACh and Glutamate, NE, ACh and GABA, Orexin). ([[COGS 17 Lecture 08 Slides.pdf#page=3|S2.3]])
- [ ] Explain step by step how adenosine promotes sleep and how caffeine blocks it. ([[COGS 17 Lecture 08 Slides.pdf#page=8|S2.8]])
- [ ] Give each EEG state's wave type and frequency, and say whether it is synchronized or desynchronized. ([[COGS 17 Lecture 08 Slides.pdf#page=11|S2.11]])
- [ ] Explain why REM is called "paradoxical", including atonia. ([[COGS 17 Lecture 08 Slides.pdf#page=15|S2.15]])
- [ ] Describe the roughly 90-minute cycle and how slow wave sleep and REM change over the night. ([[COGS 17 Lecture 08 Slides.pdf#page=14|S2.14]])
- [ ] Describe the effects of sleep deprivation and REM deprivation, and REM rebound. ([[COGS 17 Lecture 08 Slides.pdf#page=16|S2.16]])
- [ ] Lay out the proposed functions of sleep and REM, and the prey/predator puzzle. ([[COGS 17 Lecture 08 Slides.pdf#page=19|S2.19]])
- [ ] Match each of GABA, H1, ACh and 5HT to its source and its role in the sleep cycle, and trace the PGO wave. ([[COGS 17 Lecture 08 Slides.pdf#page=22|S2.22]])
- [ ] Explain how the SCN, Pineal Gland, melatonin and the retino-hypothalamic path make up the Zeitgeber and keep the clock tied to daylight. ([[COGS 17 Lecture 08 Slides.pdf#page=27|S2.27]])
