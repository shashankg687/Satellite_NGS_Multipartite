# Joint Entanglement Swapping and Distillation in Single-Satellite-to-$N$-Ground-Station Quantum Networks

**Authors:** Shashank Gupta, Cameron Paterson, Mustafa Gündoğan, and Daniel K. L. Oi

## Overview

This repository contains the manuscript, companion analytical derivations, figure-generation scripts, and Mathematica verification notebooks for multipartite entanglement distribution in a single-satellite-to-$N$-optical-ground-station (OGS) star network ($N \ge 3$).

We compare three operational strategies for preparing high-fidelity $N$-party entangled resource states ($\ket{\mathrm{GHZ}_N}$, $\ket{W_N}$, and symmetric Dicke states $\ket{D_N^{(k)}}$) across $N$ ground stations:
1. **Distill-then-Swap (DtS):** Per-link Procrustean filtering (pure skewed links) or two-copy DEJMPS recurrence (Werner links) followed by multipartite swapping at the satellite.
2. **Swap-then-Distill (StD):** Projective multipartite swapping at the satellite followed by adaptive ground-station distillation.
3. **Joint Swap-and-Distill (JSD):** A single generalized POVM at the satellite combining Procrustean amplitude equalization and multipartite projection with zero non-unitary filtering hardware at the ground stations.

### Key Results Covered
- Explicit Kraus operators and closed-form success probabilities from the $N=3$ baseline to arbitrary $N \ge 3$.
- Pure skewed link scaling showing JSD matches StD while eliminating ground-station filtering hardware, and $W_N$/Dicke projections exceeding $\ket{\mathrm{GHZ}_N}$ yields.
- Exact analytical proof of single-round $P_{\mathrm{succ}}(\gamma) = P_{\mathrm{succ}}(0)$ invariance under sequential satellite-memory $Z$-dephasing and closed-form output fidelities $F_{\mathrm{out}}(\gamma)$.
- Depolarizing Werner noise analysis and five-regime $(F_1, F_{2,3})$ operational strategy maps comparing Raw Swap, 2-Copy JSD, Bottleneck DtS, Full DtS, and Multi-Round DtS.
- Step-by-step $N=3$ $\ket{\mathrm{GHZ}_3}$ JSD derivation and $\ket{W_3}$ rescue from the failed POVM outcome $\hat{E}_{\mathrm{fail}}$.

## Repository Structure

```text
.
├── README.md
├── manuscript/
│   ├── main.tex                       # Main LaTeX manuscript
│   ├── main.pdf                       # Compiled manuscript PDF
│   ├── refs.bib                       # BibTeX bibliography (33 references)
│   ├── main.bbl                       # Compiled bibliography
│   ├── Mathematical_Note.tex / .pdf   # Extended N-station and N=3 derivations
│   ├── GHZ_JSD.tex / .pdf             # Standalone N=3 GHZ JSD & W3 rescue note
│   ├── generate_figures.py            # Python script to regenerate manuscript plots
│   └── fig*.png / fig*.pdf            # Manuscript figures
└── mathematica_notebook/              # Mathematica verification notebooks
```

## Building the Manuscript & Figures

To regenerate the numerical figures (requires `numpy`, `scipy`, `matplotlib`):
```bash
cd manuscript
python3 generate_figures.py
```

To compile the main manuscript PDF:
```bash
cd manuscript
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```
