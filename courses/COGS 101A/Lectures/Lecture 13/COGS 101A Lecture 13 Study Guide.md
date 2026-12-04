# COGS 101A Lecture 13: Colors and objects

## What this lecture is about

Opponent-process theory explains color afterimages through adaptation, and the two color theories turn out to describe different stages of the visual system. The second half asks how features become whole objects: where in the brain objects are found, how the "what" and "where/how" pathways were separated, how neurons might code objects, and two models of object representation. ([[COGS 101A Lecture 13 Slides.pdf#page=3|S3]])

## Finishing opponent-process theory

### Opponent neurons

Single-cell recordings in the 1950s found opponent neurons. They sit in the retina, the LGN (parvocellular and koniocellular layers) and later in cortex. They respond with excitation to one range of wavelengths and with inhibition to other specific wavelengths. Their receptive fields can combine in cortex. ([[COGS 101A Lecture 13 Slides.pdf#page=4|S4]])

The discovery supported opponent-process theory but changed the proposed cell types slightly: there are no black/white opponent cells. ([[COGS 101A Lecture 13 Slides.pdf#page=5|S5]])

### Color adaptation and the afterimage

Staring at a white screen means seeing achromatic color: all wavelengths of light, at high reflectance and intensity. ([[COGS 101A Lecture 13 Slides.pdf#page=6|S6]]) Before any adaptation, the four opponent cell types (B+Y-, Y+B-, R+G-, G+R-) respond to white light at the same medium level. ([[COGS 101A Lecture 13 Slides.pdf#page=7|S7]])

Adapting works like the earlier selective adaptation experiment: neurons that respond strongly for a period become fatigued and afterward fire below baseline when the stimulus is removed. ([[COGS 101A Lecture 13 Slides.pdf#page=9|S9]])

> [!example] Worked example: the red square
> 1. Stare at a red square. ([[COGS 101A Lecture 13 Slides.pdf#page=10|S10]])
> 2. While adapting to red, the R+G- cells are strongly excited and Y+B- cells are excited more weakly. G+R- cells are inhibited. B+Y- cells fire only spontaneously. ([[COGS 101A Lecture 13 Slides.pdf#page=12|S12]])
> 3. Return to a white background. R+G- and Y+B- are fatigued and fire less. G+R- rebounds from inhibition and fires more. ([[COGS 101A Lecture 13 Slides.pdf#page=13|S13]])
> 4. The result is the perception of blueish-green. In the bar chart, G+R- is highest, B+Y- is medium, Y+B- is low and R+G- is lowest. ([[COGS 101A Lecture 13 Slides.pdf#page=13|S13]])

The rebound step is the part to remember: a cell that was inhibited by the adapting color fires more once that color is removed. ([[COGS 101A Lecture 13 Slides.pdf#page=9|S9]], [[COGS 101A Lecture 13 Slides.pdf#page=13|S13]])

### How the brain builds opponent cells

Simple neural circuits can be built from receptors converging on bipolar cells in the retina to form opponent receptive fields. The real story is much more complicated and involves inputs from rods and ipRGCs. ([[COGS 101A Lecture 13 Slides.pdf#page=14|S14]]) The models in this class are from the classic hierarchical model; modern parallel or recurrent models are not covered. ([[COGS 101A Lecture 13 Slides.pdf#page=14|S14]])

> [!warning] Common confusion
> An opponent circuit such as +L -M does not map directly to the experience of red. Opponent cells may instead quantify the difference in wavelengths present, which helps construct a color experience. ([[COGS 101A Lecture 13 Slides.pdf#page=15|S15]])

### Are the two color theories compatible?

Yes, because each describes a physiological mechanism at a different stage. Trichromatic theory explains the responses of the cones in the retina. Opponent-process theory explains the neural response of cells with those cones in their receptive fields, and these signals affect activity in the retina, LGN and cortex. ([[COGS 101A Lecture 13 Slides.pdf#page=16|S16]])

### Where color perception happens

There is no single module for color perception. Color is "created" by the interaction of many brain areas. ([[COGS 101A Lecture 13 Slides.pdf#page=17|S17]])

- Cortical cells in V1, V2 and V4 may respond to specific wavelengths or have opponent responses. ([[COGS 101A Lecture 13 Slides.pdf#page=17|S17]])
- These cells usually also respond to forms and orientations, and cortical cells that respond to color may also respond to white. ([[COGS 101A Lecture 13 Slides.pdf#page=17|S17]])
- Color processing seems independent of face and place processing in cortical areas (Lafer-Sousa et al., 2016). ([[COGS 101A Lecture 13 Slides.pdf#page=17|S17]])
- Damage to some areas (like V4) can result in cerebral achromatopsia, an inability to perceive color. ([[COGS 101A Lecture 13 Slides.pdf#page=17|S17]])

## From features to objects

The problem: we need to categorize (identify) things in the environment and understand how to interact with them. The open question is how perception of features (bars of light, colors) becomes recognition of whole objects, and where in the brain to start looking. ([[COGS 101A Lecture 13 Slides.pdf#page=18|S18]])

The pathways already covered produce basic features: the ganglion axon pathway, the LGN, striate cortex (V1), a hierarchical organization and feature detectors. Objects themselves are not found in these. ([[COGS 101A Lecture 13 Slides.pdf#page=19|S19]])

### Clues from patients and monkeys

- Stroke patients with visual agnosia pointed to the inferior temporal lobe as involved in object recognition. ([[COGS 101A Lecture 13 Slides.pdf#page=20|S20]])
- Stroke patients with parietal lobe damage had difficulty with spatial relationships and remembering landmarks. ([[COGS 101A Lecture 13 Slides.pdf#page=20|S20]])
- Monkeys have similar visual brain anatomy, which suggests an animal model of visual object detection and recognition. The figure shows human and macaque brains side by side, with inferior temporal regions in orange and parietal regions in purple. ([[COGS 101A Lecture 13 Slides.pdf#page=20|S20]])

### The ablation method (Ungerleider & Mishkin, 1982)

Ungerleider & Mishkin (1982) tested this functional separation in monkeys with ablation studies in three steps. ([[COGS 101A Lecture 13 Slides.pdf#page=21|S21]])

1. Train an animal on a task that shows its perceptual abilities, then measure its behavior. ([[COGS 101A Lecture 13 Slides.pdf#page=21|S21]])
2. Remove or destroy (ablate) a specific part of the brain. ([[COGS 101A Lecture 13 Slides.pdf#page=21|S21]])
3. Test the animal again to see whether its results change. ([[COGS 101A Lecture 13 Slides.pdf#page=21|S21]])

The change in behavior shows which brain areas are associated with which behaviors. ([[COGS 101A Lecture 13 Slides.pdf#page=21|S21]])

### The two streams

| Task | What the monkey did | Lesion | Result | Pathway named |
| --- | --- | --- | --- | --- |
| Object discrimination | Recognized an object as a target, rewarded with food | Inferior temporal lobe | Trouble with the task | "What pathway" ([[COGS 101A Lecture 13 Slides.pdf#page=22\|S22]]) |
| Landmark discrimination | Picked the food well next to a cylinder (landmark) | Parietal lobe | Trouble with the task | "Where pathway" ([[COGS 101A Lecture 13 Slides.pdf#page=22\|S22]]) |

([[COGS 101A Lecture 13 Slides.pdf#page=22|S22]])

The "what" area was critical for target identification. The "where" area was necessary for using landmarks and spatial relationships. ([[COGS 101A Lecture 13 Slides.pdf#page=22|S22]])

Two further names to know: the where/how pathway is also called the dorsal pathway and seems implicated in action, or "how" we do things. The what pathway is also called the ventral pathway. ([[COGS 101A Lecture 13 Slides.pdf#page=30|S30]]) Both pathways originate in the retina and continue through ganglion cells to the LGN. Whether specific ganglion cells are involved is left as an open question. Both have many interconnections and receive feedback from higher brain areas. ([[COGS 101A Lecture 13 Slides.pdf#page=30|S30]])

> [!example] Worked example: locating a lesion
> A stroke patient has trouble using landmark information when driving but can still name objects on a map. Landmark use is the where/how pathway, so the likely damage is in the parietal lobe. ([[COGS 101A Lecture 13 Slides.pdf#page=29|S29]], [[COGS 101A Lecture 13 Slides.pdf#page=22|S22]])

### Isolating the streams in people

Neuropsychology uses natural experiments: brain injury (for example stroke) or illness that causes people to lose specific functions while retaining others. ([[COGS 101A Lecture 13 Slides.pdf#page=23|S23]])

> [!definition] Dissociation
> One function or ability is absent after specific brain damage while another is still present. ([[COGS 101A Lecture 13 Slides.pdf#page=23|S23]])

Take a person who loses the ability to name objects: do they also lose the ability to determine locations? ([[COGS 101A Lecture 13 Slides.pdf#page=23|S23]])

- If one injury removes both abilities, the abilities may be related and associated with the same brain mechanism. ([[COGS 101A Lecture 13 Slides.pdf#page=23|S23]])
- If an injury removes only one function, different brain areas may implement the two functions. The region is associated with one ability and dissociated from the other. ([[COGS 101A Lecture 13 Slides.pdf#page=23|S23]])

To demonstrate independence of the what and where/how pathways, a double dissociation of function is needed (Milner & Goodale, 1995). ([[COGS 101A Lecture 13 Slides.pdf#page=24|S24]])

| Type | Meaning | Limit |
| --- | --- | --- |
| Single dissociation | Two functions seem independent and involve different brain mechanisms | The functions may still be related ([[COGS 101A Lecture 13 Slides.pdf#page=24\|S24]]) |
| Double dissociation | Two functions involve different brain mechanisms and operate independently; requires two individuals | Open question: are the behaviors really different, and accomplished by different "modules" ([[COGS 101A Lecture 13 Slides.pdf#page=25\|S25]]) |

Table 4.2 gives the pattern. Alice, with temporal lobe damage (ventral stream), cannot name objects but can determine their locations. Bert, with parietal lobe damage (dorsal stream), can name objects but cannot determine their locations. ([[COGS 101A Lecture 13 Slides.pdf#page=25|S25]])

> [!warning] Common confusion
> One patient (Alice alone) gives only a single dissociation. The double dissociation needs two individuals with opposite patterns. ([[COGS 101A Lecture 13 Slides.pdf#page=25|S25]])

### Dissociation in intact brains: the Ponzo illusion

Dissociations can also be shown in people with intact brains (Ganel et al., 2008). Visual illusions separate object visual judgments (perceptual identity information) from action information. ([[COGS 101A Lecture 13 Slides.pdf#page=26|S26]]) In the Ponzo illusion, line 2 appears longer than line 1, but line 1 is actually longer; the background causes the illusion. ([[COGS 101A Lecture 13 Slides.pdf#page=26|S26]])

The same stimuli were presented under two tasks. ([[COGS 101A Lecture 13 Slides.pdf#page=27|S27]])

| Task | Instruction | Pathway |
| --- | --- | --- |
| Length estimate | Use finger and thumb to estimate the size of each line | What pathway (perception) ([[COGS 101A Lecture 13 Slides.pdf#page=27\|S27]]) |
| Grasping | Use finger and thumb to grasp each line | Where/how pathway (action) ([[COGS 101A Lecture 13 Slides.pdf#page=27\|S27]]) |

([[COGS 101A Lecture 13 Slides.pdf#page=27|S27]])

Participants doing the length estimate task fell victim to the illusion. The same people were more accurate during the grasping task. This supports the idea that perception and action are implemented differently, but it does not prove independence. ([[COGS 101A Lecture 13 Slides.pdf#page=27|S27]]) In the bar chart, the length estimates show the short line (2) estimated larger than the long line (1), while the grasping bars show the long line larger. ([[COGS 101A Lecture 13 Slides.pdf#page=27|S27]])

## Looking for objects: sensory codes

Because the monkey data point to the ventral pathway, the search for object representations starts there. The plan is multiple single-cell recordings beginning in the inferotemporal cortex (IT). ([[COGS 101A Lecture 13 Slides.pdf#page=31|S31]]) Before looking, we must define the sensory codes that could represent objects and how those codes fit into theoretical models of object perception. ([[COGS 101A Lecture 13 Slides.pdf#page=32|S32]])

| Code | What it means | Notes |
| --- | --- | --- |
| Specificity coding | A single neuron represents each object | In the figure, each face drives a different single cell (cells 4, 9 and 6) and the figure is crossed out ([[COGS 101A Lecture 13 Slides.pdf#page=33\|S33]]). The figure title also labels it the "Grandmother Cell" ([[COGS 101A Lecture 13 Slides.pdf#page=33\|S33]]). |
| Distributed coding | Representations are firing patterns of many groups of neurons | More efficient: fewer neurons represent more stimuli via more combinations of activity. More resistant to damage ([[COGS 101A Lecture 13 Slides.pdf#page=34\|S34]]). |
| Sparse coding | A version of distributed coding that constrains the number of neuron groups | Fewer groups needed ([[COGS 101A Lecture 13 Slides.pdf#page=35\|S35]]) |
| Population coding | Another form of distributed coding | A larger, more expansive set of neurons; more groups in any representation ([[COGS 101A Lecture 13 Slides.pdf#page=35\|S35]]) |

The figure adapted from Reddy & Kanwisher (2006) contrasts sparse and population coding on brain images and firing-response bar charts. In the sparse example few neurons respond strongly to objects A and B, and in the population example many neurons respond. The figure has no further explanation. ([[COGS 101A Lecture 13 Slides.pdf#page=36|S36]])

> [!example] Worked example: naming the code
> A small set of neurons consistently fires to pictures of one actor. More than one neuron responds, but few in number, so this is sparse coding. It could also be called distributed, but sparse is more specific. ([[COGS 101A Lecture 13 Slides.pdf#page=38|S38]])

> [!warning] Common confusion
> Sparse and population coding are both distributed coding. They differ in how many neuron groups take part: fewer for sparse, more for population. ([[COGS 101A Lecture 13 Slides.pdf#page=35|S35]])

## Models of object perception

| Model | Claim | View | Expected code |
| --- | --- | --- | --- |
| Domain specificity | Certain brain regions are dedicated to specific categories (domains) of objects, such as faces, animals, tools | Nativist: more modularity, less plasticity | More sparse codes ([[COGS 101A Lecture 13 Slides.pdf#page=39\|S39]]) |
| Property-based | Object knowledge is linked to sensory and motor attributes of the item, which is more than its physical features | Constructivist/embodied cognition: less modularity, more plasticity | More population codes ([[COGS 101A Lecture 13 Slides.pdf#page=39\|S39]]) |

([[COGS 101A Lecture 13 Slides.pdf#page=39|S39]])

Challenges in object perception and the Gestalt approach to object perception are agenda items only; they are not developed further. ([[COGS 101A Lecture 13 Slides.pdf#page=3|S3]])

## Know for the exam

- [ ] Explain, with the R+G-, Y+B-, B+Y- and G+R- cells, why adapting to red and then looking at white produces a blueish-green afterimage (fatigue and rebound). ([[COGS 101A Lecture 13 Slides.pdf#page=13|S13]])
- [ ] State where opponent neurons are found and how they respond. ([[COGS 101A Lecture 13 Slides.pdf#page=4|S4]])
- [ ] Say how trichromatic and opponent-process theory fit together. ([[COGS 101A Lecture 13 Slides.pdf#page=16|S16]])
- [ ] Explain why there is no single color module, and name cerebral achromatopsia. ([[COGS 101A Lecture 13 Slides.pdf#page=17|S17]])
- [ ] Describe the ablation method and the Ungerleider & Mishkin results: inferior temporal lobe and the what pathway, parietal lobe and the where pathway. ([[COGS 101A Lecture 13 Slides.pdf#page=22|S22]])
- [ ] Give the dorsal and ventral names and functions of the two pathways. ([[COGS 101A Lecture 13 Slides.pdf#page=30|S30]])
- [ ] Define dissociation, single dissociation and double dissociation, and read Alice and Bert. ([[COGS 101A Lecture 13 Slides.pdf#page=25|S25]])
- [ ] Describe the Ponzo illusion length estimate versus grasping result and what it does and does not show. ([[COGS 101A Lecture 13 Slides.pdf#page=27|S27]])
- [ ] Distinguish specificity, distributed, sparse and population coding. ([[COGS 101A Lecture 13 Slides.pdf#page=35|S35]])
- [ ] Contrast domain specificity and property-based models on modularity, plasticity and expected code. ([[COGS 101A Lecture 13 Slides.pdf#page=39|S39]])
