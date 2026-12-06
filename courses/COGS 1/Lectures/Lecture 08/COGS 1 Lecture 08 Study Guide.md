# COGS 1 Lecture 08: The data science future of neuroscience theory

## What this lecture is about

The material is one article: Voytek's commentary on the neuromaps software package ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=1&selection=7,0,19,6|Voytek-2022 PDF p. 1]] %%q: The data science future of neuroscience theory%%). The commentary asks how neuroscience can integrate its wealth of heterogeneous brain data into theory ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=1&selection=23,0,23,38|Voytek-2022 PDF p. 1]] %%q: An approach for integrating the wealth%%). Its answer is to put many kinds of brain data into one shared spatial framework, so a single result can be compared against genes, cell types, brain dynamics and function. It also warns about the statistical trap this creates, and asks whether more data alone will be enough.

## The problem: data rich, theory poor

Suppose a neuroimaging experiment finds that activity in Brodmann area 46 grows with task demands and is higher in older than in younger adults. An expert might guess the task tapped working memory or attention, but would still not know how the result fits with neurogenetics, neurochemistry or cortical evolution ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=1&selection=30,0,30,67|Voytek-2022 PDF p. 1]] %%q: that neural activity in Brodmann area 46 scales with the demands of%%).

No single group, let alone one scientist, can hold all of this in mind, so failing to integrate it is understandable. The cost is that data and knowledge stay separate, and neuroscience gets described as "data rich but theory poor": every group collects more data and cannot fit the pieces into a unified whole ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=1&selection=57,56,58,44|Voytek-2022 PDF p. 1]] %%q: neuroscience being described as data rich but theory poor%%).

> [!definition] Data rich but theory poor
> A description of neuroscience in which many separate datasets pile up without being fitted together into a unified account of how the brain gives rise to behavior, cognition and disease ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=1&selection=57,56,58,44|Voytek-2022 PDF p. 1]] %%q: neuroscience being described as data rich but theory poor%%).

## What neuromaps does

neuromaps is an open-source Python package introduced by Markello, Hansen and colleagues, and it is the tool the commentary is about ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=1&selection=41,53,42,24|Voytek-2022 PDF p. 1]] %%q: The open-source Python package neuromaps%%). It solves several technical problems to allow easy data integration, including these two ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=1&selection=62,7,62,71|Voytek-2022 PDF p. 1]] %%q: solved several technical problems to allow easy data integration%%):

1. **Different coordinate systems.** neuromaps transforms between four standard human brain template atlases: fsaverage, fsLR, CIVET and MNI-152 ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=1&selection=64,0,65,11|Voytek-2022 PDF p. 1]] %%q: four standard human brain template atlases: fsaverage, fsLR, CIVET and MNI-152%%).
2. **Many kinds of data.** The authors gathered heterogeneous datasets and placed them into the same coordinate system ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=1&selection=66,20,66,59|Voytek-2022 PDF p. 1]] %%q: Markello, Hansen et al. then sought out%%).

Once everything shares one spatial framework, researchers can statistically compare the spatial profiles of different datasets and ask new questions ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=181,27,182,28|Voytek-2022 PDF p. 2]] %%q: statistically compare their spatial profiles to ask novel research questions%%).

### The four categories of data

The included datasets fall into four groups ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=156,48,157,45|Voytek-2022 PDF p. 2]] %%q: four broad categories: architecture, cellular, dynamics and function%%):

| Category | Datasets named in the commentary |
| --- | --- |
| Architecture | cortical thickness; MRI T1-weighted/T2-weighted ratio; functional connectivity; intersubject variability |
| Cellular | gene expression from the Allen Human Brain Atlas; tracer images from neurotransmitter receptor positron emission tomography |
| Dynamics | canonical magnetoencephalography frequency bands; intrinsic neuronal timescale; glucose and oxygen metabolism; cerebral blood flow and volume |
| Function | evolutionary expansion; developmental expansion; Neurosynth-derived functional maps |

> [!figure] Diagram: neuromaps links features of any brain region across domains
> For any region of the human brain, the figure lists what is known about its architecture, cellular composition and genetics, neural dynamics, and functions (top), and shows that neuromaps collates and aligns these features to facilitate comparisons across domains, potentially allowing data-driven, semiautomated hypothesis generation (bottom). The figure's own feature lists (for example cortical thickness, white matter connectivity and myelination under architecture; cell type, gene expression and receptors under cellular; single-unit activity and field potentials under dynamics; cognitive correlates, disease relationships and development and aging under function) are broader than the datasets the text names. ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=1&selection=106,0,106,47|Voytek-2022 PDF p. 1]] %%q: The neuromaps package collates and aligns these%%)

## The statistical trap: spatial autocorrelation

Two brain maps cannot be compared with simple correlations, because neural data are spatially autocorrelated: features that are closer together in space are inherently likely to look more similar than features that are farther apart ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=184,57,185,67|Voytek-2022 PDF p. 2]] %%q: features that are closer together in space are inherently likely to look more similar%%).

Because nearly all neural data are autocorrelated, correlations between maps are practically guaranteed to turn up. The commentary compares this to maps of population density correlating strongly with maps of economic activity: technically correct, but not mechanistically insightful ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=190,2,190,56|Voytek-2022 PDF p. 2]] %%q: technically correct but not mechanistically insightful%%).

neuromaps responds with several spatial permutation approaches for significance testing, which help minimize the inflated P-values that spatial autocorrelation produces ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=193,13,196,49|Voytek-2022 PDF p. 2]] %%q: inflated P-values that result from spatial autocorrelations%%).

> [!warning] Common confusion
> A strong correlation between two brain maps is not evidence of a mechanistic link. Nearby locations look alike in almost any neural map, so some correlation is expected anyway. Spatial permutation approaches for significance testing help minimize the inflated P-values that result ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=187,25,187,70|Voytek-2022 PDF p. 2]] %%q: practically guarantees that correlations will%%).

## Findings from the authors' tests

Using open datasets, Markello, Hansen and colleagues ran comparisons across data types ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=198,19,198,70|Voytek-2022 PDF p. 2]] %%q: leveraged multiple open datasets to run several com%%):

- Cortical thinning in patients with chronic schizophrenia is greatest in the regions with the greatest neurodevelopmental expansion, which was measured from an entirely different, independent set of data ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=201,30,202,28|Voytek-2022 PDF p. 2]] %%q: greatest in regions that show the greatest neurodevelopmental expansion%%).
- The regions with the greatest evolutionary expansion also have the greatest interindividual variability in regional functional connectivity ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=225,0,225,72|Voytek-2022 PDF p. 2]] %%q: greatest interindividual variability in regional functional connectivity%%)

## From answering questions to generating hypotheses

The commentary revisits its opening scenario from the neuromaps side, starting from a wish to understand the neurogenetic underpinnings of Alzheimer's disease ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=25,59,26,46|Voytek-2022 PDF p. 2]] %%q: Here, we begin from a desire to understand the possible%%):

1. Take the maps of brain regions associated with Alzheimer's disease, extracted by text mining with the Neurosynth platform.
2. Compare their spatial topography with maps of gene expression, to find genes over- or underexpressed in those regions, possibly genes that were historically overlooked.
3. Or check whether those regions have a greater density of particular neuronal or glial cell types than other regions, which might reveal an overlooked cellular driver.

This shows neuromaps being used to form new hypotheses as well as to answer questions, which the commentary calls data-driven, semiautomated hypothesis generation ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=41,44,42,51|Voytek-2022 PDF p. 2]] %%q: powerful potential for data-driven semiautomated hypothesis generation%%). The commentary states that we are no longer living in a fractured, data rich and theory poor world, but in a data-rich neuroscience ecosystem that may lead to a theory-rich one ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=50,15,50,66|Voytek-2022 PDF p. 2]] %%q: data-rich neuroscience ecosystem that may lead to a%%).

## Limits and open questions

- **Historical bias.** One criticism of data-driven approaches is that the data reflect the historical biases of researchers and research trends, just as Beam, Potts, Poldrack and Etkin (2021) demonstrated for data-driven clustering of functional domains in human neuroimaging. In theory, more data from more data types and more people should improve the maps' fidelity ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=12,19,12,72|Voytek-2022 PDF p. 2]] %%q: the data reflect the historical biases of researchers%%).
- **A beginning, not an end.** neuromaps could grow to include single-neuron electrophysiological properties, laminar profiles for neuron and glial cell types, dendritic geometry and more ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=11,7,11,33|Voytek-2022 PDF p. 2]] %%q: is a beginning, not an end%%).
- **Bridging scales.** A common refrain is that understanding behavior and cognition mechanistically is limited by the difficulty of bridging scales, such as between genetics and structure or between dynamics and function ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=233,55,234,23|Voytek-2022 PDF p. 2]] %%q: the difficulty in bridging between scales%%).
- **Is more data enough?** Algorithmically churning through massive data is no guarantee of mechanistic understanding (Jonas & Kording, 2017), yet the commentary asks whether a systems-level mechanistic understanding is possible without massive data, and whether more neural data will be as "unreasonably effective" as more data has been for deep learning and AI (Halevy, Norvig & Pereira, 2009) ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=248,36,249,13|Voytek-2022 PDF p. 2]] %%q: is no guarantee of mechanistic understanding%%).

## Know for the exam

- [ ] Explain what "data rich but theory poor" means and why integration across data types is hard ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=1&selection=57,56,58,44|Voytek-2022 PDF p. 1]] %%q: neuroscience being described as data rich but theory poor%%).
- [ ] Say what neuromaps does: converts between four template atlases and places heterogeneous datasets in one spatial framework ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=1&selection=64,0,65,11|Voytek-2022 PDF p. 1]] %%q: four standard human brain template atlases: fsaverage, fsLR, CIVET and MNI-152%%).
- [ ] Name the four categories of data (architecture, cellular, dynamics, function) with an example of each ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=156,48,157,45|Voytek-2022 PDF p. 2]] %%q: four broad categories: architecture, cellular, dynamics and function%%).
- [ ] Explain why spatial autocorrelation rules out simple correlations between maps and how permutation testing helps ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=184,57,185,67|Voytek-2022 PDF p. 2]] %%q: features that are closer together in space are inherently likely to look more similar%%).
- [ ] Walk through the Alzheimer's disease example of hypothesis generation ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=41,44,42,51|Voytek-2022 PDF p. 2]] %%q: powerful potential for data-driven semiautomated hypothesis generation%%).
- [ ] State the commentary's caveats: historical bias in the data and the open question of whether more data is enough ([[Voytek (2022) - The Data Science Future of Neuroscience Theory.pdf#page=2&selection=12,19,12,72|Voytek-2022 PDF p. 2]] %%q: the data reflect the historical biases of researchers%%).
