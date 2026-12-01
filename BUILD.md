# Build the manuscript

Use Tectonic 0.17.0 and the two committed vector figures. The manuscript source is `paper/main.tex` and the tracked artifact is [`paper/main.pdf`](paper/main.pdf). Run from the repository root:

```sh
sha256sum -c MANIFEST.sha256
mkdir -p _readable
export SOURCE_DATE_EPOCH=1795132800
(cd paper && tectonic -X compile main.tex --keep-logs --outdir ../_readable)
cmp paper/main.pdf _readable/main.pdf
```

On Windows, substitute `D:/dev/tools/tectonic/tectonic.exe` for `tectonic` if needed. The fixed epoch is the original release date at UTC midnight. CI uses the same epoch and Tectonic version and checks manuscript diagnostics, page count, links, author and affiliation, and the disclosure.

Expected: the rebuilt `_readable/main.pdf` matches `paper/main.pdf`, 9 pages, 164,416 bytes, SHA-256 `d4be7b4be69e24a49d12d7b037e8e0361b66b6824ee9b86ef579265919c8200d`. To check reproducibility, extract `git -C <repo> archive HEAD` into an empty directory and run the commands above there.

## Figure sources

The committed PDF figures are build inputs; the PNG is the README preview. To regenerate them, run `python paper/figures/build_figures.py` with the same `SOURCE_DATE_EPOCH` and Matplotlib 3.11.2 (NumPy 2.5.5 in the reviewed build). The generator draws the model comparison and evaluates the exact crossover relation in `paper/main.tex`; it needs no simulation or external data.

## Original release provenance

`ADMITTED.sha256` records the raw-byte hashes of the original admitted source set and the original reviewed PDF retained in release custody. Its `paper/main.pdf` entry is not a checksum for the PDF in this checkout. `MANIFEST.sha256` pins this checkout, including its PDF.

`source-delta.diff` records the original admitted-to-release difference in `paper/main.tex` and `paper/refs.bib`: two citations requested at review, plus the title-block macros and date line carrying the article DOI and repository URL. No theorem, constant or scope sentence changed in that delta. [CHANGES-READABLE.md](CHANGES-READABLE.md) records the subsequent revision.
