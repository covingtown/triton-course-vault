# COGS 101A Lecture 19: Signals and functional anatomy of hearing

## What this lecture is about

Sound has three physical dimensions, each tied to something you perceive: amplitude to loudness, frequency to pitch, and complexity to timbre ([[COGS 101A Lecture 19 Slides.pdf#page=4|S4]], [[COGS 101A Lecture 19 Slides.pdf#page=11|S11]]). The material here covers how complex sounds are built from simple ones, what range of sounds humans can hear, and how the outer, middle and inner ear carry air-pressure waves toward the cochlea, where they are turned into neural signals ([[COGS 101A Lecture 19 Slides.pdf#page=18|S18]], [[COGS 101A Lecture 19 Slides.pdf#page=20|S20]], [[COGS 101A Lecture 19 Slides.pdf#page=27|S27]]).

## Building complex tones

Pure tones are rare in the environment. Most tones you hear are complex ([[COGS 101A Lecture 19 Slides.pdf#page=5|S5]]).

> [!definition]
> **Additive synthesis** builds a complex tone from a periodic (repeating) pure tone, the fundamental frequency, by adding more harmonics. The fundamental is also the first harmonic; every added harmonic is a whole-number multiple of it ([[COGS 101A Lecture 19 Slides.pdf#page=5|S5]]).

In the worked build, the first pure tone is 200 Hz, the second harmonic is 2 x 200 Hz, and the third and fourth are 3 x 200 Hz and 4 x 200 Hz. The complex tone is the additive waveform of all of them, and it repeats at 200 Hz ([[COGS 101A Lecture 19 Slides.pdf#page=6|S6]]).

> [!example] Worked example
> Start with a fundamental of 300 Hz. The fundamental is the 1st harmonic, so the 3rd harmonic is 3 x 300 Hz = 900 Hz ([[COGS 101A Lecture 19 Slides.pdf#page=10|S10]]).

Aperiodic sound does not repeat. Examples are a door slamming, a sneeze and speech sounds ([[COGS 101A Lecture 19 Slides.pdf#page=5|S5]]). This building process is an illustration only: complex tones in nature are not made purely of harmonics, are usually not periodic, and contain inharmonic overtones ([[COGS 101A Lecture 19 Slides.pdf#page=5|S5]]).

### Fourier analysis runs the process in reverse

Any complex wave can be decomposed into a series of sine waves by a **Fourier analysis** ([[COGS 101A Lecture 19 Slides.pdf#page=7|S7]]). The figure shows a complex waveform (the sum 1+2+3+4) above its four components. Its frequency spectrum has four lines, at the same frequencies as the four sine waves, one per component ([[COGS 101A Lecture 19 Slides.pdf#page=7|S7]]).

Fourier analysis also applies to continuous speech. The figure plots frequency (Hz) against time for the word "Had", with dark bands labeled F1, F2 and F3 ([[COGS 101A Lecture 19 Slides.pdf#page=8|S8]]). Not explained in lecture.

## Perceiving the sound stimulus

| Physical dimension | Perceptual quality |
| --- | --- |
| Amplitude: sound pressure level | Loudness (for a given frequency) ([[COGS 101A Lecture 19 Slides.pdf#page=11\|S11]]) |
| Frequency: cycles per second in which the sound pressure repeats | Pitch ([[COGS 101A Lecture 19 Slides.pdf#page=11\|S11]]) |
| Complexity | Timbre ([[COGS 101A Lecture 19 Slides.pdf#page=11\|S11]]) |

Higher physical frequency means higher perceived tone height, or pitch ([[COGS 101A Lecture 19 Slides.pdf#page=17|S17]]). Don't mix up the two columns: frequency is the physical property, and pitch is what you experience.

> [!warning] Common confusion
> When asked which physical property is most related to tone height, the answer is frequency, not "pitch" ([[COGS 101A Lecture 19 Slides.pdf#page=17|S17]]). Pitch is the perceptual side.

### Timbre

Timbre includes all the perceptual aspects of a sound besides loudness, pitch and duration. It is closely related to the harmonics, attack and decay of a tone ([[COGS 101A Lecture 19 Slides.pdf#page=11|S11]]).

- **Attack** is the build-up of sound intensity before the onset of the tone ([[COGS 101A Lecture 19 Slides.pdf#page=12|S12]]).
- **Decay** is the decrease as the tone fades ([[COGS 101A Lecture 19 Slides.pdf#page=12|S12]]).

The figure pairs the waveform of the first four notes of a Bach fugue, attack and decay marked, with the same four notes played backwards below it ([[COGS 101A Lecture 19 Slides.pdf#page=12|S12]]). Timbre is affected by this time course ([[COGS 101A Lecture 19 Slides.pdf#page=12|S12]]).

### The effect of the missing fundamental

Losing a harmonic, even the fundamental frequency, leaves the perceived periodicity pitch unchanged. This is the **effect of the missing fundamental** ([[COGS 101A Lecture 19 Slides.pdf#page=14|S14]]). The fundamental frequency itself also remains the same ([[COGS 101A Lecture 19 Slides.pdf#page=14|S14]]). The spacing of the harmonics and the repetition rate of the waveform carry the pitch information related to the fundamental ([[COGS 101A Lecture 19 Slides.pdf#page=14|S14]]).

The figure compares the waveform 1+2+3+4 with the waveform 2+3+4. In the second, the line at the lowest frequency is missing from the spectrum, yet the two waveforms repeat at the same rate ([[COGS 101A Lecture 19 Slides.pdf#page=14|S14]]). A second figure compares a pure tone, a 10-harmonic complex and harmonics 4 to 10 ([[COGS 101A Lecture 19 Slides.pdf#page=15|S15]]); not explained in lecture beyond the main points above.

## What we hear

The human hearing range is approximately 20 to 20,000 Hz ([[COGS 101A Lecture 19 Slides.pdf#page=18|S18]]).

- **Audibility curve:** the threshold of hearing in relation to frequency. Humans are most sensitive from approximately 2,000 to 4,000 Hz ([[COGS 101A Lecture 19 Slides.pdf#page=18|S18]]).
- **Auditory response area:** the region between the audibility curve and the threshold of feeling. It shows the range of response for human audition ([[COGS 101A Lecture 19 Slides.pdf#page=18|S18]]).

The graph plots dB (SPL) against frequency (Hz), with the audibility curve at the bottom, the threshold of feeling at the top, and a region marked "conversational speech" in between ([[COGS 101A Lecture 19 Slides.pdf#page=18|S18]]).

### Equal loudness curves

Equal loudness curves are found with a standard 1,000 Hz tone ([[COGS 101A Lecture 19 Slides.pdf#page=19|S19]]). Two initial levels are used, 40 or 80 dB, and participants match the perceived loudness of all other frequencies to the 1,000 Hz standard, first at 40 dB and then at 80 dB ([[COGS 101A Lecture 19 Slides.pdf#page=19|S19]]).

- A 100 Hz tone needs to be played at 60 dB to sound as loud as a 1000 Hz tone played at 40 dB ([[COGS 101A Lecture 19 Slides.pdf#page=19|S19]]).
- Many frequencies are perceived as equally loud at 80 dB ([[COGS 101A Lecture 19 Slides.pdf#page=19|S19]]).
- At high (12 kHz) and low (20 Hz) frequencies, amplitude must be higher to be perceived as the same loudness ([[COGS 101A Lecture 19 Slides.pdf#page=19|S19]]).

## Ear anatomy: three sections

The ear has an outer, a middle and an inner section. The outer ear includes the pinna and auditory canal. The middle ear holds the malleus, incus and stapes. The inner ear includes the cochlea and the semicircular canals, and the auditory nerve leaves from it ([[COGS 101A Lecture 19 Slides.pdf#page=20|S20]]).

### Outer ear

- The **pinna** helps with sound location and some amplification ([[COGS 101A Lecture 19 Slides.pdf#page=21|S21]]).
- The **auditory canal** is a tube-like structure 3 cm long. It and earwax protect the **tympanic membrane** (eardrum) at the end of the canal ([[COGS 101A Lecture 19 Slides.pdf#page=21|S21]]).
- Sound waves reflect from the closed end of the canal and create **resonance**. The resonant frequency of the canal (the most reinforced) amplifies between 1,000 and 5,000 Hz, which is important for understanding voices ([[COGS 101A Lecture 19 Slides.pdf#page=21|S21]]).

The tympanic membrane responds to pressure waves in the air. Air pressure is present on both sides of it and is equalized internally via the Eustachian tube. Motion of the eardrum drives the **ossicles** of the middle ear ([[COGS 101A Lecture 19 Slides.pdf#page=22|S22]]).

### Middle ear

The middle ear is a two cubic centimeter cavity separating the inner ear from the outer ear. It contains three ossicles ([[COGS 101A Lecture 19 Slides.pdf#page=23|S23]]):

1. **Malleus:** moves due to the vibration of the tympanic membrane.
2. **Incus:** transmits the vibrations of the malleus.
3. **Stapes:** transmits the vibrations of the incus to the inner ear via the oval window of the cochlea ([[COGS 101A Lecture 19 Slides.pdf#page=23|S23]]).

#### Why the ossicles are needed

The outer and middle ear are filled with air. The inner ear is filled with fluid that is much denser than air ([[COGS 101A Lecture 19 Slides.pdf#page=25|S25]]). Pressure changes in air transmit poorly into the denser medium: less than 1% of the vibrations can transmit directly ([[COGS 101A Lecture 19 Slides.pdf#page=25|S25]]). The ossicles amplify the vibration for better transmission to the fluid, by up to a factor of 50 ([[COGS 101A Lecture 19 Slides.pdf#page=25|S25]]).

#### The acoustic reflex

The middle ear muscles, the tensor tympani and the stapedius, can dampen the ossicles' vibrations to protect the inner ear from potentially damaging stimuli. They tense to keep the stapes from transmitting all of the pressure wave ([[COGS 101A Lecture 19 Slides.pdf#page=26|S26]]). This **acoustic reflex** (also called the stapedius reflex) can reduce transmission of loud sounds by about 20 dB. It is triggered by loud noises and by internal sounds like talking and chewing ([[COGS 101A Lecture 19 Slides.pdf#page=26|S26]]).

> [!warning] Common confusion
> The stapes, not the tympanic membrane or the malleus, pushes against the oval window and so is the ossicle closest to the inner ear. The acoustic reflex can reduce the intensity of the pressure wave it transmits ([[COGS 101A Lecture 19 Slides.pdf#page=30|S30]]).

### Inner ear

The main structure is the **cochlea**, a fluid-filled, snail-shaped structure 35 mm long that the stapes sets into vibration. Sound waves are **transduced** into neural signals within the cochlea, and the signals leave it via the auditory nerve ([[COGS 101A Lecture 19 Slides.pdf#page=27|S27]]).

Structure of the cochlea ([[COGS 101A Lecture 19 Slides.pdf#page=28|S28]]):

- It is a hard, bony structure.
- The **cochlear partition** divides it into the scala vestibuli (above, with the oval window) and the scala tympani (below, with the round window) ([[COGS 101A Lecture 19 Slides.pdf#page=28|S28]]).
- The partition extends from the **base** (stapes end) to the **apex** (top end) ([[COGS 101A Lecture 19 Slides.pdf#page=28|S28]]).
- The **organ of Corti** is contained within the cochlear partition, in the scala media ([[COGS 101A Lecture 19 Slides.pdf#page=28|S28]]).

### The path of the signal

Air-pressure wave, then pinna and auditory canal, then tympanic membrane ([[COGS 101A Lecture 19 Slides.pdf#page=21|S21]], [[COGS 101A Lecture 19 Slides.pdf#page=22|S22]]), then malleus, incus and stapes ([[COGS 101A Lecture 19 Slides.pdf#page=23|S23]]), then the oval window of the cochlea ([[COGS 101A Lecture 19 Slides.pdf#page=23|S23]]), then transduction in the cochlea and out via the auditory nerve ([[COGS 101A Lecture 19 Slides.pdf#page=27|S27]]).

## Know for the exam

- [ ] Build a complex tone by additive synthesis and compute a given harmonic of a fundamental ([[COGS 101A Lecture 19 Slides.pdf#page=5|S5]], [[COGS 101A Lecture 19 Slides.pdf#page=10|S10]]).
- [ ] State what Fourier analysis does ([[COGS 101A Lecture 19 Slides.pdf#page=7|S7]]).
- [ ] Pair each physical dimension of sound with its perceptual quality ([[COGS 101A Lecture 19 Slides.pdf#page=11|S11]], [[COGS 101A Lecture 19 Slides.pdf#page=17|S17]]).
- [ ] Define attack, decay and the effect of the missing fundamental ([[COGS 101A Lecture 19 Slides.pdf#page=12|S12]], [[COGS 101A Lecture 19 Slides.pdf#page=14|S14]]).
- [ ] Describe the audibility curve, the auditory response area and equal loudness curves, with the 20 to 20,000 Hz range and 2,000 to 4,000 Hz peak sensitivity ([[COGS 101A Lecture 19 Slides.pdf#page=18|S18]], [[COGS 101A Lecture 19 Slides.pdf#page=19|S19]]).
- [ ] Name the parts of the outer, middle and inner ear and the path of the signal through them ([[COGS 101A Lecture 19 Slides.pdf#page=20|S20]], [[COGS 101A Lecture 19 Slides.pdf#page=21|S21]], [[COGS 101A Lecture 19 Slides.pdf#page=23|S23]], [[COGS 101A Lecture 19 Slides.pdf#page=27|S27]]).
- [ ] Explain why the ossicles are needed and what the acoustic reflex does ([[COGS 101A Lecture 19 Slides.pdf#page=25|S25]], [[COGS 101A Lecture 19 Slides.pdf#page=26|S26]]).
- [ ] Describe the structure of the cochlea ([[COGS 101A Lecture 19 Slides.pdf#page=28|S28]]).
