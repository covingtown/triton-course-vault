# COGS 107A — Lecture 08: Synaptic Transmission

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture delivers a comprehensive examination of chemical synaptic transmission, exploring the biochemical mechanisms governing neurotransmitter synthesis, vesicular storage, calcium-dependent exocytosis, postsynaptic receptor signaling, and synaptic clearance. Neurotransmitters are categorized into amino acids, amines, and peptides, each possessing distinct synthesis locations and kinetic profiles ranging from fast ligand-gated ionotropic transmission (10–100 ms) to slow metabotropic G-protein-coupled signaling. The cascade of exocytosis is dissected down to molecular machinery, specifically highlighting the interaction between voltage-gated calcium channels, v-SNAREs, t-SNARES, and calcium-sensitive synaptotagmin. Furthermore, the study guide covers postsynaptic integration (EPSPs and IPSPs), autoreceptor feedback loops, pharmacological interventions (antagonists, agonists, botulinum toxin, acetylcholinesterase inhibitors, and SSRIs), and receptor desensitization mechanics.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Neurotransmitter Classification & Biochemical Synthesis
* **Amino Acids & Amines (Fast Transmission):**
  * **Composition:** Amino acids are drawn from the 20 fundamental building blocks of proteins (abundant in all cells, stored in synaptic vesicles; GABA acts as an exception as it is not used in protein construction and is made primarily by releasing neurons) (Slides 2). Amines include catecholamines (dopamine, norepinephrine, epinephrine), indolamines (serotonin), and histamine (Slides 3). 
  * **Synthesis Location:** Enzymes responsible for synthesizing amino acid and amine neurotransmitters are transported to the axon terminal for rapid, local synthesis (Slides 7).
  * **Tyrosine Pathway:** All three catecholamines share a common synthetic precursor derived from the amino acid tyrosine (Slides 4). Transporter proteins on the vesicle membrane concentrate these transmitters inside synaptic vesicles (Slides 7).
* **Peptides (Slow Transmission):**
  * **Composition:** Large molecules formed by chains of amino acids, stored and released from secretory granules (dense-core vesicles, ~100 nm in diameter compared to 50 nm synaptic vesicles) (Slides 5, 6).
  * **Synthesis Location:** Synthesized by ribosomes on the rough endoplasmic reticulum in the cell body (soma), split into smaller peptide fragments (including the active neurotransmitter) within the Golgi apparatus, and transported down the axon via axoplasmic transport (e.g., using kinesin molecular motors) (Slides 7).
* **Kinetic Profiles:** Amino acids and amines mediate fast synaptic transmission (10–100 ms), whereas peptides mediate slower forms of transmission (50 ms or more) (Slides 2, 3, 5).

### Neurotransmitter Release & Exocytosis Machinery
* **Calcium Triggering:** Depolarization of the axon terminal membrane opens voltage-gated calcium channels localized at active zones (Slides 9, 10). Because intracellular $\text{Ca}^{2+}$ concentration is exceedingly low ($\sim 0.0002\text{ mM}$), an inward electrochemical gradient drives $\text{Ca}^{2+}$ influx upon channel opening (Slides 9).
* **Molecular Docking & Fusion (SNARE Proteins):**
  * **v-SNAREs:** Located on the synaptic vesicle membrane (Slides 11).
  * **t-SNARES:** Located on the presynaptic plasma membrane (Slides 11).
  * **Docking & Priming:** v-SNARES and t-SNARES bind tightly together, docking vesicles at the membrane (Slides 11). Voltage-gated calcium channels contain specific sites that interact directly with SNARE proteins to position vesicles precisely near the calcium entry source, facilitating ultra-fast exocytosis (within $60\,\mu\text{sec}$) (Slides 11, 12, 13).
  * **Calcium Sensor:** Synaptotagmin acts as the calcium-sensitive protein that triggers vesicle fusion in response to local $\text{Ca}^{2+}$ influx (Slides 11).
* **Vesicle Recycling (Endocytosis):**
  * **Kiss-and-Run Fusion:** Transient opening and closing of the fusion pore, allowing rapid vesicle reuse without complete collapse (Slides 15).
  * **Full Fusion:** The vesicle collapses completely into the plasma membrane and is subsequently retrieved via a clathrin-coated endocytic mechanism (Slides 15).

### Clearance Mechanisms & Desensitization
* **Synaptic Clearance Pathways:**
  * **Diffusion:** Transmitter molecules drift away from the synaptic cleft through the extracellular fluid (Slides 16).
  * **Reuptake:** Transporter proteins on the presynaptic membrane (or surrounding glia) transport neurotransmitters back into the cytosol (Slides 16).
  * **Enzymatic Breakdown:** Specialized enzymes deposited in the synaptic cleft chemically degrade the neurotransmitter (Slides 16).
* **Acetylcholine (ACh) Degradation Cycle:** Acetylcholine is synthesized from acetyl-CoA and choline via choline acetyltransferase (ChAT) (Slides 17). In the cleft, acetylcholinesterase breaks ACh down into choline and acetate; a dedicated choline transporter recycles choline back into the presynaptic terminal for continuous synthesis (Slides 17).
* **Receptor Desensitization:** Despite the continued presence of neurotransmitter, transmitter-gated channels can spontaneously close or enter a refractory desensitized state (demonstrated experimentally by Katz & Thesleff, 1957, where increasing acetylcholine doses at frog neuromuscular end-plates resulted in decreasing voltage responses and potential transmission failure) (Slides 18).

### Postsynaptic Receptors: Ionotropic vs. Metabotropic
* **Ligand-Gated Ion Channels (Ionotropic Receptors):**
  * Suspended in the membrane featuring hydrophilic portions exposed to water-based environments and hydrophobic portions embedded within the lipid bilayer (Slides 22).
  * Composed of 4–6 subunits forming a central aqueous pore; selective ion permeability is governed by pore size and amino acid R-group composition (Slides 22).
  * Generates Excitatory Postsynaptic Potentials (EPSPs) via sodium $\text{Na}^{+}$ influx (depolarization) or Inhibitory Postsynaptic Potentials (IPSPs) via chloride $\text{Cl}^{-}$ influx (pulling membrane potential toward $\sim -65\text{ mV}$) (Slides 20, 21).
* **G-Protein Coupled Receptors (Metabotropic Receptors):**
  * Membrane proteins that bind neurotransmitters and activate membrane-enclosed G-proteins, which bind guanosine triphosphate (GTP) (Slides 23).
  * Activated G-proteins migrate along the intracellular membrane face to stimulate effector proteins, which can be G-protein-gated ion channels or enzymes synthesizing intracellular second messengers (Slides 23).
  * **Kinetics:** Slower, longer-lasting, and more biochemically diverse than ionotropic receptors (Slides 23).
* **Autoreceptors:** Receptors located on the presynaptic axon terminal membrane sensitive to the neuron's own released neurotransmitter (e.g., presynaptic M2 muscarinic receptors for acetylcholine) (Slides 24, 25). Activation typically initiates a negative feedback loop that inhibits further neurotransmitter release (Slides 24).
* **Co-localization:** A single synapse can house multiple receptor classes simultaneously (e.g., postsynaptic nicotinic ionotropic receptors and muscarinic metabotropic receptors responding to acetylcholine) (Slides 25).

### Neuropharmacology & Clinical Interventions
* **Receptor Pharmacology:** Agonists bind and activate receptors (e.g., nicotine); antagonists bind and inhibit receptor function (e.g., curare poisoning blocking nicotinic ACh receptors, causing paralysis) (Slides 27).
* **Botulinum Toxin:** Produced by *Clostridium botulinum*; binds acetylcholine-releasing neurons, cleaves SNARE proteins, abolishes exocytosis, and causes muscle paralysis (utilized medically to smooth facial wrinkles) (Slides 28).
* **Acetylcholinesterase Inhibitors:** Block acetylcholinesterase, preventing ACh degradation; used therapeutically for Alzheimer's disease or utilized irreversibly as insecticides (prolonged accumulation causes receptor desensitization and fatal transmission failure) (Slides 29).
* **Selective Serotonin Reuptake Inhibitors (SSRIs):** Inhibit serotonin reuptake by blocking the serotonin transporter (SERT), elevating extracellular serotonin levels to treat depression (Slides 30).

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Synaptic Vesicles** | Membrane-enclosed spheres ($\sim 50\text{ nm}$ diameter) localized in axon terminals that store amino acid and amine neurotransmitters for fast release (Slides 6). |
| **Secretory Granules (Dense-Core Vesicles)** | Larger membrane-enclosed spheres ($\sim 100\text{ nm}$ diameter) containing soluble peptide proteins, synthesized in the soma and transported via axoplasmic transport (Slides 6, 7). |
| **v-SNAREs** | Specialized vesicle-bound proteins containing a lipophilic membrane anchor and a cytosolic extension that bind t-SNARES to dock vesicles (Slides 11). |
| **t-SNAREs** | Outer membrane-bound proteins on the presynaptic terminal that form tight complexes with v-SNARES to anchor synaptic vesicles near active zones (Slides 11). |
| **Synaptotagmin** | A calcium-sensitive vesicular protein that acts as the primary trigger for fast synaptic vesicle fusion in response to local $\text{Ca}^{2+}$ influx (Slides 11). |
| **Kiss-and-Run Fusion** | A transient exocytotic mechanism involving rapid opening and closing of the fusion pore, permitting vesicle recycling without full membrane collapse (Slides 15). |
| **Acetylcholinesterase** | An enzyme deposited in the synaptic cleft that breaks down acetylcholine into choline and acetate to terminate postsynaptic signaling (Slides 17). |
| **Transmitter-Gated Ion Channel** | An ionotropic receptor composed of 4–6 protein subunits forming a selective pore that opens upon ligand binding to mediate fast EPSPs or IPSPs (Slides 22). |
| **G-Protein Coupled Receptor (GPCR)** | A metabotropic membrane receptor that binds neurotransmitters and activates intracellular GTP-binding proteins to regulate ion channels or second messengers (Slides 23). |
| **Autoreceptor** | A presynaptic membrane receptor sensitive to the terminal's own neurotransmitter that mediates negative feedback to inhibit further release (Slides 24). |
| **Curare** | A plant-derived poison that acts as a receptor antagonist at nicotinic acetylcholine receptors, producing flaccid paralysis (Slides 27). |
| **Botulinum Toxin** | A neurotoxin produced by *Clostridium botulinum* that cleaves presynaptic SNARE proteins, blocking neurotransmitter release and causing paralysis (Slides 28). |
| **SSRI (Selective Serotonin Reuptake Inhibitor)** | A therapeutic pharmacological agent that blocks the serotonin transporter (SERT), preventing reuptake and increasing extracellular serotonin (Slides 30). |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Presynaptic Action Potential Arrives"] --> B["Depolarization of Axon Terminal Membrane"]
    B --> C["Opening of Voltage-Gated Calcium Channels"]
    C --> D["Inflow of Extracellular Calcium Ions Ca2+"]
    D --> E["Ca2+ Binds to Synaptotagmin & Interacts with SNARE Complex"]
    E --> F["Vesicle Docking & Fusion at Active Zones"]
    
    subgraph "Vesicle Release Modes"
        F --> G["Kiss-and-Run Fusion (Transient Pore)"]
        F --> H["Full Fusion & Clathrin-Mediated Endocytosis"]
    end

    F --> I["Neurotransmitter Release into Synaptic Cleft"]
    
    I --> J["Postsynaptic Receptor Binding"]
    I --> K["Presynaptic Autoreceptor Negative Feedback"]

    subgraph "Postsynaptic Mechanisms"
        J --> L["Ligand-Gated Ion Channels / Ionotropic (EPSP / IPSP)"]
        J --> M["G-Protein Coupled Receptors / Metabotropic (Second Messengers)"]
    end

    subgraph "Synaptic Clearance & Inactivation"
        I --> N["Diffusion Away from Synapse"]
        I --> O["Reuptake via Transporter Proteins"]
        I --> P["Enzymatic Breakdown in Cleft (e.g., Acetylcholinesterase)"]
    end
```

---

## 4. Quantitative & Statistical Formalism
*(Note: While Lecture 08 focuses primarily on biochemical anatomy, cellular physiology, and neuropharmacology rather than advanced mathematical modeling, the ionic equilibrium potentials governing postsynaptic potentials follow the Nernst equation foundational to neurobiology:)*

$$\begin{aligned}
E_{\text{ion}} &= \frac{RT}{zF} \ln \left( \frac{[\text{ion}]_{\text{out}}}{[\text{ion}]_{\text{in}}} \right)
\end{aligned}$$

Where:
* $E_{\text{ion}}$ = Equilibrium potential for a given ionic species (e.g., $\text{Na}^{+}$, $\text{Cl}^{-}$, $\text{Ca}^{2+}$).
* $R$ = Universal gas constant.
* $T$ = Absolute temperature in Kelvin.
* $z$ = Valence charge of the ion.
* $F$ = Faraday's constant.
* $[\text{ion}]_{\text{out}}$ and $[\text{ion}]_{\text{in}}$ = Extracellular and intracellular ionic concentrations respectively.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Neurotransmitter Synthesis and Axoplasmic Transport
> A neuropharmacology researcher is tracking the synthesis and intracellular transit of two distinct neurotransmitter classes: a catecholamine (dopamine) and a neuropeptide (Substance P). Contrast their synthesis locations and mechanisms of axonal transit to the presynaptic terminal.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > * **Dopamine (Amine/Catecholamine):** The enzymes required for dopamine synthesis are synthesized in the cell body and transported down the axon to the terminal. Local synthesis of dopamine occurs directly within the axon terminal, followed by vesicular transport via membrane transporter proteins (Slides 4, 7).
> > * **Substance P (Neuropeptide):** Long peptide precursors are synthesized by ribosomes on the rough endoplasmic reticulum in the cell body, cleaved into smaller active fragments by the Golgi apparatus, packaged into secretory granules (dense-core vesicles), and transported down the axon via axoplasmic transport (utilizing kinesin motors) (Slides 5, 7).

---

> [!question] Drill 2: Molecular Mechanics of Exocytosis
> During an electrophysiological experiment, a researcher injects blocking proteins into a neuronal preparation that interferes with the physical interaction between voltage-gated calcium channels and SNARE proteins. Predict the immediate functional consequence on synaptic transmission and explain the underlying molecular failure.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > * **Functional Consequence:** Synaptic transmission will be severely disrupted or abolished, resulting in a dramatic reduction or elimination of postsynaptic potentials (EPSPs/IPSPs) in response to a presynaptic action potential (Slides 12, 13).
> > * **Molecular Failure:** Voltage-gated calcium channels are normally positioned adjacent to docked synaptic vesicles via direct sites of interaction with SNARE proteins. Interfering with this physical tethering prevents vesicles from being docked directly at the site of calcium entry. Consequently, the localized microdomain calcium concentration required to trigger rapid exocytosis via synaptotagmin is lost, preventing vesicle fusion and neurotransmitter release (Slides 11, 12, 13).

---

> [!question] Drill 3: Synaptic Clearance and Pharmacological Interventions
> A patient is administered an acetylcholinesterase inhibitor as a therapeutic intervention for a neurodegenerative disorder. Explain the normal role of acetylcholinesterase in the synapse and describe why inhibiting this enzyme can lead to receptor desensitization and transmission failure if left unregulated.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > * **Normal Role:** Acetylcholinesterase is an enzyme deposited in the synaptic cleft that rapidly hydrolyzes acetylcholine into choline and acetate, terminating receptor activation and preventing overstimulation (Slides 17).
> > * **Pathological Mechanism:** Inhibiting acetylcholinesterase causes acetylcholine molecules to accumulate and persist at high concentrations within the synaptic cleft. Prolonged exposure of postsynaptic receptors to acetylcholine drives them into a refractory desensitized state (where transmitter-gated channels close despite continuous ligand presence), ultimately causing neuromuscular block, transmission failure, and toxicity (Slides 18, 29).

---

> [!question] Drill 4: Autoreceptor Feedback Loops
> Describe the structural location and physiological function of an autoreceptor, specifically explaining how activation of presynaptic M2 muscarinic receptors regulates acetylcholine transmission.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > * **Structural Location:** Autoreceptors are G-protein coupled receptors embedded in the membrane of the presynaptic axon terminal that are sensitive to the neurotransmitter released by that very terminal (Slides 24, 25).
> > * **Physiological Function:** When acetylcholine concentration rises in the synaptic cleft, it binds to presynaptic autoreceptors (such as the M2 muscarinic receptor). Activation of these autoreceptors initiates an intracellular signaling cascade that typically inhibits further neurotransmitter release, functioning as a negative feedback loop to regulate synaptic output (Slides 24, 25).