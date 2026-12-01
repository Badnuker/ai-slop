# Eventual equality fails for broadcast densities on the infinite grid

[Read the English manuscript (PDF)](manuscript.pdf) · [LaTeX source](manuscript.tex) · [中文研究笔记](broadcast-counterexample.md)

An unsigned research draft, not a journal submission. It studies [Herrman and van Hintum's Conjecture 8](https://arxiv.org/html/1912.11560v1#Thmthm8): does increasing the tower strength by one and the reception threshold by two preserve optimal density for all sufficiently large strengths?

**Result.** For each fixed threshold $r\in\{2,6,10\}$ and every integer $t\ge r+1$, the minimum density strictly decreases: $\delta_{t+1,r+2}<\delta_{t,r}$. A tilted lattice gives the upper bound at the new parameters; a usable-signal count gives a lower bound for *all* broadcasts at the old ones. No search or numerical approximation is needed for this result.

At $(5,4)$ the best standard pattern has density $1/18$ and the best single lattice has density $1/20$. This does **not** determine the unrestricted optimum: the bounds here are $1/21\le\delta_{5,4}\le1/20$.

## Reproduce the finite calculation

```sh
python verify_broadcast.py
```

Use Python 3.8+ without `-O` (the checks use assertions). No packages, data downloads or solver are required. The first line should report `standard 1/18; single lattice 1/20`. The other three lines check coverage and strict comparison on 12 consecutive strengths for each threshold. Coset counters cover the entire infinite grid by periodicity; the 36 sample parameters are sanity checks, not the proof of eventual strictness.

## Build the paper

```sh
pdflatex -halt-on-error manuscript.tex
pdflatex -halt-on-error manuscript.tex
```

The second pass resolves internal references. The bibliography is embedded; BibTeX is not needed.

## Further results

- [Continuous broadcast](CONTINUOUS-LITERATURE.md): a counterexample to the small-demand conjecture, including after correcting its area normalization. Run `python verify_continuous_tilt.py` to check selected rational demands over entire fundamental cells.
- [Integer sublattices](LATTICE-OPTIMUM.md): the eventual exact optimum among full-rank sublattices for each fixed demand, plus three more thresholds that refute the unrestricted conjecture. Run `python verify_lattice_optimum.py` for finite checks.
- [Cartesian products of subdivided stars](PRODUCT-GAP.md): a separate family with exact broadcast domination numbers and an unbounded gap in the symmetric product inequality. Run `python verify_product_gap.py` for small-instance exhaustive checks.

## Before submission

See [submission checklist and AI-use considerations](SUBMISSION.md), [prior-art audit](RELATED-WORK.md) and [highlights](highlights.txt). The manuscript and supporting code were developed with substantive generative-AI assistance. Human authorship, independent review, priority, declarations and journal eligibility are not certified by this repository.
