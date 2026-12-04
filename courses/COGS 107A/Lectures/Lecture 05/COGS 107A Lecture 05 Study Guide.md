# COGS 107A — Lecture 05: Cell Membrane (Part 2)

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the molecular and biophysical foundations of neuronal membranes, detailing how protein structure, amino acid composition, and electrochemical gradients dictate ion channel selectivity and resting membrane potentials `(Slides 1–27)`. We examine the structural hierarchy of proteins (primary to quaternary), the mechanics of ion channel gating (ligand- and voltage-gated), and the atomic-level selectivity filters (e.g., carbonyl oxygens in potassium channels) that distinguish between ions of identical charge but different hydration radii `(Slides 3–12)`. Furthermore, we quantify active transport mechanisms—specifically the $\text{Na}^+/\text{K}^+$ pump consuming up to 70% of brain ATP, the $\text{Ca}^{2+}$ ATPase, and the $\text{Na}^+/\text{Ca}^{2+}$ exchanger—and contrast single-ion equilibrium potentials (calculated via the Nernst equation) with multi-ion resting membrane potentials (calculated via the Goldman–Hodgkin–Katz equation) `(Slides 13–23)`. Finally, we analyze the critical necessity of extracellular potassium regulation via astrocytic spatial buffering and the blood-brain barrier to prevent pathological neuronal depolarization `(Slides 24–26)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Protein Structure and Amino Acid Building Blocks `(Slides 3–5)`
- **Amino Acid Fundamentals**: All 20 canonical amino acids share a common structural backbone composed of (1) a central alpha carbon ($\text{C}_\alpha$), (2) an amino group ($\text{NH}_3^+$), (3) a carboxyl group ($\text{COO}^-$), and (4) a variable side chain ($\text{R}$ group) `(Slide 3)`.
- **R-Group Chemical Interactions**: Interactions among R groups drive unique protein folding, tertiary structures, and complex conformations via hydrophobic clustering and disulfide bonds `(Slide 3)`:
  - *Cysteine*: Capable of forming covalent disulfide bonds.
  - *Valine*: Exhibits a high structural propensity for $\alpha$-helices.
  - *Asparagine*: Exhibits a high structural propensity for $\beta$-sheets.
- **Four Levels of Protein Structure** `(Slide 4)`:
  1. *Primary ($1^\circ$)*: A linear polypeptide chain of amino acids linked together by covalent peptide bonds.
  2. *Secondary ($2^\circ$)*: Local spatial coiling and folding into 3D structural motifs such as $\alpha$-helices and $\beta$-sheets.
  3. *Tertiary ($3^\circ$)*: Further complex 3D folding of a single polypeptide chain into functional globular subunits.
  4. *Quaternary ($4^\circ$)*: Macromolecular assemblies comprising multiple folded protein subunits (e.g., multimeric $\text{K}^+$ ion channels).
- **Ion Channel Membrane Architecture**: Ion channels are suspended directly within the hydrophobic phospholipid bilayer `(Slide 5)`:
  - Hydrophobic R groups face outward toward the lipid core of the membrane.
  - Hydrophilic R groups face inward, lining the aqueous pore and the intracellular/extracellular environments.
  - Typically composed of 4 to 6 protein subunits forming a central aqueous pore.
  - *Selective Permeability*: Dictated strictly by pore diameter and the specific amino acid R-group composition lining the pore walls.
  - *Gating Mechanisms*: Selective opening and closing driven by local intracellular or extracellular environmental changes `(Slides 5–6)`:
    - *Ligand-gated channels*: Open upon direct binding of a specific neurotransmitter.
    - *Voltage-gated channels*: Open when the local membrane potential reaches a specific threshold value.

### Molecular Mechanisms of Ion Selectivity `(Slides 7–11)`
- **The Potassium Selectivity Puzzle**: Potassium channels permit $\text{K}^+$ ions to cross the membrane rapidly while excluding smaller sodium ($\text{Na}^+$) ions `(Slides 7–8)`.
- **Energetics of Hydration Shells**: 
  - Ions in aqueous solution are surrounded by a tight shell of polar water molecules ($H_2O$) `(Slide 8)`.
  - To traverse the narrow selectivity filter of an ion channel, an ion must shed its surrounding water molecules (dehydration), which requires substantial energetic investment `(Slide 8)`.
- **Carbonyl Oxygen Selectivity Filter**:
  - The selectivity filter is lined with rigid backbone carbonyl oxygen atoms whose spatial arrangement precisely matches the ionic radius of a dehydrated $\text{K}^+$ ion `(Slide 8)`.
  - These carbonyl oxygens substitute perfectly for the shed hydration shell, energetically stabilizing the dehydrated $\text{K}^+$ ion `(Slide 8)`.
  - Smaller $\text{Na}^+$ ions are physically too small to bridge the precise distance to the carbonyl oxygens; the resulting stabilization is extremely weak and energetically unfavorable, preventing $\text{Na}^+$ permeation `(Slide 8)`.
- **Historical and Genetic Discovery Methods** `(Slides 9–11)`:
  - *Charybdotoxin (CTX)*: A 37-amino acid neurotoxin isolated from scorpion venom that binds to the external pore of $\text{Ca}^{2+}$-activated potassium channels, physically plugging the pore. Intracellular $\text{K}^+$ accumulation can expel the toxin from an internal binding site `(Slide 9)`.
  - *Shaker Mutant Drosophila*: Ether-anesthetized mutant fruit flies exhibited rapid shaking of legs, wings, and abdomen due to a genetic mutation in the `Shaker` (`Sh`) gene `(Slide 10)`.
  - *Mapping Selectivity*: Using genetic mutations, physiological toxin assays, and X-ray crystallography (e.g., Doyle et al., 1998), researchers localized specific amino acid sequences (highlighted in red) absolutely required for $\text{K}^+$ selectivity `(Slides 10–11)`.

### Active Transport and Ionic Concentration Gradients `(Slides 13–17)`
- **The Sodium-Potassium Pump ($\text{Na}^+/,\text{K}^+$ ATPase)** `(Slide 13)`:
  - Consumes cellular energy by breaking down ATP into ADP to actively transport ions against their electrochemical gradients.
  - Pumps **3 sodium ions ($\text{Na}^+$) out** of the cell and **2 potassium ions ($\text{K}^+$) in** per ATP hydrolyzed.
  - *Metabolic Cost*: Consumes an estimated **70% of the total ATP** utilized by the adult human brain `(Slide 15)`.
- **Consequences of Concentration Gradients** `(Slide 14)`:
  - Establishes a high concentration of $\text{Na}^+$ outside the neuron and a high concentration of $\text{K}^+$ inside the neuron `(Slide 14)`:
    - Opening $\text{K}^+$ channels drives $\text{K}^+$ **out** of the cell via diffusion `(Slide 14)`.
    - Opening $\text{Na}^+$ channels drives $\text{Na}^+$ **into** the cell via diffusion `(Slide 14)`.
- **Calcium Regulation Mechanisms** `(Slide 16)`:
  - *Plasma Membrane $\text{Ca}^{2+}$ ATPase (PMCA)*: Hydrolyzes ATP to extrude $\text{Ca}^{2+}$ out of the neuron. Exhibits high binding affinity, maintaining exceedingly low resting intracellular calcium levels.
  - *Sodium-Calcium Exchanger ($\text{NCX}$)*: Utilizes the stored electrochemical gradient energy of $\text{Na}^+$ flowing *down* its inward gradient to actively extrude $1\text{Ca}^{2+}$ ion out of the cell.

### Biophysical Potentials and Permeability Equations `(Slides 18–23)`
- **Equilibrium Potential ($E_{ion}$)** `(Slides 18–19)`:
  - Defined as the electrical potential difference that exactly balances an ionic concentration gradient.
  - Reached when the electrical force pulling an ion inward exactly counterbalances the chemical force of diffusion pushing it outward (equal and opposite net flux). Calculated via the **Nernst equation** for single ion permeabilities `(Slides 20, 23)`.
- **Resting Membrane Potential ($V_m$)** `(Slides 20–23)`:
  - Unlike equilibrium potentials (which assume single-ion permeability), the resting membrane potential results from simultaneous permeability to **multiple ions**, determined by their relative permeabilities `(Slide 23)`.
  - *Scenario 1 (Equal Permeability)*: If a membrane has equal numbers of open $\text{Na}^+$ and $\text{K}^+$ channels, $V_m$ sits at the exact arithmetic midpoint between $E_K$ and $E_{Na}$ `(Slide 20)`.
  - *Scenario 2 (Asymmetric Permeability)*: In typical neurons, $\text{K}^+$ permeability is approximately **40 times greater** than $\text{Na}^+$ permeability (e.g., 10 open $\text{K}^+$ channels to 1 open $\text{Na}^+$ channel); hence, $V_m$ rests heavily polarized near $E_K$ at approximately **$-65\text{ mV}$** `(Slides 21–22)`.
  - Calculated precisely using the **Goldman–Hodgkin–Katz (GHK) equation** `(Slides 22–23)`.

### Extracellular Potassium Regulation `(Slides 24–26)`
- **Pathophysiological Danger of Extracellular Potassium**:
  - Increasing extracellular potassium concentration ($\text{K}^+_{out}$) depolarizes the neuronal membrane, as predicted by the GHK equation `(Slide 24)`.
  - *Empirical Impact*: Elevating extracellular $\text{K}^+$ from $5\text{ mM}$ to $50\text{ mM}$ (a 10-fold increase) induces a massive **$48\text{ mV}$ depolarization** `(Slide 24)`.
- **Potassium Spatial Buffering** `(Slide 25)`:
  - *Astrocytes* regulate and clear excess extracellular potassium to prevent runaway neuronal hyperexcitability `(Slide 25)`:
    1. Direct uptake of excess $\text{K}^+$ into astrocytes via potassium channels for temporary intracellular accumulation `(Slide 25)`.
    2. Distribution and redistribution of $\text{K}^+$ into distant extracellular regions containing lower baseline potassium concentrations `(Slide 25)`.
  - *Blood-Brain Barrier (BBB)*: Serves as a major structural and physiological defense barrier shielding the central nervous system from systemic fluctuations in blood serum potassium levels `(Slide 25)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Primary Structure ($1^\circ$)** | The linear sequence of amino acids linked together covalently by peptide bonds within a polypeptide chain `(Slide 4)`. |
| **Secondary Structure ($2^\circ$)** | Local spatial coiling and folding patterns of a polypeptide backbone into structural motifs, specifically $\alpha$-helices and $\beta$-sheets `(Slide 4)`. |
| **Tertiary Structure ($3^\circ$)** | The further complex 3D folding and bending of a single polypeptide chain driven by R-group interactions, hydrophobic clustering, and disulfide bonds to form a functional protein subunit `(Slides 3–4)`. |
| **Quaternary Structure ($4^\circ$)** | Macromolecular protein architecture composed of multiple folded polypeptide subunits assembled together (e.g., multimeric $\text{K}^+$ ion channels comprising 4–6 subunits) `(Slides 4–5)`. |
| **Selectivity Filter** | The narrowest structural region of an ion channel pore, lined with rigid carbonyl oxygen atoms that shed and replace the hydration shell of specific target ions (e.g., $\text{K}^+$) while destabilizing smaller ions (e.g., $\text{Na}^+$) `(Slide 8)`. |
| **Charybdotoxin (CTX)** | A 37-amino acid peptide toxin derived from scorpion venom that binds to the external pore of $\text{Ca}^{2+}$-activated potassium channels, physically plugging the channel until expelled by high intracellular potassium `(Slide 9)`. |
| **Sodium-Potassium Pump ($\text{Na}^+/,\text{K}^+$ ATPase)** | An active transport enzyme that hydrolyzes ATP to pump **3 sodium ions out** and **2 potassium ions in** against their electrochemical gradients, consuming up to 70% of brain ATP `(Slides 13, 15)`. |
| **Equilibrium Potential ($E_{ion}$)** | The electrical potential difference across a membrane that exactly balances an ionic concentration gradient for a single permeable ion, calculated via the Nernst equation `(Slides 18–20, 23)`. |
| **Resting Membrane Potential ($V_m$)** | The steady-state electrical potential across the neuronal membrane resulting from simultaneous permeability to multiple ions weighted by their relative permeabilities (predominantly $\text{K}^+$), calculated via the GHK equation `(Slides 20–23)`. |
| **Potassium Spatial Buffering** | The physiological mechanism by which astrocytes take up excess extracellular potassium ions through membrane channels and redistribute them to areas of lower extracellular concentration `(Slide 25)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Neuronal Cell Membrane"] --> B["Passive Transport / Channels"]
    A --> C["Active Transporters / Pumps"]
    
    B -->|"Ligand-Gated Channels"| B1["Opens upon neurotransmitter binding"]
    B -->|"Voltage-Gated Channels"| B2["Opens at specific membrane potential threshold"]
    
    C -->|"Na+/K+ ATPase Pump"| C1["Hydrolyzes ATP: 3 Na+ out, 2 K+ in (70% brain ATP)"]
    C -->|"Plasma Membrane Ca2+ ATPase"| C2["Hydrolyzes ATP: Extrudes Ca2+ with high affinity"]
    C -->|"Sodium-Calcium Exchanger (NCX)"| C3["Uses Na+ inward gradient energy to extrude Ca2+"]

    B1 --> D["Multi-Ion Permeability"]
    B2 --> D
    C1 --> D
    
    D -->|"Goldman-Hodgkin-Katz Equation"| E["Resting Membrane Potential (~ -65 mV)"]
    E --> F["Extracellular Potassium Regulation"]
    F -->|"Astrocytic Spatial Buffering"| F1["K+ uptake and redistribution"]
    F -->|"Blood-Brain Barrier"| F2["Shields brain from serum K+ fluctuations"]
```

---

## 4. Quantitative & Statistical Formalism

- **The Goldman–Hodgkin–Katz (GHK) Equation** (General Form at Body Temperature, $37^\circ\text{C}$):
  $$V_m = 61.54\text{ mV} \log_{10} \left( \frac{P_{\text{K}}[\text{K}^+]_{\text{out}} + P_{\text{Na}}[\text{Na}^+]_{\text{out}} + P_{\text{Cl}}[\text{Cl}^-]_{\text{in}}}{P_{\text{K}}[\text{K}^+]_{\text{in}} + P_{\text{Na}}[\text{Na}^+]_{\text{in}} + P_{\text{Cl}}[\text{Cl}^-]_{\text{out}}} \right)$$
  *(Note: Chloride terms invert inside/outside ratios due to negative valence).*

- **GHK Calculation Example for Normal Neuronal Parameters** `(Slide 22)`:
  - Permeability ratio: $P_{\text{K}} : P_{\text{Na}} = 40 : 1$
  - Intracellular sodium: $[\text{Na}^+]_{\text{in}} = 15\text{ mM}$
  - Extracellular serum sodium: $[\text{Na}^+]_{\text{out}} = 150\text{ mM}$
  - Intracellular potassium: $[\text{K}^+]_{\text{in}} = 100\text{ mM}$
  - Extracellular serum potassium: $[\text{K}^+]_{\text{out}} = 5\text{ mM}$

  $$\begin{aligned}
  V_m &= 61.54\text{ mV} \log_{10} \left( \frac{(40 \times 5) + (1 \times 150)}{(40 \times 100) + (1 \times 15)} \right) \\
  V_m &= 61.54\text{ mV} \log_{10} \left( \frac{200 + 150}{4000 + 15} \right) \\
  V_m &= 61.54\text{ mV} \log_{10} \left( \frac{350}{4015} \right) \\
  V_m &= -65\text{ mV}
  \end{aligned}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Ion Selectivity Mechanics
> Why is a potassium channel able to selectively conduct $\text{K}^+$ ions while excluding smaller $\text{Na}^+$ ions, despite sodium having a smaller ionic radius?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Selectivity depends on the energetic mechanics of stabilizing **dehydrated** ions, not bare size alone `(Slide 8)`. When entering the narrow selectivity filter, ions must shed their surrounding hydration shell of water molecules `(Slide 8)`. The selectivity filter is lined with rigid carbonyl oxygen atoms spaced at a precise distance that fits a dehydrated $\text{K}^+$ ion perfectly, replacing its water interactions and providing favorable energetic stabilization `(Slide 8)`. Because a $\text{Na}^+$ ion is smaller, it cannot bridge the distance to the carbonyl oxygens effectively; the resulting electrostatic stabilization is extremely weak and energetically unfavorable, preventing $\text{Na}^+$ permeation `(Slide 8)`.

---

> [!question] Drill 2: Active Transport Energetics
> What are the exact stoichiometric transport ratios and metabolic impacts of the sodium-potassium pump ($\text{Na}^+/,\text{K}^+$ ATPase)?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The $\text{Na}^+/,\text{K}^+$ ATPase hydrolyzes one molecule of ATP to actively transport **3 sodium ions ($\text{Na}^+$) out** of the neuron and **2 potassium ions ($\text{K}^+$) in** against their respective electrochemical concentration gradients `(Slide 13)`. This active transport process is extraordinarily energy-intensive, consuming an estimated **70% of the total ATP utilized by the brain**, underscoring the critical biological importance of maintaining resting ionic concentration gradients `(Slide 15)`.

---

> [!question] Drill 3: Biophysical Potentials
> What is the fundamental biophysical distinction between an ion's equilibrium potential ($E_{ion}$) and the resting membrane potential ($V_m$) of a neuron?
>
> > [!faq]- Click to reveal solution
> > **Answer:** An **equilibrium potential ($E_{ion}$)** represents the electrical potential difference that exactly balances an ionic concentration gradient for a **single** permeable ion species, calculated using the Nernst equation `(Slide 18, 23)`. In contrast, the **resting membrane potential ($V_m$)** results from simultaneous permeability to **multiple** different ion species (e.g., both $\text{K}^+$ and $\text{Na}^+$), and its value is determined by their relative permeabilities as calculated by the Goldman–Hodgkin–Katz equation `(Slides 20–23)`.

---

> [!question] Drill 4: Extracellular Potassium Regulation
> If a patient experiences a pathological increase in blood serum potassium levels causing extracellular $\text{K}^+$ to jump from $5\text{ mM}$ to $50\text{ mM}$, what is the immediate biophysical consequence on neuronal membranes, and how does the brain normally protect against this?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Increasing extracellular potassium concentration from $5\text{ mM}$ to $50\text{ mM}$ (a 10-fold increase) causes a massive **$48\text{ mV}$ depolarization** of neuronal membrane potential, loss of resting charge difference, and pathological hyperexcitability `(Slide 24)`. To defend against this, the brain utilizes two major protective systems: (1) **Astrocytic spatial buffering**, where astrocytes take up excess $\text{K}^+$ via membrane channels and temporarily accumulate or redistribute it to areas with lower $\text{K}^+$ concentration, and (2) the **blood-brain barrier (BBB)**, which acts as a primary defense against systemic increases in serum potassium `(Slide 25)`.

---
*Study Guide compiled strictly from source decks: `COGS 107A — Lecture 05` (`107A_Lecture5_Cell_Membrane_2.pdf`, 27 pages).*