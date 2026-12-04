# COGS 101A Lecture 10: Functional pathways and feature detection

## What this lecture is about

How does the brain turn the center-surround responses of retinal ganglion cells into the detection of edges and other features? The route runs from the retina through the lateral geniculate nucleus (LGN) of the thalamus to primary visual cortex (V1) ([[COGS 101A Lecture 10 Slides.pdf#page=3|S3]]). Along the way, cells keep spatial maps, keep the two eyes' signals separate, and in V1 begin to respond to specific features such as oriented bars ([[COGS 101A Lecture 10 Slides.pdf#page=25|S25]], [[COGS 101A Lecture 10 Slides.pdf#page=36|S36]]).

## Receptive fields and edge enhancement

Retinal ganglion cells can have excitatory-center, inhibitory-surround receptive fields, and the convergence of many ganglion cells eventually gives rise to more complicated receptive fields ([[COGS 101A Lecture 10 Slides.pdf#page=4|S4]], [[COGS 101A Lecture 10 Slides.pdf#page=5|S5]]). One broad result is **edge enhancement**: an increase of perceived intensity at borders in the visual field ([[COGS 101A Lecture 10 Slides.pdf#page=5|S5]]).

> [!definition]
> **Chevreul illusion**: people tend to see enhanced lightness and darkness at the borders between light and dark areas ([[COGS 101A Lecture 10 Slides.pdf#page=6|S6]]). Each band is physically flat in light level, yet its borders appear pointed toward the observer ([[COGS 101A Lecture 10 Slides.pdf#page=7|S7]]).

The enhanced borders are a construction of the visual system. The distal stimulus (the actual physical intensities) does not contain them, so something in processing must create the illusion ([[COGS 101A Lecture 10 Slides.pdf#page=8|S8]]). One hypothesis is lateral inhibition in center-surround receptive fields ([[COGS 101A Lecture 10 Slides.pdf#page=8|S8]]).

### How center-surround cells could produce it

Compare cells in the middle of a band with cells near a border ([[COGS 101A Lecture 10 Slides.pdf#page=9|S9]]):

| Receptive field | Where it sits | Light on its inhibitory surround | Resulting signal ([[COGS 101A Lecture 10 Slides.pdf#page=9\|S9]]) |
| --- | --- | --- | --- |
| A | Middle of the lighter band | Light in all areas, surround included | Baseline ([[COGS 101A Lecture 10 Slides.pdf#page=9\|S9]]) |
| B | Near the border, on the light side | Less light on its inhibitory region | More signal than A, so it appears brighter (light bar) ([[COGS 101A Lecture 10 Slides.pdf#page=9\|S9]]) |
| C | Near the border, on the dark side | More light on its inhibitory region | Less signal than D, so it appears darker (dark bar) ([[COGS 101A Lecture 10 Slides.pdf#page=9\|S9]]) |
| D | Middle of the darker band | Very little light | Baseline |

This is a simplified model ([[COGS 101A Lecture 10 Slides.pdf#page=9|S9]]).

> [!warning] Common confusion
> Lateral inhibition alone does not explain the Chevreul illusion in every situation. Adding a luminance ramp to the illusion and flipping the order of intensities gives a very different perceptual experience, which strongly suggests the effect goes beyond local lateral inhibition. It is only part of the story, and the rest must be looked for further on in the brain ([[COGS 101A Lecture 10 Slides.pdf#page=12|S12]]).

### Building models

This episode shows a general process for building explanatory theories: start with observations (perceptual experiences, physiological evidence), build a model that explains them, test it through experiment, revise it, and start over. All models are incomplete ([[COGS 101A Lecture 10 Slides.pdf#page=14|S14]]).

## Where retinal signals go

About 1 million ganglion cells send axons out of each retina, and these axons form the optic nerve ([[COGS 101A Lecture 10 Slides.pdf#page=15|S15]]). Their destinations:

- About 10% go to the superior colliculus, to aid orienting and multisensory responses ([[COGS 101A Lecture 10 Slides.pdf#page=15|S15]]).
- About 90% go to the lateral geniculate nucleus (LGN) of the thalamus ([[COGS 101A Lecture 10 Slides.pdf#page=15|S15]]).
- Other projections go to the pretectum of the midbrain (pupillary light reflex) and the suprachiasmatic nucleus of the hypothalamus (circadian rhythms) ([[COGS 101A Lecture 10 Slides.pdf#page=15|S15]]).

About 900,000 ganglion axons reach each LGN, and about 360,000 LGN axons (40%) go on to visual cortex (V1). So some processing is taking place in the LGN ([[COGS 101A Lecture 10 Slides.pdf#page=15|S15]]).

## How the LGN organizes the signals

**By side of the visual field.** Items in the left visual field fall on the right side of both retinas, and signals from the right side of both retinas go to the right LGN. The right visual field goes to the left LGN. Each LGN therefore "sees" half of the world ([[COGS 101A Lecture 10 Slides.pdf#page=16|S16]]).

**By eye.** Each LGN has six layers and receives signals from both eyes, but each eye's signals go to different layers ([[COGS 101A Lecture 10 Slides.pdf#page=17|S17]]):

- Layers 2, 3 and 5 receive the ipsilateral (same-side) eye.
- Layers 1, 4 and 6 receive the contralateral (other-side) eye.

So each (half) eye sends signals to both LGNs, but information from each eye stays segregated ([[COGS 101A Lecture 10 Slides.pdf#page=17|S17]]).

**By type of information.** The layers carry different kinds of information ([[COGS 101A Lecture 10 Slides.pdf#page=18|S18]]):

| Pathway | LGN layers | Carries | Speed |
| --- | --- | --- | --- |
| Magnocellular (M-cells) | 1 and 2 | Motion and depth | Respond faster |
| Parvocellular (P-cells) | 3 to 6 | More about detail and color | Respond slower |
| Koniocellular | Between layers | Seems involved in color vision | Not stated |

**By location.** LGN cells have center-surround receptive fields like retinal ganglion cells ([[COGS 101A Lecture 10 Slides.pdf#page=21|S21]]). Both the retina and the LGN are organized as spatial maps. In a **retinotopic map**, each place on the retina corresponds to a place in the LGN. To find the map, an electrode penetrates the LGN obliquely while receptive fields on the retina are stimulated, which shows where the corresponding neuron lies in the LGN ([[COGS 101A Lecture 10 Slides.pdf#page=22|S22]]).

### Is the LGN just a relay?

The LGN receives signals from the retina, the cortex, the brain stem and the thalamus. Signals from the eyes (bottom-up data) are organized by visual field, receptor type and type of environmental information such as color, orientation and motion. More signal comes from the cortex than from the eyes, which is top-down processing ([[COGS 101A Lecture 10 Slides.pdf#page=23|S23]]).

One idea is that the LGN acts as a perceptual gatekeeper. Feedback from cortex might amplify signals or inhibit competing neurons to enhance certain features or regions in a noisy environment, and background knowledge might help select images based on what you expect to see. This kind of feedback happens at many levels in the brain ([[COGS 101A Lecture 10 Slides.pdf#page=24|S24]]). This is a hypothesis ("perhaps"), not a settled result.

**Summary of retina to LGN** ([[COGS 101A Lecture 10 Slides.pdf#page=25|S25]]):

1. Visual field information is segregated by visual hemisphere (and hemiretina).
2. Information from each eye is kept separate in the LGN by layers ([[COGS 101A Lecture 10 Slides.pdf#page=25|S25]]).
3. Center-surround receptive fields are similar in retina and LGN.
4. Spatial retinotopic maps are preserved in the LGN.
5. Some selective processing occurs, so the LGN is not simply a relay nucleus ([[COGS 101A Lecture 10 Slides.pdf#page=25|S25]]).

## Primary visual cortex (V1)

The optic radiation (axons) runs from the LGN to V1, the primary visual cortex, also called striate cortex, in the occipital lobe ([[COGS 101A Lecture 10 Slides.pdf#page=26|S26]]). V1 cells have the smallest receptive fields in the visual cortex, and receptive fields get more complex from here. Information across visual fields and eyes is integrated for the first time in V1 ([[COGS 101A Lecture 10 Slides.pdf#page=26|S26]]).

Hubel & Wiesel (1959) demonstrated the firing properties of V1 cells by single-cell recording in anesthetized cats while presenting different stimuli. They received the Nobel prize for physiology and medicine in 1982 ([[COGS 101A Lecture 10 Slides.pdf#page=27|S27]]). Retinotopic maps are retained in visual cortex: receptive fields near one another on the retina are near one another in the cortex, shown with an oblique electrode penetration as in the LGN ([[COGS 101A Lecture 10 Slides.pdf#page=28|S28]]).

### Feature detectors

Cortical cells respond differently from retinal and LGN cells. Three types, each more specific than the last, are feature detectors ([[COGS 101A Lecture 10 Slides.pdf#page=32|S32]], [[COGS 101A Lecture 10 Slides.pdf#page=34|S34]], [[COGS 101A Lecture 10 Slides.pdf#page=36|S36]]):

| Cell type | Responds to | Does not respond to |
| --- | --- | --- |
| Simple cortical cell | Spots of light; responds best to (selects for) bars of light oriented along the length of its side-by-side receptive field ([[COGS 101A Lecture 10 Slides.pdf#page=29\|S29]]) | Not listed |
| Complex cortical cell (V1 and V2) | Bars of light of a particular orientation moving in a specific direction ([[COGS 101A Lecture 10 Slides.pdf#page=32\|S32]]) | Stationary lights ([[COGS 101A Lecture 10 Slides.pdf#page=32\|S32]]) |
| End-stopped cortical cell | Moving lines of specific length and direction; moving corners or angles ([[COGS 101A Lecture 10 Slides.pdf#page=34\|S34]]) | Stimuli that are too long, stimuli moving in the wrong direction, unmoving stimuli ([[COGS 101A Lecture 10 Slides.pdf#page=34\|S34]]) |

> [!definition]
> **Orientation tuning curve**: the response of a simple cortical cell across different stimulus orientations. The cell responds best to particular orientations and less well to others, so we say it is *tuned* to a certain kind of stimulus ([[COGS 101A Lecture 10 Slides.pdf#page=29|S29]]). The graph plots impulses per second against orientation, with the peak at vertical (0 degrees) ([[COGS 101A Lecture 10 Slides.pdf#page=29|S29]]).

### How these receptive fields could be built

- **Simple cells** are created by the convergence of LGN axons. Points of light activate a simple cell, but it is best activated by the correctly oriented bar ([[COGS 101A Lecture 10 Slides.pdf#page=31|S31]]).
- **Complex cells** can be made by converging simple cells (one hypothesis). Alternatively, they may come from convergence of motion-sensitive cells from the retina ([[COGS 101A Lecture 10 Slides.pdf#page=33|S33]]).
- **End-stopped cells** are possibly formed by converging signals from complex cells within V1 ([[COGS 101A Lecture 10 Slides.pdf#page=35|S35]]).

This is hierarchical processing: representations are built from simple receptive fields and become more complex higher in the cortex. The diagram is highly simplified and does not show overlapping receptive fields ([[COGS 101A Lecture 10 Slides.pdf#page=31|S31]]). Neurons farther along the visual pathway fire to more complex stimuli and have larger receptive fields. Think of these V1 neurons as object edge detectors ([[COGS 101A Lecture 10 Slides.pdf#page=36|S36]]).

## Cortical magnification

With fMRI, the fovea has greater representation in V1 than its size would predict. The fovea accounts for .01% of the retina, but its signals account for 8% to 10% of the retinotopic map in visual cortex ([[COGS 101A Lecture 10 Slides.pdf#page=39|S39]]). This gives extra processing for high-acuity tasks and is called **cortical magnification** (its size is the cortical magnification factor) ([[COGS 101A Lecture 10 Slides.pdf#page=39|S39]]). Cortical magnification also applies to other senses, such as somatosensory (body) maps ([[COGS 101A Lecture 10 Slides.pdf#page=40|S40]]). The figure shows a body map labeled from toes and genitals through hand, fingers, face, lips, tongue and pharynx, with no further explanation of its proportions.

## Cell responses and perception

Single-cell recordings show that individual V1 feature detectors respond to specific stimuli, but whether perception matches the cellular response is a separate question. Selective adaptation can be used to build a psychophysics experiment that tests the link between feature detector response and perception ([[COGS 101A Lecture 10 Slides.pdf#page=41|S41]]). The experiment itself is not described here.

## Know for the exam

- [ ] Describe the Chevreul illusion and how lateral inhibition in center-surround cells near a border could produce it, and say why this explanation is only partial ([[COGS 101A Lecture 10 Slides.pdf#page=9|S9]], [[COGS 101A Lecture 10 Slides.pdf#page=12|S12]]).
- [ ] Trace the pathway: retina, optic nerve, LGN (about 90%), V1; name the superior colliculus, pretectum and suprachiasmatic nucleus targets and what they do ([[COGS 101A Lecture 10 Slides.pdf#page=15|S15]]).
- [ ] Explain why each LGN "sees" half of the world, and which layers receive the ipsilateral and contralateral eye ([[COGS 101A Lecture 10 Slides.pdf#page=16|S16]], [[COGS 101A Lecture 10 Slides.pdf#page=17|S17]]).
- [ ] Contrast the magnocellular, parvocellular and koniocellular pathways ([[COGS 101A Lecture 10 Slides.pdf#page=18|S18]]).
- [ ] Define a retinotopic map and say how it is measured ([[COGS 101A Lecture 10 Slides.pdf#page=22|S22]]).
- [ ] Summarize the five points of retina-to-LGN processing and the evidence that the LGN is not simply a relay ([[COGS 101A Lecture 10 Slides.pdf#page=23|S23]], [[COGS 101A Lecture 10 Slides.pdf#page=25|S25]]).
- [ ] Distinguish simple, complex and end-stopped cells by what each responds to and does not respond to ([[COGS 101A Lecture 10 Slides.pdf#page=36|S36]]). **(Slide flag: "Good to know for the exam".)**
- [ ] Explain how each cell type could be built by convergence ([[COGS 101A Lecture 10 Slides.pdf#page=31|S31]], [[COGS 101A Lecture 10 Slides.pdf#page=33|S33]], [[COGS 101A Lecture 10 Slides.pdf#page=35|S35]]).
- [ ] Define cortical magnification and give the fovea numbers ([[COGS 101A Lecture 10 Slides.pdf#page=39|S39]]).
