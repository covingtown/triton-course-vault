# COGS 101C — Lecture 03: Phonology

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture explores **phonology**, the cognitive and structural organization of sound systems in human language. Moving beyond raw physical acoustics (**phonetics**), phonology investigates how continuous acoustic variations are mapped onto discrete mental categories (**phonemes**). Key topics include contrastive versus complementary distribution, allophonic variation, formal phonological rules (assimilation, dissimilation, aspiration, deletion, insertion), the psychological reality of categorical perception via Voice Onset Time (VOT), and language-specific **phonotactic constraints** governing legal syllable structures and consonant clusters `(Slides 1–52)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Phonetics vs. Phonology & Phonemic Inventories `(Slides 3–7)`
- **Phonetics:** The study of physical speech sounds, describing all potential sounds producible by the human vocal tract. Represents the minimal unit of language `(Slide 3)`.
- **Phonology:** The study of how sounds are organized within a language, how they interact, and how sound systems differ cross-linguistically. Defined formally as *"The study of the sound system of a language, how the particular sounds contrast in each language to form an integrated system for encoding information, and how such systems differ from one language to another"* `(Slide 3)`.
- **Phonemic Inventory:** Each human language selects a restricted subset of all possible phones to encode words. These mental units are **phonemes** `(Slide 4)`.
- **Phoneme:** The smallest unit of speech that leads to meaningful contrasts between words; it is a **mental category/representation** denoted by slashes (e.g., `/t/`) `(Slides 5, 7)`. Two sounds are distinct phonemes if substituting one for the other in the same phonetic environment changes word meaning (e.g., *tank* `/tæŋk/` vs. *dank* `/dæŋk/`) `(Slide 5)`.
- **Phone:** The actual **physical sound** being produced and literally pronounced, denoted by square brackets (e.g., `[t]`) `(Slide 7)`.
- **Minimal Pairs:** Two or more words that are identical in sound except for one phoneme occurring in the exact same position (e.g., *pain*, *bane*, *main* proving `/p/`, `/b/`, and `/m/` are distinct English phonemes). Orthography is ignored; analysis relies strictly on acoustic/phonetic sound structure `(Slide 6)`.
- **Contrastive vs. Noncontrastive:** 
  - **Contrastive:** Sounds used to differentiate word meanings in a language `(Slide 7)`.
  - **Noncontrastive:** Sounds not used to differentiate word meanings `(Slide 7)`.

### Cross-Linguistic Variation & Allophones `(Slides 8–12)`
- **Allophones:** Different physical pronunciations of the *same* underlying phoneme. They are noncontrastive, create no meaning differences, and lack minimal pairs `(Slide 12)`.
- **Analogy:** Allophones are functionally equivalent to upper- and lower-case letters ("Apple" vs. "apple" use different physical glyphs "A" and "a" for the same abstract letter), or Clark Kent and Superman `(Slide 12)`.
- **Cross-Linguistic Phoneme Mapping (`Slides 8–11`):**
  - **Korean:** The sounds `[l]` and `[r]` (specifically the alveolar tap `[ɾ]`) are allophones of a *single* phoneme `/l/` (e.g., `[pul]` for fire, `[puɾi]` for nominative fire). Conversely, English treats `/l/` and `/r/` as separate, contrastive phonemes `(Slides 8–9)`.
  - **Hindi:** The sounds `[p]` and `[pʰ]` (aspirated bilabial stop) are allophones of a *single* phoneme in English (e.g., *pat* `[pʰæt]` vs. *stop* `[stɑp]`), but represent **separate, contrastive phonemes** in Hindi (e.g., *phal* `[pʰəl]` for fruit vs. *pal* `[pəl]` for moment) `(Slides 10–11)`.

### Distributional Analysis: Contrastive vs. Complementary `(Slides 13–15)`
- **Contrastive Distribution:** The occurrence of sounds in a language such that their use distinguishes word meanings, indicating they are phones of **separate phonemes** `(Slide 13)`.
- **Complementary Distribution:** The occurrence of sounds in a language such that they are **never found in the same phonetic environment** and their occurrence can be predicted entirely by specific phonetic contexts. They are **allophones of the same phoneme** `(Slide 13)`.
- **Methodology for Phonological Problem Solving (`Slide 14`):**
  1. Read instructions and identify target phones.
  2. Inspect the dataset for minimal pairs.
  3. If minimal pairs are found $\rightarrow$ **Contrastive distribution** $\rightarrow$ Separate phonemes.
  4. If no minimal pairs exist $\rightarrow$ Test for **complementary distribution** and derive conditioning environments/rules.

### English Plural Morphology & Phonological Conditioning `(Slides 16–21)`
- The English plural morpheme `/s/` undergoes predictable allophonic variation based on the voicing and place of the preceding segment `(Slide 16)`:
  - Pronounced `[s]` after voiceless obstruents (e.g., *cats*, *hats*, *weeks*) `(Slide 19)`.
  - Pronounced `[z]` after voiced sonorants and obstruents (e.g., *dogs*, *dads*, *webs*) `(Slide 19)`.
  - Pronounced `[əz]` after sibilants (e.g., *glasses*, *mazes*, *places*) `(Slide 19)`.
- **Natural Classes:** Phonemes that share a common set of distinctive features (derived from rows/columns of the IPA chart), used to write maximally general phonological rules rather than long itemized lists `(Slide 20)`.

### Types of Phonological Rules `(Slides 22–27)`
1. **Assimilation:** A phoneme becomes *more similar* to neighboring phonemes. 
   - *Voicing Assimilation:* English plural suffix matches the voicing of the preceding segment `(Slide 23)`.
   - *Place Assimilation:* English prefix *in-* assimilates its nasal place of articulation to following consonants (`/n/` $\rightarrow$ `[m]` before bilabials like *impossible*; remains `[n]` before alveolars like *indeed*) `(Slide 23)`.
2. **Dissimilation:** A phoneme becomes *less similar* to neighboring phonemes.
   - *Greek Example:* Stops become fricatives when followed by other stops (`/epta/` $\rightarrow$ `[efta]`; `/p/` $\rightarrow$ `[f]` / `___ t`) `(Slide 24)`.
3. **Aspiration:** Voiceless stop consonants are produced with a puff of breath (breathy release) at the beginning of stressed syllables in English (*pat* `[pʰæt]`, *top* `[tʰap]`, contrasted with unaspirated `[p]` in *stop*) `(Slide 25)`.
4. **Deletion:** Phonemes are omitted in rapid or unstressed speech (e.g., `/h/` deletion in unstressed pronouns: *"He handed her his hat"* $\rightarrow$ `[hi hændəd r̩ ɪz æt]`) `(Slide 26)`.
5. **Insertion:** A phoneme is inserted between adjacent phonemes, typically to ease articulatory transition between difficult clusters.
   - *Nasals + Fricatives:* Insert a voiceless stop sharing the nasal's place of articulation (*dance* `/dæns/` $\rightarrow$ `[dænts]`; *strength* `/stɹɛŋθ/` $\rightarrow$ `[stɹɛŋkθ]`) `(Slide 27)`.

### Perception of Phonemes & Categorical Perception `(Slides 28–39)`
- **The Perception Problem:** Human vocal tracts produce an infinite, continuous physical space of phones. Language requires mapping this continuous physical continuum onto discrete mental categories (**phonemes**) `(Slide 28)`.
- **Psychological Reality:** The phoneme functions as an abstract, platonic mental ideal (slashes `/t/`), whereas allophones represent physically variable instantiations affected by speaker pitch, voice, and accent `(Slide 29)`.
- **Categorical Perception:** A phenomenon where continuous physical stimuli are perceived as belonging to discrete categories. Differences *within* a category are compressed, while differences *across* category boundaries are sharply expanded `(Slide 30)`. Infants are born capable of perceiving all global phonetic distinctions, but specialize by losing non-native allophonic boundaries `(Slide 30)`.
- **Empirical Evidence (Voice Onset Time - VOT):**
  - VOT measures the precise temporal lag between the release of a stop consonant and the onset of vocal fold vibration `(Slide 31)`.
  - For example, voiced `[g]` has a short VOT, whereas voiceless `[k]` has a longer VOT `(Slide 31)`.
  - Synthetic speech experiments varying VOT along a continuum (e.g., 0ms to 60ms) demonstrate that listeners do not perceive a linear acoustic gradient; instead, identification curves show a sharp step-function at the **phonemic category boundary** `(Slides 32–38)`.
  - Non-human animals (e.g., chinchillas) and other sensory domains (e.g., color perception) also exhibit categorical perception `(Slide 39)`.

### Phonotactics `(Slides 40–50)`
- **Phonotactics:** Language-specific rules governing the permissible sequential ordering and combination of phones and syllables `(Slide 42)`.
- **Phonotactic Constraints:** Constraints dictating which sound sequences are legal versus illegal in a given language. Native speakers show high consensus on accidental gaps versus true phonotactic violations `(Slide 42)`.
- **English Syllable Structure & Cluster Rules (`Slides 46–47`):**
  - **CC Onsets:** First consonant must be a stop or fricative; second must be a liquid or glide (e.g., *flew*, *crafts*) `(Slide 46)`.
  - **CCC Onsets:** First consonant *must* be `[s]`, second must be a voiceless stop, third must be a liquid or glide (e.g., *strengths*) `(Slide 46)`.
  - **Codas:** The velar nasal `[ŋ]` is strictly restricted to coda position (e.g., *king*) `(Slide 46)`.
  - **Illegal Clusters (Examples):** `*mbotto` (illegal initial nasal cluster), `*psore` (illegal initial stop-sibilant cluster), `*flezk` (illegal coda cluster) `(Slide 47)`.
- **Cross-Linguistic Variation:** Other languages permit massive consonant clusters (e.g., Polish allows 5–6 initial consonants like `/zvzgl/`, `/mpstf/`; Georgian permits 6+ like `/gvprtskvni/`, `/mts'vrtneli/ "trainer") `(Slide 49)`.
- **Foreign Accents & Transfer:** Native phonotactic constraints strongly influence L2 acquisition. For instance, Spanish phonotactics prohibit initial `[s]` before stops, causing native Spanish speakers to insert an epenthetic vowel (*string* $\rightarrow$ *estring*) `(Slide 50)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Phonetics** | The study of physical speech sounds, describing all potential acoustic and articulatory sounds producible by the human vocal tract as the minimal unit of language. |
| **Phonology** | The study of the abstract sound system of a language, how particular sounds contrast to encode information, and how sound systems differ cross-linguistically. |
| **Phoneme** | The smallest mental unit of speech that leads to meaningful contrasts between words; an abstract mental category denoted by slashes (e.g., `/t/`). |
| **Phone** | The actual, physical speech sound produced in the real world during utterance, denoted by square brackets (e.g., `[t]`). |
| **Minimal Pairs** | Two or more words that are identical in sound except for a single phoneme occurring in the exact same phonetic position, proving contrastive phonemic status. |
| **Contrastive Distribution** | The occurrence of speech sounds in a language such that substituting one for the other changes word meaning, proving they belong to separate phonemes. |
| **Complementary Distribution** | The occurrence of speech sounds such that they never appear in the same phonetic environment and their occurrence is strictly predictable by context (allophones). |
| **Allophones** | Predictable, physically distinct pronunciations of the same underlying phoneme that do not alter word meaning and lack minimal pairs. |
| **Natural Classes** | Groups of phonemes that share common distinctive features derived from IPA chart rows and columns, enabling generalized phonological rules. |
| **Assimilation** | A phonological process where a phoneme becomes physically more similar to a neighboring phoneme (e.g., voicing or place assimilation). |
| **Dissimilation** | A phonological process where a phoneme becomes less similar to a neighboring phoneme (e.g., Greek stops becoming fricatives before stops). |
| **Aspiration** | The production of a voiceless stop consonant with an audible breathy release (puff of air) at the beginning of stressed syllables in English (`[pʰ]`). |
| **Categorical Perception** | A perceptual phenomenon where continuous physical stimuli (like VOT) are perceived as discrete categories, compressing intra-category differences and expanding inter-category boundaries. |
| **Voice Onset Time (VOT)** | The precise temporal duration (measured in milliseconds) between the release of a stop consonant and the onset of vocal fold vibration. |
| **Phonotactics** | Language-specific structural rules and constraints governing permissible sequential combinations and orderings of phones and syllables. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Continuous Acoustic Speech Signal"] --> B["Perceptual System Input"]
    B --> C{"Phonological Analysis"}
    C -->|"Minimal Pairs Found"| D["Contrastive Distribution"]
    C -->|"Mutually Exclusive Environments"| E["Complementary Distribution"]
    
    D --> F["Separate Phonemes <br> (e.g., /t/ vs /d/)"]
    E --> G["Allophones of Same Phoneme <br> (e.g., [p"] vs["pʰ"])"]
    
    H["Voice Onset Time (VOT) Continuum"] --> I["Categorical Perception Mechanism"]
    I --> J["Perceptual Boundary Threshold"]
    J -->|"Below Threshold"| K["Perceived as Voiced /b/ or /g/"]
    J -->|"Above Threshold"| L["Perceived as Voiceless /p/ or /k/"]
    
    M["Phonotactic Constraints"] --> N["Syllable Structure Rules"]
    N --> O["Onset Rules <br> (CC, CCC restrictions)"]
    N --> P["Coda Rules <br> (e.g., [ŋ"] restriction)"]
```

---

## 4. Quantitative & Statistical Formalism

*(Note: While formal quantitative modeling of speech categorization utilizes logistic psychometric functions, explicit mathematical equations were not introduced in Lecture 3. Below is the standard psychometric identification function modeling categorical perception identification probabilities).*

The probability $P(/p/)$ of identifying a speech token along a Voice Onset Time (VOT) continuum as a voiceless stop is standardly modeled using a logistic function:

$$P(/p/) = \frac{1}{1 + e^{-k(\text{VOT} - \text{VOT}_0)}}$$

Where:
- $\text{VOT}$ = Voice onset time in milliseconds.
- $\text{VOT}_0$ = The phonemic category boundary threshold (point of 50% crossover).
- $k$ = Slope parameter governing the steepness of the categorical perception boundary shift.

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Phonemic Analysis & Minimal Pairs
> A linguist analyzing an unwritten indigenous language discovers the words `[pat]` (meaning "leaf") and `[bat]` (meaning "stone"). Furthermore, `[pat]` and `[patʰ]` (with an aspirated release) are found to occur in free variation with no change in meaning. Based on phonological theory, what is the phonemic status of `[p]` and `[b]`, and what is the status of `[p]` and `[pʰ]`?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. **`[p]` and `[b]` are in contrastive distribution:** Because `[pat]` and `[bat]` form a minimal pair (identical except for the initial segment, which shifts word meaning), `[p]` and `[b]` are distinct phonemes (`/p/` and `/b/`) in this language.
> > 2. **`[p]` and `[pʰ]` are allophones of the same phoneme:** Because they occur in free variation without altering word meaning (noncontrastive), they represent allophonic variants of a single underlying phoneme (analogous to English /p/ allophones).

> [!question] Drill 2: Complementary Distribution vs. Contrastive Distribution
> You are given a dataset where phone `[x]` always appears immediately before high vowels (`[i]`, `[u]`), while phone `[h]` never appears before high vowels and only appears before low vowels (`[a]`, `[æ]`). The two sounds never occur in identical phonetic environments. Are `[x]` and `[h]` allophones of the same phoneme or separate phonemes, and what distribution do they exhibit?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > They are in **complementary distribution** and represent **allophones of the same phoneme**. Because they are never found in the same phonetic environment and their occurrences are strictly predictable by context (high vs. low vowels), they do not form minimal pairs and do not contrastively signal differences in word meaning.

> [!question] Drill 3: Categorical Perception & Voice Onset Time
> In a categorical perception experiment using synthesized speech along a VOT continuum from 0ms to 60ms, a monolingual English speaker hears stimuli at 10ms, 15ms, 40ms, and 45ms. If 10ms and 15ms are judged as identical sounding, but 15ms and 40ms are judged as categorically different sounds, what psychological phenomenon explains this, and what happens to within-category acoustic differences?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > This demonstrates **categorical perception**. Differences *within* a category (e.g., 10ms vs. 15ms) are perceptually compressed, causing listeners to hear them as the same phoneme. Differences *across* the category boundary (e.g., 15ms vs. 40ms, straddling the phonemic boundary) are sharply expanded, allowing listeners to effortlessly map continuous acoustic inputs onto discrete mental phonemes (`/b/` vs. `/p/`).

> [!question] Drill 4: Phonotactic Constraints & Syllable Structure
> A native English speaker is asked to evaluate two nonsense words as potential English vocabulary items: `[spɹɪŋk]` and `[ŋbɪt]`. The speaker immediately rejects `[ŋbɪt]` as impossible, while accepting `[spɹɪŋk]` as phonotactically legal. Using your knowledge of English phonotactics, explain why `[ŋbɪt]` violates English phonotactic constraints.
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > `[ŋbɪt]` violates English **phonotactic constraints** regarding the distribution of the velar nasal `[ŋ]`. In English, the phone `[ŋ]` can **only** occur in syllable coda position (e.g., *king*, *strength*), never as an onset at the beginning of a syllable. Placing `[ŋ]` in onset position before a vowel violates the language-specific structural rules governing permissible phone sequences.