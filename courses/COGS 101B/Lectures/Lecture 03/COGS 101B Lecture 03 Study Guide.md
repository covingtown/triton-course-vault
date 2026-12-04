# COGS 101B — Lecture 03: Implicit Learning

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the cognitive and biological foundations of **implicit learning**—the incidental acquisition of complex information without conscious awareness. Organisms navigate thousands of potential environmental associations through evolutionary biases and biological constraints rather than blank-slate conditioning. The curriculum spans non-associative learning (habituation and sensitization), classical (Pavlovian) conditioning mechanisms (including temporal parameters, Kamin blocking, and preparatory compensatory response theory), and operant (Skinnerian) conditioning (featuring the four-consequence matrix, discriminative stimuli, and reinforcement schedules). Understanding these systems reveals how reflexive, innate, and environmentally shaped behaviors interact to guide adaptive animal and human behavior.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### 1. Overview & Biological Backdrop (Slides 1–17)
* **The Learning Problem:** 
  * Learning is fundamentally challenging because organisms must determine which environmental events and stimuli associate together among thousands of potential associations.
  * *Evolutionary Solution:* Organisms are born with specific biological constraints and evolutionary biases that constrain learning, making certain associations much easier to acquire while bootstrapping future learning.
* **Innate Mechanisms (Behaviors That Are NOT Learned):**
  * **Simple Reflexes:** Automatic, involuntary motor or physiological responses to specific environmental stimuli (e.g., startle response, infant sucking reflex, flexion/withdrawal response, orientation response).
  * **Fixed-Action Patterns (FAPs):** Innate, highly rigid skills or complex behavioral sequences that an animal does not have to learn, functioning similarly to reflexes due to being inborn, but significantly more complex.
    * *Releasers (Sign Stimuli):* Specific visual or environmental cues that initiate an FAP.
    * *Execution:* Once initiated, the behavioral pattern runs its complete course automatically, even if the triggering stimulus is removed.
    * *Examples:* Egg-rolling behavior in the Greylag Goose, leaf-sewing behavior in Tailor Birds, and male Three-Spined Stickleback aggressive defense behaviors triggered by red underbellies.
  * **Supernormal Stimuli:** Exaggerated artificial stimuli that act as stronger releasers, eliciting a much more robust behavioral response than natural releasers (e.g., sticklebacks reacting with heightened aggression to oversized artificial red-bellied models).
* **Constraints Guiding Learning:**
  * **Critical Period:** A specific, biologically determined time window in development during which an organism is maximally receptive to learning a particular behavior (e.g., filial imprinting in young birds forming parent attachment, bird song acquisition, and human language acquisition).
  * **Biological Preparedness:** An intrinsic evolutionary predisposition where animals learn certain cue-consequence combinations far more readily than others based on evolutionary history.
    * Animals are hardwired to approach desirable outcomes and retreat from dangerous ones.
    * *Garcia & Koelling (1966) "Bright Shiny Water" Experiment:*
      * Rats paired with Sweetness (Taste) $\rightarrow$ Nausea (induced via Lithium Chloride/X-ray) acquired a strong **taste aversion** (often learned in a single trial).
      * Rats paired with Click/Light (Audiovisual) $\rightarrow$ Shock (Pain) acquired strong fear/avoidance.
      * *Dissociation:* Rats **did not** acquire aversion for Sweetness $\rightarrow$ Shock, nor did they acquire avoidance for Click/Light $\rightarrow$ Nausea.
    * *Operant Preparedness:* A rat easily learns to press a lever for food, but fails to learn to press a lever to avoid a shock, nor will it successfully run away from a location to receive food in that same location.
  * **Preparedness Theory of Phobias (Seligman, 1971):** Humans are evolutionarily prepared to rapidly learn fears and phobias of objects and situations that threatened survival throughout evolutionary history.
    * *Core Phobic Targets:* Spiders, snakes, heights, open or crowded spaces, dogs, thunder/lightning, small/enclosed spaces, germs, flying, and irregular hole patterns/clusters (trypophobia).

### 2. Non-Associative Learning (Slides 19–21)
* **Definition:** A change in the strength or magnitude of a response to a single, isolated stimulus after repeated presentations, without pairing it with any other stimulus (classical or operant).
* **Core Subtypes:**
  * **Habituation:** A progressive decrease in response strength following repeated stimulus presentations. Serves an adaptive filtering function to ignore irrelevant, non-threatening background stimuli (e.g., ceasing to notice the tactile sensation of wearing an engagement ring after a few weeks).
  * **Sensitization:** A progressive increase in response strength following repeated stimulus presentations. Serves an adaptive arousal function toward potentially dangerous or intense stimuli (e.g., soldiers in combat becoming increasingly jumpy and reactive to repeated loud explosions).

### 3. Classical (Pavlovian) Conditioning (Slides 22–35)
* **Core Paradigm:** A learning process where a neutral stimulus (NS) is repeatedly paired with an unconditioned stimulus (US) that naturally elicits an unconditioned response (UR). Through pairing, the NS becomes a conditioned stimulus (CS) capable of triggering a conditioned response (CR).
  * *Standard Stages:* 
    1. *Before Conditioning:* Food ($\text{US}$) $\rightarrow$ Salivation ($\text{UR}$); Bell ($\text{NS}$) $\rightarrow$ No Salivation / No CR.
    2. *During Conditioning:* Bell ($\text{NS}$) + Food ($\text{US}$) $\rightarrow$ Salivation ($\text{UR}$).
    3. *After Conditioning:* Bell ($\text{CS}$) $\rightarrow$ Salivation ($\text{CR}$).
* **Key Principles & Phenomena:**
  * **Acquisition:** The initial developmental phase where the CS-CR connection is established and strengthened. Acquisition occurs significantly faster when either the US is more intense (e.g., highly preferred food) or the NS is more intense (e.g., a louder bell).
  * **Information Value & Kamin’s Blocking Effect (1969):** The CS must provide unique, non-redundant predictive information about the US for conditioning to occur. If a Tone $\rightarrow$ Shock association is already established, pairing Tone + Light $\rightarrow$ Shock produces **no conditioning** to the Light because the Light adds zero new predictive information.
  * **Extinction & Spontaneous Recovery:**
    * *Extinction:* The weakening and eventual elimination of the CR when the CS is repeatedly presented alone without the US.
    * *Spontaneous Recovery:* The sudden reappearance of a previously extinguished CR after a rest period.
  * **Preparatory Response & Compensatory Response Theory:**
    * The CS prepares the organism for the US in an adaptive way. While some CRs mirror the UR (e.g., dogs salivating), others act as protective physiological preparations (e.g., a rat freezing to a tone predicting a shock).
    * *Compensatory Response:* An automatic physiological response in a direction opposite to the direct effect of an expected drug stimulus. This constitutes a primary mechanism underlying **drug tolerance**.
    * *Clinical Overdose Insight:* Consuming a drug in a novel environment removes the familiar environmental CS cues, preventing the body from mounting its learned compensatory response prior to ingestion, which drastically increases the risk of accidental overdose.
  * **Latent Inhibition:** A familiar stimulus is much harder to condition as a CS than a novel stimulus because the organism has already learned through prior exposure that the familiar stimulus is non-informative.
  * **Generalization vs. Discrimination:**
    * *Generalization:* The tendency for stimuli similar to the CS to evoke the identical CR (e.g., Little Albert fearing all white, fluffy objects).
    * *Discrimination:* The ability to restrict the CR strictly to the specific CS while failing to evoke the response to similar stimuli (e.g., differential response based on auditory frequency).
* **Temporal Arrangements in Conditioning:**
  * **Delayed Conditioning:** NS onset precedes US onset, with temporal overlap between them. *Effectiveness:* Most effective; highest predictive value.
  * **Trace Conditioning:** NS onset and offset occur completely before US onset, leaving a distinct time gap. *Effectiveness:* Effective, provided the memory gap is kept short.
  * **Simultaneous Conditioning:** NS and US occur at the exact same time. *Effectiveness:* Poor; low predictive value.
  * **Backward Conditioning:** NS occurs strictly *after* US presentation. *Effectiveness:* Least effective / fails entirely (except with rare, highly biologically relevant evolutionary stimuli).

### 4. Operant (Skinnerian) Conditioning (Slides 36–49)
* **Core Distinction:** While classical conditioning involves involuntary, reflexive responses elicited by antecedent stimuli, operant conditioning involves voluntary, goal-directed behaviors controlled by their environmental consequences. The future probability of the behavior is systematically affected by its outcomes.
* **The Operant Chamber (Skinner Box):** Standardized apparatus used to study operant behavior where specific discriminative stimuli are presented, and distinct actions (e.g., lever pressing, key pecking) yield controlled food rewards or shock avoidance.
* **The Four-Consequence Matrix:**
  * *Reinforcement* always acts to **increase** behavior; *Punishment* always acts to **decrease** behavior. 
  * *Positive* denotes the **addition** of a stimulus; *Negative* denotes the **removal** of a stimulus.
  * **Positive Reinforcement:** Add a desirable stimulus to increase behavior (e.g., Lever press $\rightarrow$ Food pellet delivered).
  * **Negative Reinforcement:** Remove an undesirable stimulus to increase behavior (e.g., Lever press $\rightarrow$ Termination of electrical shock).
  * **Positive Punishment:** Add an undesirable stimulus to decrease behavior (e.g., Lever press $\rightarrow$ Electric shock delivered).
  * **Negative Punishment:** Remove a desirable stimulus to decrease behavior (e.g., Lever press $\rightarrow$ Removal of food access, or partner ignoring unwanted social behavior).
* **Discriminative Stimulus ($\text{S}^D$):** A specific environmental cue in the presence of which a behavior is reinforced or punished, but in the absence of which reinforcement/punishment is withheld (e.g., Light ON: Lever press $\rightarrow$ Food; Light OFF: Lever press $\rightarrow$ Nothing).
* **Schedules of Reinforcement:**
  * **Continuous Reinforcement:** Every single instance of the behavior is rewarded.
  * **Intermittent Reinforcement:** Only some instances of the behavior are rewarded, yielding robust behavioral persistence.
    * **Fixed Ratio (FR):** Reinforcement is delivered after a fixed, exact number of responses. *Pattern:* High rate of responding accompanied by a characteristic post-reinforcement pause.
    * **Variable Ratio (VR):** Reinforcement is delivered after an unpredictable, average number of responses (e.g., gambling, pickup lines). *Pattern:* Very high, steady rate of responding; extremely resistant to extinction.
    * **Fixed Interval (FI):** Reinforcement is delivered for the first response made after a fixed, elapsed amount of time. *Pattern:* A scalloped response pattern where responding accelerates sharply as the end of the interval approaches.
    * **Variable Interval (VI):** Reinforcement is delivered for the first response made after an unpredictable, average amount of time has elapsed. *Pattern:* Moderate, steady response rate.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Fixed-Action Pattern (FAP)** | Innate, highly complex behavioral sequences that an animal does not have to learn, initiated automatically by specific environmental releasers and executed to completion without interruption. |
| **Supernormal Stimulus** | An exaggerated artificial stimulus acting as an enhanced releaser that elicits a stronger behavioral response than the natural stimulus. |
| **Biological Preparedness** | An intrinsic evolutionary predisposition causing animals to acquire certain cue-consequence combinations rapidly while failing to learn arbitrary associations. |
| **Garcia & Koelling (1966)** | Empirical demonstration showing that rats easily pair taste with nausea and audiovisual cues with pain, but fail to cross-associate taste with pain or audiovisual cues with nausea. |
| **Habituation** | A non-associative decrease in behavioral response magnitude following repeated presentations of a non-threatening stimulus. |
| **Sensitization** | A non-associative increase in behavioral response magnitude following repeated presentations of a stimulus, reflecting heightened arousal. |
| **Kamin’s Blocking Effect** | The failure to condition a new CS when it is presented alongside an already established predictor of the US, because the new stimulus provides no unique information value. |
| **Compensatory Response Theory** | The mechanism where environmental CS cues trigger an automatic physiological response opposite to an expected drug US, generating tolerance and overdose vulnerability in novel settings. |
| **Latent Inhibition** | The experimental finding that a familiar stimulus is much harder to establish as a conditioned stimulus than a novel stimulus due to prior non-informative exposure. |
| **Discriminative Stimulus ($\text{S}^D$)** | An antecedent cue signaling whether a voluntary operant response will be reinforced or punished. |
| **Variable Ratio Schedule** | An intermittent reinforcement schedule where rewards are delivered after an unpredictable, average number of responses, yielding high, steady rates and extreme resistance to extinction. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Behavioral Acquisition / Learning"] --> B["Implicit Learning Systems"]
    
    B --> C["Non-Associative Learning"]
    C --> C1["Habituation: Decreased response to repeated neutral stimulus"]
    C --> C2["Sensitization: Increased response to repeated high-arousal stimulus"]
    
    B --> D["Classical Conditioning"]
    D --> D1["Acquisition & Information Value / Blocking"]
    D --> D2["Temporal Arrangements: Delayed > Trace > Simultaneous > Backward"]
    D --> D3["Preparatory & Compensatory Response Theory"]
    
    B --> E["Operant Conditioning"]
    E --> E1["Positive/Negative Reinforcement (Increases Behavior)"]
    E --> E2["Positive/Negative Punishment (Decreases Behavior)"]
    E --> E3["Schedules: FR, VR, FI, VI"]
```

---

## 4. Quantitative & Statistical Formalism

*(Note: Direct quantitative formulas or mathematical modeling equations are not formally presented in the source slide decks or lecture notes for Lecture 03; behavioral contingencies are operationalized qualitatively through conditioning matrices and schedules.)*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Biological Constraints & Taste Aversion
> In the classic Garcia and Koelling (1966) "Bright Shiny Water" experiment, why were rats unable to learn an association between a sweet taste and an electrical shock, despite easily learning it when paired with lithium chloride-induced nausea?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** **Biological Preparedness.** Animals possess intrinsic evolutionary biases (hardwiring) that make certain cue-consequence combinations vastly easier to acquire than others based on natural survival niches. Rats naturally associate internal visceral distress (nausea) with ingested substances (taste), and external bodily damage (pain/shock) with external environmental cues (lights/clicks), making cross-modal pairings biologically constrained and extremely difficult or impossible to learn.

---

> [!question] Drill 2: Classical Conditioning & Drug Overdose
> Joseph drinks coffee daily on his home patio, which acts as a conditioned stimulus ($\text{CS}$). According to the preparatory/compensatory response theory, what physiological effect occurs when Joseph drinks the exact same amount of coffee in a novel coffee shop for the first time?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** **A) He will feel a stronger effect from caffeine due to reduced compensatory response.** 
> > *Explanation:* In his habitual environment, environmental $\text{CS}$ cues trigger a compensatory physiological response that counteracts caffeine's stimulant effects (contributing to tolerance). In a novel environment, these predictive $\text{CS}$ cues are absent, meaning the body fails to mount the pre-emptive compensatory response, causing the unmitigated drug effect to feel significantly stronger.

---

> [!question] Drill 3: Operant Matrix Classification
> Michelle dislikes when her boyfriend Joel talks to other girls at parties. When Joel does this, Michelle ignores him all night. Eventually, Joel stops talking to other girls at parties. Which operant contingency does this represent from Joel's perspective?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** **Negative Punishment.** 
> > *Explanation:* Punishment is defined by a *decrease* in future behavior (Joel stops talking to other girls). Because Michelle *removes* a desirable stimulus (her attention and social engagement) contingent upon his behavior, it constitutes **negative punishment** (removal of a positive stimulus to decrease behavior).

---

> [!question] Drill 4: Reinforcement Schedules
> Why do individuals persist at using ineffective pickup lines or playing slot machines despite extremely low rates of overall success?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** **Variable Ratio (VR) Schedule.** 
> > *Explanation:* Reinforcement delivered after an unpredictable, average number of responses defines a Variable Ratio schedule. VR schedules generate very high, steady response rates and render behaviors **extremely resistant to extinction**, because the organism never knows which specific trial will yield the reward.

---

> [!question] Drill 5: Classical Conditioning Information Value
> During classical conditioning training, researcher Kamin paired a tone with a shock until the rat fully learned the association. Next, he paired both a tone *and* a light together with the shock, but found that the rat developed zero conditioned fear to the light. What phenomenon explains this result?
> 
> > [!faq]- Click to reveal solution
> > **Answer:** **Blocking Effect (Information Value).** 
> > *Explanation:* For conditioning to occur, the conditioned stimulus must provide unique, non-redundant predictive information about the unconditioned stimulus. Because the tone already perfectly predicted the shock, the light provided zero new informational value, blocking the acquisition of a new conditioned response to the light.