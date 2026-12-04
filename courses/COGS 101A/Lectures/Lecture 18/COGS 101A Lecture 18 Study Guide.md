# COGS 101A Lecture 18: Sound perception

## What this lecture is about

Sound is studied with the same perceptual-process framework used for vision [[COGS 101A Lecture 18 Slides.pdf#page=15|S15]]. It has a physical definition (pressure changes in a medium) and a perceptual one (the experience of hearing) [[COGS 101A Lecture 18 Slides.pdf#page=16|S16]]. A sound has three main physical dimensions, amplitude, frequency and complexity, each tied to a perceptual dimension: loudness, pitch and timbre [[COGS 101A Lecture 18 Slides.pdf#page=21|S21]]. Motion also gets wrapped up here: the corollary discharge evidence and biological motion [[COGS 101A Lecture 18 Slides.pdf#page=6|S6]] [[COGS 101A Lecture 18 Slides.pdf#page=10|S10]].

## Finishing motion

Corollary discharge theory explains why eye movements don't produce perceived motion: movement perception depends on a motor signal (MS), a corollary discharge signal (CDS, an identical copy of the motor signal) and an image displacement signal (IDS, movement of the image across the retina) [[COGS 101A Lecture 18 Slides.pdf#page=5|S5]]. The brain must register motion when an object crosses the retina while the eye is still, or when the eye tracks an object that stays at the same place on the retina, but not when the eyes move without tracking an object [[COGS 101A Lecture 18 Slides.pdf#page=5|S5]].

Evidence [[COGS 101A Lecture 18 Slides.pdf#page=6|S6]] [[COGS 101A Lecture 18 Slides.pdf#page=7|S7]]:

1. Real-movement neurons in monkeys (dorsal pathway, many locations) respond only when a stimulus moves across the retina, which causes an IDS. If the eye moves across the bar, there is both an IDS and a CDS and no neural activity occurs [[COGS 101A Lecture 18 Slides.pdf#page=6|S6]].
2. Damage (lesions or strokes) to the medial superior temporal (MST) area in humans can lead to perceived movement of a stationary environment when the eyes move, a possible loss of CDS [[COGS 101A Lecture 18 Slides.pdf#page=7|S7]].
3. Losing the ability to see motion through damage in MT is called akinetopsia (motion blindness) [[COGS 101A Lecture 18 Slides.pdf#page=7|S7]].

### Biological motion

> [!definition]
> Biological motion is movement of a person or other living organism [[COGS 101A Lecture 18 Slides.pdf#page=10|S10]].

- A point-light walker stimulus makes biological motion by placing lights in specific places on a person [[COGS 101A Lecture 18 Slides.pdf#page=10|S10]].
- Structure-from-motion takes place with point-light walkers [[COGS 101A Lecture 18 Slides.pdf#page=10|S10]].
- Biological motion is processed by the superior temporal sulcus (STS) and the fusiform gyrus (face area FFA) [[COGS 101A Lecture 18 Slides.pdf#page=10|S10]].

In Grossman et al. (2005), participants viewed point-light stimuli for activities and decided whether the motion was biological or scrambled. Noise was added to the dots so they could only achieve 71% accuracy. Transcranial magnetic stimulation (TMS) over STS decreased the ability to detect biological motion, a temporary lesion that decreased accuracy. TMS over MT had no effect, which helped determine that STS is necessary for biological motion detection [[COGS 101A Lecture 18 Slides.pdf#page=11|S11]].

The summary of the motion lectures: motion can be real, apparent, induced or an after-effect; local detectors (Reichardt detectors, complex cells) don't give the full picture because of the aperture problem, which is resolved later in the dorsal pathway; and microstimulation and selective adaptation give evidence for hierarchical convergence of motion information in MT and MSTd [[COGS 101A Lecture 18 Slides.pdf#page=12|S12]].

## Studying sound

The perceptual process diagram helps separate the steps of auditory detection and recognition, and some similarities with other senses should emerge [[COGS 101A Lecture 18 Slides.pdf#page=15|S15]].

## What sound is

Sound has two definitions [[COGS 101A Lecture 18 Slides.pdf#page=16|S16]]:

1. **Perceptual:** the experience we have when we hear.
2. **Physical:** pressure changes in the air (or other medium).

In air, what matters is the relative density of air molecules. Higher local air pressure is **condensation**; decreased pressure is **rarefaction** [[COGS 101A Lecture 18 Slides.pdf#page=16|S16]]. This is a mechanical process: force applied to local regions of air molecules is transmitted to neighboring regions, and the pattern of pressure changes across a space is a **sound wave** [[COGS 101A Lecture 18 Slides.pdf#page=16|S16]].

A speaker compresses air as the diaphragm moves out and leaves lower-pressure (rarefied) areas when it retracts; this pressure oscillation travels as a sound wave to your ear [[COGS 101A Lecture 18 Slides.pdf#page=19|S19]].

> [!warning] Common confusion
> Sound waves are longitudinal (forward and back), while water waves are transverse (up and down) [[COGS 101A Lecture 18 Slides.pdf#page=18|S18]].

## Three dimensions of sound

| Physical dimension | Perceptual dimension | Figure examples |
| --- | --- | --- |
| Amplitude (intensity) | Loudness [[COGS 101A Lecture 18 Slides.pdf#page=21\|S21]] | Tall waves are loud, small waves soft [[COGS 101A Lecture 18 Slides.pdf#page=21\|S21]] |
| Frequency | Pitch [[COGS 101A Lecture 18 Slides.pdf#page=21\|S21]] | Slow waves are low, fast waves high [[COGS 101A Lecture 18 Slides.pdf#page=21\|S21]] |
| Complexity | Timbre [[COGS 101A Lecture 18 Slides.pdf#page=21\|S21]] | Smooth waves are simple, irregular waves complex [[COGS 101A Lecture 18 Slides.pdf#page=21\|S21]] |

### Pure tones

Sound is studied first as pure tones. A pure tone is characterized by a sine wave, a smooth (single frequency), repetitive oscillation. Pure tones are relatively uncommon in nature but useful for describing basic features of sound and for characterizing speech elements [[COGS 101A Lecture 18 Slides.pdf#page=22|S22]].

### Amplitude and loudness

Amplitude is the difference in pressure (air molecule density) between the high and low peaks of the wave, and its perception is loudness [[COGS 101A Lecture 18 Slides.pdf#page=23|S23]]. The decibel (dB) scale is used as a measure of loudness but is actually a measure of pressure intensity [[COGS 101A Lecture 18 Slides.pdf#page=23|S23]].

$$\text{Number of dB} = 20 \times \text{logarithm}(p/p_o)$$
[[COGS 101A Lecture 18 Slides.pdf#page=24|S24]]

Here $p$ is the sound pressure (amplitude) and $p_o$ is the reference pressure; the same slide writes $\#\text{ of dB SPL} = 20\log_{10}(p/p_0)$ with $p_0 = 20$ micropascals of sound pressure [[COGS 101A Lecture 18 Slides.pdf#page=24|S24]]. The decibel scale relates the physical pressure of the stimulus to the psychological experience of loudness [[COGS 101A Lecture 18 Slides.pdf#page=24|S24]].

| Sound | Relative amplitude | Decibels (dB) |
| --- | --- | --- |
| Barely audible (threshold) | 1 | 0 |
| Leaves rustling | 10 | 20 |
| Quiet residential community | 100 | 40 |
| Average speaking voice | 1,000 | 60 |
| Express subway train | 100,000 | 100 |
| Propeller plane at takeoff | 1,000,000 | 120 |
| Jet engine at takeoff (pain threshold) | 10,000,000 | 140 |

Source: [[COGS 101A Lecture 18 Slides.pdf#page=24|S24]]

**Quietest place on Earth.** The anechoic chamber at Microsoft's Audio Lab measured -20.6 dB (0 dB = human hearing threshold). The theoretical limit is -23 dB, set by Brownian motion of air molecules, and the chamber is used for product testing [[COGS 101A Lecture 18 Slides.pdf#page=27|S27]].

### Frequency and pitch

Frequency is the number of cycles within a given time period, measured in Hertz (Hz), where 1 Hz is one cycle per second [[COGS 101A Lecture 18 Slides.pdf#page=28|S28]]. Perception of pitch is related to frequency, and tone height is the perceptual experience of increasing pitch that happens when frequency is increased [[COGS 101A Lecture 18 Slides.pdf#page=28|S28]].

Hearing ranges differ by animal: elephants down to 14 Hz; dogs about 40 Hz to 60,000 Hz; cats 48 Hz to 85 kHz; porpoise seems to go up to 150 kHz; bats may go up to 200,000 Hz [[COGS 101A Lecture 18 Slides.pdf#page=29|S29]].

## Know for the exam

- [ ] Give the perceptual and physical definitions of sound, and define condensation, rarefaction and sound wave [[COGS 101A Lecture 18 Slides.pdf#page=16|S16]]
- [ ] Contrast longitudinal sound waves with transverse water waves [[COGS 101A Lecture 18 Slides.pdf#page=18|S18]]
- [ ] Match amplitude, frequency and complexity to loudness, pitch and timbre [[COGS 101A Lecture 18 Slides.pdf#page=21|S21]]
- [ ] Describe a pure tone [[COGS 101A Lecture 18 Slides.pdf#page=22|S22]]
- [ ] Use the decibel formula and read the table of environmental sounds [[COGS 101A Lecture 18 Slides.pdf#page=24|S24]]
- [ ] Define frequency, Hertz, pitch and tone height [[COGS 101A Lecture 18 Slides.pdf#page=28|S28]]
- [ ] State the three pieces of evidence for corollary discharge theory and define akinetopsia [[COGS 101A Lecture 18 Slides.pdf#page=6|S6]] [[COGS 101A Lecture 18 Slides.pdf#page=7|S7]]
- [ ] Describe biological motion and the Grossman et al. (2005) result [[COGS 101A Lecture 18 Slides.pdf#page=10|S10]] [[COGS 101A Lecture 18 Slides.pdf#page=11|S11]]
