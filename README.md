# Rigorous ceilings on phonon-mediated pairing: a map from Eliashberg theory to the Holstein model

Upper bounds can rule out phonon-mediated pairing above a temperature without locating an actual transition. This paper separates two questions: when pairing can begin on a specified Eliashberg normal branch, and when local pair correlations can persist in the full lattice model. In the Holstein model, the tighter on-site bound changes with phonon energy and hopping strength, as the map below shows. A bound proportional to the phonon energy at fixed hopping and relaxation energy remains a conjecture.

![Log-log comparison of which Holstein on-site ceiling is tighter: the two-thirds ceiling below the exact crossover curve and the frequency-independent ceiling above it](paper/figures/holstein-crossover.png)

The curve evaluates the crossover equation in `paper/main.tex` on the plotted window. The regions compare upper bounds for on-site pair correlations, not physical phases or measured temperatures.

Here $t$ is bare nearest-neighbour hopping, $U$ is oscillator relaxation energy, and $\beta=1/(k_BT)$ is inverse thermal energy, with temperature $T$ and Boltzmann's constant $k_B$.

| Lattice result | Conditions | Status |
| :-- | :-- | :-- |
| Two-thirds-power clustering ceiling, with a logarithmic factor | Spinful nearest-neighbour Holstein or bond SSH on periodic square tori; independent harmonic phonons, no direct electron interaction or magnetic field; positive temperature, hopping, relaxation energy and phonon energy. Fixed finite-support electronic fields of opposite nonzero even charge. Uniform in grand-canonical volume and real chemical potential; also periodic canonical thermodynamic limits at total density in $(0,2)$, including coexistence. No bare Fermi surface assumption. | proved |
| On-site pair ceiling of $2^{27}t^2/U$ for the temperature in energy units | Spinful nearest-neighbour Holstein on periodic square tori of side at least four, with one harmonic oscillator per site, no direct electron interaction, $t\geq0$, $U>0$ and $T>0$. Distinct sites, $\beta t^2/U\leq 2^{-27}$, every positive phonon energy, any real common chemical potential, no separate $t/U$ cutoff. Also translation-invariant limits of periodic canonical states at total density tending to a value in $(0,2)$, or balanced separately fixed spin sectors with both densities tending to the same value in $(0,1)$. No finite-volume canonical bound. | proved |
| Pair ceiling linear in phonon energy | Spinful square-lattice Holstein at fixed positive hopping and relaxation energy and fixed regular density strictly between zero and two, for all sufficiently small positive phonon energies. | open |

Research record: [Rigorous ceilings on phonon-mediated pairing: a map from Eliashberg theory to the Holstein model](https://supermatics.io/research/phonon-mediated-pairing-ceiling-map).

Davis Rens  
SuperMatics Inc.  
[ORCID 0000-0001-5839-5197](https://orcid.org/0000-0001-5839-5197)

Corresponding email: [davisrens@gmail.com](mailto:davisrens@gmail.com).

Paper DOI: [10.5281/zenodo.24406996](https://doi.org/10.5281/zenodo.24406996).  
Source repository: https://github.com/SuperMatics-Inc/phonon-pairing-ceiling-map

## Scope and evidence

The preprint collects released upper bounds on phonon-mediated pairing into one map and states the missing step as a conjecture. In linearized Eliashberg theory it records successive moment ceilings, with coefficients $\sqrt{6466219/3576050}/(2\pi)$, $\sqrt{377/250}/(2\pi)$, and then $\sqrt{41/30}/(2\pi)$ and $\sqrt{45/32}/(2\pi)$ on centered and causal branches of the stated finite-channel classes. For the spinful square-lattice Holstein model it records an implicit two-thirds-power clustering threshold in the phonon frequency and a frequency-uniform pair-temperature ceiling proportional to t squared over U for the on-site pair field, and takes the smaller of the two as a regime map. A low-frequency strip remains in which neither proved route supplies a linear-in-frequency ceiling. The remaining determinantal, gap-conditioned and defect-insertion routes are summarized with their own limits. The linear step is stated strictly as a conjecture.

Nothing here is a many-body transition temperature, a measurement, or a claim about a material. The paper makes no prediction about realized pair order and no claim about patentability.

**Erratum to the prior readable revision.** In Table 1, the multipoint theorem compares the attractive pairing envelope after odd folding with the total normal kernel, not its increment. The baseline uses the envelope's transfer, the reflected solution uses the total kernel, and any increment need only add nonnegative folded normal cost. In the crossover discussion, the ceilings are compared in units of $t$ at fixed $t/U$. The coefficients, crossover equation and figure are unchanged.

## Contents and replay

- [`paper/main.pdf`](paper/main.pdf) is the manuscript PDF. [`paper/main.tex`](paper/main.tex) and [`paper/refs.bib`](paper/refs.bib) are its TeX source and bibliography.
- `ADMITTED.sha256` and `source-delta.diff` document the original release; see [BUILD.md](BUILD.md) for provenance and build instructions.
- `MANIFEST.sha256` pins each file in this repository except itself.

This paper has no supplement record and ships no numerical replay. It quotes the bounds from companion records, whose certificates or replays live with those records. It then equates the two on-site Holstein thresholds to compute the exact crossover plotted above. The figure generator evaluates that closed-form expression without external data.

The manuscript can be built from `paper/` with Tectonic:

```sh
mkdir -p _readable
export SOURCE_DATE_EPOCH=1795132800
(cd paper && tectonic -X compile main.tex --keep-logs --outdir ../_readable)
cmp paper/main.pdf _readable/main.pdf
sha256sum -c MANIFEST.sha256
```

The tracked [`paper/main.pdf`](paper/main.pdf) is 9 pages and 164,399 bytes. Its SHA-256 is `cdaed0c32a32529f8576112ccc5d21b52913f34087c0180e486ab657468fcaa9`. The local build under `_readable/` is not tracked.

The GitHub Actions workflow checks the source manifest, builds the PDF with Tectonic, and checks the page count, the link targets, the authorship lines, and the disclosure text.

## Licenses and provenance

The manuscript text in `paper/` is distributed under CC-BY-4.0 through the paper record. The repository documentation uses Apache-2.0.

AI agents generated the proofs, code and drafts under D. Rens' direction. Separate AI agents did the independent reviews. This preprint has not been peer reviewed.
