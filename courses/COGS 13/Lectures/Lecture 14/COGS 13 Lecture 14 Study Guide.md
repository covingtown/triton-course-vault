# COGS 13 Lecture 14: Computational Ethology and Embodied AI

## What this lecture is about

Behavior is what a body does as it moves through the world, and the goal is to go from a video of an animal to a description of its movement. [[COGS 13 Lecture 14 Slides.pdf#page=3|S3]] [[COGS 13 Lecture 14 Slides.pdf#page=4|S4]] The topics run from pose estimation with deep networks (LEAP, SLEAP), recognizing behaviors from pose, 2D-to-3D mapping, and simulated bodies that imitate real animals. [[COGS 13 Lecture 14 Slides.pdf#page=9|S9]] [[COGS 13 Lecture 14 Slides.pdf#page=18|S18]] [[COGS 13 Lecture 14 Slides.pdf#page=35|S35]] [[COGS 13 Lecture 14 Slides.pdf#page=38|S38]] [[COGS 13 Lecture 14 Slides.pdf#page=45|S45]]

## Behavior as a loop between body and world

A behavior-generation loop has a body and a physical world. Sensors take in signals from the environment, a controller decides, and effectors act on the world as behavior; the resulting change in the world produces new signals. [[COGS 13 Lecture 14 Slides.pdf#page=2|S2]] In neuroscience terms the controller is the brain, and the effectors are the spinal cord and muscles that produce body movement. [[COGS 13 Lecture 14 Slides.pdf#page=3|S3]]

```mermaid
flowchart LR
    W[Physical world] -->|Signals from environment| S[Sensors]
    subgraph Body
        S[Sensors]
        C[Controller]
        E[Effectors]
    end
    E -->|Behavior| W
```
[[COGS 13 Lecture 14 Slides.pdf#page=2|S2]]

The goal is to go from a video to movement. [[COGS 13 Lecture 14 Slides.pdf#page=4|S4]]

## Why track pose and not just position

Classical tracking extracts only the centroid and orientation of the animal. That is an incomplete description: it misses the gait while the animal is walking, the forelegs while it is grooming, and the wings during wing extension. [[COGS 13 Lecture 14 Slides.pdf#page=6|S6]] Pose estimation extracts the positions of all body parts, so those behaviors become visible. [[COGS 13 Lecture 14 Slides.pdf#page=6|S6]]

> [!figure] Photo grid: classical tracking against pose estimation in flies
> Three behaviors (walking, grooming, wing extension) are shown twice. The top row has a single blue ellipse per fly (centroid and orientation) and is labeled with what it misses; the bottom row overlays all the body parts. ([[COGS 13 Lecture 14 Slides.pdf#page=6|S6]])

Pose estimation is used to:

1. Study animal behavior in a quantified manner for any animal (walking, running, jumping, grooming, social interaction and so on). [[COGS 13 Lecture 14 Slides.pdf#page=7|S7]]
2. Monitor behavior 24/7 for clinical applications, to identify phenotypes that predict disease onset (ALS, Alzheimer's, cancer, aging). [[COGS 13 Lecture 14 Slides.pdf#page=7|S7]]
3. Study how spaceflight without gravity affects motor behavior (NASA). [[COGS 13 Lecture 14 Slides.pdf#page=7|S7]]
4. Study how the brain controls the body, using motion capture data to constrain biomechanical models. [[COGS 13 Lecture 14 Slides.pdf#page=7|S7]]
5. Study how plant roots grow, to engineer environmentally friendly plants. [[COGS 13 Lecture 14 Slides.pdf#page=7|S7]]

## LEAP: pose estimation with a small CNN

Deep learning for pose estimation includes fully convolutional pose estimation in humans. [[COGS 13 Lecture 14 Slides.pdf#page=8|S8]] LEAP (LEAP Estimates Animal Pose) applies the idea to animals: images go into a CNN, the CNN outputs confidence maps, and the confidence maps give the pose. [[COGS 13 Lecture 14 Slides.pdf#page=9|S9]]

```mermaid
flowchart LR
    A[Images] --> B[CNN] --> C[Confidence Maps] --> D[Pose]
```
[[COGS 13 Lecture 14 Slides.pdf#page=9|S9]]

LEAP's network is a simple, lightweight encoder-decoder CNN. [[COGS 13 Lecture 14 Slides.pdf#page=10|S10]] Its building blocks are convolution (3x3, stride 1), max pooling (2x2, stride 2) and transposed convolution (3x3, stride 2). [[COGS 13 Lecture 14 Slides.pdf#page=10|S10]] The input image $x$ has size $h \times w$. The network outputs $\hat{y}$, of size $h \times w \times c$. The training target $y$ has the same size. [[COGS 13 Lecture 14 Slides.pdf#page=10|S10]] Training minimizes the mean squared error between them:

$$n = hwc$$ [[COGS 13 Lecture 14 Slides.pdf#page=10|S10]]
$$loss = MSE = \frac{1}{n} \sum_{i}^{n} (y_i - \hat{y_i})$$ [[COGS 13 Lecture 14 Slides.pdf#page=10|S10]]

Here $n$ is the number of values in the output ($h$ times $w$ times $c$), $y_i$ is the $i$-th value of the target maps, and $\hat{y_i}$ is the $i$-th value of the network's output. [[COGS 13 Lecture 14 Slides.pdf#page=10|S10]]

> [!definition] Confidence map
> The CNN's output, shown as colored spots on a dark image, from which the pose is read. ([[COGS 13 Lecture 14 Slides.pdf#page=9|S9]])

### Training is fast

LEAP trains on a single GPU. Fast training takes 15-20 min and reaches an error distance of 1.97 px; full training takes 50-75 min and reaches 1.63 px. [[COGS 13 Lecture 14 Slides.pdf#page=11|S11]]

> [!figure] Line chart: error distance against epochs trained
> Error distance (px) falls steeply over the first epochs and then flattens, for body parts, legs, wings and all parts together. Only the two labeled endpoints (1.97 px at fast training, 1.63 px at full training) are printed. A second panel shows error circles around the fly at epoch 1. ([[COGS 13 Lecture 14 Slides.pdf#page=11|S11]])

### Human-in-the-loop training

You do not label a whole dataset by hand. The loop is: select a subset of images for labeling, label 10 frames (20 min), train for 15 epochs (15 to 20 min), estimate on the unlabeled frames (under 1 min), then correct the label estimates (1 to 60 min) and train again. [[COGS 13 Lecture 14 Slides.pdf#page=12|S12]] Correcting an estimate means clicking or dragging a wrongly placed label. [[COGS 13 Lecture 14 Slides.pdf#page=12|S12]]

```mermaid
flowchart TD
    A[Select subset of images for labeling] --> B["Label 10 frames (20 min)"]
    B --> C["Train for 15 epochs (15 to 20 min)"]
    C --> D["Estimate on unlabeled frames (<1 min)"]
    D --> E["Correct label estimates (1 to 60 min)"]
    E --> C
```
[[COGS 13 Lecture 14 Slides.pdf#page=12|S12]]

Two results make this practical: initialization decreases labeling time, and few labels are needed before accuracy plateaus. [[COGS 13 Lecture 14 Slides.pdf#page=13|S13]]

> [!figure] Two charts: labeling time and accuracy against number of labels
> Left, labeling time per frame falls as more labeled frames are used to initialize. Right, error (RMSE in px) falls as labeled frames increase and then levels off at a modest number of frames. No values are printed on the data. ([[COGS 13 Lecture 14 Slides.pdf#page=13|S13]])

The trained model tracks locomotion and anterior grooming in flies from the raw video, showing tracked leg positions at time t = 0.000s in the first frame. [[COGS 13 Lecture 14 Slides.pdf#page=14|S14]] [[COGS 13 Lecture 14 Slides.pdf#page=15|S15]]

## SLEAP: several animals at once

SLEAP (Social LEAP Estimates Animal Poses) is a deep-learning pose-tracking framework. It offers click-and-drag labeling, a GUI for training and inference, hyperparameter presets, Colab tutorials, example data, Conda and PyPI packages and an extensible API. [[COGS 13 Lecture 14 Slides.pdf#page=18|S18]]

With several animals in the frame, parts must be assigned to the right animal ([[COGS 13 Lecture 14 Slides.pdf#page=22|S22]]). There are two approaches. [[COGS 13 Lecture 14 Slides.pdf#page=19|S19]] [[COGS 13 Lecture 14 Slides.pdf#page=20|S20]]

| Approach | Step 1 | Step 2 |
| --- | --- | --- |
| Top-down | Isolate the instances | Find parts for the individual |
| Bottom-up | Find the parts | Group them into instances |

[[COGS 13 Lecture 14 Slides.pdf#page=19\|S19]] [[COGS 13 Lecture 14 Slides.pdf#page=20\|S20]]

**Top-down:** find an anchor point on each animal, crop a centered bounding box around each, then detect parts within each crop as a single-instance problem. [[COGS 13 Lecture 14 Slides.pdf#page=19|S19]]

```mermaid
flowchart LR
    A[Find instance anchor points] --> B[Crop centered bounding boxes] --> C[Perform single instance part detection]
```
[[COGS 13 Lecture 14 Slides.pdf#page=19|S19]]

**Bottom-up:** multi-instance confidence maps mark every part of every animal, and local peaks give the part locations. [[COGS 13 Lecture 14 Slides.pdf#page=21|S21]] The grouping problem follows: two detected right midlegs and two thorax points could be connected in different ways (Hypothesis A or Hypothesis B). [[COGS 13 Lecture 14 Slides.pdf#page=22|S22]] Part affinity fields lead to matched edges that connect the parts of each animal. [[COGS 13 Lecture 14 Slides.pdf#page=23|S23]]

> [!warning] Common confusion
> Top-down isolates the instances first and then finds parts; bottom-up finds the parts first and then groups them into instances, which is where the grouping problem arises. ([[COGS 13 Lecture 14 Slides.pdf#page=19|S19]] [[COGS 13 Lecture 14 Slides.pdf#page=20|S20]] [[COGS 13 Lecture 14 Slides.pdf#page=22|S22]])

### Matching the model to the dataset

Datasets differ in how large the animal is and how large the field of view (FOV) is. [[COGS 13 Lecture 14 Slides.pdf#page=24|S24]]

| Dataset (image) | Instance size | FOV | Features |
| --- | --- | --- | --- |
| Left | Large instances (384px) | Small FOV (750 x 900) | Coarse features |
| Middle | Small instances (160px) | Large FOV (1024 x 1024) | Fine features |
| Right | Large instances (448px) | Large FOV (2048 x 1536) | Fine features |

[[COGS 13 Lecture 14 Slides.pdf#page=24\|S24]]

The left image shows a rodent in a chamber, the middle two flies, and the right two insects in a honeycomb dish. [[COGS 13 Lecture 14 Slides.pdf#page=24|S24]]

SLEAP's networks are encoder-decoder fully convolutional networks: an image goes through an encoder, then a decoder, to output head(s). [[COGS 13 Lecture 14 Slides.pdf#page=25|S25]] The architectures compared are LEAP, DLC (built on a ResNet50 or MobileNet) and UNet, which differ in their downsampling blocks, skip connections and upsampling blocks. [[COGS 13 Lecture 14 Slides.pdf#page=26|S26]]

```mermaid
flowchart LR
    I[Image] --> E[Encoder] --> D[Decoder] --> O[Output head or heads]
```
[[COGS 13 Lecture 14 Slides.pdf#page=25|S25]]

The plots compare receptive field (RF) sizes; the images show RF boxes of 6, 16, 36, 76, 156 and 316 px drawn over the animal. [[COGS 13 Lecture 14 Slides.pdf#page=27|S27]] [[COGS 13 Lecture 14 Slides.pdf#page=29|S29]] What the comparison shows:

- Flies (small animals, large FOV, fine features): accuracy plateaus as the RF grows larger than the animal, and the optimal model can recover fine features. [[COGS 13 Lecture 14 Slides.pdf#page=27|S27]] [[COGS 13 Lecture 14 Slides.pdf#page=28|S28]]
- Mice (large animals, small FOV, coarse features): the dataset with coarser features benefits more from bottom-up. [[COGS 13 Lecture 14 Slides.pdf#page=29|S29]]
- Overall, varying approaches are optimal for different datasets. [[COGS 13 Lecture 14 Slides.pdf#page=31|S31]]

> [!figure] Line charts: accuracy against receptive field for flies, mice and bees
> Each panel plots accuracy (mAP) against receptive field (pixels) for bottom-up and top-down models. In the flies panel top-down sits above bottom-up; in the mice and bees panels bottom-up sits above top-down. No values are printed. ([[COGS 13 Lecture 14 Slides.pdf#page=31|S31]])

> [!figure] Box plots: error per body part
> For flies, box plots of error (px) for each part (head, thorax, abdomen, wings, legs, eyes) sit next to a fly image ringed with 50%, 90% and 95% error circles. For mice, the same display covers the snout, ears, and the tail base (tb) and tail tip (tt). The tail tip has by far the widest box. ([[COGS 13 Lecture 14 Slides.pdf#page=28|S28]] [[COGS 13 Lecture 14 Slides.pdf#page=30|S30]])

## From pose to behavior

**Supervised segmentation:** watch a video and label by hand all the behaviors of interest. It is time consuming and labor intensive. [[COGS 13 Lecture 14 Slides.pdf#page=32|S32]] **Automated supervised segmentation** instead produces behavior-label traces (social, feeding, on feeder, on rim) over time for an animal in a cage. [[COGS 13 Lecture 14 Slides.pdf#page=33|S33]]

**Unsupervised behavior recognition** finds stereotyped behaviors, such as locomotion and grooming, in the postural dynamics without hand labels. [[COGS 13 Lecture 14 Slides.pdf#page=34|S34]] The pipeline:

```mermaid
flowchart LR
    A[Postural dynamics] -->|"Spectral estimation (CWT)"| B[Spectrograms]
    B -->|"Dimensionality reduction (t-SNE)"| C[Embedding]
    C -->|"Density-based segmentation (Watershed)"| D[State map]
    D --> A
```
[[COGS 13 Lecture 14 Slides.pdf#page=35|S35]]

The resulting map is divided into regions labeled posterior grooming, idle, meandering, left grooming, anterior grooming and locomotion. [[COGS 13 Lecture 14 Slides.pdf#page=36|S36]] Within the locomotion region, the leg frequency gradient agrees with forward velocity: regions further along the gradient correspond to faster forward speed. [[COGS 13 Lecture 14 Slides.pdf#page=37|S37]]

> [!figure] Behavior map and velocity distributions
> A density map of postural states is split into named behaviors. A second view colors the locomotion region by velocity and plots, for each sub-region, a distribution of forward velocity (mm/s) whose peak shifts right as velocity increases. ([[COGS 13 Lecture 14 Slides.pdf#page=36|S36]] [[COGS 13 Lecture 14 Slides.pdf#page=37|S37]])

## 2D to 3D

The 2D-to-3D pipeline: calibration videos are used to detect calibration board keypoints and run bundle adjustment, which calibrates the cameras (locations and rotations are the extrinsics; the camera parameters are the intrinsics). Behavior videos go through a neural network that detects keypoints (for example DeepLabCut), 2D filters refine or remove wrong detections, and the refined detections are triangulated based on the camera calibrations into 3D poses. 3D filters then refine the 3D poses. [[COGS 13 Lecture 14 Slides.pdf#page=38|S38]]

```mermaid
flowchart TD
    A[Calibration videos] --> B["Detect calibration board keypoints, run bundle adjustment"] --> C[Camera calibrations]
    D[Behavior videos] --> E["Detect keypoints with a neural network"] --> F[2D detections] --> G["Apply 2D filters"] --> H[Refined 2D detections]
    C --> I["Triangulate refined detections"]
    H --> I
    I --> J[3D poses] --> K["Apply 3D filters"] --> L[Refined 3D poses]
```
[[COGS 13 Lecture 14 Slides.pdf#page=38|S38]]

3D tracking with SLEAP-Anipose is shown as a 3D skeleton of the animal. [[COGS 13 Lecture 14 Slides.pdf#page=40|S40]]

## Embodied AI: simulated bodies that imitate animals

A virtual rodent in a physics simulation has a skeleton, a body model and a visual form, tested in several environments. [[COGS 13 Lecture 14 Slides.pdf#page=41|S41]] The agent is a neural network that receives observations from the environment, sends actions to it, and receives a reward. [[COGS 13 Lecture 14 Slides.pdf#page=42|S42]] Its internal activity can be plotted with jPC projections. [[COGS 13 Lecture 14 Slides.pdf#page=43|S43]]

> [!figure] Rendered scenes: a virtual rodent in simulation
> The top row shows the rodent as a skeleton, a jointed body model, a smooth grey body and an overlay of the two. The bottom row shows it moving over varied terrain and reaching for a ball. ([[COGS 13 Lecture 14 Slides.pdf#page=41|S41]])

**MIMIC-MJX** (Neuromechanical Emulation of Animal Behavior, [[COGS 13 Lecture 14 Slides.pdf#page=55|S55]]) has two stages: stac-mjx takes 3D markerless motion capture and finds the joint positions and angles of a biomechanical model; track-mjx trains a neural network to control that model. [[COGS 13 Lecture 14 Slides.pdf#page=45|S45]] In track-mjx, a policy receives a reference and an observation window of the target movement and proprioception, produces an action, and runs it in the simulator (MuJoCo plus MJX); the reward is the difference between the reference and the simulated state. [[COGS 13 Lecture 14 Slides.pdf#page=45|S45]] The policy network is an encoder and a decoder. [[COGS 13 Lecture 14 Slides.pdf#page=45|S45]]

```mermaid
flowchart LR
    M[3D markerless motion capture] -->|stac-mjx| J[Joint positions and angles of a biomechanical model]
    J -->|track-mjx| N[Neural network controlling the biomechanical model]
```
[[COGS 13 Lecture 14 Slides.pdf#page=45|S45]]

Registration (stac-mjx) and replay (track-mjx) work on rat, fruit fly, mouse arm, stick insect and worm. [[COGS 13 Lecture 14 Slides.pdf#page=44|S44]] A decoder pretrained to produce movement can be reused for a new task: with a frozen decoder, the agent finds a solution and a natural gait, with a learnable decoder it finds a solution without a natural gait, and without transfer (random weights) it finds neither. [[COGS 13 Lecture 14 Slides.pdf#page=47|S47]]

| Condition | Solution found | Natural gait |
| --- | --- | --- |
| No Transfer Random Weights Init | No | No |
| Transfer w/ Learnable Decoder | Yes | No |
| Transfer w/ Frozen Decoder | Yes | Yes |

[[COGS 13 Lecture 14 Slides.pdf#page=47\|S47]]

The same approach is applied to a mouse arm ([[COGS 13 Lecture 14 Slides.pdf#page=44|S44]]). The network has an information-bottleneck latent space that encodes the target movement sequence and a low-level motor controller that decodes movement intention into muscle activation. [[COGS 13 Lecture 14 Slides.pdf#page=51|S51]] Comparing simulated muscle activity with EMG, a physics-aware model has lower error than a joint-reward-only model. [[COGS 13 Lecture 14 Slides.pdf#page=53|S53]]

> [!figure] Panels: forelimb model against real muscle recordings
> The panels compare triceps and biceps activation from EMG, a physics-aware model and a joint-reward-only model, and show 3D principal-component plots of intention and decoder layers colored by shoulder extension. ([[COGS 13 Lecture 14 Slides.pdf#page=48|S48]] [[COGS 13 Lecture 14 Slides.pdf#page=53|S53]])

## Muscles and biomechanics

Musculoskeletal models extend this to muscles: simulated skeletons with muscles perform tasks such as grasping, manipulating a die and holding spheres. [[COGS 13 Lecture 14 Slides.pdf#page=50|S50]] A final demonstration shows a biologically feasible spiking circuit labeled LIF, with ProprioSpinal, LRN and cerebellum panels. [[COGS 13 Lecture 14 Slides.pdf#page=54|S54]]

> [!figure] Panel grid: spiking-circuit activity
> Raster plots, firing-rate histograms, voltages and cerebellar prediction and correction traces are shown, with a shaded perturbation period in some panels. These panels have no explanation. ([[COGS 13 Lecture 14 Slides.pdf#page=54|S54]])

## Know for the exam

- [ ] Draw the behavior-generation loop and name its parts. [[COGS 13 Lecture 14 Slides.pdf#page=2|S2]] [[COGS 13 Lecture 14 Slides.pdf#page=3|S3]]
- [ ] Explain why pose estimation gives a more complete description than centroid and orientation tracking, with the three fly examples. [[COGS 13 Lecture 14 Slides.pdf#page=6|S6]]
- [ ] List applications of pose estimation. [[COGS 13 Lecture 14 Slides.pdf#page=7|S7]]
- [ ] Describe LEAP: input, encoder-decoder CNN, confidence maps, pose, and the MSE loss. [[COGS 13 Lecture 14 Slides.pdf#page=9|S9]] [[COGS 13 Lecture 14 Slides.pdf#page=10|S10]]
- [ ] Describe human-in-the-loop training and why few labels are needed. [[COGS 13 Lecture 14 Slides.pdf#page=12|S12]] [[COGS 13 Lecture 14 Slides.pdf#page=13|S13]]
- [ ] Contrast top-down and bottom-up multi-animal tracking and explain the grouping problem and part affinity fields. [[COGS 13 Lecture 14 Slides.pdf#page=19|S19]] [[COGS 13 Lecture 14 Slides.pdf#page=20|S20]] [[COGS 13 Lecture 14 Slides.pdf#page=22|S22]] [[COGS 13 Lecture 14 Slides.pdf#page=23|S23]]
- [ ] Explain why the best architecture depends on the dataset (instance size, FOV, receptive field). [[COGS 13 Lecture 14 Slides.pdf#page=24|S24]] [[COGS 13 Lecture 14 Slides.pdf#page=31|S31]]
- [ ] Contrast supervised and unsupervised behavior recognition and list the unsupervised pipeline steps. [[COGS 13 Lecture 14 Slides.pdf#page=32|S32]] [[COGS 13 Lecture 14 Slides.pdf#page=35|S35]]
- [ ] Outline how 2D detections become 3D poses. [[COGS 13 Lecture 14 Slides.pdf#page=38|S38]]
- [ ] Explain stac-mjx and track-mjx and what the frozen-decoder comparison shows. [[COGS 13 Lecture 14 Slides.pdf#page=45|S45]] [[COGS 13 Lecture 14 Slides.pdf#page=47|S47]]
