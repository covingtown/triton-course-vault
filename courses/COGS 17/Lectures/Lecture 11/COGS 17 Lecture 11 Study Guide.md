# COGS 17 Lecture 11: Learning & Memory

## What this lecture is about

Learning is a lasting change in behavior that comes from experience, and the brain stays plastic enough to keep making new connections throughout life ([[COGS 17 Lecture 11 Slides.pdf#page=2|S2.2]], [[COGS 17 Lecture 11 Slides.pdf#page=3|S2.3]]). At the cellular level, learning is long-term potentiation: repeated co-activity strengthens specific circuits. Memory is the retrieval of what was learned, and it comes in three classes that depend on different brain areas: spatial, procedural and declarative ([[COGS 17 Lecture 11 Slides.pdf#page=23|S2.23]], [[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]). You will need to know the cellular mechanism, the brain area tied to each memory class, and the evidence (rats, rabbits, H.M., Korsakoff's syndrome) for each.

## Learning and conditioning

> [!definition]
> **Learning** = the development of a permanent change in behavior based on experience ([[COGS 17 Lecture 11 Slides.pdf#page=3|S2.3]]).

The **Law of Effect**: any stimulus, action or context associated with positive reinforcement tends to be repeated. This is the basis of **conditioning** ([[COGS 17 Lecture 11 Slides.pdf#page=3|S2.3]]). Two kinds:

- **Classical conditioning** develops an association between two stimuli.
- **Operant conditioning** develops an association between a stimulus and a response ([[COGS 17 Lecture 11 Slides.pdf#page=3|S2.3]]).

### Pavlov's dog

Food is the positive reinforcement, or **unconditioned stimulus**: present it and the dog salivates without any training. The bell is the **conditioned stimulus**. Pair the bell with the food repeatedly and the dog learns a new association, so the bell alone (no food) produces salivation ([[COGS 17 Lecture 11 Slides.pdf#page=4|S2.4]]).

> [!figure] Diagram: Pavlov's dog apparatus
> A dog in a harness with a food bowl (labeled positive reinforcement, the unconditioned stimulus) and a bell (labeled conditioned stimulus). A circled device collects drops of saliva to measure the dog's response. ([[COGS 17 Lecture 11 Slides.pdf#page=4|S2.4]])

```mermaid
flowchart LR
    A["Present food (unconditioned stimulus)"] --> B["Dog salivates without training"]
    C["Repeatedly pair Bell with Food"] --> D["Bell alone (no food) produces salivation"]
```
([[COGS 17 Lecture 11 Slides.pdf#page=4|S2.4]])

### Temporal contiguity and "fire together, wire together"

The bell and the food must be contiguous, meaning they must co-occur in time, for conditioning to succeed ([[COGS 17 Lecture 11 Slides.pdf#page=4|S2.4]]). The rule has a few exceptions ([[COGS 17 Lecture 11 Slides.pdf#page=5|S2.5]]). The reason is neural: the co-occurrence of the relevant neural activity is what builds the association. Repeated co-activation of circuits raises the likelihood that when one circuit activates (hearing the bell), the other activates too (salivating) ([[COGS 17 Lecture 11 Slides.pdf#page=5|S2.5]]). Hence **Fire Together, Wire Together** ([[COGS 17 Lecture 11 Slides.pdf#page=5|S2.5]]).

> [!definition]
> A **Hebbian cell assembly** is a set of co-activated neural circuits involved in learning and retrieving associations. Hebb proposed it as the fundamental neural process in learning ([[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]). The **Hebbian synapse** is the synapse that changes this way ([[COGS 17 Lecture 11 Slides.pdf#page=6|S2.6]]).

During brain development, co-activation of pre- and post-synaptic cells forms topological maps. During learning, repeated co-activity changes patterns of activation, making co-firing of those circuits more likely ([[COGS 17 Lecture 11 Slides.pdf#page=6|S2.6]]). In contemporary computational models, this shows up as changes in "weighting" across neural nets ([[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]).

## Long-term potentiation (LTP)

In neurological terms, learning = **LTP**: (semi-)permanent structural and connectivity changes among neurons, which raise the likelihood of activity along repeated circuits ([[COGS 17 Lecture 11 Slides.pdf#page=7|S2.7]]). The best-studied mechanisms are in the rat hippocampus ([[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]).

### The glutamate receptor sequence

Glutamate is the principal neurotransmitter implicated in learning. The post-synaptic cell has two types of glutamate receptor sites, **AMPA** and **NMDA** ([[COGS 17 Lecture 11 Slides.pdf#page=8|S2.8]]). Some sites are harder to trigger than others ([[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]).

> [!figure] Diagram: LTP synapse with AMPA and NMDA receptors
> A pre-synaptic cell above releases glutamate (Glu) across the cleft. The post-synaptic cell below carries AMPA receptors and one NMDA receptor with a Mg++ ion sitting on it; Na+ and Ca++ ions are in the cleft. ([[COGS 17 Lecture 11 Slides.pdf#page=8|S2.8]])

Step by step ([[COGS 17 Lecture 11 Slides.pdf#page=9|S2.9]] to [[COGS 17 Lecture 11 Slides.pdf#page=16|S2.16]]):

1. Glutamate attaches to AMPA sites, and their ion gates open to admit Na+ and Ca++ ([[COGS 17 Lecture 11 Slides.pdf#page=10|S2.10]]). AMPA receptors are ionotropic: Na+ entering excites the post-synaptic cell ([[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]).
2. Glutamate attaches to NMDA sites, but Mg++ blocks the ion gates ([[COGS 17 Lecture 11 Slides.pdf#page=11|S2.11]], [[COGS 17 Lecture 11 Slides.pdf#page=12|S2.12]]).
3. As the circuit repeats, more and more Na+ and Ca++ enter the post-synaptic cell ([[COGS 17 Lecture 11 Slides.pdf#page=13|S2.13]]). With massive stimulation from multiple pre-synaptic cells, the AMPA receptors reduce the cell's polarity and evict the Mg++, so NMDA receptors can now respond too ([[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]).
4. Metabolic processes in the cell eject the Mg++ ([[COGS 17 Lecture 11 Slides.pdf#page=14|S2.14]]).
5. Ca++ influx changes the structure of the post-synaptic cell and raises its future responsiveness to glutamate. New AMPA receptors form or old ones become more responsive. Some NMDA receptors are changed into easier-to-stimulate AMPA sites ([[COGS 17 Lecture 11 Slides.pdf#page=15|S2.15]], [[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]).

> [!warning] Common confusion
> NMDA receptors do not respond to glutamate on their own. They only open once the cell is already partially depolarized by AMPA activity and the Mg++ is evicted. AMPA receptors respond readily to glutamate ([[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]).

### Other structural changes

| Type | Change | Source |
| --- | --- | --- |
| Post-synaptic: dendritization | Prolonged activity builds new dendritic branches, increasing the number of branches and thus receptor sites. Enzymes break the protein "bridges" that structure dendritic spines, splitting them into new branches lined with AMPA receptors | [[COGS 17 Lecture 11 Slides.pdf#page=17\|S2.17]], [[COGS 17 Lecture 11 Slides.pdf#page=18\|S2.18]], [[COGS 17 Lecture 11 Notes.pdf#page=1\|S1.1]] |
| Pre-synaptic: retrograde messengers | In some memory circuits, post-synaptic cells release retrograde messengers (e.g. nitrous oxide) throughout life, prolonging neurotransmitter release by the pre-synaptic cell. After birth, most circuits release chemicals only from the pre-synaptic cell | [[COGS 17 Lecture 11 Slides.pdf#page=19\|S2.19]] |
| Pre-synaptic: perforation | The post-synaptic cell builds a temporary protuberance that deforms the pre-synaptic terminal. This promotes division of the terminal into two terminal buttons. The dendrite then dismantles the protuberance and divides into two spines, one per new button | [[COGS 17 Lecture 11 Slides.pdf#page=20\|S2.20]], [[COGS 17 Lecture 11 Slides.pdf#page=21\|S2.21]] |
| Genetic | Segments of DNA are copied as RNA (gene transcription) to code for protein production. Such proteins can change the number of NTs available, the size and distribution of vesicles, and metabolic processes in cells | [[COGS 17 Lecture 11 Slides.pdf#page=22\|S2.22]], [[COGS 17 Lecture 11 Notes.pdf#page=1\|S1.1]] |
| Neurogenesis | Rare in the nervous system overall, but common in the hippocampus, especially for temporal-based and spatial learning | [[COGS 17 Lecture 11 Slides.pdf#page=25\|S2.25]], [[COGS 17 Lecture 11 Notes.pdf#page=1\|S1.1]] |

## Three classes of memory

> [!definition]
> **Memory** = the active process of retrieval of something learned ([[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]).

Memory is often divided into three classes, according to the brain areas most critical to each ([[COGS 17 Lecture 11 Slides.pdf#page=23|S2.23]]).

| Class | Brain areas | The question it answers | Examples | Source |
| --- | --- | --- | --- | --- |
| Spatial | Hippocampus | Where is it? How do you get there? | Specific locations, spatial judgments of familiarity | [[COGS 17 Lecture 11 Slides.pdf#page=23\|S2.23]], [[COGS 17 Lecture 11 Notes.pdf#page=1\|S1.1]] |
| Procedural | Cerebellum and Basal Ganglia | How do you do X? How do you do Y? | Motor skill (peck a target, ride a bike) | [[COGS 17 Lecture 11 Slides.pdf#page=23\|S2.23]], [[COGS 17 Lecture 11 Notes.pdf#page=1\|S1.1]] |
| Declarative | Hippocampus, MDN (Thalamus) and Prefrontal Cortex | Who is this? What are the rules? | Episodic (personal history) and semantic/associative (facts) | [[COGS 17 Lecture 11 Slides.pdf#page=23\|S2.23]], [[COGS 17 Lecture 11 Slides.pdf#page=39\|S2.39]], [[COGS 17 Lecture 11 Notes.pdf#page=1\|S1.1]] |

([[COGS 17 Lecture 11 Slides.pdf#page=23\|S2.23]], [[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]])

Mnemonic for the hippocampus: "Hippocampus" is Latin for "seahorse," and if you saw a hippo on campus you'd never forget ([[COGS 17 Lecture 11 Slides.pdf#page=24|S2.24]]).

## Spatial memory: the hippocampus

A rat first explores a maze, entering all possible tunnels. In time it develops an efficient path. Over the course of this learning the hippocampus develops **place cells**: as the animal moves from known place to known place, the corresponding cells are active ([[COGS 17 Lecture 11 Slides.pdf#page=26|S2.26]]). New cell growth (rare neurogenesis) is part of this ([[COGS 17 Lecture 11 Slides.pdf#page=26|S2.26]]).

After the rat learns the maze, remove a wall and it takes a shortcut, because it uses the **cognitive map** it developed while exploring ([[COGS 17 Lecture 11 Slides.pdf#page=27|S2.27]]).

Further evidence:

- Birds that cache thousands of seeds and must remember the locations over winter (Clark's Nutcracker) have a much larger hippocampus than non-caching relatives (Scrub Jay). Humans with extensive spatial experience (taxi drivers, bushmen) also have a larger one ([[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]).
- Humans show more hippocampal activity (PET scans) answering questions that depend on spatial information (locations in or routes through a city) than nonspatial ones (Who's Who) ([[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]).
- Damage to the human hippocampus can impair map reading, navigation and recall of location ([[COGS 17 Lecture 11 Slides.pdf#page=28|S2.28]]).

## Procedural memory: cerebellum and basal ganglia

Procedural memory is memory for "how to...": "motor memory," plus the organization of tasks, i.e. "habits" and "routines" ([[COGS 17 Lecture 11 Slides.pdf#page=29|S2.29]]).

### The conditioned eye blink (rabbits)

A puff of air to a rabbit's eye produces a blink. This is an unconditioned response (no learning required) ([[COGS 17 Lecture 11 Slides.pdf#page=32|S2.32]]). Pair a bell with the puff repeatedly and eventually the rabbit closes its eyes to the bell alone, anticipating the puff. This is classical conditioning ([[COGS 17 Lecture 11 Slides.pdf#page=33|S2.33]]).

The circuit: the **Lateral Interpositus (LIP)** of the cerebellum sends input to the **Red Nucleus** of the tegmentum, which acts through a cranial nerve to produce the eye blink ([[COGS 17 Lecture 11 Slides.pdf#page=30|S2.30]]). Targeted cooling temporarily renders an area inactive ([[COGS 17 Lecture 11 Slides.pdf#page=31|S2.31]]).

> [!figure] Anatomy drawing: Lateral Interpositus of the cerebellum and Red Nucleus
> A cerebellum drawing with the Lateral Interpositus circled, and a midbrain image showing the Red Nucleus with an arrow leading to the cranial nerve for the blink. ([[COGS 17 Lecture 11 Slides.pdf#page=30|S2.30]])

| Manipulation | Result | Source |
| --- | --- | --- |
| Cool the LIP during training | No blink during training, and the rabbit does not learn the association | [[COGS 17 Lecture 11 Slides.pdf#page=34\|S2.34]] |
| Cool the Red Nucleus during training | No blink during training (it cannot signal the eye muscles). When it warms again, the rabbit blinks to the bell, showing it has learned | [[COGS 17 Lecture 11 Slides.pdf#page=35\|S2.35]], [[COGS 17 Lecture 11 Slides.pdf#page=36\|S2.36]] |

(Notes: with extensive conditioning, LIP-damaged rabbits never learn the association, and with Red Nucleus suppression the response appears once suppression wears off ([[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]).)

The logic: learning is stored in the cerebellum, but not expressed without midbrain participation. The cerebellum is primarily responsible for this procedural learning ([[COGS 17 Lecture 11 Slides.pdf#page=36|S2.36]], [[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]).

### Basal ganglia

The striatum (input to the basal ganglia) also plays a major role in procedural learning, e.g. automating habits. An NMDA antagonist injected into the striatum interferes with recall of learned, cued procedures ([[COGS 17 Lecture 11 Slides.pdf#page=37|S2.37]]). The basal ganglia are involved in selecting, integrating and ordering motor activity ([[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]).

## Declarative memory: hippocampus, thalamus, prefrontal cortex

Declarative memory is memory for facts, abstract rules and episodic memory (particular life experiences), plus working memory ([[COGS 17 Lecture 11 Slides.pdf#page=39|S2.39]]). Mnemonic: "Memory Doctor" for the MDN of the thalamus ([[COGS 17 Lecture 11 Slides.pdf#page=39|S2.39]]). For cued facts or episodes, perceptual input is first processed by cortical sensory areas, then goes to the medial temporal lobe (hippocampus and associated structures), then to the mediodorsal thalamus, then to prefrontal cortex ("working memory") ([[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]).

### Match-to-sample and the hippocampus

In match-to-sample a sample stimulus is shown and the subject picks which of two alternatives matches. Selecting the match gains positive reinforcement; the other gains negative reinforcement ([[COGS 17 Lecture 11 Slides.pdf#page=40|S2.40]]). After repeated exposure to such problems the animal learns the rule and can respond correctly to novel stimuli ([[COGS 17 Lecture 11 Slides.pdf#page=41|S2.41]]).

> [!figure] Diagram: Match-to-sample problem
> A blue square is the sample. The alternatives are a blue square (marked +, positive reinforcement) and an orange circle (marked -, negative reinforcement). ([[COGS 17 Lecture 11 Slides.pdf#page=40|S2.40]])

If the hippocampus is lesioned after the animal has learned the rule, performance is impaired. So the hippocampus plays a role both in forming and retrieving memories ([[COGS 17 Lecture 11 Slides.pdf#page=41|S2.41]], [[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]). The hippocampus is therefore not just for spatial memory: it also consolidates and retrieves declarative memories ([[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]).

### Korsakoff's syndrome

Damage to connections from the MDN to the prefrontal cortex produces Korsakoff's syndrome. It arises from B1 deficiency (vitamin B1 is thiamine, [[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]; required for cells to metabolize glucose) developing in chronic alcoholism ([[COGS 17 Lecture 11 Slides.pdf#page=42|S2.42]]). Two symptoms:

- **Anterograde amnesia**: inability to form new memories.
- **Confabulation**: making things up based on current cues ([[COGS 17 Lecture 11 Slides.pdf#page=42|S2.42]]).

### H.M.

H.M. had epilepsy with grand mal seizures. Much of his hippocampus, plus some amygdala and temporal cortex, was removed. His seizures were much reduced, but other problems developed ([[COGS 17 Lecture 11 Slides.pdf#page=43|S2.43]]). His IQ and personality were largely intact, but he had severe anterograde amnesia (plus some retrograde amnesia for the time near the trauma) ([[COGS 17 Lecture 11 Slides.pdf#page=43|S2.43]], [[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]).

- He would meet new people and, 15 minutes later, have no memory of having met them. He could not recall episodes from his life after the operation ([[COGS 17 Lecture 11 Slides.pdf#page=44|S2.44]]). He could not remember a page he had just read, and when his parents moved he could not find his way home ([[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]).
- He could be taught a simple associative task (word plus photo), so working memory was still OK, but could not recall it 15 minutes later. So the hippocampus may act to consolidate some types of memory ([[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]).

**Tower of Hanoi.** The goal is to move the entire tower to the third pole, moving one ring at a time and never putting a larger ring on a smaller one ([[COGS 17 Lecture 11 Slides.pdf#page=45|S2.45]]). Each time H.M. was presented with the puzzle he did not recall having seen it, yet after repeated practice he got very good at it ([[COGS 17 Lecture 11 Slides.pdf#page=45|S2.45]]). The most efficient solution is a sequence of moves, i.e. a procedure ([[COGS 17 Lecture 11 Slides.pdf#page=46|S2.46]]). His procedural memory was largely intact (cerebellum and basal ganglia little affected by the surgery); his declarative memory was the most affected ([[COGS 17 Lecture 11 Slides.pdf#page=46|S2.46]]).

> [!warning] Common confusion
> H.M. did not lose the ability to learn. He lost long-term declarative (fact) memory but kept long-term procedural (skill) memory, so he improved at the Tower of Hanoi without remembering ever doing it ([[COGS 17 Lecture 11 Slides.pdf#page=46|S2.46]], [[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]).

### The amygdala and emotion

The amygdala plays a critical role in consolidating temporary associations into long-term memories. Blocking NMDA receptors in the basolateral amygdala prevents learning, but after learning the blocker has no effect ([[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]). Emotion facilitates memory formation, although extremes of emotion or stress can impair learning and memory. An arbitrary list of words is easy to forget, except a few "taboo" words that evoke an emotional response ([[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]]).

## Where long-term memories are stored

Declarative memories are not stored in the hippocampus, thalamus or prefrontal circuits. Those circuits are required for consolidation and retrieval of information stored elsewhere in cortex ([[COGS 17 Lecture 11 Slides.pdf#page=47|S2.47]]).

| Memory | Area | Damage | Source |
| --- | --- | --- | --- |
| Recognizing faces | Fusiform gyrus of inferior temporal (IT) higher visual cortex | Prosopagnosia | [[COGS 17 Lecture 11 Slides.pdf#page=48\|S2.48]] |
| Recognizing words, voices | Dorsal temporal cortex, including Wernicke's area | Disrupted memory for well-learned words and voices | [[COGS 17 Lecture 11 Slides.pdf#page=49\|S2.49]], [[COGS 17 Lecture 11 Notes.pdf#page=2\|S1.2]] |
| Praxic space (within hands' reach, egocentric frame of reference) | Medial parietal (precuneus) | Not stated in the materials | [[COGS 17 Lecture 11 Slides.pdf#page=50\|S2.50]], [[COGS 17 Lecture 11 Notes.pdf#page=2\|S1.2]] |

([[COGS 17 Lecture 11 Slides.pdf#page=48\|S2.48]], [[COGS 17 Lecture 11 Slides.pdf#page=49\|S2.49]], [[COGS 17 Lecture 11 Slides.pdf#page=50\|S2.50]], [[COGS 17 Lecture 11 Notes.pdf#page=2|S1.2]])

## Know for the exam

- [ ] Define learning, the Law of Effect, classical conditioning and operant conditioning ([[COGS 17 Lecture 11 Slides.pdf#page=3|S2.3]]).
- [ ] Explain Pavlov's dog, with unconditioned and conditioned stimulus, and why temporal contiguity matters ([[COGS 17 Lecture 11 Slides.pdf#page=4|S2.4]], [[COGS 17 Lecture 11 Slides.pdf#page=5|S2.5]]).
- [ ] Explain "fire together, wire together" and Hebbian cell assemblies ([[COGS 17 Lecture 11 Slides.pdf#page=5|S2.5]], [[COGS 17 Lecture 11 Slides.pdf#page=6|S2.6]], [[COGS 17 Lecture 11 Notes.pdf#page=1|S1.1]]).
- [ ] Describe LTP step by step: AMPA vs. NMDA, the Mg++ block, Ca++ influx, and the resulting changes ([[COGS 17 Lecture 11 Slides.pdf#page=8|S2.8]], [[COGS 17 Lecture 11 Slides.pdf#page=15|S2.15]]).
- [ ] Describe dendritization, retrograde messengers, perforation, gene transcription and neurogenesis ([[COGS 17 Lecture 11 Slides.pdf#page=17|S2.17]], [[COGS 17 Lecture 11 Slides.pdf#page=19|S2.19]], [[COGS 17 Lecture 11 Slides.pdf#page=20|S2.20]], [[COGS 17 Lecture 11 Slides.pdf#page=22|S2.22]], [[COGS 17 Lecture 11 Slides.pdf#page=25|S2.25]]).
- [ ] Name the three classes of memory and the brain areas for each ([[COGS 17 Lecture 11 Slides.pdf#page=23|S2.23]]).
- [ ] Describe place cells and the cognitive map (rat shortcut) ([[COGS 17 Lecture 11 Slides.pdf#page=26|S2.26]], [[COGS 17 Lecture 11 Slides.pdf#page=27|S2.27]]).
- [ ] Explain the conditioned eye blink experiments (LIP vs. Red Nucleus cooling) and what they show ([[COGS 17 Lecture 11 Slides.pdf#page=34|S2.34]], [[COGS 17 Lecture 11 Slides.pdf#page=36|S2.36]]).
- [ ] Explain match-to-sample and the hippocampal lesion result ([[COGS 17 Lecture 11 Slides.pdf#page=41|S2.41]]).
- [ ] Describe Korsakoff's syndrome and H.M., and the procedural/declarative dissociation shown by the Tower of Hanoi ([[COGS 17 Lecture 11 Slides.pdf#page=42|S2.42]], [[COGS 17 Lecture 11 Slides.pdf#page=46|S2.46]]).
- [ ] Explain where declarative memories are stored versus what the hippocampus does, with face, word/voice and praxic-space examples ([[COGS 17 Lecture 11 Slides.pdf#page=47|S2.47]], [[COGS 17 Lecture 11 Slides.pdf#page=48|S2.48]], [[COGS 17 Lecture 11 Slides.pdf#page=49|S2.49]], [[COGS 17 Lecture 11 Slides.pdf#page=50|S2.50]]).
