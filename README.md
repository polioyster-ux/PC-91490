# The sharp sparsity threshold for one-dimensional diffraction with a weak reference

**Nataliya Polikarpova**  
Faculty of Physics, M.V. Lomonosov Moscow State University  
[ORCID 0009-0001-4898-207X](https://orcid.org/0009-0001-4898-207X) · Revised draft for review

[Read the paper (PDF)](Article.pdf) · [LaTeX source](Article.tex) · [Physics Commons PC-91490](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91490)

**Abstract.** A reference point of strength $1/2$ at zero is used to measure a positive unit-mass sample in $[1,2+\eta]$. How many scatterers must the sample contain before the diffraction intensity can fail to determine it, even after excluding reflections? This manuscript gives a matching lower bound for arbitrary real positions and proves the limit conjectured by Zhang and Cui.

## 1. Problem and result

A sample with distinct positions $x_j$ and positive weights summing to one produces the intensity

$$
I_\mu(q)=\left|\frac12+\sum_j p_j e^{-iqx_j}\right|^2,\qquad q\in\mathbb R.
$$

Two distinct samples form an ambiguity if their intensities agree at every real $q$ and their full configurations, including the reference, are not reflections of each other. Let $N(\eta)$ be the minimum over ambiguities of the larger of the two sample counts, excluding the reference.

**Theorem.** For arbitrary real positions in the prescribed interval,

$$
\lim_{\eta\downarrow0}\eta N(\eta)=3.
$$

Zhang and Cui [1, 2] obtained the bounds $2/\eta-1\le N(\eta)\le\lceil3/\eta\rceil+4$ for small $\eta$ and proved the constant three on a particular grid. The new part of this draft is the unrestricted lower bound. The upper construction in Section 6 is theirs.

## 2. Guide to the proof

- **Sections 1–2.** Preserve all equalities and strict orderings of differences when approximating positions by rationals. Work on a grid with arbitrary denominator. The reversal identity of Zhang and Cui reduces the lower bound to counting translated intervals. A putative smaller asymptotic constant forces many cuts meeting exactly two intervals.
- **Section 3.** When the number of distinct separations grows, commuting translations give two rational functions. Their one-sided Laurent expansions isolate two sparse sequences. Each forces a positive pole, contradicting regularity of the original quotient.
- **Section 4.** For boundedly many separations, repeated translations preserve a two-dimensional space. A rank estimate for cyclic translates and the reversal identity force a quadratic denominator on a coarser lattice.
- **Section 5.** Positivity excludes the other residue classes. The resulting difference polynomial would have to vanish at one and be proportional to a quadratic that does not vanish there.

## 3. Reproduction and review

Run the following commands in the repository root with Tectonic and Python 3.

    tectonic Article.tex
    python check.py
    python review_checks.py

[check.py](check.py) verifies six rational versions of the upper construction, including all autocorrelation coefficients. [review_checks.py](review_checks.py) tests the recurrence direction, one-sided expansions, single cuts and cyclic ranks on finite families. Both scripts use the Python standard library with assertions enabled. Compare with [check_output.txt](check_output.txt) and [review_output.txt](review_output.txt).

Physics Commons designates PC-91490 for expert review. The proof is analytical. These supplementary tests cannot establish the unrestricted lower bound.

**Disclosure.** OpenAI Codex (GPT-6) developed the proof arguments, drafted the paper and ran the checks. A separate AI agent reviewed the statement and manuscript without the previous conversation. It identified a reversed recurrence in Section 4 and checked the correction. The manuscript awaits external peer review.

[Work log](log.md) · [Initial review in Russian](Review_RU.md) · [Separate AI review in Russian](Independent_review_RU.md)

## References

1. X. Zhang and Z. Cui. [Point scatterers with a known reference](https://github.com/DelicateNorman/weak-reference-ambiguity/blob/641ad8a351d78a51d045af1e6633b7532b9ec574/proof.pdf). Research note, 29 December 2026.
2. X. Zhang and Z. Cui. [How many point scatterers can hide an ambiguity near the reference separation threshold?](https://github.com/OpenRSI-Foundation/physics-commons/issues/14415) Physics Commons proposal 14415.
3. OpenRSI Foundation. [Physics Commons PC-91490](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91490). Founding Collection, optics and photonics.
