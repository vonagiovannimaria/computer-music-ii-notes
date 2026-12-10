# Computer Music I and II

Personal study notes by **Giovanni Maria Vona**, based on **Nicola Bernardini’s** Computer Music I and II courses for the Sound Engineering programme at the Ottorino Respighi Conservatory in Latina, Italy, in the 2024–2025 and 2025–2026 academic years.

## Downloads

| Edition | PDF | LaTeX source |
| --- | --- | --- |
| Italian | [Read the Italian edition](docs/CMI-I-e-II.pdf) | [Italian source](latex/cmi-i-ii/CMI-I-e-II.tex) |
| English | [Read the English edition](docs/CMI-I-e-II-EN.pdf) | [English source](latex/cmi-i-ii/CMI-I-e-II-EN.tex) |
| Previous edition · Computer Music II only | [Read the previous edition](docs/CMI2-Dispensa.pdf) | [Previous source](latex/cmi-ii/CMI2.tex) |

## Contents

- **Computer Music I** covers Fourier decomposition, the DFT and STFT, partial tracking, and spectral resynthesis in Csound.
- **Computer Music II** covers audio descriptors, spectral centroid, cepstrum and MFCCs, neural networks, and audio processing in Faust, including channel vocoders, parametric filters, fractional delays, and eight-channel spatialisation.

## Building the handout

Open the selected LaTeX source from `latex/cmi-i-ii/` and run **pdfLaTeX** twice, either from the command line or in TeXstudio. The two editions share the figures and code listings. The bilingual source bundle also includes the Csound project, Python scripts, and synthetic audio for the accompanying demonstrations.

Some historical listings depend on [SMSLAT](https://gitlab.com/SMELAT/smslat), other files from the original projects, or recordings referenced in the [course materials](https://gitlab.com/SMELAT/TR-2024-2025).

## Errata

Some listings are reproduced from the original course materials and contain the implementation or terminology issues below. Page numbers refer to the Italian edition.

- **p. 7 — DFT.** Initialise the `dft` array with `dtype=complex` to preserve the imaginary part of the coefficients.
- **p. 37 — IDCT.** In `idct()`, construct the basis matrix with `np.cos(np.pi * k * (2*n + 1) / (2*N))` and apply the normalisation factors to the respective columns.
- **p. 38 — Signal framing.** In `frame_signal()`, use `len(signal) - frame_size + 1` as the upper bound of `range()` so that the last full frame is included when one fits.
- **p. 45 — Weight initialisation.** The factor `sqrt(2.0 / input_size)` implements He initialisation. The comment calls it Xavier (Glorot) initialisation.
- **p. 46 — Activation functions.** The implementation uses ReLU in the hidden layers and a sigmoid at the output, contrary to the comment.

## Credits and licensing

This is an independent set of study notes. See [ATTRIBUTION.md](ATTRIBUTION.md) for course and third-party credits and [LICENSE.md](LICENSE.md) for the licensing scope of the Italian and English editions.
