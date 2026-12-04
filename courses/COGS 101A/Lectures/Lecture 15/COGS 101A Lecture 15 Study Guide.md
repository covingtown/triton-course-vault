# COGS 101A Lecture 15: Objects, part 3

## What this lecture is about

Bottom-up accounts of object perception are not enough. Top-down organization fills the gap, through apparent movement and how it led to Gestalt psychology, the eight Gestalt principles, figure-ground segregation, and how scenes are understood through gist, global image features and learned regularities. It ends with theories and physiology that bring prior experience into perception: unconscious inference, predictive coding and contextual modulation in V1. ([[COGS 101A Lecture 15 Slides.pdf#page=3|S3]], [[COGS 101A Lecture 15 Slides.pdf#page=8|S8]], [[COGS 101A Lecture 15 Slides.pdf#page=9|S9]], [[COGS 101A Lecture 15 Slides.pdf#page=12|S12]], [[COGS 101A Lecture 15 Slides.pdf#page=21|S21]], [[COGS 101A Lecture 15 Slides.pdf#page=24|S24]], [[COGS 101A Lecture 15 Slides.pdf#page=33|S33]], [[COGS 101A Lecture 15 Slides.pdf#page=36|S36]], [[COGS 101A Lecture 15 Slides.pdf#page=37|S37]], [[COGS 101A Lecture 15 Slides.pdf#page=41|S41]])

## Why object perception is hard

Three problems make object perception hard in the real world. ([[COGS 101A Lecture 15 Slides.pdf#page=4|S4]], [[COGS 101A Lecture 15 Slides.pdf#page=5|S5]])

1. The stimulus on the receptors is ambiguous. The inverse projection problem is that an image on the retina can be caused by an infinite number of objects, so many different distal stimuli can create a similar proximal stimulus. ([[COGS 101A Lecture 15 Slides.pdf#page=4|S4]])
2. Objects can be hidden or blurred, because occlusions are common in the environment. ([[COGS 101A Lecture 15 Slides.pdf#page=4|S4]])
3. Objects look different from alternative viewpoints. Viewpoint invariance is the ability to recognize an object regardless of viewpoint, and it is still a difficult task for computers. ([[COGS 101A Lecture 15 Slides.pdf#page=5|S5]])

These problems assume the goal is finding whole objects, not features or properties. ([[COGS 101A Lecture 15 Slides.pdf#page=5|S5]])

The models so far generally assume a bottom-up processing strategy that arrives at a unique identity for each object. Top-down information also influences perception, so theories need to take greater account of prior experience. ([[COGS 101A Lecture 15 Slides.pdf#page=8|S8]])

The region most responsive to a picture of a building is the parahippocampal cortex, called the parahippocampal place area (PPA). ([[COGS 101A Lecture 15 Slides.pdf#page=7|S7]])

## From structuralism to Gestalt psychology

Structuralism, established by Wilhelm Wundt in the late 1800s, held that perceptions are created by combining elements called "sensations". It is a hierarchical, well-ordered and strongly bottom-up approach. It could not explain apparent movement. ([[COGS 101A Lecture 15 Slides.pdf#page=9|S9]])

> [!definition] Apparent movement
> Motion is perceived when separated objects (dots, bars) flash in different locations, without the connecting sensory atoms that structuralism predicts. ([[COGS 101A Lecture 15 Slides.pdf#page=10|S10]])

In the demonstration, a line flashes on the left, there are 50 ms of darkness, and a line flashes on the right. The perception is movement from left to right. ([[COGS 101A Lecture 15 Slides.pdf#page=10|S10]]) Apparent movement works for many different images, such as animated gifs, is the basis for motion pictures, and stimulated the founding of Gestalt psychology in the 1920s. ([[COGS 101A Lecture 15 Slides.pdf#page=11|S11]])

## Gestalt principles

The Gestalt claim is that the whole is more than the sum of the parts. Perception is not built up from sensations but results from perceptual organization, a strong top-down influence. The mind makes simple assumptions (predictions) about objects in order to recognize them. ([[COGS 101A Lecture 15 Slides.pdf#page=12|S12]])

Eight principles of organization have been offered. They are heuristics the mind applies to organize the environment. ([[COGS 101A Lecture 15 Slides.pdf#page=12|S12]])

| Principle | Statement | Example |
| --- | --- | --- |
| 1. Pragnanz (good figure, simplicity) | Every stimulus is experienced as simply as possible; the easiest interpretation takes fewer cognitive resources ([[COGS 101A Lecture 15 Slides.pdf#page=13\|S13]]) | Overlapping circles (the Olympic rings drawing) seen as whole circles; a version cut into odd pieces is crossed out ([[COGS 101A Lecture 15 Slides.pdf#page=13\|S13]]) |
| 2. Similarity | Similar things are grouped together; color is one measure, but it could be shape, orientation and so on ([[COGS 101A Lecture 15 Slides.pdf#page=14\|S14]]) | A grid of dots grouped into columns when colors alternate ([[COGS 101A Lecture 15 Slides.pdf#page=14\|S14]]) |
| 3. Good continuation | Connected points resulting in straight or smooth curves belong together; lines are seen as following the smoothest path, even in complex images ([[COGS 101A Lecture 15 Slides.pdf#page=15\|S15]]) | None described |
| 4. Common region | Elements in the same defined (for example circled) region tend to be grouped together ([[COGS 101A Lecture 15 Slides.pdf#page=16\|S16]]) | Pairs of dots inside ovals ([[COGS 101A Lecture 15 Slides.pdf#page=16\|S16]]) |
| 5. Proximity | Things near each other are grouped together ([[COGS 101A Lecture 15 Slides.pdf#page=16\|S16]]) | Dots shown in figure (b) ([[COGS 101A Lecture 15 Slides.pdf#page=16\|S16]]) |
| 6. Uniform connectedness | Connected regions of visual stimuli are perceived as a single unit ([[COGS 101A Lecture 15 Slides.pdf#page=16\|S16]]) | Pairs of dots joined by a line ([[COGS 101A Lecture 15 Slides.pdf#page=16\|S16]]) |
| 7. Meaningfulness or familiarity | Stimuli form groups if they appear familiar or meaningful ([[COGS 101A Lecture 15 Slides.pdf#page=17\|S17]]) | A painting ([[COGS 101A Lecture 15 Slides.pdf#page=17\|S17]]) |
| 8. Common fate | Things moving in the same direction are grouped together ([[COGS 101A Lecture 15 Slides.pdf#page=18\|S18]]) | None described |

> [!warning] Common confusion
> Common region, proximity and uniform connectedness are three separate principles. Common region uses a defined region such as a circle, proximity uses nearness, and uniform connectedness uses an actual connection between elements. ([[COGS 101A Lecture 15 Slides.pdf#page=16|S16]])

Meaningfulness is a top-down principle. Seeing faces where they do not exist in the distal stimulus (pareidolia) is the example of top-down processing or bias attached to it. ([[COGS 101A Lecture 15 Slides.pdf#page=20|S20]])

## Figure-ground segregation

Gestalt theorists were also interested in figure-ground segregation: determining which part of the environment is the figure and which is the background. ([[COGS 101A Lecture 15 Slides.pdf#page=21|S21]])

- The figure is more "thinglike" (can be acted upon) and more memorable than the ground. ([[COGS 101A Lecture 15 Slides.pdf#page=21|S21]])
- The figure is seen in front of the ground. ([[COGS 101A Lecture 15 Slides.pdf#page=21|S21]])
- The ground is more uniform (for example one color or texture) and extends behind the figure. ([[COGS 101A Lecture 15 Slides.pdf#page=21|S21]])
- The contour separating figure from ground belongs to the figure (border ownership). ([[COGS 101A Lecture 15 Slides.pdf#page=21|S21]])

Factors that help indicate which area is likely the figure:

- Elements located in the lower part of displays tend to be interpreted as figures (objects of interest). ([[COGS 101A Lecture 15 Slides.pdf#page=22|S22]]) In the bar chart, the lower region is seen as figure in about 80% of trials and the left region in about 50%. ([[COGS 101A Lecture 15 Slides.pdf#page=22|S22]])
- Units that are symmetrical, elements that are small, units that are oriented vertically, and elements that have meaning. ([[COGS 101A Lecture 15 Slides.pdf#page=23|S23]])

All of these depend on the larger context of the object: it is not merely a feature of the objects but how they fit in with the wider scene. ([[COGS 101A Lecture 15 Slides.pdf#page=23|S23]])

## Scenes

> [!definition] Scene
> A real-world environment that contains background elements and objects organized in meaningful ways with each other and the background. ([[COGS 101A Lecture 15 Slides.pdf#page=24|S24]])

A scene is acted within; an object is acted upon. ([[COGS 101A Lecture 15 Slides.pdf#page=24|S24]])

### Gist

The gist is a quick understanding and recognition of major elements in a complex picture or sequence. Mary Potter (1976) showed that people can do this very accurately when a picture is presented for only 250 ms (90% in the trial shown). Fei-Fei Li (2007) extended this to show the range of information that becomes available with more viewing time, from 27 to 500 ms, using phenomenological reporting. ([[COGS 101A Lecture 15 Slides.pdf#page=25|S25]])

The visual system needs time to construct complex images but can do surprisingly well with a brief glimpse. ([[COGS 101A Lecture 15 Slides.pdf#page=27|S27]]) A field of fine texture with no explanation. ([[COGS 101A Lecture 15 Slides.pdf#page=26|S26]])

### Global image features

Global image features of scenes (Oliva and Torralba, 2001, 2006) help with a brief glimpse. ([[COGS 101A Lecture 15 Slides.pdf#page=28|S28]])

- Degree of naturalness (versus artificial)
- Degree of openness (with horizon versus closed off)
- Degree of roughness (smooth versus complexity)
- Degree of expansion (depth cues)
- Color

These features are holistic and perceived rapidly. ([[COGS 101A Lecture 15 Slides.pdf#page=28|S28]])

### Learned regularities

**Physical regularities** are regularly occurring physical properties. ([[COGS 101A Lecture 15 Slides.pdf#page=29|S29]])

- Oblique effect: people perceive horizontals and verticals more easily than other orientations. ([[COGS 101A Lecture 15 Slides.pdf#page=29|S29]])
- Uniform connectedness: objects are defined by areas of the same color or texture. ([[COGS 101A Lecture 15 Slides.pdf#page=29|S29]])
- Light-from-above assumption: light in the natural environment comes from above us. Flipping a photo upside down changes the scene completely, and you would perceive and act very differently in the two. ([[COGS 101A Lecture 15 Slides.pdf#page=30|S30]])

**Semantic regularities** are characteristics associated with the functions of scenes. ([[COGS 101A Lecture 15 Slides.pdf#page=31|S31]])

- Hollingworth (2005): observers saw a scene with or without a target object, then the target followed by a blank screen, and were asked where the object was in the scene or where they would expect it to be. Both groups could accurately predict where the object would be. ([[COGS 101A Lecture 15 Slides.pdf#page=31|S31]])
- Palmer (1975): observers saw a context scene, then briefly one of the target pictures, and identified the target. Targets congruent with the context were identified 80% of the time, and incongruent targets only 40% of the time. The context scene aided identification. ([[COGS 101A Lecture 15 Slides.pdf#page=32|S32]])

> [!example] Worked example: the laptop
> You glimpse a room before the light burns out and get the impression that a laptop is on the desk in front of you. That impression comes from semantic regularities: you expect a laptop to be on a desk, from a learned association. ([[COGS 101A Lecture 15 Slides.pdf#page=35|S35]])

## Theories of top-down influence

### Unconscious inference and the likelihood principle

Helmholtz (1866/1911) created the theory of unconscious inference to explain why ambiguous stimuli are interpreted in specific ways. Its main principle is that perceptions are the result of unconscious assumptions about the environment. ([[COGS 101A Lecture 15 Slides.pdf#page=33|S33]])

> [!definition] Likelihood principle
> Objects are perceived based on what is most likely to have caused the pattern. ([[COGS 101A Lecture 15 Slides.pdf#page=33|S33]])

Modern researchers use Bayesian inference, which takes prior probabilities into account. ([[COGS 101A Lecture 15 Slides.pdf#page=33|S33]])

### Predictive coding

Predictive coding suggests that prior information establishes expectations that are compared with current inputs. ([[COGS 101A Lecture 15 Slides.pdf#page=36|S36]])

- If the incoming signal matches expectations, you proceed as normal. ([[COGS 101A Lecture 15 Slides.pdf#page=36|S36]])
- If the signal is unexpected, there is a prediction error (PE), which provides feedback to the neural network. ([[COGS 101A Lecture 15 Slides.pdf#page=36|S36]])
- The prediction error may cause you to reconsider your expectations or reevaluate the stimuli. ([[COGS 101A Lecture 15 Slides.pdf#page=36|S36]])

## Physiology: V1 and the streams

Neurons in striate visual cortex (V1) respond to Gestalt grouping principles (Kapadia et al., 2000). ([[COGS 101A Lecture 15 Slides.pdf#page=37|S37]])

> [!definition] Contextual modulation
> Stimuli outside a neuron's classical receptive field can affect neural firing. ([[COGS 101A Lecture 15 Slides.pdf#page=37|S37]])

It occurs when those stimuli follow good continuation and when they are perceived as part of the figure. It is consistent with top-down influence on perception and recognition, probably via feedback from higher cortical levels. ([[COGS 101A Lecture 15 Slides.pdf#page=37|S37]])

In the demonstration, a static green bar activates V1 cells when presented with a congruent background, a square of smaller lines pointed in the same direction. Remove the square background but keep the same bar and small lines, and the activation stops, because the bar is no longer part of a square that differs from the rest of the scene. In the figure, the firing rate peaks near 110 with the congruent background and is near zero without it. ([[COGS 101A Lecture 15 Slides.pdf#page=39|S39]]) How the cell knows is unexplained, but it may involve later neural processing that provides feedback to the cell. ([[COGS 101A Lecture 15 Slides.pdf#page=39|S39]])

Gestalt principles may be implemented in the dorsal where/how pathway and fed back to earlier areas. Identity expectations may come from ventral areas. Both streams interact and could facilitate predictive coding. ([[COGS 101A Lecture 15 Slides.pdf#page=40|S40]])

## Know for the exam

- [ ] Define the inverse projection problem, occlusion and viewpoint invariance. ([[COGS 101A Lecture 15 Slides.pdf#page=4|S4]], [[COGS 101A Lecture 15 Slides.pdf#page=5|S5]])
- [ ] Explain why structuralism failed to explain apparent movement and how apparent movement led to Gestalt psychology. ([[COGS 101A Lecture 15 Slides.pdf#page=9|S9]], [[COGS 101A Lecture 15 Slides.pdf#page=11|S11]])
- [ ] Name and apply all eight Gestalt principles. ([[COGS 101A Lecture 15 Slides.pdf#page=12|S12]])
- [ ] Describe the properties of figure and ground, and the factors that indicate a figure. ([[COGS 101A Lecture 15 Slides.pdf#page=21|S21]], [[COGS 101A Lecture 15 Slides.pdf#page=22|S22]], [[COGS 101A Lecture 15 Slides.pdf#page=23|S23]])
- [ ] Define a scene and gist, and describe the Potter (1976) result. ([[COGS 101A Lecture 15 Slides.pdf#page=24|S24]], [[COGS 101A Lecture 15 Slides.pdf#page=25|S25]])
- [ ] List the global image features of scenes. ([[COGS 101A Lecture 15 Slides.pdf#page=28|S28]])
- [ ] Distinguish physical regularities (oblique effect, uniform connectedness, light-from-above) from semantic regularities, with the Palmer (1975) result. ([[COGS 101A Lecture 15 Slides.pdf#page=29|S29]], [[COGS 101A Lecture 15 Slides.pdf#page=30|S30]], [[COGS 101A Lecture 15 Slides.pdf#page=32|S32]])
- [ ] Explain the likelihood principle and predictive coding, including prediction error. ([[COGS 101A Lecture 15 Slides.pdf#page=33|S33]], [[COGS 101A Lecture 15 Slides.pdf#page=36|S36]])
- [ ] Define contextual modulation in V1 and describe the green-bar demonstration. ([[COGS 101A Lecture 15 Slides.pdf#page=37|S37]], [[COGS 101A Lecture 15 Slides.pdf#page=39|S39]])
- [ ] State that domain specificity and property-based frameworks predict sparse versus population codes, and that bottom-up properties alone do not define an object. ([[COGS 101A Lecture 15 Slides.pdf#page=41|S41]])
