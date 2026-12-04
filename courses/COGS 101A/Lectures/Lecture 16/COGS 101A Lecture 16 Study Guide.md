# COGS 101A Lecture 16: Scenes and motion perception

## What this lecture is about

You can grasp a scene from a brief glimpse, helped by global image features and learned regularities about the world [[COGS 101A Lecture 16 Slides.pdf#page=4|S4]] [[COGS 101A Lecture 16 Slides.pdf#page=5|S5]]. Predictive coding and contextual modulation in V1 offer a neural account of how past experience guides perception [[COGS 101A Lecture 16 Slides.pdf#page=13|S13]] [[COGS 101A Lecture 16 Slides.pdf#page=15|S15]]. The second half turns to motion: why it matters, the kinds of perceived motion, and how neurons in V1, MT and MSTd detect it [[COGS 101A Lecture 16 Slides.pdf#page=20|S20]] [[COGS 101A Lecture 16 Slides.pdf#page=21|S21]] [[COGS 101A Lecture 16 Slides.pdf#page=26|S26]]. The aperture problem and its proposed solution, and the motion after-effect, tie the physiology to the behaviour [[COGS 101A Lecture 16 Slides.pdf#page=29|S29]] [[COGS 101A Lecture 16 Slides.pdf#page=32|S32]] [[COGS 101A Lecture 16 Slides.pdf#page=37|S37]].

## Extracting information from a scene

The visual system needs time to build complex images, but does well with a brief glimpse [[COGS 101A Lecture 16 Slides.pdf#page=4|S4]]. Cues in the environment help [[COGS 101A Lecture 16 Slides.pdf#page=5|S5]].

**Global image features** are holistic and perceived rapidly (Oliva and Torralba; 2001, 2006) [[COGS 101A Lecture 16 Slides.pdf#page=5|S5]]:

- Degree of naturalness (natural vs. artificial) [[COGS 101A Lecture 16 Slides.pdf#page=5|S5]]
- Degree of openness (with horizon vs. closed off) [[COGS 101A Lecture 16 Slides.pdf#page=5|S5]]
- Degree of roughness (smooth vs. complexity) [[COGS 101A Lecture 16 Slides.pdf#page=5|S5]]
- Degree of expansion (depth cues) [[COGS 101A Lecture 16 Slides.pdf#page=5|S5]]
- Color [[COGS 101A Lecture 16 Slides.pdf#page=5|S5]]

**Learned regularities** let you make inferences about the environment [[COGS 101A Lecture 16 Slides.pdf#page=5|S5]].

### Physical regularities

> [!definition]
> Physical regularities are regularly occurring physical properties of the world [[COGS 101A Lecture 16 Slides.pdf#page=6|S6]].

| Regularity | What it is |
| --- | --- |
| Oblique effect | Horizontals and verticals are perceived more easily than other orientations [[COGS 101A Lecture 16 Slides.pdf#page=6\|S6]] |
| Uniform connectedness | Objects are defined by areas of the same color or texture [[COGS 101A Lecture 16 Slides.pdf#page=6\|S6]] |
| Light-from-above assumption | Light in the natural environment comes from above us [[COGS 101A Lecture 16 Slides.pdf#page=6\|S6]] |

The light-from-above assumption is a powerful cue. In the sand photograph, flipping photo (a) upside-down gives scene (b), and this completely changes the nature of the experience; you would perceive, and act, very differently in the two scenes [[COGS 101A Lecture 16 Slides.pdf#page=7|S7]].

### Semantic regularities

> [!definition]
> Semantic regularities are characteristics associated with the functions of scenes [[COGS 101A Lecture 16 Slides.pdf#page=8|S8]].

- **Hollingworth (2005).** Observers saw a scene with or without a target object, then saw the target followed by a blank screen. They were asked where the object was in the scene or where they would expect it to be. Both groups could accurately predict where the object would be [[COGS 101A Lecture 16 Slides.pdf#page=8|S8]].
- **Palmer (1975).** Observers saw a context scene, then briefly one of the target pictures, and had to identify the target. Targets congruent with the context were identified 80% of the time; incongruent targets only 40% of the time. The context scene provided information that aided identification [[COGS 101A Lecture 16 Slides.pdf#page=9|S9]].

### Theory of unconscious inference

Helmholtz (1866/1911) created this theory to explain why ambiguous stimuli can be interpreted in specific ways. Its main principle is that perceptions are the result of unconscious assumptions about the environment [[COGS 101A Lecture 16 Slides.pdf#page=10|S10]].

> [!definition]
> Likelihood principle: objects are perceived based on what is most likely to have caused the pattern [[COGS 101A Lecture 16 Slides.pdf#page=10|S10]].

Modern researchers use Bayesian inference, which takes prior probabilities into account [[COGS 101A Lecture 16 Slides.pdf#page=10|S10]].

## Connecting physiology with behavior

### Predictive coding

Predictive coding proposes that prior information establishes expectations (models) that are compared with current inputs [[COGS 101A Lecture 16 Slides.pdf#page=13|S13]] [[COGS 101A Lecture 16 Slides.pdf#page=14|S14]].

1. If the incoming signal matches expectations, you use the existing model [[COGS 101A Lecture 16 Slides.pdf#page=14|S14]].
2. If the signal is unexpected, you get a prediction error (PE), which provides feedback to your neural network [[COGS 101A Lecture 16 Slides.pdf#page=14|S14]].
3. The prediction error may cause you to reconsider your expectations or reevaluate the stimuli [[COGS 101A Lecture 16 Slides.pdf#page=14|S14]].

This can operate at many layers, updating specific information [[COGS 101A Lecture 16 Slides.pdf#page=14|S14]]. The diagram shows stacked layers, each with a local model, with predictions (P) passing down and prediction errors (PE) passing up [[COGS 101A Lecture 16 Slides.pdf#page=14|S14]].

### Contextual modulation in V1

Neurons in striate visual cortex (V1) respond to Gestalt grouping principles (Kapadia et al, 2000) [[COGS 101A Lecture 16 Slides.pdf#page=15|S15]].

> [!definition]
> Contextual modulation: stimuli outside a neuron's (classical) receptive field can affect neural firing [[COGS 101A Lecture 16 Slides.pdf#page=15|S15]].

It happens when the outside stimuli follow good continuation, and when they are perceived as part of the figure [[COGS 101A Lecture 16 Slides.pdf#page=15|S15]]. This is consistent with top-down influence on perception and recognition, probably via feedback from higher cortical levels [[COGS 101A Lecture 16 Slides.pdf#page=15|S15]].

**Example.** A static green bar activates V1 cells when it is presented with a congruent background, a square of smaller lines pointed in the same direction. Remove the square background but keep the same green bar and small lines, and the activation stops, because the bar is no longer part of a square that differed from the rest of the scene [[COGS 101A Lecture 16 Slides.pdf#page=17|S17]]. In the figure, firing shows a sharp peak in the first condition and stays near zero in the second [[COGS 101A Lecture 16 Slides.pdf#page=17|S17]]. How the cell "knows" is not settled; it may involve later neural processing that feeds back to the cell [[COGS 101A Lecture 16 Slides.pdf#page=17|S17]].

### Streams

The dorsal "where/how" pathway is implicated in action, "how" we do things; the ventral pathway is the "what" pathway [[COGS 101A Lecture 16 Slides.pdf#page=18|S18]]. Gestalt principles may be implemented in the dorsal stream and fed back to earlier areas, and identity expectations may come from ventral areas. Both streams interact and could facilitate predictive coding [[COGS 101A Lecture 16 Slides.pdf#page=18|S18]].

### Summary of object perception

- Frameworks of object perception (domain specificity and property based) make different predictions about neural implementation (sparse vs. population codes) [[COGS 101A Lecture 16 Slides.pdf#page=19|S19]].
- Physical (bottom-up) properties of the stimulus alone aren't enough to define an object; perceptual (top-down) organization biases can be described by Gestalt principles [[COGS 101A Lecture 16 Slides.pdf#page=19|S19]].
- Physical and semantic cues are used to extract and predict information from scenes [[COGS 101A Lecture 16 Slides.pdf#page=19|S19]].
- Neurophysiological evidence supports some aspects of these algorithmic-level accounts, but we are not close to a complete theory of object perception and recognition [[COGS 101A Lecture 16 Slides.pdf#page=19|S19]].

## Seeing motion

### Why motion matters

- **Motion attracts attention.** In a noisy or complex environment, movement quickly draws attention from a static background to an object. This is an example of attentional capture, and it appears in predator vs. prey behavior [[COGS 101A Lecture 16 Slides.pdf#page=20|S20]].
- **Motion helps us understand the environment.** We attribute importance and urgency based on the motion in a scene. Events are bounded by different types of motion, and we ascribe emotional states to agents based on the types of motion we perceive (Heider & Simmel, 1944) [[COGS 101A Lecture 16 Slides.pdf#page=20|S20]].

### Kinds of perceived motion

| Kind | Definition | Example |
| --- | --- | --- |
| Real motion | An object is physically moving across space [[COGS 101A Lecture 16 Slides.pdf#page=21\|S21]] | |
| Illusory motion | No real motion is present, but it is perceived [[COGS 101A Lecture 16 Slides.pdf#page=21\|S21]] | |
| Apparent motion (illusory) | Stationary stimuli are alternately presented in different locations [[COGS 101A Lecture 16 Slides.pdf#page=21\|S21]] | Basis of movement in movies and TV [[COGS 101A Lecture 16 Slides.pdf#page=21\|S21]] |
| Induced motion (illusory) | Real movement of one object results in perceived movement in another [[COGS 101A Lecture 16 Slides.pdf#page=21\|S21]] | Moving clouds may make the moon appear to move [[COGS 101A Lecture 16 Slides.pdf#page=21\|S21]] |
| Motion after-effect (illusory) | After looking at movement for 30 to 60 seconds, you look at a stationary object, and movement appears in the opposite direction [[COGS 101A Lecture 16 Slides.pdf#page=21\|S21]] | The waterfall illusion [[COGS 101A Lecture 16 Slides.pdf#page=21\|S21]] |

### Real vs. apparent motion in the brain

Larsen et al. (2006) scanned participants with fMRI while they viewed three displays [[COGS 101A Lecture 16 Slides.pdf#page=22|S22]]:

- Control: two dots in different positions flashed simultaneously [[COGS 101A Lecture 16 Slides.pdf#page=22|S22]].
- Real motion: a small dot moved back and forth [[COGS 101A Lecture 16 Slides.pdf#page=22|S22]].
- Apparent motion: dots flashed so they appear to move [[COGS 101A Lecture 16 Slides.pdf#page=22|S22]].

In the control condition, each fixed dot activated a separate area of visual cortex (retinotopic mapping). Apparent and real motion produced similar activation of visual cortex (V1), so perception of motion in both cases appears to be related to the same brain mechanism(s) [[COGS 101A Lecture 16 Slides.pdf#page=23|S23]]. What that mechanism is was left as an open question [[COGS 101A Lecture 16 Slides.pdf#page=23|S23]].

## Physiological account of motion

### Reichardt detectors

> [!definition]
> Reichardt detectors are circuits that fire to real movement in a specific direction while the eye is stationary [[COGS 101A Lecture 16 Slides.pdf#page=26|S26]].

They work through one-way delayed activation [[COGS 101A Lecture 16 Slides.pdf#page=26|S26]]:

1. Neuron A is activated by the motion, but its signal is delayed.
2. The delayed signal reaches the output unit just as the object gets to point B, so the summed activity signals motion [[COGS 101A Lecture 16 Slides.pdf#page=26|S26]].
3. When the object moves the other way, neuron B sends activity to the output first, and the delayed activity from A doesn't summate with it, so no motion is signaled [[COGS 101A Lecture 16 Slides.pdf#page=26|S26]].

Motion is detected when the timing and direction are right [[COGS 101A Lecture 16 Slides.pdf#page=26|S26]]. Different directions need different circuits [[COGS 101A Lecture 16 Slides.pdf#page=27|S27]].

### Complex cortical cells and the aperture problem

Complex cortical cells respond preferentially to an oriented bar moving in a specific direction. This can be accomplished with Reichardt detectors and/or convergence of simple cortical cells [[COGS 101A Lecture 16 Slides.pdf#page=28|S28]]. Each cell has a small receptive field and can't "see" what a large object is doing, so it only detects local activity as the bar moves across its receptive field [[COGS 101A Lecture 16 Slides.pdf#page=28|S28]].

> [!definition]
> Aperture problem: observing a small portion of a larger stimulus may lead to misleading (ambiguous) information about the direction of movement [[COGS 101A Lecture 16 Slides.pdf#page=29|S29]].

Activity of a single complex cell does not provide sufficient information about direction of movement [[COGS 101A Lecture 16 Slides.pdf#page=29|S29]]. In the pencil figure, the red arrow marks the small portion seen through the aperture and the blue arrows the movement of the whole stimulus; seen through the small portion alone, the direction is ambiguous [[COGS 101A Lecture 16 Slides.pdf#page=29|S29]]. A second demo shows a striped circle seen through a small window [[COGS 101A Lecture 16 Slides.pdf#page=31|S31]]. Not explained in lecture.

### One solution: pooling in MT

Responses of a number of V1 neurons are pooled via hierarchical convergence in higher areas [[COGS 101A Lecture 16 Slides.pdf#page=32|S32]]. This may occur in the middle temporal (MT) cortex, part of the dorsal where/how stream, and evidence for it has been found in the MT cortex of monkeys [[COGS 101A Lecture 16 Slides.pdf#page=32|S32]].

### Evidence from monkeys

| Experiment | Procedure | Result |
| --- | --- | --- |
| Newsome et al. (1995), firing and coherence | Coherence of dot-pattern movement was varied from 0% to 100%. Monkeys judged the direction of dot movements while MT neurons were recorded [[COGS 101A Lecture 16 Slides.pdf#page=33\|S33]] | As coherence increased, so did firing of the MT neurons and the accuracy of movement judgments [[COGS 101A Lecture 16 Slides.pdf#page=33\|S33]] |
| Britten and colleagues (1992), microstimulation | A monkey was trained to indicate the direction of fields of moving dots, and MT neurons responding to specific directions were activated by appropriate stimuli. Different direction-sensitive neurons were then activated by microstimulation [[COGS 101A Lecture 16 Slides.pdf#page=34\|S34]] [[COGS 101A Lecture 16 Slides.pdf#page=35\|S35]] | The monkey shifted its judgment to the artificially stimulated direction [[COGS 101A Lecture 16 Slides.pdf#page=35\|S35]] |

The microstimulation result shows that neural activation can play a causal role in altering perception [[COGS 101A Lecture 16 Slides.pdf#page=34|S34]].

### The motion after-effect in MT and MSTd

If coherent motion is associated with cells in MT, those cells may become "fatigued" through selective adaptation [[COGS 101A Lecture 16 Slides.pdf#page=37|S37]].

1. Assume MT cells have a spontaneous firing rate [[COGS 101A Lecture 16 Slides.pdf#page=37|S37]].
2. After watching the waterfall stimulus, the "upward" responding cells become adapted and fire less when shown a static image [[COGS 101A Lecture 16 Slides.pdf#page=37|S37]].
3. MT cells that fire spontaneously to the other directions now have relatively more activity [[COGS 101A Lecture 16 Slides.pdf#page=37|S37]].
4. The vector sum (the convergence) of the activity from these cells could cause the perception of downward movement [[COGS 101A Lecture 16 Slides.pdf#page=37|S37]].

For spiral motion after-effects, MT cells converge on cells in the medial superior temporal, dorsal (MSTd) area. These cells respond to optic flow, the relative motion of you going through your environment. Watching an expanding optic flow pattern can selectively adapt MSTd neurons [[COGS 101A Lecture 16 Slides.pdf#page=38|S38]]. The figure labels receptive fields of MSTd neurons as expansion and contraction patterns of arrows [[COGS 101A Lecture 16 Slides.pdf#page=38|S38]].

> [!warning] Common confusion
> Apparent motion is not the same as real motion: in apparent motion the stimuli are stationary and alternately presented in different locations [[COGS 101A Lecture 16 Slides.pdf#page=21|S21]], yet it activates V1 similarly to real motion [[COGS 101A Lecture 16 Slides.pdf#page=23|S23]].

## Know for the exam

- [ ] List the global image features and the three physical regularities (oblique effect, uniform connectedness, light-from-above) [[COGS 101A Lecture 16 Slides.pdf#page=5|S5]] [[COGS 101A Lecture 16 Slides.pdf#page=6|S6]]
- [ ] Describe Hollingworth (2005) and Palmer (1975) and what semantic regularities are [[COGS 101A Lecture 16 Slides.pdf#page=8|S8]] [[COGS 101A Lecture 16 Slides.pdf#page=9|S9]]
- [ ] State the likelihood principle and Helmholtz's theory of unconscious inference [[COGS 101A Lecture 16 Slides.pdf#page=10|S10]]
- [ ] Explain predictive coding, prediction error and contextual modulation [[COGS 101A Lecture 16 Slides.pdf#page=14|S14]] [[COGS 101A Lecture 16 Slides.pdf#page=15|S15]] [[COGS 101A Lecture 16 Slides.pdf#page=17|S17]]
- [ ] Distinguish real, apparent, induced motion and the motion after-effect [[COGS 101A Lecture 16 Slides.pdf#page=21|S21]]
- [ ] Summarize Larsen et al. (2006) [[COGS 101A Lecture 16 Slides.pdf#page=22|S22]] [[COGS 101A Lecture 16 Slides.pdf#page=23|S23]]
- [ ] Explain how a Reichardt detector detects direction of motion [[COGS 101A Lecture 16 Slides.pdf#page=26|S26]]
- [ ] Define the aperture problem and its proposed solution in MT [[COGS 101A Lecture 16 Slides.pdf#page=29|S29]] [[COGS 101A Lecture 16 Slides.pdf#page=32|S32]]
- [ ] Describe the Newsome et al. (1995) and Britten et al. (1992) experiments [[COGS 101A Lecture 16 Slides.pdf#page=33|S33]] [[COGS 101A Lecture 16 Slides.pdf#page=35|S35]]
- [ ] Explain the motion after-effect via selective adaptation in MT, and the role of MSTd [[COGS 101A Lecture 16 Slides.pdf#page=37|S37]] [[COGS 101A Lecture 16 Slides.pdf#page=38|S38]]
