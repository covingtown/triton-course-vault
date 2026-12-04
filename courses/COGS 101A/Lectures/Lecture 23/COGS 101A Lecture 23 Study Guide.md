# COGS 101A Lecture 23: Scene analysis and auditory localization

## What this lecture is about

Sounds from many sources arrive mixed together, so the auditory system has to separate them and keep each one coherent over time ([[COGS 101A Lecture 23 Slides.pdf#page=4|S4]]). It also has to work out where each sound is coming from, because location is not given directly by the receptors ([[COGS 101A Lecture 23 Slides.pdf#page=14|S14]]). This guide covers the grouping heuristics for scene analysis, the binaural and monaural cues for localization, and two proposals for how the brain represents sound location ([[COGS 101A Lecture 23 Slides.pdf#page=6|S6]], [[COGS 101A Lecture 23 Slides.pdf#page=15|S15]], [[COGS 101A Lecture 23 Slides.pdf#page=28|S28]]).

## Auditory scene analysis

> [!definition]
> **Auditory space**: the area surrounding an observer that includes sound signals and locations. **Auditory scene**: the array of all sound sources (and their qualities) in the environment. **Auditory scene analysis**: the way sound sources in the scene are separated into individual perceptions ([[COGS 101A Lecture 23 Slides.pdf#page=4|S4]]).

Scene analysis does not happen at the cochlea, because simultaneous sounds are together in the pattern of vibrations on the basilar membrane ([[COGS 101A Lecture 23 Slides.pdf#page=4|S4]]).

There are two challenges ([[COGS 101A Lecture 23 Slides.pdf#page=5|S5]]):

- **Simultaneous grouping**: when multiple sources are active at once, how are they separated? Example: how the singer is separated from the guitar. ([[COGS 101A Lecture 23 Slides.pdf#page=5|S5]])
- **Sequential grouping**: as sounds follow each other in time, how do they stay perceived as belonging together? Example: how the melody produced by a keyboard stays grouped. ([[COGS 101A Lecture 23 Slides.pdf#page=5|S5]])

### Heuristics for simultaneous grouping

These principles (heuristics) separate distinct sources ([[COGS 101A Lecture 23 Slides.pdf#page=6|S6]]):

1. **Location**: a single source tends to be at one location and to move continuously. ([[COGS 101A Lecture 23 Slides.pdf#page=6|S6]])
2. **Onset synchrony**: sounds that start together belong together; sounds that start at different times likely come from different sources. ([[COGS 101A Lecture 23 Slides.pdf#page=6|S6]])
3. **Timbre and pitch**: sounds with the same pitch or timbre are grouped with the same source (flute trills with the flute, trumpet blares with the trumpet). ([[COGS 101A Lecture 23 Slides.pdf#page=6|S6]])
4. **Harmonicity**: a harmonic series (fundamental plus harmonics) is inferred to come from a single source. ([[COGS 101A Lecture 23 Slides.pdf#page=6|S6]])

### Heuristics for sequential grouping

These keep a source together over time ([[COGS 101A Lecture 23 Slides.pdf#page=7|S7]]):

1. **Similarity of pitch**: consecutive sounds of similar pitch are grouped as a single source. ([[COGS 101A Lecture 23 Slides.pdf#page=7|S7]])
2. **Proximity in time**: sounds in rapid succession usually come from the same source. ([[COGS 101A Lecture 23 Slides.pdf#page=7|S7]])
3. **Auditory continuity**: sounds that stay constant or change smoothly are usually from the same source. ([[COGS 101A Lecture 23 Slides.pdf#page=7|S7]])
4. **Effect of experience**: top-down knowledge forms expectations. In music, melody schemas are used to identify tunes or songs. ([[COGS 101A Lecture 23 Slides.pdf#page=7|S7]])

Such grouping allows **auditory stream segregation**, based on attributing different pitch and timing to multiple sources ([[COGS 101A Lecture 23 Slides.pdf#page=7|S7]]).

The stream segregation demonstration plots two sets of tones, high (H1, H2, H3) and low (L1, L2, L3), in a slow version and a fast version. In the fast version the high tones and the low tones form two separate zigzag lines. The demonstration is labelled "based on pitch and proximity in time" but gives no further explanation of what listeners hear ([[COGS 101A Lecture 23 Slides.pdf#page=8|S8]]).

> [!example] Worked example
> Auditory continuity (Warren et al., 1972): tones were presented and interrupted by gaps of silence or noise. With silent gaps, listeners perceived that the sound pauses during the gaps. With noise filling the gaps, listeners perceived that the sound continued behind the noise. The effect begins as the noise gets louder ([[COGS 101A Lecture 23 Slides.pdf#page=11|S11]], [[COGS 101A Lecture 23 Slides.pdf#page=12|S12]]).

## Auditory localization

Auditory space surrounds an observer and exists wherever there are sound sources. Sounds are localized along three dimensions ([[COGS 101A Lecture 23 Slides.pdf#page=13|S13]]):

- **Azimuth**: position left to right.
- **Elevation**: position up and down.
- **Distance** from the observer.

Location cues are not contained in the receptor cells, as they are on the retina, so the location of a sound must be calculated ([[COGS 101A Lecture 23 Slides.pdf#page=14|S14]]).

| Cue type | Cue | Notes |
| --- | --- | --- |
| Binaural (both ears) | Interaural time difference (ITD) | [[COGS 101A Lecture 23 Slides.pdf#page=15\|S15]] |
| Binaural (both ears) | Interaural level difference (ILD) | [[COGS 101A Lecture 23 Slides.pdf#page=15\|S15]] |
| Monaural (one ear) | Spectral cues and the head-related transfer function (HRTF) | [[COGS 101A Lecture 23 Slides.pdf#page=15\|S15]] |

### Interaural time difference (ITD)

Binaural cues are location cues based on comparing the signals received by the left and right ears. ITD is the difference between the times at which a sound reaches the two ears ([[COGS 101A Lecture 23 Slides.pdf#page=16|S16]]).

- When the distance to each ear is the same (point A), there is no time difference. When the source is to the side (point B), the times differ ([[COGS 101A Lecture 23 Slides.pdf#page=16|S16]]).
- ITD is better for low-frequency tones (below 800 Hz) and may use temporal coding (phase locking) in the cochlea ([[COGS 101A Lecture 23 Slides.pdf#page=16|S16]]).
- It is considered the dominant binaural cue because most environmental sounds have low-frequency components ([[COGS 101A Lecture 23 Slides.pdf#page=16|S16]]).

### Interaural level difference (ILD)

ILD is the difference in sound pressure level reaching the two ears ([[COGS 101A Lecture 23 Slides.pdf#page=17|S17]]).

- For high-frequency sounds, intensity is reduced at the far ear: the head casts an acoustic shadow, blocking (reflecting) and absorbing some of the high-frequency pressure wave ([[COGS 101A Lecture 23 Slides.pdf#page=17|S17]]).
- This does not occur for low-frequency sounds. ILD works best above 800 Hz ([[COGS 101A Lecture 23 Slides.pdf#page=17|S17]]).
- ILD is largest at locations farther to the side. In the graph, ILD (in dB) rises with frequency, and the curve for a source at 90 degrees is above the curve for 45 degrees, which is above the curve for 10 degrees ([[COGS 101A Lecture 23 Slides.pdf#page=18|S18]]).

> [!warning] Common confusion
> ITD works best below 800 Hz and ILD works best above 800 Hz. Both are binaural cues ([[COGS 101A Lecture 23 Slides.pdf#page=16|S16]], [[COGS 101A Lecture 23 Slides.pdf#page=17|S17]]).

### Limits of ITD and ILD: the cone of confusion

ILD and ITD are useful for judging locations along most of the azimuth plane but are not effective for detecting differences in elevation ([[COGS 101A Lecture 23 Slides.pdf#page=19|S19]]).

- For points A and B in the diagram, the level and time differences at the two ears are zero. Points C and D show a similar ambiguity ([[COGS 101A Lecture 23 Slides.pdf#page=19|S19]]).
- Such points lie on a **cone of confusion**: you can tell the difference between most cones, but not where you are on a single cone. Multiple (infinite) cones of confusion are possible ([[COGS 101A Lecture 23 Slides.pdf#page=19|S19]]).
- An additional cue is necessary for reliable elevation judgments ([[COGS 101A Lecture 23 Slides.pdf#page=19|S19]]).

### Monaural cues: spectral cues and the HRTF

The pinna and head affect the intensities of frequencies. This is the **head-related transfer function (HRTF)**, and it is unique to each head ([[COGS 101A Lecture 23 Slides.pdf#page=20|S20]]). Measurements are made by placing small microphones in the ears and comparing the intensities of frequencies with those at the sound source. It is a **spectral cue** because the location information comes from the spectrum of frequencies ([[COGS 101A Lecture 23 Slides.pdf#page=20|S20]]).

**Hoffman et al. (1998)** tested spectral cues ([[COGS 101A Lecture 23 Slides.pdf#page=21|S21]], [[COGS 101A Lecture 23 Slides.pdf#page=22|S22]], [[COGS 101A Lecture 23 Slides.pdf#page=23|S23]]):

1. Listeners' accuracy was measured while locating sounds that differed in elevation.
2. They were fitted with an ear mold that changed the shape of the pinna. ([[COGS 101A Lecture 23 Slides.pdf#page=21|S21]])
3. Right after the molds were inserted, performance was poor for elevation but unaffected for azimuth. ([[COGS 101A Lecture 23 Slides.pdf#page=22|S22]])
4. After 19 days, elevation performance was close to the original.
5. Once the molds were removed, performance remained high.

One suggestion is that there are two different sets of neurons, one for each set of spectral cues (new and old). This is an example of experience-dependent plasticity ([[COGS 101A Lecture 23 Slides.pdf#page=23|S23]]).

### Why we localize best in front

- ITD and ILD azimuth cues are most effective to the side, but they are hard to tell apart on a cone of confusion ([[COGS 101A Lecture 23 Slides.pdf#page=26|S26]]).
- Perception is an active process: no single observation is used. We orient to make ITD and ILD zero in front of us ([[COGS 101A Lecture 23 Slides.pdf#page=26|S26]]).
- Spectral cues (HRTF) are always used, expectations (top-down information) help, and visual cues become important when the object is in front of us ([[COGS 101A Lecture 23 Slides.pdf#page=26|S26]]).

### Summary of the cues

Binaural cues give azimuth: ITD is useful for low frequencies, ILD for high frequencies. Monaural spectral cues (HRTF) give elevation. The cues work together effectively but are used for orienting; in real use we move our heads and take many "auditory samples" with all the cues ([[COGS 101A Lecture 23 Slides.pdf#page=27|S27]]).

## Representing auditory space in the brain

Two approaches have been proposed, using ITD as the model ([[COGS 101A Lecture 23 Slides.pdf#page=28|S28]]):

| Approach | Neurons respond to | How location is read out | Code |
| --- | --- | --- | --- |
| Narrowly tuned ITD neurons | Specific time differences only | One neuron gives a location | Specificity coding (or sparse, if more than one neuron) [[COGS 101A Lecture 23 Slides.pdf#page=28\|S28]] |
| Broadly tuned ITD neurons | A broad range of time differences | Location is calculated from a range of neural responses | Distributed coding [[COGS 101A Lecture 23 Slides.pdf#page=28\|S28]] |

### Narrowly tuned neurons: the Jeffress coincidence model

1. The neurons receive signals from both ears ([[COGS 101A Lecture 23 Slides.pdf#page=29|S29]]).
2. Coincidence detectors fire only when signals arrive from both ears simultaneously ([[COGS 101A Lecture 23 Slides.pdf#page=29|S29]]).
3. If a signal reaches both ears at the same time, the ITD is zero (neuron 5 in the diagram) ([[COGS 101A Lecture 23 Slides.pdf#page=29|S29]]).
4. If a signal arrives at the right ear earlier, it travels farther along the cells and meets the left signal at a different location (neuron 3) ([[COGS 101A Lecture 23 Slides.pdf#page=29|S29]]).

These are called **ITD detectors** ([[COGS 101A Lecture 23 Slides.pdf#page=29|S29]]).

Support: neurons in the inferior colliculus and superior olivary nucleus respond to a narrow range of ITDs. Single-cell recordings in the barn owl show a response to ITD from left and right, which looks similar to a specificity code. The graph shows six curves, each peaking at a different ITD ([[COGS 101A Lecture 23 Slides.pdf#page=32|S32]]).

### Broadly tuned neurons

- Recordings of neurons in gerbils' superior olivary nucleus show a much less specific tuning curve ([[COGS 101A Lecture 23 Slides.pdf#page=33|S33]]).
- Further up, in auditory cortex, neurons in the left hemisphere respond best to sound from the right, and vice versa ([[COGS 101A Lecture 23 Slides.pdf#page=33|S33]]).
- Location is indicated by the ratio of responding of two types of ITD neurons, left sensitive and right sensitive. This is a distributed coding system, similar to a population code ([[COGS 101A Lecture 23 Slides.pdf#page=33|S33]]).
- Mammals and birds may use different encoding schemes, but it is an oversimplification to say they are completely different ([[COGS 101A Lecture 23 Slides.pdf#page=33|S33]]).

## Know for the exam

- [ ] Define auditory space, auditory scene and auditory scene analysis, and explain why scene analysis does not happen at the cochlea ([[COGS 101A Lecture 23 Slides.pdf#page=4|S4]]).
- [ ] Contrast simultaneous and sequential grouping, and list the heuristics for each ([[COGS 101A Lecture 23 Slides.pdf#page=5|S5]], [[COGS 101A Lecture 23 Slides.pdf#page=6|S6]], [[COGS 101A Lecture 23 Slides.pdf#page=7|S7]]).
- [ ] Describe the Warren et al. (1972) auditory continuity experiment ([[COGS 101A Lecture 23 Slides.pdf#page=11|S11]], [[COGS 101A Lecture 23 Slides.pdf#page=12|S12]]).
- [ ] Name the three dimensions of auditory localization ([[COGS 101A Lecture 23 Slides.pdf#page=13|S13]]).
- [ ] Explain ITD and ILD, which frequencies each suits, and why ([[COGS 101A Lecture 23 Slides.pdf#page=16|S16]], [[COGS 101A Lecture 23 Slides.pdf#page=17|S17]]).
- [ ] Explain the cone of confusion and why a further cue is needed for elevation ([[COGS 101A Lecture 23 Slides.pdf#page=19|S19]]).
- [ ] Explain the HRTF as a spectral cue and the Hoffman et al. (1998) ear-mold result ([[COGS 101A Lecture 23 Slides.pdf#page=20|S20]], [[COGS 101A Lecture 23 Slides.pdf#page=22|S22]], [[COGS 101A Lecture 23 Slides.pdf#page=23|S23]]).
- [ ] Explain why localization is best in front of us ([[COGS 101A Lecture 23 Slides.pdf#page=26|S26]]).
- [ ] Contrast narrowly tuned (Jeffress, specificity coding) and broadly tuned (distributed coding) ITD neurons, with their evidence ([[COGS 101A Lecture 23 Slides.pdf#page=28|S28]], [[COGS 101A Lecture 23 Slides.pdf#page=29|S29]], [[COGS 101A Lecture 23 Slides.pdf#page=32|S32]], [[COGS 101A Lecture 23 Slides.pdf#page=33|S33]]).
