# COGS 101A Lecture 17: Motion perception, part 2

## What this lecture is about

Motion can be real or illusory, and the brain detects it in stages: small receptive fields in V1 first, then pooling in higher dorsal-pathway areas [[COGS 101A Lecture 17 Slides.pdf#page=4|S4]] [[COGS 101A Lecture 17 Slides.pdf#page=8|S8]] [[COGS 101A Lecture 17 Slides.pdf#page=14|S14]]. A second problem is why moving your own eyes doesn't make the world look like it is moving; corollary discharge theory answers it with a comparator that checks two signals [[COGS 101A Lecture 17 Slides.pdf#page=23|S23]] [[COGS 101A Lecture 17 Slides.pdf#page=24|S24]]. Biological motion rounds out the topic, along with the brain areas it needs [[COGS 101A Lecture 17 Slides.pdf#page=33|S33]] [[COGS 101A Lecture 17 Slides.pdf#page=34|S34]].

## Kinds of perceived motion

Real motion is an object physically moving across space; illusory motion is perceived although no real motion is present [[COGS 101A Lecture 17 Slides.pdf#page=4|S4]].

| Kind | Definition | Example |
| --- | --- | --- |
| Apparent motion | Stationary stimuli are alternately presented in different locations [[COGS 101A Lecture 17 Slides.pdf#page=4\|S4]] | Basis of movement in movies and TV [[COGS 101A Lecture 17 Slides.pdf#page=4\|S4]] |
| Induced motion | Real movement of one object results in perceived movement in another [[COGS 101A Lecture 17 Slides.pdf#page=4\|S4]] | Moving clouds may make the moon appear to move [[COGS 101A Lecture 17 Slides.pdf#page=4\|S4]] |
| Motion after-effect | After looking at movement for 30 to 60 seconds, a stationary object appears to move in the opposite direction [[COGS 101A Lecture 17 Slides.pdf#page=4\|S4]] | The waterfall illusion [[COGS 101A Lecture 17 Slides.pdf#page=4\|S4]] |

## From small receptive fields to pooled motion

### Reichardt detectors

> [!definition]
> Reichardt detectors are circuits that fire to real movement in a specific direction while the eye is stationary [[COGS 101A Lecture 17 Slides.pdf#page=6|S6]].

They work through one-way delayed activation [[COGS 101A Lecture 17 Slides.pdf#page=6|S6]]:

1. Neuron A is activated by motion, but its signal is delayed.
2. It reaches the output unit as the object gets to point B, so the summed activity signals motion [[COGS 101A Lecture 17 Slides.pdf#page=6|S6]].
3. In the opposite direction, neuron B sends activity to the output while the activity from A is delayed, so they don't summate and no motion is signaled [[COGS 101A Lecture 17 Slides.pdf#page=6|S6]].

Motion is detected when the timing and direction are right, and different directions need different circuits [[COGS 101A Lecture 17 Slides.pdf#page=6|S6]] [[COGS 101A Lecture 17 Slides.pdf#page=7|S7]].

### Complex cells and the aperture problem

Complex cortical cells respond preferentially to an oriented bar moving in a specific direction, which can be accomplished with Reichardt detectors and/or convergence of simple cortical cells [[COGS 101A Lecture 17 Slides.pdf#page=8|S8]]. Each has a small receptive field and cannot "see" what a large object is doing; it detects only local activity as the bar crosses its receptive field [[COGS 101A Lecture 17 Slides.pdf#page=8|S8]].

> [!definition]
> Aperture problem: observing a small portion of a larger stimulus may lead to misleading (ambiguous) information about the direction of movement [[COGS 101A Lecture 17 Slides.pdf#page=9|S9]].

Activity of a single complex cell does not provide sufficient information about direction of movement [[COGS 101A Lecture 17 Slides.pdf#page=9|S9]]. The figure uses a small red arrow for the portion seen and blue arrows for the larger stimulus [[COGS 101A Lecture 17 Slides.pdf#page=9|S9]].

### Solution: pooling in MT

Responses of a number of V1 neurons are pooled via hierarchical convergence in higher areas. This may occur in the middle temporal (MT) cortex, part of the dorsal where/how pathway, and evidence has been found in monkey MT cortex [[COGS 101A Lecture 17 Slides.pdf#page=14|S14]].

| Experiment | Procedure | Result |
| --- | --- | --- |
| Newsome et al. (1995) | Coherence of dot-pattern movement varied from 0% to 100%; monkeys judged direction while MT neurons were measured [[COGS 101A Lecture 17 Slides.pdf#page=15\|S15]] | As coherence increased, so did MT firing and judgment accuracy [[COGS 101A Lecture 17 Slides.pdf#page=15\|S15]] |
| Britten and colleagues (1992) | A monkey indicated the direction of moving dots; MT neurons for specific directions were activated by appropriate stimuli, then different direction-sensitive neurons were microstimulated [[COGS 101A Lecture 17 Slides.pdf#page=16\|S16]] [[COGS 101A Lecture 17 Slides.pdf#page=17\|S17]] | The monkey shifted its judgment to the artificially stimulated direction [[COGS 101A Lecture 17 Slides.pdf#page=17\|S17]] |

The microstimulation experiment demonstrates that neural activation can play a causal role in altering perception [[COGS 101A Lecture 17 Slides.pdf#page=16|S16]].

### The motion after-effect in MT and MSTd

If coherent motion is associated with MT cells, they may become fatigued through selective adaptation [[COGS 101A Lecture 17 Slides.pdf#page=20|S20]].

1. MT cells have a spontaneous firing rate [[COGS 101A Lecture 17 Slides.pdf#page=20|S20]].
2. After the waterfall stimulus, the "upward" cells adapt and fire less to a static image [[COGS 101A Lecture 17 Slides.pdf#page=20|S20]].
3. MT cells that fire spontaneously to the other directions now have relatively more activity [[COGS 101A Lecture 17 Slides.pdf#page=20|S20]].
4. The vector sum (the convergence) of that activity could cause the perception of downward movement [[COGS 101A Lecture 17 Slides.pdf#page=20|S20]].

For spiral motion after-effects, MT cells converge on cells in the medial superior temporal, dorsal (MSTd) area. These respond to optic flow, the relative motion of you going through your environment, and watching an expanding optic flow pattern can selectively adapt MSTd neurons [[COGS 101A Lecture 17 Slides.pdf#page=22|S22]].

## Eye movement and corollary discharge theory

Objects move across the visual field, but we also move our eyes and heads. The question is why we don't perceive motion every time we move our eyes [[COGS 101A Lecture 17 Slides.pdf#page=23|S23]].

> [!definition]
> Corollary discharge theory: movement perception depends on three signals [[COGS 101A Lecture 17 Slides.pdf#page=23|S23]].
> - Motor signal (MS): the signal sent to the eyes to move the eye muscles [[COGS 101A Lecture 17 Slides.pdf#page=23|S23]].
> - Corollary discharge signal (CDS): an identical copy of the motor signal [[COGS 101A Lecture 17 Slides.pdf#page=23|S23]].
> - Image displacement signal (IDS): movement of the image stimulating receptors across the retina [[COGS 101A Lecture 17 Slides.pdf#page=23|S23]].

The brain must register motion when (1) an object moves across the retina while the eye is still, or (2) the eye tracks an object that stays at the same place on the retina, but must not register motion when the eyes move while not tracking an object [[COGS 101A Lecture 17 Slides.pdf#page=23|S23]].

Movement is perceived when an evaluation unit, the **comparator**, receives either a CDS or an IDS. You must have only one of these [[COGS 101A Lecture 17 Slides.pdf#page=24|S24]].

| Situation | Signals reaching the comparator | Result |
| --- | --- | --- |
| Eyes track a person | CDS (eyes moving), no IDS because the image stays at the same retinal location, the fovea [[COGS 101A Lecture 17 Slides.pdf#page=25\|S25]] | Motion is perceived [[COGS 101A Lecture 17 Slides.pdf#page=24\|S24]] [[COGS 101A Lecture 17 Slides.pdf#page=25\|S25]] |
| Person crosses the visual field, eye stationary | IDS only; no identical CDS from motor cortex [[COGS 101A Lecture 17 Slides.pdf#page=26\|S26]] | The comparator signals that external motion has been detected [[COGS 101A Lecture 17 Slides.pdf#page=26\|S26]] |
| Eye moves across a stationary scene | IDS and CDS [[COGS 101A Lecture 17 Slides.pdf#page=28\|S28]] | The retinal movement is attributed to the motion command sent to the eye, so no external motion is detected [[COGS 101A Lecture 17 Slides.pdf#page=28\|S28]] |

> [!warning] Common confusion
> Image moving across the retina does not by itself mean you see motion. With both an IDS and a CDS, the comparator signals no external motion [[COGS 101A Lecture 17 Slides.pdf#page=28|S28]].

### Physiological evidence

1. **Real-movement neurons** in monkeys (dorsal pathway, many locations) respond only when a stimulus moves across the retina, which causes an IDS. If the eye moves across the bar, there is both an IDS and a CDS, and no neural activity occurs [[COGS 101A Lecture 17 Slides.pdf#page=29|S29]].
2. Damage (lesions or strokes) to the medial superior temporal (MST) area in humans can lead to perceived movement of a stationary environment when the eyes move, a possible loss of CDS [[COGS 101A Lecture 17 Slides.pdf#page=30|S30]].
3. Losing the ability to see motion through damage in MT is called akinetopsia (motion blindness) [[COGS 101A Lecture 17 Slides.pdf#page=30|S30]].

## Biological motion

> [!definition]
> Biological motion is movement of a person or other living organism [[COGS 101A Lecture 17 Slides.pdf#page=33|S33]].

- A point-light walker stimulus makes biological motion by placing lights in specific places on a person [[COGS 101A Lecture 17 Slides.pdf#page=33|S33]].
- Structure-from-motion takes place with point-light walkers [[COGS 101A Lecture 17 Slides.pdf#page=33|S33]].
- Neurological studies show biological motion is processed by the superior temporal sulcus (STS) and the fusiform gyrus (face area FFA) [[COGS 101A Lecture 17 Slides.pdf#page=33|S33]].

**Grossman et al. (2005).** Participants viewed point-light stimuli for activities and decided whether the motion was biological or scrambled. Noise was added to the dots so they could only achieve 71% accuracy [[COGS 101A Lecture 17 Slides.pdf#page=34|S34]]. Transcranial magnetic stimulation (TMS) applied to STS decreased the ability to detect biological motion; this temporary lesion interrupted brain functioning and decreased accuracy. TMS over MT had no effect. This helped determine that STS is necessary for biological motion detection [[COGS 101A Lecture 17 Slides.pdf#page=34|S34]].

## Know for the exam

- [ ] Distinguish apparent motion, induced motion and the motion after-effect [[COGS 101A Lecture 17 Slides.pdf#page=4|S4]]
- [ ] Explain how a Reichardt detector signals direction [[COGS 101A Lecture 17 Slides.pdf#page=6|S6]]
- [ ] Define the aperture problem and the MT pooling solution [[COGS 101A Lecture 17 Slides.pdf#page=9|S9]] [[COGS 101A Lecture 17 Slides.pdf#page=14|S14]]
- [ ] Describe Newsome et al. (1995) and Britten et al. (1992) [[COGS 101A Lecture 17 Slides.pdf#page=15|S15]] [[COGS 101A Lecture 17 Slides.pdf#page=17|S17]]
- [ ] Explain the motion after-effect by selective adaptation in MT, and the role of MSTd [[COGS 101A Lecture 17 Slides.pdf#page=20|S20]] [[COGS 101A Lecture 17 Slides.pdf#page=22|S22]]
- [ ] Name MS, CDS, IDS and the comparator, and predict the outcome for each eye/object situation [[COGS 101A Lecture 17 Slides.pdf#page=23|S23]] [[COGS 101A Lecture 17 Slides.pdf#page=24|S24]] [[COGS 101A Lecture 17 Slides.pdf#page=28|S28]]
- [ ] Give the physiological evidence for corollary discharge theory, and define akinetopsia [[COGS 101A Lecture 17 Slides.pdf#page=29|S29]] [[COGS 101A Lecture 17 Slides.pdf#page=30|S30]]
- [ ] Describe biological motion, point-light walkers and the Grossman et al. (2005) TMS result [[COGS 101A Lecture 17 Slides.pdf#page=33|S33]] [[COGS 101A Lecture 17 Slides.pdf#page=34|S34]]
