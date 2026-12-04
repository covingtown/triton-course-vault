# COGS 101A Lecture 11: Feature and color vision

## What this lecture is about

V1 contains feature detectors, and selective adaptation is a psychophysical way to test whether perception matches what those cells do ([[COGS 101A Lecture 11 Slides.pdf#page=3|S3]], [[COGS 101A Lecture 11 Slides.pdf#page=19|S19]]). Color follows: why color matters, color basics (physical and perceptual), and the trichromatic theory of color vision ([[COGS 101A Lecture 11 Slides.pdf#page=3|S3]]), including how mixing changes the wavelengths that reach the eye ([[COGS 101A Lecture 11 Slides.pdf#page=38|S38]]).

## V1 feature detectors (review)

The optic radiation carries axons from the LGN to V1 (primary visual cortex, also called striate cortex) in the occipital lobe. V1 cells have the smallest receptive fields in the visual cortex, and receptive fields get more complex from there. Information across visual fields and eyes is integrated for the first time in V1 ([[COGS 101A Lecture 11 Slides.pdf#page=4|S4]]).

Hubel & Wiesel (1959) used single-cell recording in anesthetized cats while presenting different stimuli, and received the Nobel prize for physiology and medicine in 1982 ([[COGS 101A Lecture 11 Slides.pdf#page=5|S5]]). Retinotopic maps are retained in visual cortex: receptive fields near one another on the retina are near one another in the cortex ([[COGS 101A Lecture 11 Slides.pdf#page=6|S6]]).

Three cell types act as feature detectors ([[COGS 101A Lecture 11 Slides.pdf#page=14|S14]]):

| Cell type | Responds to | Does not respond to |
| --- | --- | --- |
| Simple cortical cell | Spots of light; responds best to (selects for) bars of light oriented along the length of its side-by-side receptive field ([[COGS 101A Lecture 11 Slides.pdf#page=7\|S7]]) | Not listed |
| Complex cortical cell (V1 and V2) | Bars of a particular orientation moving in a specific direction ([[COGS 101A Lecture 11 Slides.pdf#page=10\|S10]]) | Stationary lights ([[COGS 101A Lecture 11 Slides.pdf#page=10\|S10]]) |
| End-stopped cortical cell | Moving lines of specific length and direction; moving corners or angles ([[COGS 101A Lecture 11 Slides.pdf#page=12\|S12]]) | Stimuli that are too long, stimuli moving in the wrong direction, unmoving stimuli ([[COGS 101A Lecture 11 Slides.pdf#page=12\|S12]]) |

> [!definition]
> An **orientation tuning curve** shows a simple cortical cell's response to stimuli at different orientations. The cell responds best to particular orientations and less well to others, so it is said to be *tuned* to a certain kind of stimulus ([[COGS 101A Lecture 11 Slides.pdf#page=7|S7]]).

How the receptive fields could be built ([[COGS 101A Lecture 11 Slides.pdf#page=9|S9]], [[COGS 101A Lecture 11 Slides.pdf#page=11|S11]], [[COGS 101A Lecture 11 Slides.pdf#page=13|S13]]):

- Simple cells come from the convergence of center-surround LGN axons ([[COGS 101A Lecture 11 Slides.pdf#page=9|S9]]).
- Complex cells can come from converging simple cells (one hypothesis), or alternatively from convergence of motion-sensitive cells from the retina ([[COGS 101A Lecture 11 Slides.pdf#page=11|S11]]).
- End-stopped cells are possibly formed by converging signals from complex cells within V1 ([[COGS 101A Lecture 11 Slides.pdf#page=13|S13]]).

This is hierarchical processing: representations built from simple receptive fields become more complex higher in the cortex. Neurons farther along the visual pathway fire to more complex stimuli and have larger receptive fields. Think of these neurons as object edge detectors ([[COGS 101A Lecture 11 Slides.pdf#page=9|S9]], [[COGS 101A Lecture 11 Slides.pdf#page=14|S14]]).

## Cortical magnification

The fovea accounts for .01% of the retina, yet its signals account for 8% to 10% of the retinotopic map in V1, as found with fMRI. This gives extra processing for high-acuity tasks and is called **cortical magnification** (its size is the cortical magnification factor) ([[COGS 101A Lecture 11 Slides.pdf#page=17|S17]]). It also applies to other senses, such as somatosensory (body) maps ([[COGS 101A Lecture 11 Slides.pdf#page=18|S18]]).

## Selective adaptation: matching cells to perception

Single-cell recordings show what V1 cells do, but whether perception matches the cellular response is a separate question. Selective adaptation lets a psychophysics experiment test the link ([[COGS 101A Lecture 11 Slides.pdf#page=19|S19]]).

> [!definition]
> **Selective adaptation**: neurons tuned to specific stimuli (features) fatigue when exposed for a long time. Adaptation has two main effects: the firing rate decreases, and those same neurons fire less when a similar stimulus is immediately presented again. "Selective" means only neurons that respond to the stimulus (or very similar ones) adapt ([[COGS 101A Lecture 11 Slides.pdf#page=20|S20]]).

### The procedure

1. Measure contrast thresholds for bars at a number of orientations, one at a time: how intense or bright must the bars be for you to detect their orientation ([[COGS 101A Lecture 11 Slides.pdf#page=29|S29]])?
2. Adapt to a single high-contrast grating by extended exposure (1 to 2 minutes) ([[COGS 101A Lecture 11 Slides.pdf#page=29|S29]]).
3. Re-measure the thresholds of the initial stimuli to see how much more contrast is needed for detection ([[COGS 101A Lecture 11 Slides.pdf#page=29|S29]]).

After adapting to high-intensity vertical bars, it becomes harder to see the original stimuli that match the adapting orientation. This is a short-term effect ([[COGS 101A Lecture 11 Slides.pdf#page=31|S31]]).

### The result

If neurons are tuned to orientation, the psychophysical curve should show selective adaptation for specific orientations. The graph of the increase in contrast threshold peaks at the adapting (vertical) orientation, and it has the same shape as the tuning curve recorded from a vertical simple cell (impulses per second against orientation). Change in perceptual sensitivity matches the selectivity of neurons ([[COGS 101A Lecture 11 Slides.pdf#page=32|S32]]).

### Experience-dependent plasticity (long-term)

When animals are reared in environments containing only certain types of stimuli, neurons that respond to those stimuli become more predominant through neural plasticity. Blakemore and Cooper (1970) reared kittens in tubes with either horizontal or vertical lines. Both behavioral and neural responses showed neurons specific to the environmental stimuli, and an absence of cells responding to the opposite orientation. This shows how early experience affects later processing ([[COGS 101A Lecture 11 Slides.pdf#page=33|S33]]).

**Summary of the feature section** ([[COGS 101A Lecture 11 Slides.pdf#page=34|S34]]):

- Information in the visual pathway is spatially segregated and organized (retinotopic mapping) ([[COGS 101A Lecture 11 Slides.pdf#page=34|S34]]).
- Receptive fields are largely center-surround until V1, where features are represented, and they get more complex from there (hierarchical processing) ([[COGS 101A Lecture 11 Slides.pdf#page=34|S34]]).
- Selective adaptation tests feature selectivity at the psychophysical level.

## Why color matters

- Color is a visual feature that helps classify and identify objects ([[COGS 101A Lecture 11 Slides.pdf#page=35|S35]]).
- It facilitates perceptual organization of elements into objects and can make some objects "pop out" ([[COGS 101A Lecture 11 Slides.pdf#page=35|S35]]).
- It may give an evolutionary advantage in foraging, especially for calorie-packed (ripe) fruits and berries ([[COGS 101A Lecture 11 Slides.pdf#page=35|S35]]).

## What is color?

Color is associated with our sensitivity to particular wavelengths in the electromagnetic spectrum. But colors are not a property of light waves: the experience of color results from an interaction with our sensory systems ([[COGS 101A Lecture 11 Slides.pdf#page=36|S36]]).

> [!definition]
> **Chromatic colors (hues)** are perceived when particular wavelengths reach the eyes. **Achromatic colors** are seen if all wavelengths are transmitted equally ([[COGS 101A Lecture 11 Slides.pdf#page=36|S36]]).

### Color in objects

- Selective reflection of an object specifies its chromatic color. For clear objects, selective transmission does ([[COGS 101A Lecture 11 Slides.pdf#page=37|S37]]).
- A **reflectance curve** plots the percentage of light reflected at each wavelength ([[COGS 101A Lecture 11 Slides.pdf#page=37|S37]]). The graph shows curves for white paper, green pigment, yellow pigment, blue pigment, tomato, gray card and black paper, across the visible wavelength range ([[COGS 101A Lecture 11 Slides.pdf#page=37|S37]]).
- Achromatic colors reflect equal amounts of each wavelength, and the percentage reflectance determines brightness ([[COGS 101A Lecture 11 Slides.pdf#page=37|S37]]).
- Spectral colors (hues) correspond to wavelengths of light reflected from an object, and we can discriminate about 200 colors purely on wavelength ([[COGS 101A Lecture 11 Slides.pdf#page=37|S37]]).
- Nonspectral colors (e.g. brown) do not appear in the light color spectrum; they result from mixing other colors ([[COGS 101A Lecture 11 Slides.pdf#page=37|S37]]).
- In total, we can theoretically differentiate about 2.3 million colors ([[COGS 101A Lecture 11 Slides.pdf#page=37|S37]]).

### Mixing colors

Color perception can be changed by mixing colors so that different wavelengths, in different amounts, reach the eyes. The two methods are additive and subtractive color mixing ([[COGS 101A Lecture 11 Slides.pdf#page=38|S38]]).

| | Subtractive mixing | Additive mixing |
| --- | --- | --- |
| What is mixed | Paints with different pigments ([[COGS 101A Lecture 11 Slides.pdf#page=39\|S39]]) | Lights of different, specific wavelengths ([[COGS 101A Lecture 11 Slides.pdf#page=40\|S40]]) |
| What happens | Additional pigments reflect fewer wavelengths, changing the selective reflectance ([[COGS 101A Lecture 11 Slides.pdf#page=39\|S39]]) | All contributed wavelengths are available to the observer: a direct combination of wavelengths ([[COGS 101A Lecture 11 Slides.pdf#page=40\|S40]]) |
| Example | Blue and yellow give green, because each pigment reflects green ([[COGS 101A Lecture 11 Slides.pdf#page=39\|S39]]) | Superimposing blue and yellow lights gives white ([[COGS 101A Lecture 11 Slides.pdf#page=40\|S40]]) |

## How do we see color? Trichromatic theory

Color is not "contained" in the wavelength, but it is correlated with it. A physiological account is needed, with help from psychophysics and algorithmic models ([[COGS 101A Lecture 11 Slides.pdf#page=43|S43]]).

The **trichromatic theory of color vision** was proposed by Young (1802) and Helmholtz (1860). It suggests that three different receptor mechanisms are responsible for color vision ([[COGS 101A Lecture 11 Slides.pdf#page=44|S44]]).

**Evidence: color-matching experiments** (Maxwell, 1855). Observers adjusted the intensities of three wavelengths in a comparison field to match a test field of one wavelength ([[COGS 101A Lecture 11 Slides.pdf#page=44|S44]]).

- Observers with typical color vision need three wavelengths to make the matches ([[COGS 101A Lecture 11 Slides.pdf#page=45|S45]]).
- Color matches based on different physical stimuli are called **metamers** ([[COGS 101A Lecture 11 Slides.pdf#page=45|S45]]).
- Observers with color deficiencies can match colors using only two wavelengths ([[COGS 101A Lecture 11 Slides.pdf#page=45|S45]]).
- This is strong evidence for the idea that three receptor mechanisms enable color vision, and it lets you build a model and look for physiological causes ([[COGS 101A Lecture 11 Slides.pdf#page=45|S45]]).

Opponent-process theory and the physiology of color vision are not developed here; color vision continues in the next lecture (([[COGS 101A Lecture 11 Slides.pdf#page=46|S46]])).

## Know for the exam

- [ ] Distinguish simple, complex and end-stopped cells by what each responds to and does not respond to ([[COGS 101A Lecture 11 Slides.pdf#page=14|S14]]). **(Slide flag: "Good to know for the exam".)**
- [ ] Define cortical magnification and give the fovea numbers ([[COGS 101A Lecture 11 Slides.pdf#page=17|S17]]).
- [ ] Define selective adaptation, describe the three-step procedure, and say what the result shows about feature detectors ([[COGS 101A Lecture 11 Slides.pdf#page=20|S20]], [[COGS 101A Lecture 11 Slides.pdf#page=29|S29]], [[COGS 101A Lecture 11 Slides.pdf#page=32|S32]]).
- [ ] Describe experience-dependent plasticity and the Blakemore and Cooper (1970) kitten study ([[COGS 101A Lecture 11 Slides.pdf#page=33|S33]]).
- [ ] Define chromatic and achromatic colors, reflectance curve, spectral and nonspectral colors ([[COGS 101A Lecture 11 Slides.pdf#page=36|S36]], [[COGS 101A Lecture 11 Slides.pdf#page=37|S37]]).
- [ ] Contrast additive and subtractive mixing, and tell selective reflection from selective transmission ([[COGS 101A Lecture 11 Slides.pdf#page=39|S39]], [[COGS 101A Lecture 11 Slides.pdf#page=40|S40]], [[COGS 101A Lecture 11 Slides.pdf#page=42|S42]]).
- [ ] State the trichromatic theory, who proposed it, and the color-matching evidence including metamers ([[COGS 101A Lecture 11 Slides.pdf#page=44|S44]], [[COGS 101A Lecture 11 Slides.pdf#page=45|S45]]).
