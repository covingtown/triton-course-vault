# COGS 107A — Lecture 04: Cell Membrane

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture explores the biophysical and chemical foundations of the neuronal cell membrane, tracing how structural properties create an excitable barrier capable of maintaining concentration gradients and generating electrical potentials. We examine molecular composition (phospholipid bilayers, polar heads, and nonpolar tails), electrochemical principles (diffusion, electrical potential difference, current, conductance, resistance, and Ohm’s Law), equilibrium mechanics ($E_{\text{ion}}$), ionic driving forces ($V_m - E_{\text{ion}}$), membrane capacitance, and quantitative formalisms via the Nernst Equation. Grounded strictly in *Neuroscience (4th Edition, Bear, Connors, Paradiso)* and historical context (Galvani, 1791), this guide archives essential domain knowledge for active-recall mastery `(Slides 1–26)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Historical Foundations & Axonal Conduction
- **Historical Context:** Luigi Galvani’s 1791 treatise (*De Viribus Electricitatis in Motu Musculari*) established that animal tissues generate and respond to electrical forces `(Slides 1–2)`:
  - The brain conducts information over long distances using electrical signals that sweep along the axon `(Slides 2)`:
- **Simplified Chemical Composition:** Intracellular and extracellular fluids contain polar molecules (e.g., water, exhibiting unequal sharing of electrons and creating a dipole) and nonpolar molecules (e.g., carbon dioxide, exhibiting equal sharing of electrons) `(Slides 3)`:

### Phospholipid Bilayer Structure & Biophysical Barrier
- **Molecular Architecture of the Neuronal Membrane:**
  - **Polar Head:** Hydrophilic, interacting with aqueous intracellular and extracellular environments `(Slides 4–5)`:
  - **Nonpolar Tail:** Lipophilic hydrocarbon chains that face inward, creating an oil-like hydrophobic core `(Slides 4–5)`:
  - **Phospholipids:** Construct a lipid bilayer sheet that is two molecules thick `(Slides 4–6)`:
- **Barrier Function:** The hydrophobic core forms an impermeable barrier to water-soluble ions (such as $\text{Na}^+$, $\text{K}^+$, $\text{Ca}^{2+}$, $\text{Cl}^-$) `(Slides 6–8)`:
  - Ions cannot pass through the nonpolar tails without specialized transmembrane proteins (ion channels) inserted into the membrane `(Slides 7–8)`:

### Chemical Concentration Gradients & Diffusion
- **Diffusion Dynamics:** The temperature-dependent net movement of molecules from regions of high concentration to regions of low concentration, resulting in a more even distribution `(Slides 7)`:
- **Role of Ion Channels:** When ion channels are inserted or opened, ions flow down their concentration gradients until equal concentrations are achieved on both sides of the membrane `(Slides 7)`:

### Electrochemical Principles: Voltage, Current, Conductance, and Ohm's Law
- **Electrical Potential Difference (Voltage, $V$):** The difference in electric potential energy between two points per unit charge `(Slides 9)`:
  - Analogy: Like a battery (e.g., $9\text{ Volts}$) creating a height difference in a gravitational field where greater height equates to higher potential energy `(Slides 9)`:
- **Electrical Current ($I$):** The rate of movement of electrical charge, measured in Amperes `(Slides 11–12)`:
  - Current is conventionally positive in the direction of positive charge movement `(Slides 11)`:
  - Inserting an ion channel allows positive ions (e.g., $\text{Na}^+$) to flow across the membrane, establishing an electrical current `(Slides 11–12)`:
- **Ohm's Law:** 
  $$\text{I} = \text{g}V$$
  where $I$ = current, $g$ = conductance, and $V$ = potential difference (voltage) `(Slides 11–13)`:
- **Electrical Conductance ($g$) & Resistance ($R$):**
  - **Conductance ($g$):** The relative ability of an electrical charge to migrate from one point to another, measured in siemens (S); increasing the number of open ion channels increases conductance `(Slides 13)`:
  - **Resistance ($R$):** The relative inability of an electrical charge to migrate from one point to another, measured in ohms ($\Omega$). Resistance is the exact inverse of conductance: 
    $$R = \frac{1}{g}$$
    `(Slides 13)`:

### Membrane Potential Measurement & Equilibrium Potential ($E_{\text{ion}}$)
- **Experimental Measurement:** Resting membrane potential is measured by placing a microelectrode inside the neuron and a reference ground outside the neuron `(Slides 14)`:
- **Equilibrium Potential ($E_{\text{ion}}$):** The electrical potential difference that exactly balances an ionic concentration gradient `(Slides 15–16)`:
  - **Potassium ($\text{K}^+$) Example:** Inserting potassium channels causes $\text{K}^+$ to move down its concentration gradient; equilibrium results when the electrical force pulling $\text{K}^+$ ions *inside* exactly counterbalances the diffusional force pushing them *out* (equal and opposite) `(Slides 15)`:
  - **Sodium ($\text{Na}^+$) Example:** Inserting sodium channels causes $\text{Na}^+$ to move; equilibrium results when the electrical force pulling $\text{Na}^+$ ions *outside* exactly counterbalances the diffusional force pushing them *in* (equal and opposite) `(Slides 16)`:
- **Macro-Scale Conservation:** Overall bulk ionic concentrations do not change significantly, even when equilibrium is reached, because net charge transfer affects only an infinitesimally thin shell of ions adjacent to the membrane surfaces `(Slides 19–20)`:
  - **Capacitor Analogy:** Because the net difference in electrical charge is restricted to the inner and outer surfaces of the membrane, the lipid bilayer acts like a capacitor that stores electrical energy `(Slides 19)`:

### Ionic Driving Force & The Nernst Equation
- **Ionic Driving Force:** The difference between the real membrane potential ($V_m$) and the equilibrium potential ($E_{\text{ion}}$) `(Slides 18)`:
  - The rate at which ions are driven across the membrane is directly proportional to this difference: $(V_m - E_{\text{ion}})$ `(Slides 18)`:
  - If the membrane potential is close to the equilibrium potential, net ionic flow is reduced `(Slides 18)`:
- **The Nernst Equation (Quantitative Formalism):** Calculates the exact equilibrium potential for an ion given its transmembrane concentration ratio `(Slides 21, 25)`:
  $$E_{\text{ion}} = \frac{RT}{zF} \ln\left(\frac{[\text{ion}]_{\text{outside}}}{[\text{ion}]_{\text{inside}}}\right) = 2.303 \frac{RT}{zF} \log_{10}\left(\frac{[\text{ion}]_{\text{outside}}}{[\text{ion}]_{\text{inside}}}\right)$$
- **Potassium Nernst Calculation (at Body Temperature $37^\circ\text{C}$):**
  - Intracellular $[\text{K}^+] = 120\text{ mEq/L}$; Extracellular $[\text{K}^+] = 5\text{ mEq/L}$ `(Slides 21)`:
  - $E_{\text{K}} = 61.54\text{ mV} \times \log_{10}\left(\frac{5}{120}\right) = -84\text{ mV}$ `(Slides 21)`:
- **Sodium Nernst Calculation (at Body Temperature $37^\circ\text{C}$):**
  - Intracellular $[\text{Na}^+] = 12\text{ mEq/L}$; Extracellular $[\text{Na}^+] = 140\text{ mEq/L}$ `(Slides 25)`:
  - $E_{\text{Na}} = 61.54\text{ mV} \times \log_{10}\left(\frac{140}{12}\right) = +66\text{ mV}$ `(Slides 25)`:

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Phospholipid Bilayer** | A two-molecule-thick sheet of phospholipids featuring hydrophilic polar heads and lipophilic nonpolar tails that acts as a structural hydrophobic barrier to water-soluble ions `(Slides 4–6)` |
| **Diffusion** | The temperature-dependent net movement of molecules from regions of high concentration to regions of low concentration, driven by thermal kinetic energy until uniform distribution is reached `(Slides 7)` |
| **Electrical Potential ($V$)** | The difference in electric potential energy between two points per unit charge, measured in Volts, representing the stored electrochemical driving force across the membrane `(Slides 9)` |
| **Electrical Current ($I$)** | The rate of movement of electrical charge across the membrane, measured in Amperes, flowing in the direction of net positive charge migration when ion channels are open `(Slides 11–12)` |
| **Electrical Conductance ($g$)** | The relative ability of an electrical charge to migrate through open ion channels, measured in siemens (S); directly proportional to the number of open channels `(Slides 13)` |
| **Electrical Resistance ($R$)** | The relative inability of an electrical charge to migrate across a medium, measured in ohms ($\Omega$), defined mathematically as the inverse of conductance ($R = 1/g$) `(Slides 13)` |
| **Equilibrium Potential ($E_{\text{ion}}$)** | The specific electrical potential difference across the membrane that exactly balances an ionic concentration gradient, resulting in zero net flux `(Slides 15–16)` |
| **Ionic Driving Force** | The quantitative difference between the actual membrane potential ($V_m$) and the ion's equilibrium potential ($E_{\text{ion}}$), determining the rate and direction of net ion flux through open channels `(Slides 18)` |
| **Membrane Capacitance** | The biophysical property of the lipid bilayer allowing it to store electrical charge, resulting from charge separation restricted to the immediate inner and outer membrane surfaces `(Slides 19)` |
| **The Nernst Equation** | A thermodynamic formula calculating the equilibrium potential of an ion based on the transmembrane concentration ratio, temperature, ionic charge, and fundamental physical constants `(Slides 21, 25)` |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Extracellular Fluid (High Na+, Low K+)"] --> B["Phospholipid Bilayer Barrier"]
    C["Intracellular Fluid (Low Na+, High K+)"] --> B
    B -->|"Hydrophobic Core"| D["Water-Soluble Ions Blocked"]
    
    E["Insertion of Ion Channels"] --> F["Conductance (g) Increases"]
    F --> G["Ohm's Law: I = gV"]
    
    H["Concentration Gradient (Diffusion)"] --> I["Net Ionic Movement"]
    J["Electrical Potential Gradient"] --> I
    
    I --> K["Dynamic Equilibrium: Inward Force = Outward Force"]
    K --> L["Equilibrium Potential (Eion reached)"]
    
    M["Nernst Equation Calculation"] -->|"Calculates E_K (-84 mV) & E_Na (+66 mV)"| L
```

---

## 4. Quantitative & Statistical Formalism

- **Ohm's Law in Neurophysiology:**
  $$\text{I} = \text{g}V \quad \text{or} \quad \text{I}_{\text{ion}} = \text{g}_{\text{ion}}(V_m - E_{\text{ion}})$$
- **Relationship Between Resistance and Conductance:**
  $$R = \frac{1}{\text{g}}$$
- **The Nernst Equation:**
  $$E_{\text{ion}} = \frac{RT}{zF} \ln\left(\frac{[\text{ion}]_{\text{outside}}}{[\text{ion}]_{\text{inside}}}\right)$$
- **Nernst Equation Simplified at Body Temperature ($T = 37^\circ\text{C}$):**
  $$E_{\text{ion}} = \frac{61.54}{z} \log_{10}\left(\frac{[\text{ion}]_{\text{outside}}}{[\text{ion}]_{\text{inside}}}\right)$$
  - For monovalent cations like $\text{K}^+$ and $\text{Na}^$ ($z = +1$):
    $$E_{\text{ion}} = 61.54\text{ mV} \times \log_{10}\left(\frac{[\text{ion}]_{\text{outside}}}{[\text{ion}]_{\text{inside}}}\right)$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Biophysical Properties of the Lipid Bilayer
> Why are water-soluble ions unable to freely cross the unassisted phospholipid bilayer of a neuronal cell membrane?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The phospholipid bilayer is constructed with hydrophilic polar heads facing the aqueous extracellular and intracellular fluids and hydrophobic nonpolar hydrocarbon tails forming the core of the membrane `(Slides 4–6)`. Water-soluble ions are surrounded by hydration shells of polar water molecules and cannot traverse the greasy, lipophilic nonpolar core without specialized transmembrane ion channels `(Slides 6–8)`.

> [!question] Drill 2: Ohm's Law and Channel Conductance
> If a population of potassium channels suddenly opens in a neuronal membrane, what immediate effect does this have on membrane conductance ($g$) and current ($I$), assuming a constant voltage difference?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Opening potassium channels increases electrical conductance ($g$), because conductance is defined as the relative ability of charge to migrate and is directly proportional to the number of open channels `(Slides 13)`. According to Ohm's Law ($\text{I} = \text{g}V$), an increase in conductance ($g$) at a constant potential difference ($V$) results in a proportional increase in ionic current ($I$) `(Slides 11–13)`.

> [!question] Drill 3: Equilibrium Potential Mechanics
> Define the state of a cell membrane when it reaches the potassium equilibrium potential ($E_{\text{K}}$). What two opposing forces are balanced?
>
> > [!faq]- Click to reveal solution
> > **Answer:** At the potassium equilibrium potential ($E_{\text{K}} = -84\text{ mV}$), the net flux of potassium ions is zero because the diffusional force driving $\text{K}^+$ out of the cell (down its concentration gradient) is exactly counterbalanced and opposed by the electrical force pulling $\text{K}^+$ back inside the cell (due to the negative interior potential) `(Slides 15, 21)`.

> [!question] Drill 4: Nernst Equation Calculations
> Given that intracellular potassium concentration is $120\text{ mEq/L}$ and extracellular concentration is $5\text{ mEq/L}$, what is the approximate calculated equilibrium potential for potassium at body temperature, and what formula is utilized?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The equilibrium potential is calculated using the Nernst Equation ($E_{\text{ion}} = 61.54\text{ mV} \times \log_{10}([\text{ion}]_{\text{outside}} / [\text{ion}]_{\text{inside}})$) `(Slides 21)`. Substituting the values:
> > $$E_{\text{K}} = 61.54\text{ mV} \times \log_{10}\left(\frac{5}{120}\right) = -84\text{ mV}$$
> > `(Slides 21)`.