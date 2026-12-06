# COGS 1 Lecture 11: Decision Making & Reinforcement Learning

## What this lecture is about

People and animals learn what to do by trial and error, and that learning is driven by surprise: the gap between what happened and what you expected ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=4|S4]]). Reinforcement learning (RL) is the computational framework that describes this ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=7|S7]]). Two learning rules turn the idea into math, Rescorla-Wagner and temporal-difference (TD) learning ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=5|S5]]). Dopamine neurons in the brain carry the same prediction-error signal, and ADHD and addiction are presented as conditions in which this signaling is disrupted ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=24|S24]], [[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=27|S27]], [[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=29|S29]]).

## Learning is driven by surprise

Learning follows a simple rule of thumb ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=4|S4]]):

- Positive surprise means repeat the behavior.
- Negative surprise means stop the behavior.
- No surprise means no change.

Surprise is measured as a **prediction error**:

$$\text{Error} = \text{Actual} - \text{Expected}$$ ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=4|S4]])

> [!example] Worked example
> You expected $0 and you received $5. Error = $5 − $0 = $5, which is a positive prediction error, so the behavior that led to the $5 gets repeated ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=4|S4]]).

## Reinforcement learning: agent, environment, policy

Reinforcement learning is a subfield of machine learning that describes how agents learn from trial and error. The agent's goal is to maximize long-term reward ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=7|S7]]). Reward is pleasure to maximize; punishment is pain to minimize ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=6|S6]]). Examples of this kind of learning include learning the best chess plays, learning social norms from social interactions, and cats learning to escape from a box ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=6|S6]]).

The agent and the environment form a loop. The agent selects an action using its **policy**, written π(a|s): given the current state s, which action a to take. The environment returns the next state and a reward of +1 or −1 ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=7|S7]]).

```mermaid
flowchart LR
    A["Agent"] -->|"action A_t"| E["Environment"]
    E -->|"State S_t+1"| A
    E -->|"reward R_t+1 (+1 or -1)"| A
```
[[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=7|S7]]

> [!definition]
> **Policy** π(a|s): the rule an agent uses to select actions given the state. The agent's goal is to learn a policy that maximizes overall reward ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=8|S8]], [[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=9|S9]]).

### Learning a policy: where to eat each weekday

The running example is choosing where to eat. The state is the weekday, the action is which food to get, and the reward is how good the food was. The chef changes every day, so the food is not consistent ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=8|S8]]). The goal is to figure out where to eat each day to maximize overall reward ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=8|S8]]). Each week you try different actions in each state, which is trial and error ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=9|S9]]).

| State (weekday) | Action (food) | Reward |
| --- | --- | --- |
| Monday | Lemongrass Thai Fusion | +0 |
| Tuesday | Fan-Fan | +1 |
| Wednesday | Showa Ramen | +0 |
| Thursday | Tahini | +1 |
| Friday | Fan-Fan | +0 |

[[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=9|S9]]

Trying different actions week after week continues until you find the "optimal" policy, the one that maximizes reward ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=10|S10]]). With more learning, every weekday earns +1:

| State (weekday) | Action (food) | Reward |
| --- | --- | --- |
| Monday | Showa Ramen | +1 |
| Tuesday | Fan-Fan | +1 |
| Wednesday | Lemongrass Thai Fusion | +1 |
| Thursday | Tahini | +1 |
| Friday | Subway | +1 |

[[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=10|S10]]

The takeaway: do things that lead to rewarding experiences, and avoid things that don't ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=11|S11]]).

## Rescorla-Wagner: learning from prediction errors

Pavlov's dogs show the pattern ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=13|S13]]):

1. Before learning, the dog salivates to food (the reward), and the bell (the cue) has no meaning to the dog. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=13|S13]])
2. During learning, the bell is paired with the food.
3. After learning, the dog salivates to the bell, because the bell predicts food. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=13|S13]])

The **Rescorla-Wagner rule** explains how the cue acquires its value. Its main idea is that learning is driven by surprise, or errors ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=14|S14]]). The value of the cue is updated using the prediction error (actual − expected):

$$V_{\text{new}} = V_{\text{old}} + \alpha \left(R - V_{\text{old}}\right)$$ ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=14|S14]])

$$\delta = R - V_{\text{old}}$$ ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=14|S14]])

- $V_{\text{new}}$ and $V_{\text{old}}$: the updated value of the cue ($V_{\text{new}}$) and the previous value, which is the expected value ($V_{\text{old}}$). ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=14|S14]])
- $R$: the reward (the actual outcome). ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=14|S14]])
- $\delta = R - V_{\text{old}}$: the prediction error. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=14|S14]])
- $\alpha \in [0,1]$: the learning rate, which controls how fast the association between cue and reward is learned. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=14|S14]])


Each trial nudges the cue's value toward the reward by a fraction α of the error. After many repetitions the dog learns that the cue predicts the reward, so $\delta = R - V = 0$ and there is no more surprise ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=15|S15]]). When the error reaches zero, the value stops changing: no surprise, no change ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=4|S4]], [[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=15|S15]]).

Written in the form used to compare it with TD learning, the Rescorla-Wagner prediction error is $\delta = R - V$, which is "reward right now" minus "what I expect right now" ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=17|S17]]).

### The problem: time delays

Rescorla-Wagner completely ignores the time delay between the cue and the reward ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=16|S16]]). A bell followed immediately by food is treated the same as a bell followed by food five minutes later, so the rule cannot explain why animals start responding to the cue instead of the delayed reward ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=16|S16]]).

```mermaid
flowchart LR
    B1["bell"] --> F1["food"]
    B2["bell"] -->|"5 minutes later..."| F2["food"]
```
[[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=16|S16]]

> [!figure] Cartoon sequence: waiting for a text reply
> A buzzing phone and a smiling SpongeBob lead, after 2 seconds, to a conversation with a crush; after 3 more minutes, a "typing" bubble appears and a happy SpongeBob returns. A delay separates each step. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=16|S16]])

## Temporal-difference (TD) learning

TD learning is the solution: a way to associate cues or actions with a delayed reward ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=18|S18]]). It adds the value of the next time step to the prediction error:

$$\delta_t = r_t + \gamma V_{t+1} - V_t$$ ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=18|S18]])

- $\delta_t$: the TD prediction error. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=18|S18]])
- $r_t$: the current reward at time $t$. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=18|S18]])
- $V_t$: the value at time $t$ (how much future reward the agent expects). ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=18|S18]])
- $V_{t+1}$: the value one step later, at time $t + 1$. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=18|S18]])
- $\gamma \in [0,1]$: how much the agent cares about future rewards. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=18|S18]])


In words, the TD error is (reward right now + what I expect in the future) − what I expect right now ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=18|S18]]). Compare it with Rescorla-Wagner's "reward right now − what I expect right now" ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=17|S17]]): the only new ingredient is the expectation about the future, $\gamma V_{t+1}$ ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=18|S18]]).

| | Prediction error | In words |
| --- | --- | --- |
| Rescorla-Wagner | $\delta = R - V$ | reward right now − what I expect right now ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=17\|S17]]) |
| TD learning | $\delta_t = r_t + \gamma V_{t+1} - V_t$ | (reward right now + what I expect in the future) − what I expect right now ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=18\|S18]]) |

([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=17|S17]], [[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=18|S18]])

TD learning is the algorithm used to train AI systems for these games ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=19|S19]]):

| Game | System | Year |
| --- | --- | --- |
| Atari | Deep Q-network | 2015 |
| Go | AlphaGo | 2016 |
| Chess | AlphaZero | 2018 |
| StarCraft | AlphaStar | 2019 |

([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=19|S19]])

## Dopamine encodes prediction error

The brain implements this learning process through dopamine ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=22|S22]]). Dopamine neurons in the ventral tegmental area (VTA) and substantia nigra project to the prefrontal cortex, nucleus accumbens, caudate nucleus and putamen, and other areas ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=23|S23]]).

> [!figure] Brain diagram: dopamine pathways
> A side view of the brain with the dopamine molecule drawn beside it. Arrows fan out from the ventral tegmental area and substantia nigra (boxed) toward the prefrontal cortex, the nucleus accumbens, and the caudate nucleus and putamen; the amygdala and arcuate nucleus are also labeled. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=23|S23]])

The circuit's wiring is as follows. Human reward signaling starts in the VTA ([[MSU OpenBooks (2022) - Motivated Behavior Reward Pathway.pdf#page=1&selection=50,15,54,1|MSU-2022 PDF p. 1]] %%q: our reward signaling neural circuitry starts with the ventral tegmental area (VTA).%%). The mesolimbic pathway carries dopamine from the VTA to the nucleus accumbens ([[MSU OpenBooks (2022) - Motivated Behavior Reward Pathway.pdf#page=2&selection=2,0,9,17|MSU-2022 PDF p. 2]] %%q: The mesolimbic pathway consists of dopamine-producing neurons that release dopamine onto the cells in the nucleus accumbens%%). The mesocortical pathway carries it to the prefrontal cortex ([[MSU OpenBooks (2022) - Motivated Behavior Reward Pathway.pdf#page=2&selection=23,0,30,1|MSU-2022 PDF p. 2]] %%q: The second area that receives VTA innervation is the prefrontal cortex (PFC), and this projection is called the mesocortical pathway.%%).

Dopamine responses encode prediction error (error = actual − expected) in three cases ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=24|S24]]):

| Situation | Prediction error | Dopamine response |
| --- | --- | --- |
| Before learning (no prediction), reward occurs (surprise) | positive (+) | burst at the reward ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=24\|S24]]) |
| Cue predicts reward, reward occurs | zero (0) | burst at the cue, none at the reward ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=24\|S24]]) |
| Cue predicts reward, no reward occurs | negative (−) | burst at the cue, dip below baseline where the reward was due ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=24\|S24]]) |

([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=24|S24]])

> [!figure] Spike rasters and histograms: dopamine neuron firing in three conditions
> Three panels of recorded neuron firing, each labeled with its error. Top: with no cue (No CS) a reward (R) produces a firing peak, error = positive (+). Middle: a cue (CS) produces a peak and the later reward produces none, error = zero (0). Bottom: a cue produces a peak and, where the reward (No R) should arrive, firing dips, error = negative (−). ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=24|S24]])

The same pattern appears in the TD error ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=25|S25]]):

- Before learning, the TD error is positive at the reward.
- After learning, the TD error is positive at the cue.
- This exact pattern is mirrored by dopamine neurons in the brain.

> [!figure] Trial-by-trial traces: TD prediction error and dopamine neurons
> Two columns of traces run from early trials at the top to late trials at the bottom, with a cue line and a reward line. In both columns the peak at the reward shrinks across trials while a peak at the cue grows. In the TD prediction error column the peak moves gradually (red marks) from the reward toward the cue; in the dopamine neuron column the same shift appears. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=25|S25]])

> [!warning] Common confusion
> Dopamine is not simply a reward signal. It is not the reward itself that increases dopamine, but the predicted expectation of the reward ([[MSU OpenBooks (2022) - Motivated Behavior Reward Pathway.pdf#page=4&selection=9,67,10,86|MSU-2022 PDF p. 4]] %%q: It appears that it is not the reward itself that increases dopamine, but the predicted expectation of the reward%%). If the reward is more than predicted, reward learning occurs and dopamine signaling and motivation to repeat the behavior increase ([[MSU OpenBooks (2022) - Motivated Behavior Reward Pathway.pdf#page=4&selection=11,72,13,45|MSU-2022 PDF p. 4]] %%q: If the level of reward is more than predicted, reward learning occurs, and dopamine signaling and motivation to repeat that behavior increases.%%). If it is less than predicted, they decrease.

### Evidence from self-stimulation

Early evidence for a reward circuit came from Olds and Milner at McGill in the early 1950s, who implanted electrodes in rats ([[MSU OpenBooks (2022) - Motivated Behavior Reward Pathway.pdf#page=2&selection=51,0,51,70|MSU-2022 PDF p. 2]] %%q: One of the earliest experiments demonstrating functional evidence of a reward circuit%%). In a chamber where a lever press activated the electrode, rats with electrodes in the medial forebrain bundle (on the VTA to nucleus accumbens pathway) pressed frequently, one nearly 2000 times in under an hour ([[MSU OpenBooks (2022) - Motivated Behavior Reward Pathway.pdf#page=3&selection=36,9,37,54|MSU-2022 PDF p. 3]] %%q: Electrical activation of reward centers is so desirable, rats will choose electrical stimulation over food even to the point of starvation.%%). This paradigm is intracranial self-stimulation (ICSS), and drugs that block dopamine receptors reduce it ([[MSU OpenBooks (2022) - Motivated Behavior Reward Pathway.pdf#page=3&selection=41,2,42,49|MSU-2022 PDF p. 3]] %%q: Treatment with drugs that block the receptors for dopamine reduce the self-stimulating behavior%%). Hungry human patients given a stimulation button looked at a meal but did not stop stimulating long enough to eat ([[MSU OpenBooks (2022) - Motivated Behavior Reward Pathway.pdf#page=4&selection=2,33,3,14|MSU-2022 PDF p. 4]] %%q: simply looked at the meal, but couldn't pull themselves away from the stimulation button long enough to eat.%%).

## When TD learning goes wrong: ADHD and addiction

### ADHD

The dopamine transfer deficit theory holds that people with ADHD are less able to associate cues or behaviors with delayed reward, because the dopamine activity does not transfer to the cue. This goes with an impaired ability to sustain attention and being easily distracted ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=27|S27]]).

> [!figure] Firing-rate sketches: controls versus ADHD under the dopamine transfer deficit hypothesis
> Two columns of dopamine cell firing-rate traces, each with three rows: unexpected reward, cued reward (early in learning), and cued reward (late in learning). In controls, the late-learning trace has a peak at the cue and none at the reward. In ADHD, the cue peak is very small even late in learning and a large peak remains at the actual reward. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=27|S27]])

### Addiction

Many drugs of abuse increase dopamine levels directly (for example cocaine) or indirectly (for example nicotine and heroin) ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=28|S28]]). The mechanisms differ by drug: cocaine blocks dopamine reuptake, while heroin and nicotine increase dopamine release from the VTA ([[MSU OpenBooks (2022) - Motivated Behavior Reward Pathway.pdf#page=4&selection=31,0,44,70|MSU-2022 PDF p. 4]] %%q: cocaine blocks dopamine reuptake into presynaptic VTA terminals; heroin and nicotine increase dopamine release from the VTA.%%).

Cocaine directly produces a phasic increase in dopamine ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=29|S29]]). Compare the two kinds of TD learning ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=29|S29]]):

| | Healthy TD learning | "Addicted" TD learning |
| --- | --- | --- |
| What happens | Once reward is fully predicted, learning stops ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=29\|S29]]) | Cocaine sustains dopamine (TD error), so learning never stops ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=29\|S29]]) |

([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=29|S29]])

Because the cocaine always feels better than expected, drug-seeking behaviors keep getting reinforced ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=29|S29]]).

> [!figure] Synapse diagrams: normal communication versus communication when cocaine is present
> Two diagrams of a transmitting neuron, a receiving neuron and the gap between them, with neurotransmitters, receptors and a transporter labeled. In the cocaine diagram, the blocked transporter carries the label Cocaine Blocking Transporter. ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=29|S29]])

## Know for the exam

- [ ] Understand how reinforcement learning can be used to model how people and other animals learn to make decisions ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=5|S5]]).
- [ ] Describe the Rescorla-Wagner and Temporal-Difference (TD) learning algorithms ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=5|S5]]).
- [ ] Explain how dopamine signals in the brain represent prediction error, and how this signaling is disrupted in conditions such as addiction and ADHD ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=5|S5]]).
- [ ] State that prediction error = actual − expected, and explain positive, zero and negative errors ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=4|S4]], [[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=24|S24]]).
- [ ] Define agent, state, action, reward and policy π(a|s), and state the agent's goal ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=7|S7]], [[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=8|S8]]).
- [ ] Write and explain the Rescorla-Wagner update and define δ, R, V and α ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=14|S14]]).
- [ ] Explain why Rescorla-Wagner fails with time delays ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=16|S16]]) and how TD error adds $\gamma V_{t+1}$ to fix it ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=18|S18]]).
- [ ] Describe how the TD error and dopamine neurons shift from the reward to the cue over learning ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=25|S25]]).
- [ ] Explain the dopamine transfer deficit theory of ADHD and the "addicted" TD learning account of cocaine ([[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=27|S27]], [[COGS 1 Lecture 11 Slides - Decision Making & Reinforcement Learning (Lai).pdf#page=29|S29]]).
- [ ] Trace the reward circuit: VTA to nucleus accumbens (mesolimbic) and to the prefrontal cortex (mesocortical) ([[MSU OpenBooks (2022) - Motivated Behavior Reward Pathway.pdf#page=2&selection=23,0,30,1|MSU-2022 PDF p. 2]] %%q: The second area that receives VTA innervation is the prefrontal cortex (PFC), and this projection is called the mesocortical pathway.%%).
