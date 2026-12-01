# Rigorous ceilings on phonon-mediated pairing: a map from Eliashberg theory to the Holstein model

Upper bounds can rule out phonon-mediated pairing above a temperature without locating an actual transition. This paper separates two questions: when pairing can begin on a specified Eliashberg normal branch, and when local pair correlations can persist in the full lattice model. In the Holstein model, the tighter on-site bound changes with phonon energy and hopping strength, as the map below shows. A bound proportional to the phonon energy at fixed hopping and relaxation energy remains a conjecture.

![Log-log comparison of which Holstein on-site ceiling is tighter: the two-thirds ceiling below the exact crossover curve and the frequency-independent ceiling above it](paper/figures/holstein-crossover.png)

The curve evaluates the crossover equation in `paper/main.tex` on the plotted window. The regions compare upper bounds for on-site pair correlations, not physical phases or measured temperatures.

| Lattice result | Conditions | Status |
| :-- | :-- | :-- |
| Two-thirds-power clustering ceiling, with a logarithmic factor | Spinful nearest-neighbour Holstein or bond SSH on square tori; independent harmonic phonons, no direct electron interaction or magnetic field; positive hopping, relaxation energy and phonon energy. Fixed finite-support electronic fields of opposite nonzero even charge. Uniform in grand-canonical volume and real chemical potential; also periodic canonical thermodynamic limits at total density in $(0,2)$. No bare Fermi surface assumption. | proved |
| On-site pair ceiling of $2^{27}t^2/U$ for the temperature in energy units | Spinful nearest-neighbour Holstein on periodic square tori of side at least four, with one harmonic oscillator per site, no direct electron interaction, nonnegative hopping and $U>0$. Distinct sites, $\beta t^2/U\leq 2^{-27}$, every positive phonon energy, any real common chemical potential, no separate $t/U$ cutoff. Also translation-invariant periodic canonical thermodynamic limits at total density in $(0,2)$ or balanced spin densities in $(0,1)$, not finite-volume canonical bounds. | proved |
| Pair ceiling linear in phonon energy | Spinful square-lattice Holstein at fixed positive hopping and relaxation energy and fixed regular density strictly between zero and two, for all sufficiently small positive phonon energies. | open |

Research record: [Rigorous ceilings on phonon-mediated pairing: a map from Eliashberg theory to the Holstein model](https://supermatics.io/research/phonon-mediated-pairing-ceiling-map).

Davis Rens  
SuperMatics Inc.  
[ORCID 0000-0001-5839-5197](https://orcid.org/0000-0001-5839-5197)

Corresponding email: [davisrens@gmail.com](mailto:davisrens@gmail.com).

Paper DOI: [10.5281/zenodo.24406996](https://doi.org/10.5281/zenodo.24406996).  
Source repository: https://github.com/SuperMatics-Inc/phonon-pairing-ceiling-map

## Scope and evidence

The preprint collects released upper bounds on phonon-mediated pairing into one map and states the missing step as a conjecture. In linearized Eliashberg theory it records successive moment ceilings, with coefficients 0.2140146706, 0.19544330695, and then 0.1860593214 and 0.1887345454 on centered and causal branches of the stated finite-channel classes. For the spinful square-lattice Holstein model it records an implicit two-thirds-power clustering threshold in the phonon frequency and a frequency-uniform pair-temperature ceiling proportional to t squared over U for the on-site pair field, and takes the smaller of the two as a regime map. A low-frequency strip remains in which neither proved route supplies a linear-in-frequency ceiling. The remaining determinantal, gap-conditioned and defect-insertion routes are summarized with their own limits. The linear step is stated strictly as a conjecture.

Nothing here is a many-body transition temperature, a measurement, or a claim about a material. The paper makes no prediction about realized pair order and no claim about patentability.

## Contents and replay

- `paper/` contains the publication-metadata-filled manuscript source and its bibliography.
- `ADMITTED.sha256` records the raw-byte hashes of the admitted source set. Its `paper/main.pdf` entry names the reviewed build retained in release custody; that file is not included in this repository.
- `source-delta.diff` shows the admitted-to-release difference in `paper/main.tex` and `paper/refs.bib`. It adds the two companion citations requested by the manuscript review, the title-block macros and the date line that carry the article DOI and the repository URL. No theorem, constant, or scope sentence changed.
- `source-delta.diff` is historical release provenance, not the delta for the readable manuscript. See [CHANGES-READABLE.md](CHANGES-READABLE.md) for that revision and [BUILD.md](BUILD.md) for its pinned build.
- `MANIFEST.sha256` pins each file in this repository except itself.

This paper ships no replay and has no supplement record. Every quantitative statement it uses is quoted from a companion record whose certificate or replay lives in that companion's repository, and its own printed numbers are closed-form values, so there is no new finite computation to replay. The printed decimals were recomputed independently during the manuscript review.

The manuscript can be built from `paper/` with Tectonic:

```sh
mkdir -p _readable
export SOURCE_DATE_EPOCH=1795132800
(cd paper && tectonic -X compile main.tex --keep-logs --outdir ../_readable)
sha256sum -c MANIFEST.sha256
```

The pinned build produces `_readable/main.pdf` (8 pages, 160,698 bytes; SHA-256 `63ea382fc93be5df48ba6abe40c428f44e97f392eaa06200eee375f2b82c1741`). The PDF is not committed.

The GitHub Actions workflow checks the source manifest, builds the PDF with Tectonic, and checks the page count, the link targets, the authorship lines, and the disclosure text.

## Licenses and provenance

The manuscript text in `paper/` is distributed under CC-BY-4.0 through the paper record. The repository documentation uses Apache-2.0.

AI agents generated the proofs, code and drafts under D. Rens' direction. Separate AI agents did the independent reviews. This preprint has not been peer reviewed.
