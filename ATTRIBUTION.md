# Attribution

## Study notes and translation

**Giovanni Maria Vona** — author and editor of the study notes, responsible for the Italian text, the English edition, the LaTeX layout, and the original demonstrations. See [LICENSE.md](LICENSE.md) for the scope of the license on that material.

**Nicola Bernardini** — instructor for Computer Music I and II at the Ottorino Respighi Conservatory in Latina in 2024–2025 and 2025–2026. The notes draw on his lectures and on the published [SMELAT course materials](https://gitlab.com/SMELAT/TR-2024-2025). The handout is an independent study publication.

## Course material and code

Paths below refer to the current edition under `latex/cmi-i-ii/`. Earlier copies of some listings also appear in `latex/` and `examples/instructor-code/`. The same credits apply to excerpts in either PDF. The English edition translates the manuscript and captions. It reproduces the underlying figures and code listings with their original labels and comments.

| Material | Credit and source | License or notice |
| --- | --- | --- |
| `materiali-I/` | Nicola Bernardini and contributors credited in the [SMELAT course materials](https://gitlab.com/SMELAT/TR-2024-2025). Includes dated first-year whiteboards, plots, and Python examples. | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) where stated for the source material. File-specific terms apply where present. |
| Second-year Python listings and the plots `images/04-log_power_spectrum.png`, `images/05-cepstrum.png`, and `images/TdS_II_20251124.png` | Nicola Bernardini and contributors credited in the [SMELAT course materials](https://gitlab.com/SMELAT/TR-2024-2025) and [SMSLAT](https://gitlab.com/SMELAT/smslat). | Follow the notices for the individual course or library files. |
| `filter_channel.dsp`, `filter_bank.dsp` | Nicola Bernardini, [FVocoder](https://gitlab.com/nicb/FVocoder). The files acknowledge Julius Smith, Romain Michon, Yann Orlarey, and Stéphane Letz. | The headers declare “GNU GPL”. The version is unspecified in those headers. |
| `filter_bank_freq_response.png`, `filter_bank_mesh.png`, `envelope_follower_bank_surf.png` | Plots of the Freiburg vocoder reconstruction discussed in the handout. See [FVocoder](https://gitlab.com/nicb/FVocoder) for project context. | Image-specific licensing has not been verified. |
| `nicb_simple_fractional_delay_line.dsp` | Nicola Bernardini, distributed in the second-year [SMELAT course materials](https://gitlab.com/SMELAT/TR-2024-2025). The source credits DeepSeek assistance. | The source header provides an author credit. Refer to the applicable upstream terms. |
| `untitled4.dsp` | © GRAME 2009, oscillator example. | The header declares “BSD”. The specific variant is unspecified in that header. |
| `4bandeq.dsp`, `filtropar_appunti_TODO.dsp`, `SPATIALIZER8ch.dsp` | Giovanni Maria Vona, equaliser and spatialisation examples. | The retained headers use the identifier `GMV4`. Its full terms are unverified. |

The five corrections in the [README errata](README.md#errata) document issues in the printed listings and give the corresponding corrections.

## Figures from published sources

| Asset | Credit and source | License or notice |
| --- | --- | --- |
| `electronics-13-00875-g001.png` | J. Vreča, R. Pilipović, and A. Biasizzo, Figure 1 from [*Hardware–Software Co-Design of an Audio Feature Extraction Pipeline for Machine Learning Applications*](https://doi.org/10.3390/electronics13050875), *Electronics* 13(5), 875 (2024). | © 2024 by the authors. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The image is reproduced and resized for layout. |
| `Faust-simple-block-diagrams.jpg` | GRAME, [*Faust-simple-block-diagrams.jpg*](https://commons.wikimedia.org/wiki/File:Faust-simple-block-diagrams.jpg), via Wikimedia Commons. | [CC BY-SA 3.0 Unported](https://creativecommons.org/licenses/by-sa/3.0/). The image is reproduced and resized for layout. |
| `SpeakerIdentificationUsingPitchAndMFCCExample_01.png` | MathWorks, [*Speaker Identification Using Pitch and MFCC*](https://www.mathworks.com/help/audio/ug/speaker-identification-using-pitch-and-mfcc.html), Audio Toolbox documentation. | MathWorks material. Permission for redistribution in this repository has not been verified. |

The sources and reuse terms of several other illustrations still need to be recorded. These include the cover illustration `images/fourier_series-011.png`, the MFCC, activation, and neural-network diagrams `images/mfcc_graph.jpg`, `images/act_func.png`, and `images/nnmult.png`, and the beamforming, fractional-delay, and image-source illustrations `micDelay*.png`, `sincplot.pdf`, and `Virtualimage.png`.
