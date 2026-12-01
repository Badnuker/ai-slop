# Counting palindromic periodicities

An AI-assisted research note on the explicit enumeration question in [Fici, Shallit & Simpson, CPM 2025, §7](https://doi.org/10.4230/LIPIcs.CPM.2025.11): how many **distinct** binary words of length $n$ are prefixes of $(ps)^\omega$, where $p,s$ are palindromes and $1\le |ps|\le n$?

The note derives $(5n+O(1))2^{n/2}$ for even $n$ and $(7n+O(1))2^{(n-1)/2}$ for odd $n$, as well as coefficients for every fixed alphabet size $q\ge2$. A word can have several admissible periods and cuts. The main lemma bounds their total overcount via connected components of two reflection matchings; counting only concatenations of two palindromes misses words with shorter period witnesses.

- [Full theorem and proof (中文)](asymptotic-count.md)
- [Prior-art review and limitations (中文)](priority.md)
- [Finite verifier (Python, no dependencies)](verify.py)

From the repository root:

```sh
python palindromic-periodicities/verify.py
```

The verifier compares binary counts with [OEIS A374495](https://oeis.org/A374495), checks membership against the literal definition for small binary and ternary words, and checks the rank bound for all 52,650 witness pairs with period lengths at most 25. Finite checks do not prove the asymptotics. This repository records an AI-assisted derivation and review, not peer review or a certification of priority.
