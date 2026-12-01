# Readable revision

Baseline: `origin/main` at `51dc748`. The main text starts with a plain-language overview and separate conditions-and-status tables for the two pairing diagnostics. It keeps the pairing ceilings, a sketch of how the lattice proofs differ, the crossover and the open conjecture. It distinguishes a stability bound on an Eliashberg normal branch from a correlation bound for a full lattice Gibbs state.

Appendix A collects the exact Eliashberg coefficients with the cited branch hypotheses. Appendix B collects the Holstein on-site decay estimate and gives the two lattice proof sources. Appendix C collects the dimensionless crossover calculation. Appendix D contains the determinant, gap-conditioning and defect-insertion limitations and the related model results. The lattice proofs themselves remain in the cited companion records.

The pinned Tectonic 0.17.0 build (`SOURCE_DATE_EPOCH=1795132800`) goes from 6 pages in `origin/main` to 9 pages. The tracked `paper/main.pdf` is 164,416 bytes, SHA-256 `d4be7b4be69e24a49d12d7b037e8e0361b66b6824ee9b86ef579265919c8200d`. The TeX log has no undefined references, undefined citations, overfull boxes or underfull boxes. The two tables each sit with their explanatory text.

The corresponding email is updated in the paper, README and citation metadata. The affiliation, DOI and original release date are unchanged. The fingerprint identifies the repository PDF, not a replacement deposit at the DOI.

## Review fixes

1. Kept the manuscript sources in `paper/` and tracked the PDF at `paper/main.pdf`. `_readable/` remains scratch. `ADMITTED.sha256` and `source-delta.diff` retain their original release meaning.
2. Restored the linear-onset definition, the shifted propagator's effective-frequency self-map, the causal DOS composition and the Harnack factors and width floor. The lattice rows now require positive temperature and identify the separately fixed canonical spin sectors.
3. Used exact radicals in the README to avoid rounding a strict upper bound down.
4. Put the thermal and oscillator notation, ceiling coefficient, static gap, defect set and multi-mode parameters before their formulas.
5. Fixed the CI prose guard to recognize rendered dashes and fail on grep errors instead of treating them as no matches. The disclosure check normalizes whitespace so PDF line wrapping does not change the required text.
6. Moved source-delta provenance out of the README and distinguished the quoted bounds from the crossover calculated from them.

## Figures

| Figure | Source |
| :-- | :-- |
| `paper/figures/pairing-argument.pdf` | Schematic of the two diagnostics as described in `paper/main.tex`. No quantitative data. |
| `paper/figures/holstein-crossover.pdf` and `.png` | Exact Holstein crossover relation `eq:crossover` in `paper/main.tex`, with $E=t$, $10^{-5}\le t/U\le 10^{-3}$ and $10^{-4}\le \Omega/t\le 10^3$. The shaded regions compare upper bounds, not phases or observations. |

Both vector figures and the 1330 × 695 README preview come from `paper/figures/build_figures.py`. No numerical replay was needed.

## Statement corrections

No theorem-like statement, quoted result or equation changed relative to `origin/main`. The linear-in-frequency statement remains a conjecture. The manuscript and README disclosures are unchanged. The following corrections are to summaries in the readable revision:

1. **Multipoint normal-kernel condition (Table 1).** Old: “Use a positive reflected solution of the matched normal equation” and “added normal cost must dominate the pairing envelope after odd folding.” New: “Use a positive reflected solution of the normal equation with the total normal kernel” and “the baseline normal kernel uses the same transfer as the attractive pairing envelope, and the total normal kernel dominates that envelope after odd folding.” The added normal cost need only be nonnegative after odd folding, so the matched case with no increment is included.
2. **Fixed-ratio comparison (the Holstein crossover map).** Old: “At fixed $x$, the two-thirds ceiling grows with $y$ and the uniform-frequency ceiling stays constant.” New: “In units of $t$, the two-thirds ceiling grows with $y$ at fixed $x$, while the uniform-frequency ceiling stays constant.” Fixing $x=t/U$ does not fix the dimensionful ceiling $2^{27}xt$. Equation (3) and Figure 2 are unchanged.
3. **Energy-dependent DOS normal-kernel condition (Table 1).** Old: “Shared Eliashberg conditions and $s_n\geq w_n$ in every channel.” New: “Shared Eliashberg conditions; the baseline normal kernel uses the same transfer as the attractive pairing envelope, and the total normal kernel dominates that envelope after odd folding. Require $s_n\geq w_n$ in every channel.” The cited finite-energy proof uses a matched normal equation and permits a nonnegative excess after odd folding, not a nonnegative increment over an unspecified baseline. The exact coefficients, width floor, centered width cone and causal Harnack conditions are unchanged. The README states the matched-kernel scope directly; the correction history is kept here.

## Verbatim check

From the repository root (Python 3):

```sh
python - <<'PY'
from pathlib import Path
import re, subprocess

base = subprocess.check_output(['git', '-C', '.', 'show', 'origin/main:paper/main.tex']).decode('utf-8')
new = Path('paper/main.tex').read_bytes().decode('utf-8')

def normalize(text):
    text = re.sub(r'\\(?:label|ref|eqref)\{[^{}]*\}', '', text)
    return ' '.join(text.split())

formal = r'\\begin\{(theorem|lemma|proposition|corollary|conjecture|definition|claim)(?:\*)?\}.*?\\end\{\1(?:\*)?\}'
conjecture = r'^\\noindent\\textit\{Conjecture\.\}.*$'
for name, pattern, flags in [('theorem-like environments', formal, re.M | re.S),
                             ('inline conjectures', conjecture, re.M)]:
    a, b = ([m.group() for m in re.finditer(pattern, s, flags)] for s in (base, new))
    assert sorted(map(normalize, a)) == sorted(map(normalize, b)), name
    print(f'{name}: {len(a)} origin/main, {len(b)} revised; normalized diff empty')

blocks = [
    r'The relevant control parameter.*?particular lattice Hamiltonian\.',
    r'\\begin\{equation\}\\label\{eq:two-thirds\}.*?stated grand-canonical and thermodynamic canonical settings~\\cite\{linear4\}\.',
    r'If\s*\\\[\s*\\frac\{\\beta t\^2\}\{U\}.*?\^\{d\(x,y\)\}\.\s*\\\]',
    r'\\begin\{equation\}\\label\{eq:strong-coupling\}.*?\\end\{equation\}',
    r'\\begin\{equation\}\\label\{eq:z-two-thirds\}.*?\\end\{equation\}',
    r'\\begin\{equation\}\\label\{eq:crossover\}.*?\\end\{equation\}',
]
for pattern in blocks:
    a, b = (re.search(pattern, s, re.S).group() for s in (base, new))
    assert normalize(a) == normalize(b), pattern
print(f'quoted result and formula blocks: {len(blocks)}; normalized diff empty')

for source in ['paper/main.tex', 'README.md']:
    a = subprocess.check_output(['git', '-C', '.', 'show', f'origin/main:{source}'])
    b = Path(source).read_bytes()
    pattern = rb'^AI agents generated[^\r\n]*'
    assert re.findall(pattern, a, re.M) == re.findall(pattern, b, re.M) != []
print('manuscript and README disclosure text: byte-identical')
PY
```

```text
theorem-like environments: 0 origin/main, 0 revised; normalized diff empty
inline conjectures: 1 origin/main, 1 revised; normalized diff empty
quoted result and formula blocks: 6; normalized diff empty
manuscript and README disclosure text: byte-identical
```
