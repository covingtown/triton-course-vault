# COGS 101A Lecture 14: More on Objects

## What this lecture is about

Object perception starts from the ventral pathway: the search for object representations begins in inferotemporal cortex (IT). Face-selective cells, the fusiform face area, and neighboring regions for places and bodies make a case for brain modules, while training effects on the fusiform gyrus make a case for plasticity. The topic closes with why object perception is hard to model: ambiguity of the retinal image, occlusion, and changes of viewpoint. ([[COGS 101A Lecture 14 Slides.pdf#page=5|S5]], [[COGS 101A Lecture 14 Slides.pdf#page=14|S14]], [[COGS 101A Lecture 14 Slides.pdf#page=16|S16]], [[COGS 101A Lecture 14 Slides.pdf#page=17|S17]], [[COGS 101A Lecture 14 Slides.pdf#page=23|S23]], [[COGS 101A Lecture 14 Slides.pdf#page=26|S26]], [[COGS 101A Lecture 14 Slides.pdf#page=27|S27]])

## Review: the search for object codes

The ventral (what) pathway is the place to look for object representations, using multiple single-cell recordings that begin in IT. The question is what firing patterns would be expected. ([[COGS 101A Lecture 14 Slides.pdf#page=4|S4]], [[COGS 101A Lecture 14 Slides.pdf#page=5|S5]]) Before looking, the possible sensory codes have to be defined, along with how they fit into theoretical models of object perception. ([[COGS 101A Lecture 14 Slides.pdf#page=6|S6]])

| Code | What it means | Notes |
| --- | --- | --- |
| Specificity coding | A single neuron represents each object | ([[COGS 101A Lecture 14 Slides.pdf#page=7\|S7]]) |
| Distributed coding | Representations are firing patterns of many groups of neurons | More efficient, since fewer neurons can represent more stimuli through more combinations of activity, and more resistant to damage ([[COGS 101A Lecture 14 Slides.pdf#page=8\|S8]]) |
| Sparse coding | A form of distributed coding with constraints on the number of neuron groups | Fewer groups needed ([[COGS 101A Lecture 14 Slides.pdf#page=9\|S9]]) |
| Population coding | A form of distributed coding | A larger, more expansive set of neurons; more groups in any representation ([[COGS 101A Lecture 14 Slides.pdf#page=9\|S9]]) |

The figure adapted from Reddy & Kanwisher (2006) contrasts sparse and population coding; it has no further explanation. ([[COGS 101A Lecture 14 Slides.pdf#page=10|S10]])

> [!example] Worked example: naming the code
> A small set of neurons consistently fires to pictures of one actor. More than one neuron responds, but few in number, so the code is sparse. It could also be called distributed, but sparse is more specific. ([[COGS 101A Lecture 14 Slides.pdf#page=12|S12]])

### Two models of object representation

| Model | Claim | View | Expected code |
| --- | --- | --- | --- |
| Domain specificity | Certain brain regions are dedicated to specific categories (domains) of objects, such as faces, animals, tools | Nativist: more modularity, less plasticity | More sparse codes ([[COGS 101A Lecture 14 Slides.pdf#page=13\|S13]]) |
| Property-based | Object knowledge is linked to sensory and motor attributes of the item, which is more than its physical features | Constructivist/embodied cognition: less modularity, more plasticity | More population codes ([[COGS 101A Lecture 14 Slides.pdf#page=13\|S13]]) |

Property-based models favor greater plasticity and predict more population codes and fewer sparse codes. ([[COGS 101A Lecture 14 Slides.pdf#page=21|S21]])

## Faces in the brain

### Face cells in monkey IT

Rolls & Tovee (1995) recorded from IT neurons in monkeys and found that many cells responded best to faces. ([[COGS 101A Lecture 14 Slides.pdf#page=14|S14]]) An additional study found that 97% of cells in IT were selective for faces. ([[COGS 101A Lecture 14 Slides.pdf#page=14|S14]]) The bar chart shows a firing rate near 18 for faces and a rate at or just below zero for nonfaces. ([[COGS 101A Lecture 14 Slides.pdf#page=15|S15]])

### The fusiform face area (FFA)

An fMRI study found that humans have a facial recognition area in the fusiform gyrus, directly under the IT. It is called the fusiform face area (FFA) (Kanwisher et al., 1997). Whether it is a face module is left as an open question. ([[COGS 101A Lecture 14 Slides.pdf#page=16|S16]]) The graph of FFA response plots percent signal change for six pictured stimuli, A to F. It has no further explanation. ([[COGS 101A Lecture 14 Slides.pdf#page=16|S16]])

### Experience changes the FFA

fMRI experiments show that training (experience) tunes FFA neurons to respond to novel or non-face stimuli. ([[COGS 101A Lecture 14 Slides.pdf#page=17|S17]])

- In one study, people were trained to distinguish and recognize Greebles, and the fusiform gyrus responded to the artificial Greebles after 7 hours of training. ([[COGS 101A Lecture 14 Slides.pdf#page=17|S17]])
- FFA neurons have also been shown to respond to cars in people who have expertise in identifying cars. ([[COGS 101A Lecture 14 Slides.pdf#page=17|S17]])
- This expertise hypothesis is taken as evidence for property-based theories (Gauthier et al., 1999). ([[COGS 101A Lecture 14 Slides.pdf#page=17|S17]])

In the bar chart, the FFA response to Greebles is low before training and higher after training, while the response to faces is lower after training than before. ([[COGS 101A Lecture 14 Slides.pdf#page=17|S17]])

### Is the FFA computationally specialized for faces?

Biologically inspired neural networks can be trained on faces or on objects and then tested on cars. Kanwisher and colleagues (2023) found that a deep convolutional neural network (CNN) identified cars better if it had first been trained on objects rather than faces. They argue that systems optimize for specific functions, so it is implausible that the brain has a generalized system that is suboptimal. ([[COGS 101A Lecture 14 Slides.pdf#page=18|S18]])

> [!warning] Common confusion
> The counterpoint is that the result also shows the same architecture can do both. ([[COGS 101A Lecture 14 Slides.pdf#page=18|S18]])

### Prosopagnosia

Damage to the FFA from stroke, tumor or other injury may cause prosopagnosia, the inability to recognize or distinguish faces, even your own. ([[COGS 101A Lecture 14 Slides.pdf#page=19|S19]]) Three points qualify this:

- It is only a visual deficit: hearing a voice can allow identification. ([[COGS 101A Lecture 14 Slides.pdf#page=19|S19]])
- Prosopagnosia can also occur with damage to other areas, so there is no double dissociation. ([[COGS 101A Lecture 14 Slides.pdf#page=19|S19]])
- Other areas involved in facial recognition are the superior temporal sulcus, inferior occipital lobe, amygdala, temporal pole and frontal areas. ([[COGS 101A Lecture 14 Slides.pdf#page=19|S19]])

### Seeing faces that are not there

Pareidolia is the phenomenon of perceiving a vague stimulus as something of importance. The visual system may be biased to create (recognize) a perception that is ambiguous in the stimulus. ([[COGS 101A Lecture 14 Slides.pdf#page=22|S22]]) The examples shown are a piece of toast, a cookie and a cloud. ([[COGS 101A Lecture 14 Slides.pdf#page=22|S22]])

## Other suggested modules

| Area | Location | Responds best to |
| --- | --- | --- |
| Parahippocampal place area (PPA) | Parahippocampal cortex | Spatial layout, including buildings and places ([[COGS 101A Lecture 14 Slides.pdf#page=23\|S23]]) |
| Extrastriate body area (EBA) | Occipitotemporal cortex | Pictures of full bodies and body parts, not faces ([[COGS 101A Lecture 14 Slides.pdf#page=23\|S23]]) |

### Binocular rivalry (Tong et al., 1998)

1. Each picture is shown to a different eye at the same time: a house to one eye and a face to the other. You can be aware of only one at a time. ([[COGS 101A Lecture 14 Slides.pdf#page=24|S24]])
2. Participants press a button to indicate what they perceive. ([[COGS 101A Lecture 14 Slides.pdf#page=24|S24]])
3. fMRI shows an increase in activity in the parahippocampal place area for the house and in the fusiform face area for the face. ([[COGS 101A Lecture 14 Slides.pdf#page=24|S24]])

Perception and recognition therefore correlate with specific brain activity. ([[COGS 101A Lecture 14 Slides.pdf#page=24|S24]])

## Why object perception models fall short

Feature detectors in V1 exist, and specific brain areas seem to respond to stimulus classes. Yet we cannot simply build a model that combines these levels to represent all objects: deep convolutional neural networks perform very well on specific categories such as faces but do not tend to generalize well (Poggio & Bizzi, 2004). ([[COGS 101A Lecture 14 Slides.pdf#page=25|S25]])

Three reasons object perception is hard:

1. **Ambiguous stimulus on the receptors.** An image on the retina can be caused by an infinite number of objects, so many different distal stimuli can create a similar proximal stimulus. ([[COGS 101A Lecture 14 Slides.pdf#page=26|S26]])
2. **Hidden or blurred objects.** Occlusions are common in the environment. ([[COGS 101A Lecture 14 Slides.pdf#page=26|S26]])
3. **Different viewpoints.** Viewpoint invariance is the ability to recognize an object regardless of viewpoint or perspective, and it is still a difficult task for computers. ([[COGS 101A Lecture 14 Slides.pdf#page=27|S27]])

> [!definition] Inverse projection problem
> An image on the retina can be caused by an infinite number of objects. ([[COGS 101A Lecture 14 Slides.pdf#page=26|S26]])

These problems assume that the task is finding whole objects rather than features or properties. ([[COGS 101A Lecture 14 Slides.pdf#page=27|S27]])

## Know for the exam

- [ ] Describe the Rolls & Tovee (1995) result and the 97% figure for IT. ([[COGS 101A Lecture 14 Slides.pdf#page=14|S14]])
- [ ] Define the FFA, say where it is, and explain how Greeble and car-expert training support property-based theories. ([[COGS 101A Lecture 14 Slides.pdf#page=16|S16]], [[COGS 101A Lecture 14 Slides.pdf#page=17|S17]])
- [ ] Define prosopagnosia and explain why it does not give a double dissociation. ([[COGS 101A Lecture 14 Slides.pdf#page=19|S19]])
- [ ] Define pareidolia. ([[COGS 101A Lecture 14 Slides.pdf#page=22|S22]])
- [ ] Name the PPA and EBA and what each responds to. ([[COGS 101A Lecture 14 Slides.pdf#page=23|S23]])
- [ ] Describe the Tong et al. (1998) binocular rivalry experiment and its result. ([[COGS 101A Lecture 14 Slides.pdf#page=24|S24]])
- [ ] Contrast domain specificity and property-based models on modularity, plasticity and expected code. ([[COGS 101A Lecture 14 Slides.pdf#page=13|S13]], [[COGS 101A Lecture 14 Slides.pdf#page=21|S21]])
- [ ] Define the inverse projection problem, occlusion and viewpoint invariance. ([[COGS 101A Lecture 14 Slides.pdf#page=26|S26]], [[COGS 101A Lecture 14 Slides.pdf#page=27|S27]])
