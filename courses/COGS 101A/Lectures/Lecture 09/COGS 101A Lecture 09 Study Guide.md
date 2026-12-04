# COGS 101A Lecture 09: Visual Processing & Encoding, Part 3

## What this lecture is about

A ganglion cell's response depends on the pattern of light across a patch of retina called its receptive field ([[COGS 101A Lecture 09 Slides.pdf#page=13|S13]]). Lateral inhibition explains why many receptive fields are organized as a center and a surround ([[COGS 101A Lecture 09 Slides.pdf#page=14|S14]], [[COGS 101A Lecture 09 Slides.pdf#page=16|S16]]), and center-surround cells give a possible account of the Chevreul illusion ([[COGS 101A Lecture 09 Slides.pdf#page=25|S25]], [[COGS 101A Lecture 09 Slides.pdf#page=26|S26]]). The last part follows the ganglion axons out of the eye: where they go, how many reach each target, and how the left and right visual fields are split between the two LGNs ([[COGS 101A Lecture 09 Slides.pdf#page=32|S32]], [[COGS 101A Lecture 09 Slides.pdf#page=33|S33]]).

## Review: convergence and lateral inhibition

- In low light, rods are more sensitive than cones because they need less light energy and converge more, so inputs from many rods sum onto a ganglion cell. The trade-off is that rods cannot distinguish detail ([[COGS 101A Lecture 09 Slides.pdf#page=4|S4]]).
- In higher intensity light, one-to-one wiring in the all-cone fovea gives high visual acuity, but cones need more light than rods (rods need 1 photon, cones about 4-5) ([[COGS 101A Lecture 09 Slides.pdf#page=5|S5]], [[COGS 101A Lecture 09 Slides.pdf#page=6|S6]]).
- Convergence can be excitatory or inhibitory. Receptors 3, 4 and 5 excite neuron B (EPSPs); receptors 1, 2, 6 and 7 converge on inhibitory neurons (IPSPs) that reduce activity at B. This lateral inhibition lowers B's activity even when the stimulus at receptors 3, 4 and 5 stays constant ([[COGS 101A Lecture 09 Slides.pdf#page=7|S7]]).
- In the horseshoe crab (Limulus) lateral eye, each ommatidium has its own lens and receptor, and each can be recorded from separately. Light on one receptor makes its fiber fire rapidly; light on neighboring receptors reduces that firing ([[COGS 101A Lecture 09 Slides.pdf#page=8|S8]]).
- Hartline, Wagner and Ratliff (1956): light on A alone gives rapid firing; adding light on B decreases A's firing, and more intensity at B reduces it further. Neighbors' signals travel across the lateral plexus. In the human retina the lateral connections are via amacrine and horizontal cells ([[COGS 101A Lecture 09 Slides.pdf#page=9|S9]]).
- Firing suppressed below the spontaneous rate suggests strong lateral inhibition ([[COGS 101A Lecture 09 Slides.pdf#page=11|S11]]).

## Receptive fields

> [!definition]
> The **receptive field** of a neuron is the area on the retina that affects the neuron's firing rate, both excitatory and inhibitory ([[COGS 101A Lecture 09 Slides.pdf#page=19|S19]]).

### From the frog to the cat

- **Hartline (frog):** signals were recorded from individual fibers in the optic nerve. Light at a specific retinal location caused action potentials in a specific ganglion cell, and that area is the cell's receptive field. A receptive field can include hundreds or thousands of receptors, and the receptive fields of different ganglion cells can overlap ([[COGS 101A Lecture 09 Slides.pdf#page=13|S13]]).
- **Kuffler (cat):** ganglion cells have **center-surround receptive fields**, with different excitatory and inhibitory regions ([[COGS 101A Lecture 09 Slides.pdf#page=14|S14]]).

| Receptive field type | Light on the center | Light on the surround |
| --- | --- | --- |
| Excitatory-center, inhibitory-surround | More action potentials ([[COGS 101A Lecture 09 Slides.pdf#page=14\|S14]]) | Action potentials decrease ([[COGS 101A Lecture 09 Slides.pdf#page=15\|S15]]) |
| Inhibitory-center, excitatory-surround | Fewer action potentials ([[COGS 101A Lecture 09 Slides.pdf#page=14\|S14]]) | Not explained in lecture. |

### Center-surround antagonism

For a single excitatory-center, inhibitory-surround ganglion cell, the rate of action potentials increases as light covers the center. When light enters the inhibitory surround, the action potentials decrease. This is **center-surround antagonism** in the ganglion cell's "best" response ([[COGS 101A Lecture 09 Slides.pdf#page=15|S15]]).

The lateral inhibition seen in Limulus helps explain how center-surround fields form. Summing excitatory and inhibitory connections in the retina creates receptive fields for ganglion cells and other visual neurons ([[COGS 101A Lecture 09 Slides.pdf#page=16|S16]]). In the circuit figure, B's firing rate rises when receptors 3-5 are stimulated and falls back as receptors 2-6 and then 1-7 are stimulated, as read off the figure ([[COGS 101A Lecture 09 Slides.pdf#page=16|S16]]).

### Measuring receptive fields

Microelectrodes measure a neuron's activity while different stimuli are presented in its receptive field. In the example (an excitatory-center, inhibitory-surround field), recordings come from points A, B and C in the visual field, with On and Off marking the stimulus ([[COGS 101A Lecture 09 Slides.pdf#page=20|S20]]). Each receptive field on the retina corresponds to a region in space (the visual field) ([[COGS 101A Lecture 09 Slides.pdf#page=19|S19]]).

The receptive field on the retina influences neurons throughout the visual system. In the simple drawing, all neurons beyond B (in the LGN and V1) have the same receptive field ([[COGS 101A Lecture 09 Slides.pdf#page=21|S21]]).

## Receptive fields and perception

We rarely experience the world as individual points of light, but convergence of retinal ganglion cells eventually gives more complicated receptive fields. One broad feature is **edge enhancement**: an increase of perceived intensity at borders in the visual field ([[COGS 101A Lecture 09 Slides.pdf#page=22|S22]]).

### The Chevreul illusion

People tend to see enhanced lightness and darkness at the borders between light and dark areas ([[COGS 101A Lecture 09 Slides.pdf#page=23|S23]]). The physical light levels are flat within each band, even though the borders appear pointed toward the observer ([[COGS 101A Lecture 09 Slides.pdf#page=24|S24]]).

The enhanced edges are a construction of the visual system. The actual physical intensities (the distal stimulus) show no such enhancement, so something in processing creates the illusion. One hypothesis is lateral inhibition in center-surround receptive fields ([[COGS 101A Lecture 09 Slides.pdf#page=25|S25]]).

How the hypothesis works ([[COGS 101A Lecture 09 Slides.pdf#page=26|S26]]):

1. Receptive field A gets light in all areas, including its inhibitory surround.
2. Receptive field B, near the border on the light side, gets less light on its inhibitory region than A does, so it sends more signal (brighter) than A. ([[COGS 101A Lecture 09 Slides.pdf#page=26|S26]])
3. Receptive field D gets very little light.
4. Receptive field C, near the border on the dark side, gets more light on its inhibitory region than D does, so it sends less signal than D (darker). ([[COGS 101A Lecture 09 Slides.pdf#page=26|S26]])

### Limits of lateral inhibition

Lateral inhibition alone fails to explain the illusion in some situations. Adding a luminance ramp and flipping the order of intensities gives a very different perceptual experience (Geier & Hudák, 2011). This suggests the effect goes beyond local lateral inhibition, which is only part of the story ([[COGS 101A Lecture 09 Slides.pdf#page=29|S29]], [[COGS 101A Lecture 09 Slides.pdf#page=30|S30]]).

### Building models

The Chevreul story is an example of the general process for building models or explanatory theories ([[COGS 101A Lecture 09 Slides.pdf#page=31|S31]]):

1. Start with observations (perceptual experiences, physiological evidence, etc.).
2. Build a model or theory that explains them.
3. Test it through experimentation.
4. Revise it where needed.
5. Start over and keep testing. All models are incomplete.

## Where retinal signals go

By the numbers ([[COGS 101A Lecture 09 Slides.pdf#page=32|S32]]):

| Fact | Value |
| --- | --- |
| Ganglion cells sending axons out of each retina (these form the optic nerve) | about 1 million [[COGS 101A Lecture 09 Slides.pdf#page=32\|S32]] |
| Share going to the superior colliculus (orienting, multisensory responses) | about 10% |
| Share going to the lateral geniculate nucleus (LGN) of the thalamus | about 90% [[COGS 101A Lecture 09 Slides.pdf#page=32\|S32]] |
| Ganglion axons to each LGN | about 900,000 |
| LGN axons going to visual cortex (V1) | about 360,000 (40%) |

Because far fewer LGN axons reach V1 than arrive at the LGN, some processing is taking place there ([[COGS 101A Lecture 09 Slides.pdf#page=32|S32]]). There are also projections to the pretectum of the midbrain (pupillary light reflex) and the suprachiasmatic nucleus of the hypothalamus (circadian rhythms) ([[COGS 101A Lecture 09 Slides.pdf#page=32|S32]]).

### Spatial organization

- Items in the left visual field go to the right side of both retinas, and signals from the right side of both retinas go to the right LGN. ([[COGS 101A Lecture 09 Slides.pdf#page=33|S33]])
- The right visual field goes to the left side of the retinas and the left LGN. ([[COGS 101A Lecture 09 Slides.pdf#page=33|S33]])
- So each LGN "sees" half of the world ([[COGS 101A Lecture 09 Slides.pdf#page=33|S33]]).

## Know for the exam

- [ ] Define receptive field and describe Hartline's frog work and Kuffler's cat work ([[COGS 101A Lecture 09 Slides.pdf#page=13|S13]], [[COGS 101A Lecture 09 Slides.pdf#page=14|S14]], [[COGS 101A Lecture 09 Slides.pdf#page=19|S19]]).
- [ ] Describe the responses of excitatory-center, inhibitory-surround and inhibitory-center, excitatory-surround cells, and explain center-surround antagonism ([[COGS 101A Lecture 09 Slides.pdf#page=14|S14]], [[COGS 101A Lecture 09 Slides.pdf#page=15|S15]]).
- [ ] Explain how lateral inhibition helps form center-surround receptive fields ([[COGS 101A Lecture 09 Slides.pdf#page=16|S16]]).
- [ ] Explain edge enhancement and the Chevreul illusion, including the lateral-inhibition hypothesis and why it is incomplete ([[COGS 101A Lecture 09 Slides.pdf#page=22|S22]], [[COGS 101A Lecture 09 Slides.pdf#page=25|S25]], [[COGS 101A Lecture 09 Slides.pdf#page=26|S26]], [[COGS 101A Lecture 09 Slides.pdf#page=29|S29]], [[COGS 101A Lecture 09 Slides.pdf#page=30|S30]]).
- [ ] State the general process of building and revising models ([[COGS 101A Lecture 09 Slides.pdf#page=31|S31]]).
- [ ] Give the ganglion cell and LGN numbers and the targets of the optic nerve, including the superior colliculus, pretectum and suprachiasmatic nucleus ([[COGS 101A Lecture 09 Slides.pdf#page=32|S32]]).
- [ ] Explain how the left and right visual fields map to the retinas and LGNs ([[COGS 101A Lecture 09 Slides.pdf#page=33|S33]]).
