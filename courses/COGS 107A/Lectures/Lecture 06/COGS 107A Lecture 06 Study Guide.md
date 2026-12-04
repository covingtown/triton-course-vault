# COGS 107A — Lecture 06: Action Potentials

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture explores the generation, biophysical mechanisms, and informational coding of action potentials within neural circuits. Moving beyond the simplistic binary model of neuronal communication, the material examines how the frequency and temporal patterns of action potentials encode complex data streams (Slides 1–8). It details postsynaptic processing, including quantal neurotransmitter release (Fatt & Katz, 1952), spatial and temporal summation of excitatory (EPSP) and inhibitory (IPSP) postsynaptic potentials, length constants ($\lambda$), and shunting inhibition (Slides 9–19). The guide then dissects electrophysiological recording configurations and the precise ionic gating mechanisms governing action potential phases: resting potential, rising phase driven by voltage-gated $\text{Na}^+$ channel opening and inactivation, falling phase driven by delayed rectifier $\text{K}^+$ channels, and undershoot (Slides 20–24). Finally, it covers action potential conduction physics, including internal versus membrane resistance, orthodromic versus antidromic propagation, and saltatory conduction via myelin sheaths and nodes of Ranvier (Slides 25–28).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Phases and Simplified Model of Neuronal Communication
- **Core Definitions of Membrane Potential Shifts (Slides 3–4):**
  - **Depolarization:** A change in the neuronal membrane potential to a *less negative* value (moving toward zero or positive voltages).
  - **Hyperpolarization:** A change in the membrane potential to a *more negative* value than the resting state.
  - **Resting Potential:** A steady electric potential difference across the neuronal membrane, maintained by relative intracellular/extracellular ion concentrations and resting ion permeability.
  - **Rising Phase:** Rapid depolarization of the membrane.
  - **Overshoot:** The peak phase where the inside of the neuron becomes positively charged relative to the outside.
  - **Falling Phase:** Rapid repolarization returning the membrane potential toward negative values.
  - **Undershoot:** A subsequent period of hyperpolarization below the resting potential.
  - **All-or-None Response:** The action potential propagates along the axon without decrement to instigate vesicular neurotransmitter release (Slides 3–4).
- **Simplified Communication Model and its Limitations (Slide 5):**
  - **Standard Model:** Upstream Neuron 1 experiences a large voltage change (action potential), triggering neurotransmitter release. Downstream Neuron 2 detects this via ligand-gated ion channels, producing a matching voltage change. This transmits messages with high fidelity.
  - **Critical Shortcomings:** This model underappreciates (1) how the frequency and temporal patterns of action potentials convey complex information, and (2) the rich internal computations occurring within a neuron leading up to an action potential (Slide 5).

### Information Coding via Frequency and Pattern
- **Spike Timing and Frequency (Slides 7–8, 14, 17):**
  - Action potentials (referred to as "spikes") are discrete events. Downstream neurons interpret information from spike intervals and repeating temporal patterns (Slides 7, 14).
  - **Current-Frequency Relationship:** The frequency of action potentials increases with higher injected or synaptic current (Slide 8). Rapid current increases occur when a downstream neuron receives synchronous inputs from multiple upstream sources, causing numerous channels to open simultaneously.
  - **Inhibitory Interference:** Synchronous firing of inhibitory neurons alongside excitatory neurons can disrupt communication and reduce the likelihood of downstream action potentials (Slide 17).

### Postsynaptic Potentials, Quantal Release, and Summation
- **Excitatory Postsynaptic Potentials (EPSPs) (Slides 9, 11, 13):**
  - Binding of excitatory neurotransmitters (e.g., glutamate) to postsynaptic receptors opens channels, instigating an EPSP—a transient postsynaptic membrane depolarization (Slide 9).
  - Summation of multiple EPSPs can depolarize the membrane past a critical threshold to trigger an action potential (Slides 11, 13).
- **Quantal Release of Neurotransmitter (Slide 10):**
  - Postsynaptic potentials are *quantized* (multiples of an indivisible unit) (Fatt & Katz, 1952).
  - **Miniature Postsynaptic Potential (Mini):** The postsynaptic response to the spontaneous release of a single vesicle of neurotransmitter. All postsynaptic potentials at a given synapse are multiples of this fundamental quantum unit (Slide 10).
- **Passive Cable Properties and Length Constant (Slide 12):**
  - **Length Constant ($\lambda$):** The distance at which membrane potential depolarization falls to $37\%$ of its original value as it spreads passively down a cable (axon or dendrite).
  - **Ionic Leakage:** Current leaks through membrane channels as it travels away from the synapse, decreasing EPSP amplitude.
  - **Mathematical Determinants:** $\lambda$ depends on the ratio of membrane resistance ($r_m$, number of open channels) to internal resistance ($r_i$, axon/dendrite diameter):
    $$\lambda = \sqrt{\frac{r_m}{r_i}}$$
    *(Note: Slide 12 text notation displays `λ = \sqrt{\frac{r_m}{r_i}}`)*.

### Inhibitory Mechanisms and Shunting Inhibition
- **Inhibitory Postsynaptic Potentials (IPSPs) (Slides 15–16):**
  - Binding of inhibitory neurotransmitters (e.g., GABA) causes transient postsynaptic membrane hyperpolarization, reducing action potential probability (Slide 15).
  - **Shunting Inhibition Mechanics (Slide 16):** GABAergic synapses are permeable to chloride ions ($\text{Cl}^-$). Opening these channels drives membrane potential toward the $\text{Cl}^-$ equilibrium potential ($E_{\text{Cl}} = -65\text{ mV}$). If the membrane is depolarized above $-65\text{ mV}$, opening GABAergic channels hyperpolarizes the cell and inhibits depolarization. This inward movement of negative $\text{Cl}^-$ ions is functionally equivalent to an outward positive current flow (a "leaky hose" effect) (Slide 16).

### Electrophysiological Recording Methods
- **Intracellular vs. Extracellular Recording (Slide 20):**
  - **Intracellular Recording:** Measures voltage across the membrane. Influx of positive ions depolarizes the neuron, showing an upward deflection.
  - **Extracellular Recording:** Measures field potentials outside the cell. Positive ion flow away from the electrode causes the action potential deflection to appear downward (Slide 20).

### Ionic Basis and Voltage-Gated Channels of the Action Potential
- **Four-Phase Ionic Sequence (Slide 21):**
  1. **Resting State:** Membrane is primarily permeable to potassium ($V_m = E_K$) (Slide 21a).
  2. **Rising Phase / Depolarization:** Sodium channels open, making the membrane far more permeable to sodium than potassium. $V_m$ rapidly approaches $E_{\text{Na}}$ ($+66\text{ mV}$) (Slide 21b).
  3. **Falling Phase:** Sodium channels close, and a large driving force on $K^+$ pulls $V_m$ back toward $E_K$ (Slide 21c).
  4. **Restoration:** Neuron returns to its resting state (Slide 21d).
- **Voltage-Gated Sodium Channels (Slides 22–23):**
  - Highly concentrated at the axon hillock; open when membrane potential reaches a critical threshold (Slides 22–23).
  - Remain open for $\sim 1\text{ ms}$ before a globular protein domain physically blocks the pore, causing *inactivation* (Slides 22–23).
  - The membrane potential must return to a negative value near threshold for *deinactivation* to occur (globular domain swings away) and the pore to close (Slides 22–23).
- **Voltage-Gated Potassium Channels (Slide 24):**
  - Provide a transient increase in outward potassium current to rapidly restore a negative membrane potential (Slide 24).
  - Do not open immediately upon depolarization ($\sim 1\text{ ms}$ delay), producing a **delayed rectifier current** (Slide 24).

### Action Potential Conduction Physics and Myelination
- **Conduction Mechanics (Slides 25–26):**
  - Positive ion influx during an action potential depolarizes adjacent membrane patches, bringing them to threshold (Slides 25–26).
  - **Conduction Velocity Factors:** (1) Internal resistance ($r_i$, dictated by dendrite/axon diameter), and (2) membrane resistance ($r_m$, dictated by open channel count). Action potentials propagate faster along large-diameter axons (Slides 25–26).
  - **Conduction Directions:** *Orthodromic* conduction travels from soma to terminal; *antidromic* conduction travels from terminal to soma (Slides 25–26).
- **Myelination and Saltatory Conduction (Slide 27):**
  - Oligodendrocytes (CNS) and Schwann cells (PNS) wrap axons to form electrical insulation called myelin sheaths (Slide 27).
  - Voltage-gated ion channels are densely concentrated at unmyelinated gaps called **nodes of Ranvier** (Slide 27).
  - **Saltatory Conduction:** The action potential skips rapidly from node to node, significantly enhancing propagation velocity (Slide 27).

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Depolarization** | A shift in the neuronal membrane potential to a less negative value (Slides 3–4). |
| **Hyperpolarization** | A shift in the neuronal membrane potential to a more negative value than the resting potential (Slides 3–4). |
| **Miniature Postsynaptic Potential** | The postsynaptic response to the spontaneous release of a single vesicle of neurotransmitter, serving as the quantal unit of all synaptic potentials (Slide 10; Fatt & Katz, 1952). |
| **Length Constant ($\lambda$)** | The distance at which a membrane potential change falls to $37\%$ of its original value during passive spread; determined by the square root of the ratio of membrane resistance to internal resistance ($\lambda = \sqrt{r_m / r_i}$) (Slide 12). |
| **Shunting Inhibition** | A form of synaptic inhibition mediated by $\text{Cl}^-$ influx through GABAergic channels that holds the membrane potential near $E_{\text{Cl}}$ ($-65\text{ mV}$), short-circuiting depolarizing currents (Slide 16). |
| **Delayed Rectifier Current** | The delayed opening ($\sim 1\text{ ms}$ post-depolarization) of voltage-gated potassium channels that provides an outward current to restore negative membrane potential (Slide 24). |
| **Inactivation (Voltage-Gated $\text{Na}^+$)** | The process by which a globular protein domain physically blocks the pore of an open voltage-gated $\text{Na}^+$ channel after $\sim 1\text{ ms}$ (Slides 22–23). |
| **Saltatory Conduction** | The rapid propagation of an action potential by jumping from one node of Ranvier to the next along a myelinated axon (Slide 27). |
| **Orthodromic Conduction** | Action potential propagation moving in the physiological direction from the soma to the axon terminal (Slides 25–26). |
| **Antidromic Conduction** | Action potential propagation moving in the reverse direction from the axon terminal toward the soma (Slides 25–26). |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Resting Potential (Vm = EK)"] -->|"Threshold Reached"| B["Rising Phase (Voltage-Gated Na+ Open)"]
    B -->|"Overshoot (Vm Approaches ENa +66mV)"| C["Inactivation (Globular Domain Blocks Na+ Pore)"]
    C -->|"Delayed Rectifier Activation"| D["Falling Phase (Voltage-Gated K+ Open)"]
    D -->|"Undershoot (Hyperpolarization)"| E["Return to Resting State"]
    
    subgraph "Postsynaptic Integration"
        F["Excitatory Input (Glutamate)"] -->|"EPSP Depolarization"| H["Axon Hillock Summation"]
        G["Inhibitory Input (GABA)"] -->|"IPSP / Shunting Inhibition"| H
        H -->|"Critical Threshold Reached"| A
    end
```

---

## 4. Quantitative & Statistical Formalism

- **Length Constant Equation:**
  $$\lambda = \sqrt{\frac{r_m}{r_i}}$$
  *Where:*
  - $\lambda$ = Length constant (distance at which depolarization decays to $37\%$).
  - $r_m$ = Membrane resistance (proportional to open ion channel density).
  - $r_i$ = Internal resistance (proportional to axonal/dendritic cross-sectional diameter).

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Quantal Neurotransmitter Release
> What empirical observation underlies the concept of quantal neurotransmitter release, and who first demonstrated it?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Fatt and Katz (1952) demonstrated that postsynaptic potentials are quantized into multiples of an indivisible unit. This fundamental quantum is the miniature postsynaptic potential, which represents the postsynaptic response to the spontaneous release of a single neurotransmitter vesicle (Slide 10).

> [!question] Drill 2: Length Constant Mechanics
> If a neuroscientist experimentally decreases the internal resistance ($r_i$) of a dendrite by increasing its diameter while holding membrane resistance ($r_m$) constant, what happens to the length constant ($\lambda$) and how does this affect passive signal spread?
>
> > [!faq]- Click to reveal solution
> > **Answer:** According to the length constant formula $\lambda = \sqrt{\frac{r_m}{r_i}}$, decreasing internal resistance ($r_i$ in the denominator) increases the length constant $\lambda$. A larger length constant means that changes in membrane potential can passively spread farther down the cable before decaying to $37\%$ of their original amplitude, improving passive electrotonic conduction (Slide 12).

> [!question] Drill 3: Shunting Inhibition Biophysics
> Explain the biophysical mechanism of shunting inhibition when GABAergic channels open at a membrane potential of $-40\text{ mV}$ (given $E_{\text{Cl}} = -65\text{ mV}$).
>
> > [!faq]- Click to reveal solution
> > **Answer:** GABAergic synapses are permeable to $\text{Cl}^-$ ions, which have an equilibrium potential ($E_{\text{Cl}}$) of $-65\text{ mV}$. When the membrane is depolarized to $-40\text{ mV}$ and GABAergic channels open, $\text{Cl}^-$ ions flow inward to drive the membrane potential toward $-65\text{ mV}$. This inward movement of negative charge hyperpolarizes the neuron and counteracts any simultaneous depolarizing EPSPs. This acts like a "leaky hose," short-circuiting the positive current before it can reach the action potential threshold (Slide 16).

> [!question] Drill 4: Voltage-Gated Sodium Channel Inactivation
> Describe the structural state of a voltage-gated sodium channel $2\text{ ms}$ after it has opened, and explain what must occur before it can open again.
>
> > [!faq]- Click to reveal solution
> > **Answer:** After remaining open for approximately $1\text{ ms}$, a globular protein portion of the sodium channel physically blocks the pore, resulting in **inactivation**. At $2\text{ ms}$, the channel is inactivated and cannot reopen immediately, regardless of depolarization. The membrane potential must return to a negative value near threshold for **deinactivation** to occur—meaning the globular domain swings away from the pore and the activation gate closes—before the channel is capable of opening again in response to a new threshold depolarization (Slides 22–23).