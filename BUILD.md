# Build the manuscript

Use Tectonic 0.17.0 and the two committed vector figures. The manuscript source is `paper/main.tex`; the PDF is not tracked. Run from the repository root:

```sh
sha256sum -c MANIFEST.sha256
mkdir -p _readable
export SOURCE_DATE_EPOCH=1795132800
(cd paper && tectonic -X compile main.tex --keep-logs --outdir ../_readable)
```

On Windows, substitute `D:/dev/tools/tectonic/tectonic.exe` for `tectonic` if needed. The fixed epoch is the original release date at UTC midnight. CI uses the same epoch and Tectonic version and checks manuscript diagnostics, page count, links, author and affiliation, and the disclosure.

Expected output: `_readable/main.pdf`, 8 pages, 160,698 bytes, SHA-256 `63ea382fc93be5df48ba6abe40c428f44e97f392eaa06200eee375f2b82c1741`. To check reproducibility, extract `git -C <repo> archive HEAD` into an empty directory, build there with the same epoch and toolchain, and compare the two PDFs byte for byte.

## Figure sources

The committed PDF figures are build inputs; the PNG is the README preview. To regenerate them, run `python paper/figures/build_figures.py` with the same `SOURCE_DATE_EPOCH` and Matplotlib 3.11.2 (NumPy 2.5.5 in the reviewed build). The generator draws the model comparison and evaluates the exact crossover relation in `paper/main.tex`; it needs no simulation or external data.

The original admitted-source manifest and source delta are retained as release provenance; `MANIFEST.sha256` covers this checkout instead.
