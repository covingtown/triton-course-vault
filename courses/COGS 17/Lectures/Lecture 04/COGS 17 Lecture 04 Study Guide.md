# COGS 17 Lecture 04: Vision

## What this lecture is about

Vision starts in the retina, where rods and cones turn light into a neural signal [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]]. The retina's wiring (convergence, receptive fields, lateral inhibition) explains acuity, sensitivity and illusions like simultaneous contrast [[COGS 17 Lecture 04 Slides.pdf#page=40|S2.40]]. The signal then crosses over and travels to visual cortex, where two largely independent pathways handle "who/what" (color and detail) and "where/how" (motion and depth) [[COGS 17 Lecture 04B Slides.pdf#page=6|S4.6]]. The topic closes with the binding problem: if features travel separately, how do you see a whole object? [[COGS 17 Lecture 04B Slides.pdf#page=72|S4.72]]

## Rods and cones

Two kinds of receptor sit in the rearmost neural layer of the retina [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]]. They share a design: photopigment molecules embedded in outer segments, graded potentials, and release of an inhibitory neurotransmitter (NT) [[COGS 17 Lecture 04 Slides.pdf#page=8|S2.8]]. They differ in nearly everything else.

| | Rods | Cones |
| --- | --- | --- |
| Photopigment kinds | 1 [[COGS 17 Lecture 04 Slides.pdf#page=9\|S2.9]] | 3 (1 type per cone) [[COGS 17 Lecture 04 Slides.pdf#page=9\|S2.9]] |
| Color | Do not code color [[COGS 17 Lecture 04 Slides.pdf#page=9\|S2.9]] | Do code color [[COGS 17 Lecture 04 Slides.pdf#page=9\|S2.9]] |
| Motion | Excellent for motion detection [[COGS 17 Lecture 04 Slides.pdf#page=9\|S2.9]] | Poor for motion detection [[COGS 17 Lecture 04 Slides.pdf#page=9\|S2.9]] |
| Acuity | Poor [[COGS 17 Lecture 04 Slides.pdf#page=9\|S2.9]] | Excellent (detail discrimination) [[COGS 17 Lecture 04 Slides.pdf#page=9\|S2.9]] |
| Sensitivity | High (operate in dim light) [[COGS 17 Lecture 04 Slides.pdf#page=9\|S2.9]] | Low (require bright light) [[COGS 17 Lecture 04 Slides.pdf#page=9\|S2.9]] |
| Pathway | Mainly Dorsal [[COGS 17 Lecture 04 Slides.pdf#page=9\|S2.9]] | Mainly Ventral [[COGS 17 Lecture 04 Slides.pdf#page=9\|S2.9]] |
| Number | ~120 million/eye [[COGS 17 Lecture 04 Slides.pdf#page=6\|S2.6]] | ~6 million/eye [[COGS 17 Lecture 04 Slides.pdf#page=6\|S2.6]] |
| Size | Larger outer segment, more photopigment [[COGS 17 Lecture 04 Slides.pdf#page=6\|S2.6]] | Smaller, cone-shaped outer segment [[COGS 17 Lecture 04 Slides.pdf#page=6\|S2.6]] |
| Location | None in the fovea; abundant throughout the rest of the retina [[COGS 17 Lecture 04 Slides.pdf#page=7\|S2.7]] | Concentrated in the fovea; fewer, dispersed throughout the rest [[COGS 17 Lecture 04 Slides.pdf#page=7\|S2.7]] |

The fovea is a small central area holding only cones, built for high detail resolution [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]]. The blind spot (optic disk) is where the optic nerve leaves the eye and blood vessels enter and leave, so it has no receptors [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]].

> [!figure] Diagram: the retina is built backwards
> A cross-section of the retina labels the outer segments of the receptors as the part that responds to light. Light has to pass through the other layers to reach them, a design that is not particularly "intelligent". [[COGS 17 Lecture 04 Slides.pdf#page=3|S2.3]]

## Turning light into a signal

### Photopigment and isomerization

> [!definition] Isomerization
> Converting light into a neural signal. A photopigment molecule reacts to light and changes shape, which changes the NT the receptor releases. [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]]

Each photopigment molecule has two parts: opsin, a long protein chain, and retinal, a short lipid segment made from Vitamin A [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]]. When 11-cis retinal absorbs a photon it straightens into all-trans retinal and detaches from opsin [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]]. The opsin then changes from reddish-purple ("visual purple") to pale yellow, which is called "bleached" [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]] [[COGS 17 Lecture 04 Slides.pdf#page=24|S2.24]]. Each rod has about 10 million of these molecules, called rhodopsin; cones have less photopigment, with their own variants [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]].

### The dark current: receptors fire in the dark

In the dark, visual receptors fire [[COGS 17 Lecture 04 Slides.pdf#page=15|S2.15]]. The cycle runs like this [[COGS 17 Lecture 04 Slides.pdf#page=13|S2.13]]:

```mermaid
flowchart TD
    A["In the dark, cGMP holds Na+ gates open"] --> B["Na+ enters"]
    B --> C["As Na+ accumulates, the change in polarity opens the Ca++ gate"]
    C --> D["Ca++ enters: Ca++ in, NT out"]
    D --> E["Na+ exits via electrostatic pressure; Ca++ pump ejects Ca++ (requires energy)"]
    E --> A
```
[[COGS 17 Lecture 04 Slides.pdf#page=13|S2.13]] [[COGS 17 Lecture 04 Slides.pdf#page=15|S2.15]] [[COGS 17 Lecture 04 Slides.pdf#page=17|S2.17]] [[COGS 17 Lecture 04 Slides.pdf#page=19|S2.19]]

Ejecting Ca++ should end NT release, but the whole cycle begins again, so NT is repeatedly released as long as there is no light [[COGS 17 Lecture 04 Slides.pdf#page=19|S2.19]] [[COGS 17 Lecture 04 Slides.pdf#page=21|S2.21]]. Visual receptors fire in the dark [[COGS 17 Lecture 04 Slides.pdf#page=15|S2.15]].

Light shuts the cycle down [[COGS 17 Lecture 04 Slides.pdf#page=27|S2.27]]:

```mermaid
flowchart TD
    L["Photopigment isomerizes"] --> M["Metabolic chain reaction"]
    M --> N["cGMP changes into 5'GMP, which will not hold Na+ gates open"]
    N --> O["No influx of Na+, so Ca++ gates remain shut"]
    O --> P["Dark Current is shut down: no NT is released"]
```
[[COGS 17 Lecture 04 Slides.pdf#page=26|S2.26]] [[COGS 17 Lecture 04 Slides.pdf#page=27|S2.27]]

### Light and dark adaptation

After isomerization a photopigment molecule soon regenerates into its original form, ready for the next photon [[COGS 17 Lecture 04 Slides.pdf#page=28|S2.28]]. Regeneration recombines retinal and opsin using enzymes from the pigment epithelium, and it takes time [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]].

- **Light adapted**: much of your photopigment has been isomerized. Coming indoors on a sunny day, the room at first seems very dim [[COGS 17 Lecture 04 Slides.pdf#page=28|S2.28]]. Bright snow can temporarily blind you if all your photopigment is isomerized at once [[COGS 17 Lecture 04 Slides.pdf#page=28|S2.28]].
- **Dark adapted**: after time in the dark, regenerated photopigment lets you see faint shapes. Right after you turn out the light you cannot see anything [[COGS 17 Lecture 04 Slides.pdf#page=28|S2.28]].

In both cases sensitivity returns as photopigment regenerates [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]].

## The retina's circuit

The retina is multi-layered neurons (except the pigment epithelium) covering the rear inner wall of the eyeball [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]]. Three cell types carry the signal toward the brain and two interneuron types adjust it sideways [[COGS 17 Lecture 04 Slides.pdf#page=31|S2.31]].

| Cell | Potentials | NT effect | Role |
| --- | --- | --- | --- |
| Receptors (rods, cones) | Spontaneous, graded [[COGS 17 Lecture 04 Slides.pdf#page=32\|S2.32]] | Inhibitory [[COGS 17 Lecture 04 Slides.pdf#page=32\|S2.32]] | Rearmost layer of neurons [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] |
| Bipolars | Spontaneous, graded [[COGS 17 Lecture 04 Slides.pdf#page=32\|S2.32]] | Excitatory [[COGS 17 Lecture 04 Slides.pdf#page=32\|S2.32]] | Postsynaptic to receptors [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] |
| Ganglions | Action potentials [[COGS 17 Lecture 04 Slides.pdf#page=32\|S2.32]] | Excitatory [[COGS 17 Lecture 04 Slides.pdf#page=32\|S2.32]] | Postsynaptic to bipolars; their axons form the optic nerve [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] |
| Horizontals | Graded [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] | Mostly inhibitory [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] | Modify the interface of receptors and bipolars [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] |
| Amacrines | Graded [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] | Mostly inhibitory [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] | Modify the interface of bipolars and ganglions; many kinds [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] |

The pigment epithelium is the rearmost layer of non-neural cells; it feeds and recycles from the receptors and helps reflect light to maximize it [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]].

Whether glutamate is excitatory or inhibitory depends on its effect on the postsynaptic cell. At the receptor-to-bipolar junction it is inhibitory (letting Cl- into the next cell); at the bipolar-to-ganglion junction it is excitatory (letting Na+ into the next cell) [[COGS 17 Lecture 04 Slides.pdf#page=30|S2.30]].

> [!definition] Mnemonic: where firing becomes all-or-none
> Once you get to the ganglion, firing is all-or-none. Everything before it is graded. [[COGS 17 Lecture 04 Slides.pdf#page=33|S2.33]]

### Strange but true: light turns receptors off

If light reduces the receptors' NT release, how do they signal that light is present? What matters is not what one cell does but how the cells are connected [[COGS 17 Lecture 04 Slides.pdf#page=34|S2.34]]. By convention, circuit drawings mark excitatory and inhibitory connections differently [[COGS 17 Lecture 04 Slides.pdf#page=35|S2.35]].

| Condition | Receptor | Bipolar | Ganglion (message to brain) |
| --- | --- | --- | --- |
| Dark | Releases enough inhibitory NT to keep bipolars from triggering ganglions [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] | Silent [[COGS 17 Lecture 04 Slides.pdf#page=37\|S2.37]] | Does not fire: "No light" [[COGS 17 Lecture 04 Slides.pdf#page=36\|S2.36]] |
| Bright light | Shut down; does not inhibit bipolars [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] | Releases enough excitatory NT to pass the ganglion's threshold [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] | Fires: "Light!" [[COGS 17 Lecture 04 Slides.pdf#page=37\|S2.37]] |
| Dim light | NT release is decreased, a graded reaction: more light, less NT [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] | Only somewhat inhibited, so it sometimes triggers the ganglion [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] | Fires some: "Dim Light" [[COGS 17 Lecture 04 Slides.pdf#page=38\|S2.38]] |

In short, the ganglion's silence reports darkness, and its firing reports light [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]].

## Connectivity: acuity and sensitivity

The retina's wiring, not just its cells, determines how well it transmits information. Four examples show this: acuity in cones, sensitivity in rods, receptive fields and simultaneous contrast [[COGS 17 Lecture 04 Slides.pdf#page=40|S2.40]].

**Convergence** is the number of receptors (through their bipolars) that feed one ganglion [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]].

| | Convergence onto one ganglion |
| --- | --- |
| Cones | Low: 1:1 or few:1; 6:1 on average across the retina [[COGS 17 Lecture 04 Slides.pdf#page=41\|S2.41]] |
| Cones in the fovea | Very low, often 1:1 onto a midget ganglion [[COGS 17 Lecture 04 Notes.pdf#page=1\|S1.1]] |
| Rods | High: many:1; 120:1 on average across the retina [[COGS 17 Lecture 04 Slides.pdf#page=41\|S2.41]] |

### Why cones give high acuity

When light from three points in the world falls on three cones and each cone has its own ganglion, three ganglions report "3 things out there": details are preserved [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]] [[COGS 17 Lecture 04 Slides.pdf#page=42|S2.42]]. When three rods converge on one ganglion, that ganglion can only report "Something out there": details are lost [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]] [[COGS 17 Lecture 04 Slides.pdf#page=43|S2.43]].

### Why rods give high sensitivity

In dim light each cone reacts slightly, but not enough activity from each bipolar crosses the threshold for its ganglion to fire, so the light is not perceived [[COGS 17 Lecture 04 Slides.pdf#page=44|S2.44]]. Each rod also reacts slightly, but because many rods converge on one ganglion, the bipolar activity summates and crosses the threshold, so the dim light is perceived [[COGS 17 Lecture 04 Slides.pdf#page=45|S2.45]].

> [!example] Worked example: seeing a dim star
> A dim star gives little light, so look slightly away from it. Looking directly at it puts its image on the fovea, which has only cones and little convergence. The surrounding retina has rods whose summed input can trigger a ganglion, so you see the dim star best by not looking directly at it. [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]]

Convergence is not the whole story. Rods are also larger and hold more photopigment, so a given photon is more likely to hit a rod than a cone, which also contributes to sensitivity [[COGS 17 Lecture 04 Slides.pdf#page=46|S2.46]]. Mnemonic: "More and bigger rods, better the odds!" [[COGS 17 Lecture 04 Slides.pdf#page=46|S2.46]]

## Receptive fields and lateral inhibition

> [!definition] Receptive field (RF)
> The set of receptors whose activity influences the activity of a "target" cell (any downstream cell). Its size and type are set by patterns of convergence and lateral influences. [[COGS 17 Lecture 04 Notes.pdf#page=2|S1.2]] [[COGS 17 Lecture 04 Slides.pdf#page=47|S2.47]]

A ganglion fed by converging rods has a large RF; one fed by cones has a small RF. Cells with small RFs are often involved in high-acuity perception [[COGS 17 Lecture 04 Notes.pdf#page=2|S1.2]].

### Center-surround receptive fields

Some ganglions, LGN cells and V1 cells have center-surround RFs, a pattern of excitation, inhibition and convergence [[COGS 17 Lecture 04 Notes.pdf#page=2|S1.2]]. For an excitatory-center, inhibitory-surround ganglion [[COGS 17 Lecture 04 Notes.pdf#page=2|S1.2]]:

- Light on the center excites the ganglion, through bipolars from that area. [[COGS 17 Lecture 04 Notes.pdf#page=2|S1.2]]
- Light on the surround inhibits it, through amacrines from that area. [[COGS 17 Lecture 04 Notes.pdf#page=2|S1.2]]
- More light on the center than the surround makes it more likely to reach threshold or fire faster. More on the surround than the center makes it less likely or slower. [[COGS 17 Lecture 04 Notes.pdf#page=2|S1.2]]

> [!figure] Receptive-field diagrams: excitatory center, inhibitory surround
> Five diagrams show a ring-shaped RF (plus in the center, minus around it) with light covering more of it each time, each paired with a spike train for the target cell. Light on the center alone gives the strongest firing. As light spreads into the surround, firing falls, and light on the surround only gives no response. [[COGS 17 Lecture 04 Slides.pdf#page=48|S2.48]]

The circuit: receptors feed bipolars, bipolars feed ganglions, and amacrines (lateral inhibitors) carry inhibition sideways to neighboring ganglions [[COGS 17 Lecture 04 Slides.pdf#page=49|S2.49]]. Light on the RF center of ganglion B gives the strongest response [[COGS 17 Lecture 04 Slides.pdf#page=50|S2.50]]. Light on the surround gives no response [[COGS 17 Lecture 04 Slides.pdf#page=51|S2.51]], and light on both gives some response [[COGS 17 Lecture 04 Slides.pdf#page=52|S2.52]]. The same receptors contribute to many overlapping receptive fields, for example those of ganglions A and B [[COGS 17 Lecture 04 Slides.pdf#page=53|S2.53]] [[COGS 17 Lecture 04 Slides.pdf#page=54|S2.54]].

### Lateral inhibition

> [!definition] Lateral inhibition
> A connectivity pattern seen throughout the brain that helps create center-surround RFs. It mainly exaggerates differences, such as between dark and light areas, which highlights the edges of objects. [[COGS 17 Lecture 04 Notes.pdf#page=2|S1.2]]

For example, an amacrine excited by its bipolar sends lateral inhibition to nearby ganglions. Its response is graded: the more excitation from the bipolar, the more inhibition it sends to the neighbors [[COGS 17 Lecture 04 Notes.pdf#page=2|S1.2]].

### Simultaneous contrast

The same medium grey looks different depending on its surround: the darker the surround, the brighter the central mid-grey square appears, and the brighter the surround, the darker it appears [[COGS 17 Lecture 04 Slides.pdf#page=55|S2.55]]. The patches are physically identical [[COGS 17 Lecture 04 Notes.pdf#page=2|S1.2]].

Lateral inhibition explains it. Bipolars are more excited by the light border than the dark border, so amacrines near the light border send more lateral inhibition to the center region than amacrines from the dark border do [[COGS 17 Lecture 04 Notes.pdf#page=2|S1.2]] [[COGS 17 Lecture 04 Slides.pdf#page=60|S2.60]].

> [!example] Worked example: the numbers behind the illusion
> The figure gives a value for each ganglion in two displays (the same medium grey beside a bright region and beside a dark region). Each cell's output is printed as a subtraction [[COGS 17 Lecture 04 Slides.pdf#page=58|S2.58]].
>
> | Cell | Value |
> | --- | --- |
> | Medium grey beside the bright region | 7-4=3 [[COGS 17 Lecture 04 Slides.pdf#page=58\|S2.58]] |
> | Bright region cell | 10-2=8 [[COGS 17 Lecture 04 Slides.pdf#page=58\|S2.58]] |
> | Medium grey beside the dark region | 7-1=6 [[COGS 17 Lecture 04 Slides.pdf#page=58\|S2.58]] |
> | Dark region cell | 3-2=1 [[COGS 17 Lecture 04 Slides.pdf#page=58\|S2.58]] |
>
> The same grey sends 3 in one case and 6 in the other, so the ganglions "lie" to the brain about it, and you perceive one as darker (3) and one as lighter (6) [[COGS 17 Lecture 04 Slides.pdf#page=59|S2.59]].

## Crossover and visual cortex

### Visual fields and the optic chiasm

Each optic nerve divides and goes to both sides of the brain [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]]. When you fixate on a point, your foveas are aligned with it. Anything to the right of that point (the right visual field, RVF) falls on the left side of both retinas, and anything to the left (LVF) falls on the right side of both retinas [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]]. The result: LVF goes to the right brain and RVF to the left brain [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].

| Path | Route |
| --- | --- |
| LVF, right eye | Ipsilateral: right retina side, right LGN, right striate cortex [[COGS 17 Lecture 04B Notes.pdf#page=1\|S3.1]] [[COGS 17 Lecture 04B Slides.pdf#page=2\|S4.2]] |
| LVF, left eye | Contralateral: crosses at the optic chiasm to the right LGN, right striate cortex [[COGS 17 Lecture 04B Notes.pdf#page=1\|S3.1]] [[COGS 17 Lecture 04B Slides.pdf#page=2\|S4.2]] |
| RVF | The same, mirrored: left eye is ipsilateral, right eye is contralateral [[COGS 17 Lecture 04B Slides.pdf#page=2\|S4.2]] |

Only after the information reaches cortex are the two visual fields combined, via the corpus callosum [[COGS 17 Lecture 04B Slides.pdf#page=2|S4.2]] [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]]. The optic nerve axons are those of ganglions and travel to the LGN of the thalamus; the cross-over occurs along the way [[COGS 17 Lecture 04B Slides.pdf#page=8|S4.8]].

> [!figure] Diagram: visual crossover
> Two visual fields (left and right) feed the left and right eyes, which connect to the left and right hemispheres. The diagram labels each field-eye pair as ipsilateral or contralateral to the brain side it reaches. [[COGS 17 Lecture 04B Slides.pdf#page=2|S4.2]]

### Organization of V1

Visual cortex, like all cerebral cortex, has six layers of cells, and layer 4 receives input from the LGN [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].

- **Column**: cells in all six layers that respond to the same "preferred" stimulus, for example lines of one orientation [[COGS 17 Lecture 04B Slides.pdf#page=14|S4.14]] [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].
- **Hypercolumn**: one set of orientation columns with the same receptive field [[COGS 17 Lecture 04B Slides.pdf#page=15|S4.15]]. It includes columns for one full set of orientations, plus "blobs" for color processing from the same retinal area [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].
- **Pairs**: hypercolumns come in pairs (left- or right-eye dominant) with corresponding RFs in the two eyes [[COGS 17 Lecture 04B Slides.pdf#page=16|S4.16]].
- **Retinotopic map**: adjacent hypercolumn pairs have adjacent receptive fields in the retina, a topological map of the retina in V1 [[COGS 17 Lecture 04B Slides.pdf#page=17|S4.17]]. It preserves spatial relationships (A next to B next to C) but not necessarily absolute distances [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]] [[COGS 17 Lecture 04B Slides.pdf#page=3|S4.3]].

### Magnification and imagery

Cortical cells with small RFs fill a disproportionally large area of visual cortex, called the magnification factor. The fovea takes up only .01% of the retina but 8% of V1 [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]]. The fovea is greatly (80X) magnified in V1 [[COGS 17 Lecture 04B Slides.pdf#page=3|S4.3]].

Visual imagery, with no actual input, activates some of the same areas as perception [[COGS 17 Lecture 04B Slides.pdf#page=4|S4.4]]. Visualizing a distant mouse activates the macular (fovea and nearby) map; visualizing a close-up elephant activates the peripheral map too [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].

## Two visual pathways

While the pathways share stops (LGN, V1, V2), their sub-pathways remain largely independent [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].

| | Ventral stream | Dorsal stream |
| --- | --- | --- |
| Other names | Parvocellular, temporal, "Who/What" [[COGS 17 Lecture 04B Notes.pdf#page=1\|S3.1]] | Magnocellular, parietal, "Where/How" [[COGS 17 Lecture 04B Notes.pdf#page=1\|S3.1]] |
| Function | Identifying stimuli: color and detail [[COGS 17 Lecture 04B Notes.pdf#page=1\|S3.1]] [[COGS 17 Lecture 04B Slides.pdf#page=6\|S4.6]] | Visuo-spatial mapping: motion and depth [[COGS 17 Lecture 04B Notes.pdf#page=1\|S3.1]] [[COGS 17 Lecture 04B Slides.pdf#page=6\|S4.6]] |
| Begins at | Cones in and near the fovea (low convergence, 1:1) [[COGS 17 Lecture 04B Notes.pdf#page=1\|S3.1]] [[COGS 17 Lecture 04B Slides.pdf#page=7\|S4.7]] | Rods and cones in the periphery (high convergence, many:1 rods) [[COGS 17 Lecture 04B Notes.pdf#page=1\|S3.1]] [[COGS 17 Lecture 04B Slides.pdf#page=7\|S4.7]] |
| Ganglions | Mostly parvocellular (small) "X" ganglions: small RFs, sustained response [[COGS 17 Lecture 04B Notes.pdf#page=1\|S3.1]] | Mostly magnocellular (large) "Y" ganglions: large RFs, transient response [[COGS 17 Lecture 04B Notes.pdf#page=1\|S3.1]] |
| LGN layers | Layers 3-6 (parvocellular) [[COGS 17 Lecture 04B Slides.pdf#page=9\|S4.9]] | Layers 1 and 2 (magnocellular) [[COGS 17 Lecture 04B Slides.pdf#page=9\|S4.9]] |

```mermaid
flowchart LR
    subgraph Ventral
    A1["Cones in and near fovea"] --> A2["Top 4 layers of LGN"] --> A3["V1"] --> A4["V2"] --> A5["V3"] --> A6["V4"] --> A7["IT"]
    end
    subgraph Dorsal
    B1["Rods and cones in periphery"] --> B2["Bottom 2 layers of LGN"] --> B3["V1"] --> B4["V2"] --> B5["MT"] --> B6["MST"] --> B7["Posterior Parietal"]
    end
```
[[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]]

The LGN is also organized by which eye is dominant in each layer [[COGS 17 Lecture 04B Slides.pdf#page=9|S4.9]]. Some magnocellular axons go first to the superior colliculus in the tectum of the midbrain, which maps the location of visually moving stimuli, and then on to the LGN. This sub-pathway is implicated in "blindsight" [[COGS 17 Lecture 04B Slides.pdf#page=10|S4.10]] [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].

## Ventral stream: detail

To determine shape and texture, visual cortex analyzes the scene by orientations and spatial frequencies [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].

- **V1 simple cells** ("bar detectors") respond best to a bar of a particular orientation in a given receptive field and less well to similar orientations [[COGS 17 Lecture 04B Slides.pdf#page=19|S4.19]] [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].
- **V2 complex cells** respond best to a moving bar of a particular orientation [[COGS 17 Lecture 04B Slides.pdf#page=19|S4.19]].
- **V3** cells respond to combinations of lines [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].

> [!definition] Spatial frequency
> The number of dark-light changes (changes in contrast) per degree of visual (retinal) arc. High spatial frequencies carry detail, low spatial frequencies carry the gross outline. [[COGS 17 Lecture 04B Slides.pdf#page=20|S4.20]] [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]]

The ideal stimulus for these cells is usually a sine wave gradient, which shifts gradually from dark to light to dark at different spatial frequencies [[COGS 17 Lecture 04B Slides.pdf#page=21|S4.21]].

**Spatial frequency channels.** For one image on the retina, simple cells simultaneously respond to different spatial frequencies at different orientations [[COGS 17 Lecture 04B Slides.pdf#page=23|S4.23]]. The scene is coded as simultaneous activity along multiple, semi-independent channels, and combinations of these at multiple orientations form the image used to identify objects and faces [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]]. Further up the path the information is reassembled in an abstract, relational way, so almost any version of a face can be recognized [[COGS 17 Lecture 04B Slides.pdf#page=26|S4.26]].

**Inferior temporal cortex (IT)** is the end of the path and is active in recognizing complex stimuli [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].

- Some cells in the fusiform gyrus respond best to faces. Damage to certain parts of it can cause prosopagnosia, the inability to recognize familiar faces [[COGS 17 Lecture 04B Slides.pdf#page=27|S4.27]] [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].
- Other IT cells respond to objects you are an expert (highly practiced) at discriminating, such as dog breeds or cars [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]].

## Ventral stream: color

Visible light is wavelengths (λ) from about 350 nm to about 700 nm. A prism refracts the wavelengths into the rainbow, ROYGBV [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]]. Short wavelengths look violet and blue, medium green, medium-long yellow, and long orange and red [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]].

### Trichromatic theory (Young-Helmholtz)

There are three cone types (short, medium, long), each with a different type of opsin that determines which wavelengths it responds to [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]] [[COGS 17 Lecture 04B Slides.pdf#page=31|S4.31]]. Each responds best to its own range and less well to adjacent wavelengths, so their response ranges overlap [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]].

> [!figure] Line graph: response of the three cone types across wavelength
> Three overlapping curves plot percentage of maximum response against wavelength in nanometers (400 to 650): short-wavelength cones peak at the left (blue end), medium in the middle (green-yellow), and long toward the right (yellow-red). [[COGS 17 Lecture 04B Slides.pdf#page=31|S4.31]]

Orange (about 630 nm) gives high response from long-wavelength cones, less from medium, and none from short [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]]. So color is coded partly by the ratio of activity across receptor types, which is across-fiber coding [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]].

### Color opponency

The trichromatic signal is recoded into opponent systems: red/green, blue/yellow (and black/white) [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]]. Evidence:

- **Afterimages.** Adapt to red and you see a green afterimage; adapt to green, red; adapt to yellow, blue; adapt to blue, yellow [[COGS 17 Lecture 04B Slides.pdf#page=32|S4.32]].
- **Color blindness.** People are blind to red and green together, or to yellow and blue together, not to one of a pair alone [[COGS 17 Lecture 04B Slides.pdf#page=33|S4.33]] [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]].
- **V1 blobs.** Embedded within each pair of hypercolumns are columns called blobs that process color. One blob is specialized for red and green, the other for blue and yellow [[COGS 17 Lecture 04B Slides.pdf#page=34|S4.34]] [[COGS 17 Lecture 04B Slides.pdf#page=35|S4.35]].

Opponency arises via lateral inhibition, through horizontal cells in the retina and interneurons in the LGN and V1 [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]]. Some ganglion and LGN cells are **opponent cells** with RFs that are R+G-, G+R-, B+Y- or Y+B-. R+G- means red light on the RF increases the response and green light on the same RF decreases it [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]].

```mermaid
flowchart TD
    L["Long wavelength cone (L)"] --> BP1["Bipolar"] --> G1["R+G- ganglion: turned on by Red, off by Green"]
    M["Medium wavelength cone (M)"] --> BP2["Bipolar"] --> G2["G+R- ganglion: turned on by Green, off by Red"]
    H["Horizontal C cells (lateral inhibitors) link the L and M pathways"]
```
[[COGS 17 Lecture 04B Slides.pdf#page=36|S4.36]]

In the absence of inhibition the horizontal "C" cells fire spontaneously, inhibiting neighboring bipolars [[COGS 17 Lecture 04B Slides.pdf#page=37|S4.37]]. Blue/yellow opponency works much the same way: short-wavelength cones are set against medium plus long cones, which respond equally to yellow light [[COGS 17 Lecture 04B Slides.pdf#page=43|S4.43]].

**Double opponent cells** in striate cortex (V1) are created by the convergence of opponent cells from the LGN. Most have an R+G- center and G+R- surround, which makes their optimal stimulus ripe fruit [[COGS 17 Lecture 04B Slides.pdf#page=40|S4.40]] [[COGS 17 Lecture 04B Slides.pdf#page=41|S4.41]] [[COGS 17 Lecture 04B Slides.pdf#page=42|S4.42]] [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]].

### Color constancy

> [!definition] Color constancy
> Recognizing colors under changing light, where the actual wavelengths change. If a whole scene is tinted green you can still identify white, red and blue, as long as you can compare across the scene (not if you see only one object). [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]] [[COGS 17 Lecture 04B Slides.pdf#page=45|S4.45]]

Retinex theory (retina plus cortex): V4 detects and filters out the overall tint of the scene by comparing color and light levels across it, probably through feedback circuits [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]] [[COGS 17 Lecture 04B Slides.pdf#page=45|S4.45]].

## Dorsal stream: motion

Many cells on the route to MT and MST are direction-sensitive: they respond to a stimulus moving in a certain direction [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]]. MT is medial, not on the outer surface of the temporal lobe [[COGS 17 Lecture 04B Slides.pdf#page=47|S4.47]].

Their receptive fields consist mainly of rods, which suit motion because of their convergence and clustering. An image sweeping across several clustered peripheral rods is more likely to trigger a ganglion than one sweeping across scattered, non-convergent cones [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]].

> [!warning] Common confusion: which way does the inhibition run?
> The circuit relies on uni-directional lateral inhibition, which runs in the opposite direction from the motion the circuit detects [[COGS 17 Lecture 04B Slides.pdf#page=61|S4.61]]. The same MT cell that does not react to left-to-right motion across the retina does react to right-to-left motion [[COGS 17 Lecture 04B Slides.pdf#page=54|S4.54]] [[COGS 17 Lecture 04B Slides.pdf#page=60|S4.60]].

> [!figure] Circuit diagram: direction-sensitive motion detector in MT
> A row of cells feeds an MT cell, with a row of lateral inhibitors alongside that inhibit in one direction only (a red arrow marks the direction of inhibition). The circuit is animated step by step for each direction of motion; the steps are not explained in writing. [[COGS 17 Lecture 04B Slides.pdf#page=54|S4.54]] [[COGS 17 Lecture 04B Slides.pdf#page=60|S4.60]]

Other MT cells detect other directions (downward, upward, diagonal, and so on) [[COGS 17 Lecture 04B Slides.pdf#page=62|S4.62]].

In MST, some cells respond best to optic flow: the whole environment streaming toward or away from you, as when you move forward or backward [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]] [[COGS 17 Lecture 04B Slides.pdf#page=63|S4.63]].

Motion is also represented elsewhere. The superior temporal sulcus (STS) is active when you observe biological motion: walking, head movements, facial expressions, gestures [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]] [[COGS 17 Lecture 04B Slides.pdf#page=70|S4.70]].

## Dorsal stream: depth from binocular disparity

> [!definition] Binocular (retinal) disparity
> When both foveas are aligned on a focal point, the farther another point is from it, the greater the disparity (in degrees of visual angle) between where that point falls on the two retinas. [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]]

Demo: line up two fingers with your nose and focus on the closer one. Look with one eye, then the other: the finger you are not focused on seems to shift. Repeat with it farther away, and then focus on the far finger [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]].

A point near the focal point falls on nearly corresponding positions in the two retinas (a few degrees of disparity). A very distant point falls on very different locations (many degrees) [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]]. The visual system uses these disparities to judge relative distance in depth [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]].

> [!example] Worked example: the policeman and the tree
> Focused on the tree, the closer policeman falls about 15° to the right of the fovea in the left eye and about 15° to the left of the fovea in the right eye. The total disparity is 15° + 15° = 30° [[COGS 17 Lecture 04B Slides.pdf#page=66|S4.66]].

**Disparity detectors.** In V2, detectors respond differentially to ranges of disparity (0°, 15°, 30° and so on) within a given RF [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]]. Each detector has a preferred disparity to which it responds most, but also responds to other, overlapping disparities; 0° disparity means the images fall on the same place on both retinas [[COGS 17 Lecture 04B Slides.pdf#page=67|S4.67]]. In MT, disparity detectors respond to ranges of disparity regardless of RF, anywhere on the retina [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]].

> [!figure] Tuning curves: disparity detectors in V2
> Detector response is plotted against degree of disparity (0°, 15°, 30°, 45°, 60°). Several bell-shaped curves, each peaking at a different disparity, overlap one another. [[COGS 17 Lecture 04B Slides.pdf#page=67|S4.67]]

## Higher parietal cortex

Higher parietal cortex integrates vision with touch and proprioception, with connections to premotor and motor cortex in the frontal lobe [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]] [[COGS 17 Lecture 04B Slides.pdf#page=68|S4.68]].

- **Canonical cells** (in AIP, anterior intra-parietal) respond to the affordances of objects: given its size and shape, does the object afford grasping, sitting on, and so on? Activity reverberates with premotor cortex, shaping how the hand approaches [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]] [[COGS 17 Lecture 04B Slides.pdf#page=68|S4.68]].
- **Mirror cells** (in the frontal lobe, premotor cortex) respond to seeing yourself or another perform a familiar action, which promotes imitation [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]] [[COGS 17 Lecture 04B Slides.pdf#page=69|S4.69]].

## Modularity and the binding problem

> [!definition] Module
> A brain area specialized for processing a particular type of information or function. [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]] [[COGS 17 Lecture 04B Slides.pdf#page=72|S4.72]]

For example, MT cells respond to movement and IT cells do not; V4 cells are sensitive to color and MST cells are not [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]]. Other modules include V1, STS, the fusiform gyrus and AIP [[COGS 17 Lecture 04B Slides.pdf#page=72|S4.72]].

If color, shape, location and motion travel along independent pathways to different destinations, how do you perceive a coherent whole, like a blue Frisbee flying at you? This is the **binding problem** [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]] [[COGS 17 Lecture 04B Slides.pdf#page=72|S4.72]]. One possible answer is temporal: cell assemblies across different brain regions synchronize their activity when their inputs come from the same stimulus. The data are preliminary [[COGS 17 Lecture 04B Notes.pdf#page=2|S3.2]] [[COGS 17 Lecture 04B Slides.pdf#page=72|S4.72]].

## Know for the exam

- [ ] Compare rods and cones on number, location, photopigment, color, acuity, sensitivity, motion and pathway [[COGS 17 Lecture 04 Slides.pdf#page=9|S2.9]] [[COGS 17 Lecture 04 Slides.pdf#page=6|S2.6]] [[COGS 17 Lecture 04 Slides.pdf#page=7|S2.7]]
- [ ] Explain isomerization: 11-cis retinal, all-trans retinal, opsin, bleaching, and regeneration [[COGS 17 Lecture 04 Notes.pdf#page=1|S1.1]] [[COGS 17 Lecture 04 Slides.pdf#page=24|S2.24]]
- [ ] Describe the dark current (cGMP, Na+, Ca++, NT release) and how light shuts it down (cGMP to 5'GMP) [[COGS 17 Lecture 04 Slides.pdf#page=13|S2.13]] [[COGS 17 Lecture 04 Slides.pdf#page=27|S2.27]]
- [ ] Explain light and dark adaptation [[COGS 17 Lecture 04 Slides.pdf#page=28|S2.28]]
- [ ] Name the retinal cell types, their potentials and NT effects, and where firing becomes all-or-none [[COGS 17 Lecture 04 Slides.pdf#page=32|S2.32]] [[COGS 17 Lecture 04 Slides.pdf#page=33|S2.33]]
- [ ] Explain why light turns receptors off yet ganglions report light: darkness, bright light, dim light [[COGS 17 Lecture 04 Slides.pdf#page=36|S2.36]] [[COGS 17 Lecture 04 Slides.pdf#page=37|S2.37]] [[COGS 17 Lecture 04 Slides.pdf#page=38|S2.38]]
- [ ] Explain acuity (cones, low convergence) and sensitivity (rods, high convergence, plus more and bigger rods) [[COGS 17 Lecture 04 Slides.pdf#page=41|S2.41]] [[COGS 17 Lecture 04 Slides.pdf#page=46|S2.46]]
- [ ] Define receptive field; describe an excitatory-center, inhibitory-surround RF and its responses [[COGS 17 Lecture 04 Slides.pdf#page=47|S2.47]] [[COGS 17 Lecture 04 Slides.pdf#page=48|S2.48]]
- [ ] Define lateral inhibition and use it to explain simultaneous contrast, including the 3 vs. 6 numbers [[COGS 17 Lecture 04 Slides.pdf#page=58|S2.58]] [[COGS 17 Lecture 04 Slides.pdf#page=59|S2.59]]
- [ ] Trace visual crossover (LVF to right brain, RVF to left brain), the chiasm and the corpus callosum [[COGS 17 Lecture 04B Slides.pdf#page=2|S4.2]] [[COGS 17 Lecture 04B Notes.pdf#page=1|S3.1]]
- [ ] Define column, hypercolumn, retinotopic map and magnification in V1 [[COGS 17 Lecture 04B Slides.pdf#page=14|S4.14]] [[COGS 17 Lecture 04B Slides.pdf#page=15|S4.15]] [[COGS 17 Lecture 04B Slides.pdf#page=17|S4.17]] [[COGS 17 Lecture 04B Slides.pdf#page=3|S4.3]]
- [ ] Contrast the ventral (parvocellular, who/what) and dorsal (magnocellular, where/how) pathways [[COGS 17 Lecture 04B Slides.pdf#page=6|S4.6]] [[COGS 17 Lecture 04B Slides.pdf#page=7|S4.7]] [[COGS 17 Lecture 04B Slides.pdf#page=9|S4.9]]
- [ ] Describe simple cells, complex cells, spatial frequency and spatial frequency channels; fusiform gyrus and prosopagnosia [[COGS 17 Lecture 04B Slides.pdf#page=19|S4.19]] [[COGS 17 Lecture 04B Slides.pdf#page=20|S4.20]] [[COGS 17 Lecture 04B Slides.pdf#page=23|S4.23]] [[COGS 17 Lecture 04B Slides.pdf#page=27|S4.27]]
- [ ] Explain trichromatic theory, color opponency (afterimages, color blindness, R+G- cells), double opponent cells and color constancy [[COGS 17 Lecture 04B Slides.pdf#page=31|S4.31]] [[COGS 17 Lecture 04B Slides.pdf#page=32|S4.32]] [[COGS 17 Lecture 04B Slides.pdf#page=36|S4.36]] [[COGS 17 Lecture 04B Slides.pdf#page=42|S4.42]] [[COGS 17 Lecture 04B Slides.pdf#page=45|S4.45]]
- [ ] Explain the direction-sensitive motion circuit in MT, optic flow in MST and biological motion in STS [[COGS 17 Lecture 04B Slides.pdf#page=61|S4.61]] [[COGS 17 Lecture 04B Slides.pdf#page=63|S4.63]] [[COGS 17 Lecture 04B Slides.pdf#page=70|S4.70]]
- [ ] Explain binocular disparity and disparity detectors, with the 15° + 15° = 30° example [[COGS 17 Lecture 04B Slides.pdf#page=66|S4.66]] [[COGS 17 Lecture 04B Slides.pdf#page=67|S4.67]]
- [ ] Describe canonical cells and mirror cells [[COGS 17 Lecture 04B Slides.pdf#page=68|S4.68]] [[COGS 17 Lecture 04B Slides.pdf#page=69|S4.69]]
- [ ] State the binding problem and the temporal (synchrony) proposal [[COGS 17 Lecture 04B Slides.pdf#page=72|S4.72]]
