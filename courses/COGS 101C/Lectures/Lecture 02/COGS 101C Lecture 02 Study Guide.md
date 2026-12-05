# COGS 101C Lecture 02: Phonetics

## What this lecture is about

Phonetics is the subfield of linguistics that systematically studies the sounds of human speech ([[COGS 101C Lecture 02 Slides.pdf#page=3|S3]]). It sits first in the list of levels of linguistic analysis, ahead of phonology, morphology, syntax, semantics and pragmatics ([[COGS 101C Lecture 02 Slides.pdf#page=2|S2]]). You learn to describe a speech sound three ways: how it is produced, how it travels, and how it is received. Then you learn the International Phonetic Alphabet (IPA), which is based on the way sounds are produced in the human vocal tract ([[COGS 101C Lecture 02 Slides.pdf#page=16|S16]]), and the suprasegmental features such as stress and tone that go on top of phones ([[COGS 101C Lecture 02 Slides.pdf#page=32|S32]]).

## Three branches, one speech chain

Phonetics splits by what part of the journey of a sound you study ([[COGS 101C Lecture 02 Slides.pdf#page=3|S3]]):

| Branch | What it studies |
| --- | --- |
| Articulatory phonetics | How speech sounds are produced |
| Acoustic phonetics | How speech sounds are transmitted |
| Auditory phonetics | How speech sounds are received |

The speech chain pictures the whole journey from speaker to listener. The speaker's brain sends commands along motor nerves to the vocal muscles. The sound waves travel through the air. A feedback link carries the sound back to the speaker's own ear, and the listener's ear sends the signal along sensory nerves to the listener's brain ([[COGS 101C Lecture 02 Slides.pdf#page=4|S4]]).

```mermaid
flowchart LR
    A["Linguistic level (speaker)"] --> B["Physiological level (speaker)"]
    B --> C["Acoustic level"]
    C --> D["Physiological level (listener)"]
    D --> E["Linguistic level (listener)"]
```

([[COGS 101C Lecture 02 Slides.pdf#page=4|S4]])

## Acoustic phonetics: sound and spectrograms

Sound is the movement of air molecules: regions where molecules are bunched together alternate with regions where they are spread out, and that pattern travels to the ear ([[COGS 101C Lecture 02 Slides.pdf#page=5|S5]]).

> [!figure] Diagram: air molecules and the matching wave
> Bunched-up and spread-out bands of dots travel toward an ear, with a repeating wave drawn beneath them. Each bunched band lines up with a peak of the wave, so the wave is a picture of air movement. ([[COGS 101C Lecture 02 Slides.pdf#page=5|S5]])

Two displays turn a recording of speech into a picture. A **waveform** plots amplitude against time. A **spectrogram** plots frequency against time ([[COGS 101C Lecture 02 Slides.pdf#page=6|S6]]).

> [!definition] Spectrogram
> A display with time along the horizontal axis and frequency up the vertical axis. A darker color means higher amplitude/intensity ([[COGS 101C Lecture 02 Slides.pdf#page=7|S7]]).

Why bother? Speech sounds have distinctive patterns of frequency spectra, which linguists call **formants**. The stripes in a spectrogram are the frequency spectra present in a given sound ([[COGS 101C Lecture 02 Slides.pdf#page=8|S8]]). That is what lets you recognize a sound, and even tell vowels apart, from its spectrogram.

> [!figure] Spectrograms: formants of vowels
> Eight small spectrograms, one per vowel ([i], [ɪ], [ɛ], [æ], [ɑ], [ɔ], [ʊ], [u]), each show dark horizontal bands at different heights, marked with arrows. A second pair of larger spectrograms has red dots tracing the bands. Each vowel has its own arrangement of bands. ([[COGS 101C Lecture 02 Slides.pdf#page=8|S8]])

> [!figure] Waveform above a spectrogram of one utterance
> The top panel plots amplitude over about 2.6 seconds, and the bottom panel plots frequency (up to about 5000 Hz) over the same time. Bursts of energy in the waveform line up with dark patches in the spectrogram. ([[COGS 101C Lecture 02 Slides.pdf#page=6|S6]])

## Articulatory phonetics: how speech is produced

Humans produce speech by bringing air from the lungs through the larynx, where the vocal folds might or might not vibrate. The articulators then shape that airflow ([[COGS 101C Lecture 02 Slides.pdf#page=41|S41]]). The articulators are the tongue, upper and lower lips, upper teeth, alveolar ridge (upper gum ridge), hard palate, velum (soft palate), uvula, pharyngeal wall and glottis (the space between the vocal cords). You do not need to memorize this list ([[COGS 101C Lecture 02 Slides.pdf#page=9|S9]]).

> [!figure] Photo and MRI: vocal folds and vocal tract
> One slide shows the vocal folds seen from above, and another shows an MRI of the vocal tract as someone speaks. Both link to videos. ([[COGS 101C Lecture 02 Slides.pdf#page=10|S10]], [[COGS 101C Lecture 02 Slides.pdf#page=11|S11]])

> [!figure] Diagram: side view of the vocal tract
> A cutaway of the head labels the nasal cavity, tongue, spine, vocal folds, esophagus (food) and trachea (air), with air flowing up from the trachea through the mouth. ([[COGS 101C Lecture 02 Slides.pdf#page=12|S12]])

A hands-on walk-through of the tract, from the front to the back ([[COGS 101C Lecture 02 Slides.pdf#page=41|S41]]):

- Lips: rounding your lips while saying "aaaaa" changes the vowel. Blocking airflow with the lips gives the consonants [b] and [p]. [[COGS 101C Lecture 02 Slides.pdf#page=41|S41]]
- Teeth: the tip of the tongue between the teeth gives [θ] and [ð]. The top teeth against the bottom lip give [f] and [v]. [[COGS 101C Lecture 02 Slides.pdf#page=41|S41]]
- Hard palate (the bony roof of the mouth): English has few palatal sounds, but the tongue rises toward the palate for the glide [j]. [[COGS 101C Lecture 02 Slides.pdf#page=41|S41]]
- Alveolar ridge: the tip of the tongue blocking airflow here gives [t] and [d]. [l] and [n] are also made here, and some people make [s] and [z] here too. [[COGS 101C Lecture 02 Slides.pdf#page=41|S41]]
- Velum (soft palate): when airflow is blocked in the mouth but allowed through the nasal cavity, you get the nasals [m], [n] and [ŋ]. Pulling the velum away from the back of the throat lets air into the nose. [[COGS 101C Lecture 02 Slides.pdf#page=41|S41]]
- Tongue body against the velum gives [k] and [ɡ].
- Uvula and pharynx: English doesn't use these articulators in its set of speech sounds. [[COGS 101C Lecture 02 Slides.pdf#page=41|S41]]

Every different configuration of the articulators leads to a different acoustic output ([[COGS 101C Lecture 02 Slides.pdf#page=41|S41]]).

## Phones and why we need the IPA

**Phones** are speech sounds ([[COGS 101C Lecture 02 Slides.pdf#page=12|S12]]). Ordinary spelling is a poor way to write them down, because English orthography is not very transparent: the mappings between letters and sounds are not obvious ([[COGS 101C Lecture 02 Slides.pdf#page=14|S14]]).

> [!definition] Orthography
> The conventional spelling system of a language ([[COGS 101C Lecture 02 Slides.pdf#page=15|S15]]).

A phonetic alphabet would have a one-to-one correspondence between symbol and sound, and English orthography does not do this ([[COGS 101C Lecture 02 Slides.pdf#page=15|S15]]):

- "cake" and "certain" both start with the same letter but start with different phones, [k] and [s]. [[COGS 101C Lecture 02 Slides.pdf#page=15|S15]]
- "sea" and "see" are spelled with different letters but have the same phones, [si]. [[COGS 101C Lecture 02 Slides.pdf#page=15|S15]]

> [!figure] Cartoon: "ghoti"
> A cartoon fish captioned "ghoti" makes the point about spelling. Beneath it, the underlined letters in Enough ("gh" as "f"), Women ("o" as "i") and Nation ("ti" as "sh") show how letters can stand for unexpected sounds. ([[COGS 101C Lecture 02 Slides.pdf#page=14|S14]])

> [!definition] International Phonetic Alphabet (IPA)
> A standardized representation of speech sounds in written form, with a 1-to-1 sound-to-symbol correspondence, based on the way sounds are produced in the human vocal tract ([[COGS 101C Lecture 02 Slides.pdf#page=16|S16]]).

Every "letter" on the IPA chart is a symbol for a speech sound ([[COGS 101C Lecture 02 Slides.pdf#page=29|S29]]).

> [!figure] Chart: the IPA consonant table and vowel diagram
> On the left, a grid with places of articulation as columns (Bilabial, Labiodental, Dental, Alveolar, Post-alveolar, Retroflex, Palatal, Velar, Uvular, Pharyngeal, Glottal) and manners as rows (Plosive, Nasal, Trill, Tap or flap, Fricative, Lateral fricative, Approximant, Lateral approximant). On the right, a vowel diagram arranged front to back and high to low. Some cells are shaded grey; shading marks articulations judged to be impossible ([[COGS 101C Lecture 02 Slides.pdf#page=18|S18]]). ([[COGS 101C Lecture 02 Slides.pdf#page=17|S17]], [[COGS 101C Lecture 02 Slides.pdf#page=22|S22]])

Different languages have different inventories of sounds. A version of the consonant chart highlights which consonants English uses, which Mandarin uses, and which both use ([[COGS 101C Lecture 02 Slides.pdf#page=18|S18]]).

> [!figure] Chart: consonants used in English, Mandarin, or both
> The same consonant grid is color-coded: red marks English consonants, blue marks Mandarin, purple marks both. Many cells are purple (for example [m], [p], [b], [k], [g], [f], [s], [j], [l]), while some are English only (for example [θ], [ð], [h]) or Mandarin only (for example [ʂ], [ʐ]). ([[COGS 101C Lecture 02 Slides.pdf#page=18|S18]])

## Consonants

> [!definition] Consonant
> A speech sound produced with constriction/closure somewhere in the vocal tract. Three features define it: **place** (where is the constriction?), **manner** (what type of constriction?) and **voicing** (are the vocal cords vibrating?) ([[COGS 101C Lecture 02 Slides.pdf#page=19|S19]]).

Place and manner correspond to the chart's layout: places are the columns and manners are the rows ([[COGS 101C Lecture 02 Slides.pdf#page=21|S21]], [[COGS 101C Lecture 02 Slides.pdf#page=25|S25]]). Neither list needs to be memorized.

### Place of articulation

Place is where the constriction is made ([[COGS 101C Lecture 02 Slides.pdf#page=20|S20]]).

| Place | How it is made | Examples |
| --- | --- | --- |
| Bilabial | two lips touch each other | [b] [m] |
| Labiodental | lips touch teeth | [f] [v] |
| Dental | tongue touches teeth | [θ] "th" |
| Alveolar | tongue touches alveolar ridge | [d] [n] |
| Post-Alveolar | tongue touches behind ridge | [ʃ] "sh" |
| Retroflex | tongue is curled so the bottom of it touches the post-alveolar region [[COGS 101C Lecture 02 Slides.pdf#page=21\|S21]] | |
| Palatal | tongue touches hard palate | [ j ] "yuh" |
| Velar | tongue touches velum (soft part near the back) | [k] [g] [ŋ] |
| Uvular | tongue touches back of velum | |
| Pharyngeal | tongue touches back of throat | |
| Glottal | produced by your vocal chords | [ʔ] "uh-oh" |

([[COGS 101C Lecture 02 Slides.pdf#page=21|S21]])

> [!figure] Vocal-tract sketches and spectrograms: /ba/, /da/, /ga/
> Three side-view sketches of the mouth with a red arrow at the point of constriction (lips for /ba/, further back for /da/, back of the mouth for /ga/), each above its spectrogram. Changing the place of constriction changes the spectrogram. ([[COGS 101C Lecture 02 Slides.pdf#page=20|S20]])

### Manner of articulation

Manner is the type of constriction ([[COGS 101C Lecture 02 Slides.pdf#page=23|S23]]).

| Manner | What happens | Examples |
| --- | --- | --- |
| Stops / Plosives | closure, totally stop airflow | |
| Fricatives | very constricted airflow | |
| Affricates | a stop immediately followed by a fricative | [tʃ] "church", [dʒ] judge |
| Nasals | vocal tract is completely closed and air comes out the nose [[COGS 101C Lecture 02 Slides.pdf#page=25\|S25]] | [m] [n] [ŋ] |
| Taps / Flaps | tongue quickly touches roof | [ɾ], as in "butter" |
| Trills | series of short bursts of air | [ʙ] [r] |
| Liquids (aka lateral approximates) | closure is not complete (there are "side passages" for air to go through) [[COGS 101C Lecture 02 Slides.pdf#page=25\|S25]] | |
| Glides | slight closure, almost vowels | [w] [j] |

([[COGS 101C Lecture 02 Slides.pdf#page=25|S25]])

Manner shows up acoustically. Fricatives have only a few frequencies present and can continue for a long time. Stops have many different frequencies present and happen very quickly ([[COGS 101C Lecture 02 Slides.pdf#page=24|S24]]).

> [!figure] 3-D spectrograms: fricatives versus stops
> The left panel shows broad horizontal bands that persist for a stretch of time (fricatives). The right panel shows tall, narrow vertical bursts spread across many frequencies (stops). ([[COGS 101C Lecture 02 Slides.pdf#page=24|S24]])

### Voicing

Consonants are also distinguished by voicing, whether or not your vocal chords are vibrating. "Voiced" means with vibration; "voiceless" (or unvoiced) means without. Voiced sounds are on the right within each pair of cells on the IPA chart ([[COGS 101C Lecture 02 Slides.pdf#page=26|S26]]).

English has many voiced/voiceless pairs, such as [s] and [z], and [θ] and [ð] (as in "three" and "there") ([[COGS 101C Lecture 02 Slides.pdf#page=26|S26]]).

> [!example] Worked example: naming features of a phone
> To place [θ]: the tongue touches the teeth, so its place is dental ([[COGS 101C Lecture 02 Slides.pdf#page=21|S21]]). Its voicing is the other half of a pair: [θ] and [ð] are a voiceless/voiced pair, as in "three" and "there" ([[COGS 101C Lecture 02 Slides.pdf#page=26|S26]]). To place [m]: the two lips touch, so it is bilabial ([[COGS 101C Lecture 02 Slides.pdf#page=21|S21]]), and the vocal tract is completely closed with air coming out the nose, so it is a nasal ([[COGS 101C Lecture 02 Slides.pdf#page=25|S25]]).

Not every language's sounds look like English's. Khoisan, for instance, has click consonants, and the word Khoisan is written in IPA as [kxʰoesaːn] ([[COGS 101C Lecture 02 Slides.pdf#page=30|S30]]).

## Vowels

> [!definition] Vowel
> A speech sound produced without constriction (just tongue position). Three features define it: **height** (how close is the tongue to the roof of the mouth?), **backness** (how close is the tongue to the front or back of the mouth?) and **rounding** (are the lips rounded or not?) ([[COGS 101C Lecture 02 Slides.pdf#page=27|S27]]).

The English vowel chart lays vowels out by height (high, mid, low) and backness (front, central, back). All the back vowels shown except the lowest one are marked rounded ([[COGS 101C Lecture 02 Slides.pdf#page=28|S28]]).

| Height | Front | Central | Back (rounded vowels boxed on slide) |
| --- | --- | --- | --- |
| High | [i] Beat | | [u] Food |
| High | [ɪ] Bit | | [ʊ] Foot |
| Mid | [e] Bait | [ə] "uh" (sofa) | [o] Foe |
| Mid | [ɛ] Bet | | [ɔ] Fraught |
| Low | [æ] Bat | | [ɑ] Frog |

([[COGS 101C Lecture 02 Slides.pdf#page=28|S28]])

> [!figure] Diagram: tongue positions for English vowels
> Two side views of the mouth show a colored line for the tongue shape of each vowel. For the front vowels ([i], [e], [ɛ], [a]) and the back vowels ([u], [o], [ɔ], [ɑ]) the tongue's highest point moves lower as you go down the list. ([[COGS 101C Lecture 02 Slides.pdf#page=28|S28]])

Some languages also have nasal vowels: say an "aaaaa" vowel, then make it nasal, [ããããã] ([[COGS 101C Lecture 02 Slides.pdf#page=41|S41]]).

> [!warning] Common confusion: consonant features versus vowel features
> Consonants vary in place, manner and voicing. Vowels vary in height, backness and rounding. The reason is that consonants involve a constriction or closure of airflow, whereas vowels involve no constriction and differ only in tongue position ([[COGS 101C Lecture 02 Slides.pdf#page=29|S29]]).

## Suprasegmental features

Suprasegmental features go "on top" of phones. They are like the "style" of production. There are four: length, stress, intonation and tone ([[COGS 101C Lecture 02 Slides.pdf#page=32|S32]]).

### Length

Some phones can be produced for a long time, and the IPA symbol for this is ː. Notice how long the [i] sound is when you say beat, bead, bees, in IPA [bit], [bid], [bis] ([[COGS 101C Lecture 02 Slides.pdf#page=33|S33]]).

Some languages use vowel length contrastively, meaning it contributes to a meaning difference. In Finnish, [muta] means "mud" and [muːta] means "some other", while [tapan] means "I kill" and [tapaːn] means "I meet" ([[COGS 101C Lecture 02 Slides.pdf#page=33|S33]]).

### Syllable structure (a detour)

A syllable has internal structure. It splits into an onset and a rhyme, and the rhyme splits into a nucleus and a coda ([[COGS 101C Lecture 02 Slides.pdf#page=34|S34]]). This detour is marked "not on quiz" ([[COGS 101C Lecture 02 Slides.pdf#page=34|S34]]).

```mermaid
flowchart TD
    S["σ"] --> O[Onset]
    S --> R[Rhyme]
    R --> N[Nucleus]
    R --> C[Coda]
```

([[COGS 101C Lecture 02 Slides.pdf#page=34|S34]])

### Stress

Syllables may be more or less stressed, written in IPA as ˈ and ˌ. The acoustic and articulatory correlates of stress are complex (length, loudness, more extreme vowels, and so on) ([[COGS 101C Lecture 02 Slides.pdf#page=35|S35]]). Compare FO-tuh-graf with fuh-TAH-grafee: the stressed syllable moves ([[COGS 101C Lecture 02 Slides.pdf#page=35|S35]]).

Stress patterns can also be used contrastively, changing the meaning of the word. In English they often distinguish nouns from verbs ([[COGS 101C Lecture 02 Slides.pdf#page=36|S36]]):

| Nouns | Verbs |
| --- | --- |
| She broke a world REH-kerd | She ruh-CORDed the play |
| The CON-vickt was innocent | They kun-VICKTed him yesterday |

([[COGS 101C Lecture 02 Slides.pdf#page=36|S36]])

### Pitch and intonation

We can talk in relatively higher and lower pitches, and pitch varies across the length of an utterance. In English, statements and questions typically have different pitch contours ([[COGS 101C Lecture 02 Slides.pdf#page=37|S37]]).

### Tone

Some languages use the pitch contours of individual syllables contrastively, so the contour changes the meaning of the word ([[COGS 101C Lecture 02 Slides.pdf#page=38|S38]]).

> [!warning] Common confusion: intonation versus tone
> Both involve pitch. Intonation is pitch across a whole utterance (in English, statements versus questions). Tone is the pitch contour of an individual syllable, used to tell words apart ([[COGS 101C Lecture 02 Slides.pdf#page=37|S37]], [[COGS 101C Lecture 02 Slides.pdf#page=38|S38]]).

Thai has 5 tones that create meaning differences ([[COGS 101C Lecture 02 Slides.pdf#page=38|S38]]):

| Tone | Example |
| --- | --- |
| MID | khā: 'to be stuck' |
| LOW | khà: 'galangal' |
| FALLING | khâ: 'value' |
| HIGH | khá: 'to trade' |
| RISING | khǎ: 'leg' |

([[COGS 101C Lecture 02 Slides.pdf#page=38|S38]])

Mandarin Chinese also uses tone contrastively ([[COGS 101C Lecture 02 Slides.pdf#page=40|S40]]):

| Syllable | Meaning | Tone |
| --- | --- | --- |
| mā | mother | First tone (flat) |
| má | numb | second tone (going up) |
| mǎ | horse | third tone (down and up) |
| mà | scold | fourth tone (going down) |
| ma | question word | neutral tone (light) |

([[COGS 101C Lecture 02 Slides.pdf#page=40|S40]])

> [!figure] Pitch-contour plots: Thai and Mandarin tones
> For Thai, a line plot shows five pitch curves (falling, high, mid, rising, low) over time. For Mandarin, a plot of pitch against time shows Tone 1 as a flat high bar, Tone 2 rising, Tone 3 dipping then rising, and Tone 4 falling steeply. ([[COGS 101C Lecture 02 Slides.pdf#page=38|S38]], [[COGS 101C Lecture 02 Slides.pdf#page=40|S40]])

## Know for the exam

- [ ] Define the branches of phonetics: articulatory (production), acoustic (transmission), auditory (reception) ([[COGS 101C Lecture 02 Slides.pdf#page=43|S43]], [[COGS 101C Lecture 02 Slides.pdf#page=3|S3]])
- [ ] Recognize a spectrogram, and know that time runs along the horizontal axis, frequency up the vertical axis, and darker color means higher amplitude ([[COGS 101C Lecture 02 Slides.pdf#page=43|S43]], [[COGS 101C Lecture 02 Slides.pdf#page=7|S7]])
- [ ] Use an IPA chart to name the features of a given phone, and to name a phone from listed features ([[COGS 101C Lecture 02 Slides.pdf#page=43|S43]])
- [ ] Explain that consonants are classified by place and manner of articulation and voicing, and vowels by height, backness and roundness ([[COGS 101C Lecture 02 Slides.pdf#page=43|S43]], [[COGS 101C Lecture 02 Slides.pdf#page=29|S29]])
- [ ] Name and give examples of suprasegmental features: length, stress, intonation, tone ([[COGS 101C Lecture 02 Slides.pdf#page=43|S43]], [[COGS 101C Lecture 02 Slides.pdf#page=32|S32]])
- [ ] Explain why English spelling is a poor phonetic alphabet and what the IPA fixes ([[COGS 101C Lecture 02 Slides.pdf#page=15|S15]], [[COGS 101C Lecture 02 Slides.pdf#page=16|S16]])
- [ ] Know that the list of articulators, the places of articulation and the manners of articulation do not need to be memorized, and that syllable structure is not on the quiz ([[COGS 101C Lecture 02 Slides.pdf#page=9|S9]], [[COGS 101C Lecture 02 Slides.pdf#page=21|S21]], [[COGS 101C Lecture 02 Slides.pdf#page=25|S25]], [[COGS 101C Lecture 02 Slides.pdf#page=34|S34]])
