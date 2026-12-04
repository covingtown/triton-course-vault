# COGS 13 — Lecture 14: Computational Ethology and Embodied AI

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture explores the intersection of computational ethology, computer vision, deep learning, and neuro-mechanics. Traditional animal tracking relied on extracting coarse geometric metrics like centroids and orientations, which fail to capture intricate behavioral phenotypes such as gait anomalies, grooming, or wing extensions. Modern computational ethology leverages deep convolutional neural networks (CNNs) for markerless 2D and 3D pose estimation (via LEAP and SLEAP), supervised and unsupervised behavior segmentation (mapping postural dynamics through spectrograms, continuous wavelet transforms, and t-SNE embedding), and physics-based neuromechanical emulation (MIMIC-MJX, musculoskeletal modeling, and biologically feasible Leaky Integrate-and-Fire spiking circuits). These computational pipelines bridge the explanatory gap between neural activity, spinal cord dynamics, muscle activation, and observable body movement.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Foundations of Behavior through Neuroscience
- **The Neuro-Behavioral Loop**: Behavior is conceptualized through the lens of neuroscience as a causal chain: Brain $\rightarrow$ Spinal cord $\rightarrow$ Muscles $\rightarrow$ Body movement `(Slides 2–3)`
- **Limitations of Classical Tracking**: Traditional video tracking extracts only basic metrics (centroid and orientation), resulting in an incomplete description of behavior because it misses fine-grained kinematics like gait, foreleg movement, and wing extensions `(Slide 6)`
- **Pose Estimation Paradigm**: Replaces or supplements classical tracking by extracting the precise spatial coordinates of all body parts across video frames `(Slide 6)`
- **Core Applications of Pose Estimation**:
  - *Quantified Ethology*: Studying normal and social animal behaviors (walking, running, jumping, grooming, social interaction) `(Slide 7)`
  - *Clinical Phenotyping*: 24/7 monitoring to identify early disease predictors for conditions such as ALS, Alzheimer's, cancer, and aging `(Slide 7)`
  - *Aerospace/Spaceflight Research*: Assessing how zero-gravity spaceflight affects motor behavior for long-term space travel (NASA collaboration) `(Slide 7)`
  - *Biomechanical Modeling*: Constraining musculoskeletal models to understand how the brain controls the body using motion capture data `(Slide 7)`
  - *Plant Biology*: Tracking plant root growth dynamics to engineer environmentally friendly plants `(Slide 7)`

### Deep Learning for Single-Animal Pose Estimation: LEAP
- **Architectural Lineage**: Built upon human fully convolutional pose estimation frameworks developed by Wei et al. (2016) and Newell et al. (2016) `(Slide 8)`
- **LEAP Pipeline**: Takes raw video images, passes them through a Convolutional Neural Network (CNN) to generate confidence maps, and outputs tracked pose coordinates `(Slides 9–10)`
- **Core Architectural Attributes of LEAP**:
  - Employs a simple and lightweight encoder-decoder CNN architecture `(Slide 10)`
  - Optimized for fast training on a single GPU `(Slide 11)`
  - Utilizes a *human-in-the-loop* training paradigm `(Slide 12)` where initialization drastically decreases labeling time, requiring very few manual labels before hitting a performance plateau `(Slide 13)`
- **Demonstrated Ethological Use Cases**: Locomotion tracking and anterior grooming analysis in Drosophila and murine models `(Slides 14–16)`

### Multi-Animal Pose Tracking & SLEAP
- **SLEAP Definition**: Social LEAP Estimates Animal Poses; a deep learning-based framework for multi-animal pose tracking featuring click-and-drag labeling, GUIs for training and inference, hyperparameter presets, Colab tutorials, Conda/PyPI packages, and an extensible API `(Slide 18)`
- **Multi-Instance Processing Paradigms**:
  - *Top-Down Approach*: Detects individual animals first (bounding boxes) and then performs single-animal pose estimation within each cropped region `(Slide 19)`
  - *Bottom-Up Approach*: Detects all body parts across the entire frame simultaneously using multi-instance confidence maps and local peaks `(Slides 20–21)`
- **The Grouping Problem & Solutions**:
  - *The Grouping Problem*: In bottom-up approaches, identifying isolated body parts (e.g., Right midleg, Thorax) creates ambiguity regarding which parts belong to which individual animal (Hypothesis A vs. Hypothesis B) `(Slide 22)`
  - *Part Affinity Fields (PAFs)*: Solves the grouping problem by predicting vector fields that connect matched anatomical edges between body parts `(Slide 23)`
- **Data-Specific Network Architecture Design**:
  - Model performance depends heavily on matching receptive fields (RF) to instance scale and field of view (FOV) `(Slide 24)`
  - *Receptive Field Scaling*: Accuracy plateaus when the network's receptive field grows excessively larger than the target animal `(Slide 27)`
  - Optimal models must be tuned to recover fine features versus coarse features depending on dataset constraints (e.g., small instances in large FOVs vs. large instances in small FOVs) `(Slides 28–31)`

### Behavior Segmentation & Unsupervised Recognition
- **Supervised Segmentation Bottleneck**: Manual video labeling of behavioral repertoires is exceptionally time-consuming and labor-intensive `(Slide 32)`
- **Automated Supervised & Unsupervised Recognition**: Shifts from manual annotation to automated discovery of stereotyped behavioral modules (such as locomotion and grooming) based on postural dynamics `(Slides 33–34)`
- **Unsupervised Pipeline Mechanics**:
  1. *Spectral Estimation*: Utilizing Continuous Wavelet Transforms (CWT) to generate spectrograms of postural dynamics `(Slide 35)`
  2. *Dimensionality Reduction*: Applying algorithms like t-SNE to compress high-dimensional postural embeddings into lower-dimensional state maps `(Slide 35)`
  3. *Density-Based Segmentation*: Using watershed algorithms to segment density landscapes into discrete behavioral states `(Slide 35)`
- **Empirical Validation**: Leg frequency gradients derived from unsupervised state maps exhibit high agreement with measured forward velocity `(Slides 36–37)`

### 3D Tracking, Neuromechanics, & Embodied AI
- **2D to 3D Mapping**: Transforming multi-view 2D camera coordinates into robust markerless 3D pose estimation (Anipose / SLEAP-Anipose) `(Slides 38–40)`
- **Neuromechanical Emulation**: Integrating motion capture data, musculoskeletal models, and physics engines (MIMIC-MJX) to simulate animal behavior and muscle activation dynamics `(Slides 41–50)`
- **Biologically Feasible Neural Control**: Implementing spiking neural circuits utilizing Leaky Integrate-and-Fire (LIF) dynamics to model neural control of movement `(Slide 54)`

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Classical Tracking** | Video tracking methodology that extracts only the centroid and orientation of an animal, resulting in an incomplete description of behavior by missing gait, forelegs, and wings (`Slide 6`). |
| **Pose Estimation** | Computer vision process that extracts precise spatial coordinates of all anatomical body parts from video frames to quantify fine-grained motor behavior (`Slide 6`). |
| **LEAP** | Lightweight encoder-decoder CNN designed for fast, single-GPU animal pose estimation utilizing human-in-the-loop training to minimize manual labeling requirements (`Slides 9–13`). |
| **SLEAP** | Social LEAP; a deep learning framework capable of multi-animal pose tracking utilizing GUI-based inference, hyperparameter presets, and extensible APIs (`Slide 18`). |
| **Top-Down Multi-Instance Tracking** | A multi-animal tracking strategy that first detects bounding boxes for each individual animal and subsequently applies single-animal pose estimation inside each crop (`Slide 19`). |
| **Bottom-Up Multi-Instance Tracking** | A multi-animal tracking strategy that detects all anatomical parts across the entire image simultaneously and reconstructs animal instances using confidence maps (`Slides 20–21`). |
| **Part Affinity Fields (PAFs)** | Vector fields predicted by bottom-up pose networks that encode spatial orientation and connectivity between anatomical keypoints to solve the multi-animal grouping problem (`Slide 23`). |
| **Continuous Wavelet Transform (CWT)** | Spectral estimation technique used in unsupervised behavior recognition to extract time-frequency spectrograms of postural dynamics (`Slide 35`). |
| **t-SNE** | Nonlinear dimensionality reduction technique used to embed high-dimensional postural time-series data into low-dimensional state maps for behavioral clustering (`Slide 35`). |
| **Watershed Segmentation** | Density-based image segmentation algorithm applied to behavioral embedding landscapes to delineate discrete, stereotyped behavioral states (`Slide 35`). |
| **Anipose** | Open-source toolkit for robust markerless 3D pose estimation combining multi-view 2D tracking data (`Slides 38–40`). |
| **MIMIC-MJX** | Neuromechanical emulation framework coupling physics engines and musculoskeletal simulations to model animal behavior (`Slide 49`). |
| **Leaky Integrate-and-Fire (LIF)** | Biologically feasible spiking neural circuit model used to simulate membrane potential dynamics and spike generation in motor control circuits (`Slide 54`). |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw Video Input"] --> B["Pose Estimation Layer"]
    B -->|"Single Animal"| C["LEAP Encoder-Decoder CNN"]
    B -->|"Multi-Animal"| D["SLEAP Framework"]
    
    D -->|"Top-Down Approach"| E["Detect Bounding Boxes --> Single-Animal Crop Pose"]
    D -->|"Bottom-Up Approach"| F["Detect All Body Parts --> Confidence Maps & Local Peaks"]
    F --> G["Part Affinity Fields (PAFs)"]
    G -->|"Resolve Grouping Problem"| H["Reconstructed Multi-Animal Poses"]
    
    C --> I["Extracted 2D / 3D Kinematics"]
    H --> I
    
    I --> J["Behavioral Analysis Pipeline"]
    J -->|"Supervised Segmentation"| K["Manual / Automated Hand-Labeled Behaviors"]
    J -->|"Unsupervised Recognition"| L["CWT & Spectrograms"]
    L --> M["t-SNE Dimensionality Reduction"]
    M --> N["Watershed Density-Based State Mapping"]
    
    I --> O["Embodied AI & Neuromechanics"]
    O --> P["Biomechanical Musculoskeletal Models"]
    O --> Q["MIMIC-MJX Physics Simulation"]
    O --> R["Leaky Integrate-and-Fire Spiking Neural Circuits"]
```

---

## 4. Quantitative & Statistical Formalism

*(Note: While Lecture 14 focuses primarily on algorithmic architectures, computer vision pipelines, and deep learning frameworks rather than explicit statistical equations, the underlying mechanics of confidence map generation and spatial coordinate regression rely on continuous probability distributions over image coordinates.)*

Let $I$ be an input video frame of dimensions $H \times W \times C$. A fully convolutional pose estimation network parameterized by weights $\theta$ maps the image to a set of $K$ 2D confidence maps $S = \{S_1, S_2, \dots, S_K\}$, where each confidence map $S_k \in \mathbb{R}^{H' \times W'}$ represents the spatial probability distribution of anatomical keypoint $k$:

$$S_k(x, y) = \exp \left( - \frac{(x - x_k^0)^2 + (y - y_k^0)^2}{2\sigma^2} \right)$$

where $(x_k^0, y_k^0)$ represents the ground-truth coordinate of keypoint $k$ in the image grid, and $\sigma$ controls the variance of the Gaussian peak. 

For bottom-up multi-instance tracking, Part Affinity Fields $L_c(x, y) \in \mathbb{R}^{2}$ assign a 2D vector to each pixel $(x, y)$ connecting body part $j_1$ to body part $j_2$, evaluated via line integral conformity along limb segments during inference grouping.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Limitations of Classical Tracking
> > [!abstract] Question
> > Why is classical tracking (extracting only the centroid and orientation of an animal) considered insufficient for comprehensive computational ethology studies?
> >
> > > [!faq]- Click to reveal solution
> > > **Answer:** Classical tracking extracts an incomplete description of behavior because it captures only gross spatial location and heading (centroid and orientation). It completely misses fine-grained motor kinematics and phenotypic details such as gait abnormalities, foreleg movements, wing extensions, and grooming behaviors, which are essential for precise neuroethological and clinical analyses `(Slide 6)`.


> [!question] Drill 2: Multi-Animal Pose Estimation Strategies
> > [!abstract] Question
> > Compare and contrast Top-Down and Bottom-Up approaches in SLEAP for multi-animal pose tracking, and explain how the "grouping problem" is solved in the bottom-up approach.
> >
> > > [!faq]- Click to reveal solution
> > > **Answer:** 
> > > - **Top-Down Approach:** Detects individual animals first (via bounding boxes) and subsequently performs single-animal pose estimation within each cropped sub-image `(Slide 19)`.
> > > - **Bottom-Up Approach:** Detects all body parts across the entire image simultaneously, generating multi-instance confidence maps and local peaks `(Slides 20–21)`.
> > > - **Solving the Grouping Problem:** Because bottom-up approaches detect isolated body parts across all animals, they create ambiguity regarding which parts belong to which individual. This is solved using **Part Affinity Fields (PAFs)**, which predict vector fields that connect matched anatomical edges between body parts to correctly group limbs and thoraxes to the appropriate animal `(Slides 22–23)`.


> [!question] Drill 3: Unsupervised Behavioral Segmentation Pipeline
> > [!abstract] Question
> > Outline the sequential computational steps involved in unsupervised behavior recognition of postural dynamics as described by Berman et al. (2014) and implemented in computational ethology pipelines.
> >
> > > [!faq]- Click to reveal solution
> > > **Answer:** The unsupervised recognition pipeline proceeds through the following computational stages:
> > > 1. **Spectral Estimation:** Continuous Wavelet Transforms (CWT) are applied to postural kinematic time-series to generate time-frequency spectrograms `(Slide 35)`.
> > > 2. **Dimensionality Reduction:** High-dimensional spectral features are compressed into low-dimensional embeddings using techniques like t-SNE `(Slide 35)`.
> > > 3. **Density-Based Segmentation:** Watershed algorithms are applied to the resulting density landscapes to segment continuous embedding spaces into discrete behavioral states and state maps `(Slide 35)`.


> [!question] Drill 4: Receptive Field Scaling in Network Architecture
> > [!abstract] Question
> > What occurs to pose estimation accuracy when a network's receptive field (RF) grows excessively larger than the target animal instance being tracked?
> >
> > > [!faq]- Click to reveal solution
> > > **Answer:** Accuracy plateaus as the receptive field grows larger than the animal `(Slide 27)`. Optimal network architecture design requires matching the model's receptive field and field of view (FOV) to the specific scale of the dataset's instances (e.g., small instances require preserving fine features rather than overly large receptive fields that wash out local anatomical details) `(Slides 24–28)`.

---

## Target File Export Confirmation
This study guide has been successfully formatted and synchronized to:
1. `/Users/ericcovington/Documents/Dev/LLM Wiki/projects/cognitive_science/courses/COGS 13/Lectures/Lecture 14/COGS 13 Lecture 14 Study Guide (Leonardis).md`
2. `/Users/ericcovington/Documents/Research/Cognitive Science/courses/COGS 13/Lectures/Lecture 14/COGS 13 Lecture 14 Study Guide (Leonardis).md`