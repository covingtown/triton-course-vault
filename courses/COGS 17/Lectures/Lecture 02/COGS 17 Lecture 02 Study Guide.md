# COGS 17 — Lecture 02: Neurobiology of Cognition (Structure & Function of Cells in the Nervous System & The Synapse)

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide provides an exhaustive, source-grounded active-recall breakdown of cellular neurobiology, covering the physical and electrochemical foundations of neural communication `(Slides 1–70, Lecture 2a & Slides 1–66, Lecture 2b)`. It details subcellular organelle functions, passive and active transmembrane ion gradients, the mechanics of the all-or-none action potential, saltatory conduction via myelination, chemical synaptic transmission (ionotropic and metabotropic mechanisms), summation principles, pharmacological agonism/antagonism, and structural/metabolic exceptions such as autoreceptors and axoaxonal synapses.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Subcellular Structures & Cellular Constituents `(Slides 1–8, Lecture 2a)`
- **Soma (Cell Body):** Contains cytoplasm and core organelles; houses the nucleus where DNA stores instructions for protein production `(Slides 1–3)`.
- **Nucleus & Ribosomes:** DNA dispatches messenger RNA (mRNA) to ribosomes. Ribosomes synthesize proteins critical for cell structure, transport, metabolism, and membrane gate construction `(Slide 1)`.
- **Mitochondria:** Synthesize adenosine triphosphate (ATP), releasing metabolic energy to power active, energy-demanding cellular functions `(Slide 1)`. Mitochondria cluster densely in active metabolic zones, such as presynaptic terminal buttons `(Slide 1)`.
- **Double Lipid Membrane:** A lipid bilayer measuring approximately 8 nm thick containing hydrophobic tails. Permeable to small molecules ($\text{H}_2\text{O}$, $\text{O}_2$, $\text{CO}_2$, and select fats) while remaining generally impermeable to charged ions and large molecules `(Slides 1–3)`.
- **Glial Cells (Glia):** Non-neural cells comprising roughly 50% of brain mass by weight, outnumbering neurons 10-to-1 despite being approximately one-tenth the size `(Slides 1, 5)`. Glia do not directly participate in information transfer `(Slide 1)`:
  - **Astrocytes:** Provide metabolic nutrients to neurons, maintain the blood-brain barrier, recycle neurotransmitters (NTs), and remove cellular debris `(Slide 1)`.
  - **Microglia:** Proliferate in regions of neural tissue damage, functioning as the central nervous system's immune cells to remove toxic materials `(Slide 1)`.
  - **Schwann Cells:** Myelinate axons in the peripheral nervous system (PNS) by wrapping entirely around axonal segments `(Slide 1)`.
  - **Oligodendrocytes:** Extend specialized cellular arms to myelinate multiple axonal segments in the central nervous system (CNS) `(Slide 1)`.
  - **Ependymal Cells:** Line brain ventricles, secrete cerebrospinal fluid (CSF), and beat cilia to circulate CSF `(Slide 1)`.
  - **Radial Glia:** Guide the physical migration and axonal growth of developing neurons during embryogenesis `(Slide 1)`.
  - **Pathology:** Unlike most mature neurons, many glial cells retain regenerative capacity; runaway glial cell proliferation results in gliomas (brain tumors) `(Slide 1)`.
- **Neurons:** Specialized cells optimized for intercellular information transfer via specialized processes and selectively permeable membranes `(Slide 1)`. Cell body diameters range from $\sim 4 \times 10^{-6}\text{ m}$ (making a scaled-up neuron car-sized render axonal trees up to 2 meters long—a million times longer than the soma) `(Slide 7)`.

### Electrochemical Gradients & Resting Membrane Potential `(Slides 9–30, Lecture 2a)`
- **Key Ionic Species:** Sodium ($\text{Na}^+$), Potassium ($\text{K}^+$), Calcium ($\text{Ca}^{2+}$), Chloride ($\text{Cl}^-$), and large negatively charged intracellular proteins `(Slides 1, 9)`.
- **The Two Competing Forces (Nature's Balance):**
  - **Concentration Gradient:** Molecules diffuse randomly from regions of higher concentration to regions of lower concentration `(Slides 10–17)`.
  - **Electrical Gradient (Electrostatic Pressure):** Like-charged particles repel each other, while oppositely charged particles attract `(Slides 10, 18–20)`.
- **Resting Potential Mechanics:** 
  - In a resting, non-signaling neuron, the interior is maintained at approximately **$-70\text{ mV}$** relative to the extracellular fluid, making the cell **highly polarized** (more positive charges outside than inside) `(Slides 24–28)`.
  - **Sodium-Potassium Pump ($3\text{Na}^+/2\text{K}^+$ Pump):** An active, energy-requiring transport mechanism that continuously pumps **$3\text{ Na}^+$ ions out** of the cell for every **$2\text{ K}^+$ ions pumped in** `(Slides 25, 61)`.
  - **Ionic Conditions at Rest:** Extracellular fluid resembles seawater rich in $\text{NaCl}$. $\text{Na}^+$ gates are closed, trapping high concentrations of $\text{Na}^+$ outside ($10:1$ outside-to-inside ratio). $\text{K}^+$ gates remain semi-open, allowing some $\text{K}^+$ to leak out, establishing a $1:10$ outside-to-inside ratio `(Slide 1)`. Negatively charged protein molecules remain trapped inside `(Slide 1)`.
  - **Mnemonic:** The resting cell is like a **salted banana**: $3\text{ Na}^+$ (from sodium chloride) outside, and $2\text{ K}^+$ (from potassium chloride) inside `(Slide 61)`.

### The Action Potential & Neural Conduction `(Slides 31–70, Lecture 2a)`
- **Initiation & Depolarization:** Triggered by neurotransmitters, electrical stimulation, or sensory transduction beginning at the axon hillock `(Slides 1, 31–32)`:
  - Voltage-activated $\text{Na}^+$ gates open, allowing $\text{Na}^+$ to rush down its electrochemical gradient into the cell, reversing local polarization to **$+50\text{ mV}$** (depolarization) `(Slides 2, 33)`.
  - The influx of positive charge triggers adjacent voltage-activated $\text{Na}^+$ gates to open while preceding $\text{Na}^+$ gates close, propagating the spike down the axon toward the terminal `(Slides 2, 34–35)`.
- **Repolarization & Hyperpolarization:**
  - As the depolarization wave advances, voltage-activated $\text{K}^+$ gates open wide, allowing $\text{K}^+$ to exit the cell driven by both concentration and electrical gradients, restoring local negativity (`$-50\text{ mV}$` and returning toward baseline) `(Slides 2, 36–38, 52–53)`.
  - When the spike reaches the axon terminal, voltage-gated $\text{Ca}^{2+}$ channels open; $\text{Ca}^{2+}$ influx triggers vesicle fusion and neurotransmitter exocytosis `(Slides 2, 49–51)`.
  - The $\text{Na}^+/\text{K}^+$ pump and calcium pumps actively restore ionic distribution and resting potential ($-70\text{ mV}$) `(Slide 2)`.
- **Refractory Period & All-or-None Law:**
  - **Refractory Period:** A temporary post-firing state during which the cell resists or prevents subsequent action potentials, locking gates behind the propagating impulse to enforce unidirectional travel toward the terminal `(Slides 2, 58)`.
  - **All-or-None Law:** Once threshold is crossed, an action potential maintains a fixed amplitude and velocity regardless of stimulus intensity `(Slides 2, 62)`. Signal intensity is encoded dynamically via **firing frequency** (spikes per second) and **firing patterns** `(Slide 2)`.
- **Myelination & Saltatory Conduction:**
  - Glial sheaths (Oligodendrocytes in CNS, Schwann cells in PNS) insulate axonal segments, permitting rapid **Electrical Conduction** beneath the sheath where ionic flux is absent `(Slides 2, 64–65)`.
  - Because electrical signals degrade under insulation, naked gaps called **Nodes of Ranvier** contain high concentrations of voltage-gated ion channels where slower, high-amplitude **Ionic Conduction** regenerates the signal `(Slides 2, 64–65)`.
  - **Saltatory Conduction ("Jumping"):** The action potential effectively leaps from node to node, accelerating propagation velocity from $1\text{–}10\text{ m/s}$ up to $100\text{–}120\text{ m/s}$ `(Slide 2)`.
  - **Multiple Sclerosis (MS):** A demyelinating pathology where myelin destruction exposes uninsulated axonal membrane lacking adequate $\text{Na}^+$ gates, causing electrical signal decay and conduction failure `(Slides 2, 66–68)`.
- **Graded Potentials:**
  - Occur in specialized receptor cells (e.g., retinal hair cells in the cochlea), lateral inhibitors, and small local neurons without traditional axons `(Slide 2)`.
  - Amplitudes vary directly in proportion to input stimulus intensity (e.g., loud sounds generate large cilia deflections, massive $\text{Ca}^{2+}$ influx, and high neurotransmitter release) `(Slides 2, 70)`.

### The Synapse & Intercellular Communication `(Slides 1–38, Lecture 2b)`
- **Synaptic Architecture:** The synaptic cleft spans $20\text{–}50\text{ nm}$ between the presynaptic terminal and postsynaptic membrane `(Lecture 2a Notes, Slide 1)`.
- **Exocytosis:** Terminal membrane depolarization opens voltage-gated $\text{Ca}^{2+}$ channels; extracellular $\text{Ca}^{2+}$ floods the terminal, triggering vesicle fusion pores that release neurotransmitter packets into the cleft `(Lecture 2b Notes, Slides 4–6)`.
- **Postsynaptic Potentials (PSPs):**
  - **EPSP (Excitatory Post-Synaptic Potential):** Neurotransmitter binding opens $\text{Na}^+$ channels, causing intracellular influx of positive ions that **hypo-polarize** the postsynaptic cell (bringing it closer to firing threshold). *Mnemonic:* When you are **excited**, you say **"O!"** `(Slides 12–13, 18)`.
  - **IPSP (Inhibitory Post-Synaptic Potential):** Neurotransmitter binding opens $\text{Cl}^-$ influx or $\text{K}^+$ efflux channels, causing **hyper-polarization** (moving the cell further from firing threshold). *Mnemonic:* When you are **inhibited**, you say **"ER..."** `(Slides 15–18)`.
- **Summation Principles:** Neurons integrate thousands of simultaneous excitatory and inhibitory inputs `(Slide 17)`:
  - **Temporal Summation:** Rapid, repeated stimulation from a single presynaptic source over time.
  - **Spatial Summation:** Simultaneous convergence of inputs from multiple different presynaptic cells at once.
- **Synaptic Clearance Mechanisms:** To prevent continuous receptor activation, neurotransmitters detach and undergo:
  1. Enzymatic degradation in the cleft (e.g., Acetylcholinesterase) `(Slide 23)`.
  2. Astrocytic uptake and metabolic disposal into the bloodstream `(Slide 21)`.
  3. Whole re-uptake back into the presynaptic terminal via transporter proteins `(Slides 26–28)`.
- **Receptor Mechanisms:**
  - **Ionotropic Receptors:** Neurotransmitter binding directly opens an attached ion gate; yields rapid, short-lived responses ideal for precise sensory pathway signaling `(Slides 29, 37)`.
  - **Metabotropic Receptors:** Neurotransmitter binding alters receptor configuration, releasing intracellular **G-proteins** that trigger **Second Messengers**, which subsequently open separate ion gates through complex metabolic cascades. Slower onset, longer duration (lasting up to hours), ideal for modulating baseline states like mood and attention `(Slides 30–37)`.

### Pharmacology: Agonists, Antagonists & Regulatory Mechanisms `(Slides 39–66, Lecture 2b)`
- **Agonist vs. Antagonist Taxonomy:**
  - **Agonist:** A chemical that increases the net functional effect of a neurotransmitter (whether excitatory or inhibitory) `(Slide 39)`.
  - **Antagonist:** A chemical that decreases the net functional effect of a neurotransmitter `(Slide 39)`.
- **Empirical Acetylcholine (ACh) Processing & Pharmacology:**
  - ACh in the cleft is normally cleaved by the enzyme **Acetylcholinesterase (AChE)** into acetate (cleared by glia) and choline (re-uptaken by the presynaptic cell) `(Slides 43–48)`.
  - **$\text{AChE}-Blockers$ (e.g., nerve agents/insecticides):** Prevent enzymatic breakdown of ACh, allowing ACh to repeatedly re-stimulate postsynaptic receptors. Therefore, an $\text{AChE}-blocker$ functions as an **ACh Agonist** `(Slides 49–51)`.
  - **Choline Reuptake-Blockers:** Prevent choline recycling, depleting synthetic precursors and reducing ACh availability. Therefore, a reuptake-blocker here functions as an **ACh Antagonist** `(Slides 52–53)`.
- **Empirical Serotonin (5-HT) Processing & Pharmacology:**
  - Serotonin is typically cleared from the cleft by being **re-uptaken whole** into the presynaptic terminal `(Slides 55–57)`.
  - **Selective Serotonin Reuptake Inhibitors (SSRIs like Prozac):** Block whole reuptake of 5-HT, prolonging its residence in the cleft to repeatedly re-stimulate postsynaptic receptors. Therefore, an SSRI reuptake-blocker functions as a **5-HT Agonist** `(Slides 58–60)`.
- **Metabolic Precursors & Structural Modifications:**
  - Dietary precursors cross the blood-brain barrier (e.g., tryptophan for serotonin, choline for ACh, or pharmacological L-DOPA for dopamine) `(Slide 63)`.
  - Chronic neural activity increases dendritic spine density and receptor site counts (dendritization) `(Slide 62)`.
- **Synaptic Exceptions & Feedback Loops:**
  - **Autoreceptors:** Inhibitory receptor sites located on the presynaptic terminal that bind the neuron's own released neurotransmitter, establishing an intracellular negative feedback loop (e.g., closing $\text{Ca}^{2+}$ channels or suppressing $\text{Na}^+/\text{K}^+$ pumps) to suppress further exocytosis `(Slide 65)`.
  - **Axoaxonic Synapses:** Presynaptic terminals equipped with receptor sites for neurotransmitters released by *other* neurons (e.g., brain endorphins binding to opiate receptors on pain terminals to inhibit the release of Substance P) `(Slide 66)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Resting Membrane Potential** | The electrical polarization of a resting neuron maintained at $-70\text{ mV}$ (interior negative relative to exterior), established and sustained by the active $3\text{ Na}^+/2\text{ K}^+$ pump and selective membrane permeability. |
| **Action Potential ("Spike")** | An all-or-none rapid depolarization of the axonal membrane from resting potential up to $+50\text{ mV}$, propagated via voltage-gated $\text{Na}^+$ influx followed by $\text{K}^+$ efflux. |
| **Saltatory Conduction** | The rapid propagation of an action potential along myelinated axons where electrical conduction beneath glial sheaths alternates with ionic regeneration at exposed Nodes of Ranvier. |
| **EPSP (Excitatory Post-Synaptic Potential)** | A graded depolarization (hypo-polarization) of the postsynaptic membrane caused by $\text{Na}^+$ influx, bringing the cell closer to its action potential firing threshold. |
| **IPSP (Inhibitory Post-Synaptic Potential)** | A graded hyper-polarization of the postsynaptic membrane caused by $\text{Cl}^-$ influx or $\text{K}^+$ efflux, pushing the cell further from its firing threshold. |
| **Ionotropic Receptor** | A fast-acting synaptic receptor complex where neurotransmitter binding directly opens an associated ion gate, producing rapid, short-lived electrical responses. |
| **Metabotropic Receptor** | A slow-acting synaptic receptor where neurotransmitter binding releases intracellular G-proteins that activate second-messenger cascades to open separate ion gates, altering cellular state over hours. |
| **$\text{AChE}-Blocker$ (ACh Agonist)** | A pharmacological agent that inhibits Acetylcholinesterase in the synaptic cleft, preventing the breakdown of ACh and thereby increasing its net postsynaptic excitatory effect. |
| **Serotonin Reuptake Blocker (5-HT Agonist)** | A pharmacological agent (such as Prozac) that blocks the whole reuptake of Serotonin into the presynaptic terminal, prolonging its presence in the cleft to increase net postsynaptic stimulation. |
| **Autoreceptor** | An inhibitory presynaptic receptor that binds the neuron's own neurotransmitter to enact an intracellular negative feedback loop that suppresses further neurotransmitter release. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Resting Neuron (-70mV)"] -->|"Threshold Crossed / Stimulus"| B["Axon Hillock Depolarization"]
    B --> C["Voltage-Activated Na+ Gates Open"]
    C --> D["Na+ Rushes In (+50mV Spike)"]
    D --> E["Voltage-Activated K+ Gates Open"]
    E --> F["K+ Exits Cell (Repolarization)"]
    F --> G["Action Potential Reaches Terminal"]
    G --> H["Voltage-Gated Ca++ Channels Open"]
    H --> I["Ca++ Influx Triggers Exocytosis"]
    I --> J["Neurotransmitter Released into Synaptic Cleft"]
    
    J -->|"Binds Ionotropic Receptor"| K["Direct Ion Gate Open (Rapid EPSP/IPSP)"]
    J -->|"Binds Metabotropic Receptor"| L["G-Protein & Second Messenger Cascade"]
    L --> M["Indirect Ion Gate Open (Slow, Long-Lasting Modulatory State)"]
    
    J -->|"Cleft Clearance"| N["Enzymatic Breakdown / Astrocytic Uptake / Reuptake"]
```

---

## 4. Quantitative & Statistical Formalism
*(Note: Quantitative mechanics in this domain center on electrical potential differences and ion ratios established across the membrane rather than algebraic statistical formulas. The fundamental biophysical metrics are summarized below.)*

- Resting Membrane Potential: 
$$\text{V}_{\text{rest}} \approx -70\text{ mV}$$
- Action Potential Peak Depolarization: 
$$\text{V}_{\text{peak}} \approx +50\text{ mV}$$
- Active Ion Transport Stoichiometry ($3\text{ Na}^+/2\text{ K}^+$ Pump): 
$$\text{3 Na}^+_{\text{out}} : \text{2 K}^+_{\text{in}} \text{ per ATP hydrolyzed}$$
- Synaptic Cleft Dimensions: 
$$\text{Width} \approx 20\text{–}50\text{ nm} \quad (1\text{ nm} = 10^{-9}\text{ m})$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Transmembrane Ion Dynamics at Rest
> Which of the following accurately describes the ionic distribution and active transport parameters maintaining a neuron's resting potential of $-70\text{ mV}$?
> A. The sodium-potassium pump transports $2\text{ Na}^+$ out and $3\text{ K}^+$ in, utilizing passive diffusion.
> B. The sodium-potassium pump actively transports $3\text{ Na}^+$ out and $2\text{ K}^+$ in, establishing high extracellular $\text{Na}^+$ and high intracellular $\text{K}^+$.
> C. Extracellular fluid is depleted of sodium, while intracellular fluid contains high concentrations of free $\text{Na}^+$.
> D. Resting potential is maintained at $+50\text{ mV}$ by continuous $\text{Ca}^{2+}$ influx across the lipid bilayer.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B**
> > **Explanation:** Option B correctly identifies the stoichiometry and active nature of the $\text{Na}^+/\text{K}^+$ pump ($3\text{ Na}^+$ out, $2\text{ K}^+$ in using ATP energy), which maintains the high extracellular sodium and high intracellular potassium concentration gradients characteristic of a polarized resting neuron ($-70\text{ mV}$). Option A is incorrect because the pump moves sodium *out* and potassium *in* via active transport, not passive diffusion. Option C reverses ionic concentrations. Option D misstates both the resting voltage (which is $-70\text{ mV}$, not $+50\text{ mV}$) and the primary ion responsible.

---

> [!question] Drill 2: Pharmacological Mechanisms (Agonism vs. Antagonism)
> Why does an $\text{AChE}-blocker$ function as an acetylcholine agonist, whereas a choline reuptake-blocker functions as an acetylcholine antagonist?
> A. $\text{AChE}-blockers$ destroy postsynaptic receptors, while reuptake-blockers stimulate dendritic spine growth.
> B. $\text{AChE}-blockers$ prevent the enzymatic degradation of ACh in the cleft, allowing it to repeatedly restimulate receptors, whereas reuptake-blockers starve the presynaptic terminal of choline needed to synthesize fresh ACh.
> C. $\text{AChE}-blockers$ hyper-polarize the postsynaptic membrane, while reuptake-blockers trigger immediate action potentials.
> D. Both mechanisms act exclusively through metabotropic second-messenger G-protein cascades without affecting neurotransmitter recycling.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **B**
> > **Explanation:** Option B correctly explains the underlying biochemical mechanics from the source material. Acetylcholinesterase ($\text{AChE}$) normally breaks down ACh in the cleft into acetate and choline; blocking this enzyme leaves free ACh available to repeatedly activate postsynaptic receptors (an agonistic effect). Conversely, blocking choline reuptake prevents the presynaptic terminal from re-synthesizing ACh, thereby depleting neurotransmitter supply and reducing overall signaling efficacy (an antagonistic effect). Option A, C, and D introduce false mechanisms not supported by the lecture notes.

---

> [!question] Drill 3: Conduction Velocity & Myelination Pathology
> In Multiple Sclerosis (MS), myelin is destroyed along CNS axons. Why does this demyelination lead to conduction failure rather than simply slower saltatory conduction?
> A. Uninsulated axons possess high concentrations of voltage-gated $\text{Na}^+$ channels under the myelin sheath that override the nodes of Ranvier.
> B. Myelinated axons rely purely on chemical synapses along the axon trunk, which fail when glia degenerate.
> C. Under normal conditions, electrical conduction degrades as it travels under the myelin sheath and must be regenerated by ionic conduction at the uninsulated nodes of Ranvier; without myelin, the signal rapidly decays and uninsulated axonal segments lack the necessary $\text{Na}^+$ gates to sustain ionic conduction.
> D. Demyelination converts all action potentials into graded potentials that permanently hyper-polarize the soma to $-90\text{ mV}$.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **C**
> > **Explanation:** Option C captures the exact physiological mechanics taught in the slides: electrical conduction (flow of electrons under insulation) degrades over distance and requires periodic re-boosting via ionic conduction at the Nodes of Ranvier. Because uninsulated axonal segments beneath missing myelin lack the necessary voltage-gated $\text{Na}^+$ channels to support ionic conduction, the electrical signal decays completely and the cell cannot fire. Options A, B, and D contain factually incorrect biological statements.