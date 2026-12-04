# COGS 14A — Lecture 11: More Measures & Ethics in Research

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture bridges advanced cognitive neuroscience recording methodologies with the historical, ethical, and regulatory foundations of human-subjects research. Methodologically, the lecture details how physiological and neuroimaging techniques—ranging from electrophysiological recordings (EEG, MEG) and structural/functional neuroimaging (CT, PET, MRI, fMRI, DTI) to neuromodulation (TMS)—map cognitive processes onto neural substrates, balancing temporal and spatial resolution trade-offs. Ethically, the lecture examines catastrophic historical violations (Tuskegee, HeLa, MKUltra, Milgram, Stanford Prison) that catalyzed the establishment of modern ethical codes (Nuremberg Code, Declaration of Helsinki) and institutional protections.
> *(Slides 1–35)*

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Experimental Research Methods and Recording Techniques Overview
* **Experimental vs. Field Methods:** 
  * Experimental research methods and related recording techniques rely on the direct manipulation of the independent variable by the experimenter `(Slides 5)`.
  * Field studies typically do not manipulate independent variables directly; they are often used purely descriptively `(Slides 5)`. While field studies may suggest causal relationships, establishing causality usually requires a follow-up experimental study `(Slides 5)`.
* **Core Methodological Questions:** Every empirical investigation requires defining the unit of analysis, the specific questions being asked, and how the answer is quantified `(Slides 5)`.
* **Method Selection Criteria:** The choice of cognitive neuroscience method depends on the temporal and spatial resolution requirements of the research question, as well as financial resources (`$`) `(Slides 22–23)`.

### Electrophysiological and Magnetophysiological Techniques
* **Electroencephalography (EEG):**
  * **Biophysical Mechanism:** Records electrical activity (fields) at the scalp occurring as a result of ionic currents within similarly oriented neurons in the brain `(Slides 6)`.
  * **Theoretical Assumption:** Post-synaptic potentials (Excitatory Post-Synaptic Potentials [EPSPs] and Inhibitory Post-Synaptic Potentials [IPSPs]) serve as appropriate measures of internal cognitive states `(Slides 6)`.
  * **Clinical and Research Utility:** Used clinically for epilepsy and basic neurological functions, alongside wide-spread cognitive research uses across tasks, ages, and populations `(Slides 6–7)`.
  * **Advantages:** Fantastic temporal resolution (milliseconds) of actual brain activity, rich data sets, non-invasive, and safe `(Slides 7)`.
  * **Disadvantages:** Very poor spatial resolution due to the "inverse problem" (an infinite number of neural source configurations can produce the exact same electrical field recorded at the scalp), strict control requirements (minimal movement), and poor ecological validity due to lab constraints `(Slides 7)`.
* **Magnetoencephalography (MEG):**
  * **Biophysical Mechanism:** Detects extremely small magnetic fields produced by the synchronized activity of neurons in the brain, requiring a strongly shielded room `(Slides 8)`.
  * **Advantages:** Excellent temporal resolution and better spatial resolution than EEG; non-invasive and safe `(Slides 9)`.
  * **Disadvantages:** Restricted task utility (primarily sensory and decision studies), poor ecological validity due to confinement in a shielded chamber, and extreme financial expense (only ~30 centers in the United States) `(Slides 9)`.

### Structural and Functional Neuroimaging Techniques
* **Computed Tomography (CT):**
  * **Biophysical Mechanism:** Utilizes multiple X-ray images to reconstruct a 3-dimensional image of a living brain `(Slides 10)`.
  * **Clinical vs. Research Utility:** Primarily used as a diagnostic, descriptive tool to highlight structural damage (e.g., tumors or hemorrhages) in brain tissue; rarely used for pure cognitive research `(Slides 10)`.
  * **Safety:** Mildly invasive (involves ionizing radiation/potentially damaging to the patient) `(Slides 10)`. Sometimes combined with PET to provide static structural images `(Slides 10)`.
* **Positron Emission Tomography (PET):**
  * **Biophysical Mechanism:** The first technology to provide a 3-dimensional image of a functional brain process `(Slides 11)`. A positron-emitting tracer (radiopharmaceutical) is injected into the bloodstream, where metabolically active brain regions take up more of the tracer `(Slides 11)`.
  * **Theoretical Assumption:** Metabolic activity is a valid proxy for cognitive activity `(Slides 11)`.
  * **Utility:** Heavily used in clinical research (e.g., drug studies) and patient diagnostics (e.g., cancer monitoring) `(Slides 12)`.
  * **Advantages:** Tracks brain function and metabolic processes (including specific drug/molecule uptake) with reasonable spatial resolution `(Slides 12)`.
  * **Disadvantages:** Poor temporal resolution, mildly invasive (radiological exposure), poor ecological validity, and expensive to maintain `(Slides 12)`.
* **functional Magnetic Resonance Imaging (fMRI):**
  * **Biophysical Mechanism:** Tracks blood flow within the brain using the Blood Oxygenation Level Dependent (BOLD) signal `(Slides 13)`. Neural activity triggers increased blood flow to replenish glucose and oxygen consumed `(Slides 13)`. Large magnets align brain protons, and brief radio pulses alter their orientation; protons in different tissues (brain, bone, blood) return to baseline at different rates `(Slides 13)`. Deoxygenated hemoglobin (consumed) is more magnetic than oxygenated hemoglobin `(Slides 13)`.
  * **Theoretical Assumption:** Blood flow is a reliable proxy for cognitive activity `(Slides 13)`.
  * **Advantages:** Excellent spatial resolution (approximately $3 \times 3 \times 3\text{ mm}$ voxels), considered safe and non-invasive `(Slides 14)`.
  * **Disadvantages:** Poor temporal resolution (seconds delay in the hemodynamic response), noisy and confined environment reducing ecological validity, questions regarding statistical reliability/objectivity, and high financial cost `(Slides 14)`.
* **Magnetic Resonance Imaging (MRI) & Diffusion Tensor Imaging (DTI):**
  * **Structural MRI:** Tracks grey matter structure `(Slides 15)`.
  * **Diffusion Tensor Imaging (DTI):** Tracks the diffusion of water in brain tissue to image white matter (myelin sheaths covering axons), producing a whole-brain connectivity map `(Slides 15)`.
  * **Utility:** Highly useful for identifying growth patterns, lesions, and cerebral atrophy `(Slides 15)`.

### Neuromodulation and Causal Brain Intervention
* **Transcranial Magnetic Stimulation (TMS):**
  * **Biophysical Mechanism:** Induces an electrical current in the neurons of the cortex via magnetic pulses applied through the scalp `(Slides 24)`.
  * **Functional Utility:** Can stimulate cortical activity or induce temporary inactivation, known as a "virtual lesion" `(Slides 24)`.
  * **Causal Inference:** Crucial for determining whether a specific brain area is *causally necessary* for a behavioral function (unlike correlational neuroimaging) `(Slides 24)`.
  * **Classification:** Considered an **independent variable** manipulation rather than a dependent recording measure `(Slides 24)`.
  * **Safety:** Generally considered non-invasive, though minor seizure risks exist depending on the stimulation protocol `(Slides 24)`.

---

### Historical Ethics Violations and Regulatory Foundations
* **Tuskegee Syphilis Experiment (1932–1972):**
  * **Scope:** Longitudinal study of ~600 poor African American sharecroppers (399 with latent syphilis) conducted by the U.S. Public Health Service `(Slides 26)`.
  * **Ethical Breach:** Participants were deceived and denied treatment even after penicillin became the standardized cure (1945–1947) to observe the natural disease progression `(Slides 26)`.
  * **Societal Impact:** Terminated in 1972 after a whistleblower leaked details; severely damaged trust in medical research and contributed to lower rates of medical care seeking among African Americans `(Slides 26, 29)`.
* **Henrietta Lacks and HeLa Cells (1951):**
  * **Scope:** Cervical cancer tumor cells were biopsied at Johns Hopkins Hospital without her knowledge or permission `(Slides 27)`.
  * **Ethical Breach:** Researcher George Otto Gey discovered the cells could multiply indefinitely (immortalized cell line), used globally for decades (polio vaccine, cancer research) without family consent until disclosures and agreements in 2013 `(Slides 27)`.
* **Project MKUltra (1950s–1973):**
  * **Scope:** CIA-sponsored clandestine human behavior modification research involving surreptitious administration of drugs (e.g., LSD) and behavioral control techniques at 44 universities, 3 prisons, and 12 hospitals without subject consent `(Slides 28)`.
  * **Societal Impact:** Fueled public fears of mind control and resistance to public health initiatives (e.g., water fluoridation, vaccines) `(Slides 29)`.
* **Milgram Obedience Experiments (1963):**
  * **Scope:** Investigated willingness to obey authority figures by instructing participants ("teachers") to administer escalating electric shocks (up to 450V) to confederates ("learners") for memory errors `(Slides 31)`.
  * **Ethical Concerns:** Heavy reliance on deception and severe psychological stress placed on participants (25 of 40 complied to the maximum shock) `(Slides 31)`.
* **Stanford Prison Experiment (1971):**
  * **Scope:** Simulated prison environment assessing whether situational roles drive behavior; 21 healthy male college students were randomly assigned as guards or prisoners `(Slides 33)`.
  * **Ethical Breach:** Rapid escalation of sadistic guard behavior and severe psychological trauma (five participants released early for extreme emotional depression, rage, and anxiety); terminated after 6 days instead of 14 `(Slides 33)`.
* **Early Ethical Guidelines & Regulatory Frameworks:**
  * **Nuremberg Code (1947):** Established 10 foundational principles for human subjects research in response to Nazi atrocities, centering on informed consent, absence of coercion, and societal benefit `(Slides 30)`.
  * **Declaration of Helsinki (1964):** Refined Nuremberg principles and serves as the international ethical baseline for human subjects treatment in Europe and the United States `(Slides 30)`.
  * **Institutional Mandate:** Institutions must actively protect the welfare, rights, and interests of research participants `(Slides 29)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Electroencephalography (EEG)** | Electrophysiological recording method measuring electrical potential fields at the scalp generated by post-synaptic potentials (EPSPs and IPSPs) of pyramidal neurons, providing millisecond temporal resolution but poor spatial localization due to the inverse problem. |
| **Magnetoencephalography (MEG)** | Neuroimaging method detecting tiny magnetic fields produced by synchronized neural firing, conducted in magnetically shielded rooms to yield high temporal and moderate spatial resolution for sensory/decision paradigms. |
| **Computed Tomography (CT)** | Mildly invasive structural diagnostic tool utilizing multiple X-ray attenuation profiles to reconstruct 3D anatomical images, primarily applied clinically to detect gross structural pathology such as tumors and hemorrhages. |
| **Positron Emission Tomography (PET)** | Functional neuroimaging technique involving the systemic injection of positron-emitting radiotracers, relying on the empirical assumption that regional metabolic uptake indexes local cognitive and biochemical activity. |
| **functional Magnetic Resonance Imaging (fMRI)** | Functional neuroimaging method tracking regional cerebral blood flow via the Blood Oxygenation Level Dependent (BOLD) signal, leveraging differential magnetic properties of oxygenated versus deoxygenated hemoglobin across high-resolution voxels ($3 \times 3 \times 3\text{ mm}$). |
| **Diffusion Tensor Imaging (DTI)** | MRI-based structural imaging modality measuring directional water diffusion constraints to map white matter fiber tracts and neural connectivity networks. |
| **Transcranial Magnetic Stimulation (TMS)** | Neuromodulation technique applying dynamic magnetic fields to the scalp to induce localized cortical currents, serving as an independent variable to establish causal necessity via temporary "virtual lesions." |
| **Inverse Problem** | The mathematical impossibility of uniquely determining the exact intracranial neural generators from surface electrical potentials (EEG) without additional physiological constraints. |
| **Nuremberg Code (1947)** | The first international code of research ethics, establishing 10 mandates prioritizing voluntary informed consent, risk-benefit ratios, and freedom from coercion following WWII war crimes. |
| **Declaration of Helsinki (1964)** | Comprehensive set of ethical principles developed by the World Medical Association providing the foundational framework for human subject protections in clinical and behavioral research. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Cognitive Neuroscience Research Question"] --> B{"Required Resolution Domain"}
    B -->|"High Temporal Resolution (Milliseconds)"| C["Electrophysiological Methods"]
    B -->|"High Spatial Resolution (Millimeters)"| D["Neuroimaging Methods"]
    B -->|"Causal Necessity / Interventive"| E["Transcranial Magnetic Stimulation (TMS)"]
    
    C --> C1["EEG: Scalp Potential Fields<br>(Inverse Problem Limitation)"]
    C --> C2["MEG: Magnetic Field Detection<br>(Shielded Room Required)"]
    
    D --> D1["fMRI: BOLD Signal / Hemodynamic Proxy"]
    D --> D2["PET: Radiotracer Metabolic Uptake"]
    D --> D3["DTI: White Matter Water Diffusion"]
    D --> D4["CT: X-Ray Structural Pathology"]
    
    E -->|"Independent Variable Manipulation"| E1["Cortical Stimulation or Temporary Virtual Lesions"]
```

---

## 4. Quantitative & Statistical Formalism
*(Note: While Lecture 11 focuses heavily on methodological biophysics, research design frameworks, and historical ethics rather than formal statistical proofs, the structural resolution of imaging modalities can be formally conceptualized by voxel dimensions.)*

* **Spatial Resolution Formalism (Voxel Volume):**
  $$\text{Voxel Volume} = \Delta x \times \Delta y \times \Delta z$$
  * For standard high-resolution fMRI acquisition, spatial voxels are parameterized as:
    $$\Delta x = 3\text{ mm}, \quad \Delta y = 3\text{ mm}, \quad \Delta z = 3\text{ mm} \implies \text{Volume} = 27\text{ mm}^3 \quad \text{(Slides 14)}$$

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Neuroimaging Methodology Selection
> You are designing a study to investigate which cortical regions are activated when human participants attend to rapidly flickering visual stimuli presented within milliseconds. Which recording methodology is best suited to capture these rapid neural dynamics, and what is its primary technical limitation?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** **Electroencephalography (EEG)** (or Magnetoencephalography [MEG]) is best suited due to its **fantastic temporal resolution (milliseconds)** `(Slides 7)`. However, its primary technical limitation is **poor spatial resolution** caused by the **inverse problem** (an infinite number of intracranial source configurations can produce the exact same electrical field recorded at the scalp) `(Slides 7)`.

---

> [!question] Drill 2: Correlational Neuroimaging vs. Causal Interventions
> A researcher observes via fMRI that the dorsolateral prefrontal cortex (dlPFC) shows significant BOLD signal increases during a working memory task. The researcher concludes that the dlPFC is *necessary* for working memory execution. What methodological flaw exists in this conclusion, and what technique should be used to establish true causal necessity?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** The primary flaw is that correlational neuroimaging (such as fMRI measuring BOLD blood flow proxies) demonstrates *correlation* rather than *causation* `(Slides 13, 24)`. To establish causal necessity, the researcher must use **Transcranial Magnetic Stimulation (TMS)** as an independent variable to induce a temporary "virtual lesion" and observe whether behavioral task performance is impaired `(Slides 24)`.

---

> [!question] Drill 3: Historical Ethics and Regulatory Evolution
> Following the revelation of historical atrocities such as the Tuskegee syphilis experiment and Project MKUltra, what international codes were established to govern human subjects research, and what are their primary pillars?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** The primary foundational frameworks established are the **Nuremberg Code (1947)** and the **Declaration of Helsinki (1964)** `(Slides 30)`. Their core pillars mandate **voluntary informed consent**, the **absence of coercion**, a favorable risk-benefit ratio ensuring **benefit to society**, and rigorous institutional protection of human participant welfare `(Slides 29, 30)`.