# What a larger width on the full box would force

**Author candidate for the slack obligation.** A separation between finite menus and the continuum would force a power-law loss of conditioning **after arbitrary redesign**. This isolates a mandatory degeneration. The full fractional box remains undecided at the subcubic budget.

## Decision at a fixed size

Use one complete bipartite allocation split, the entire box $[1-\delta,1+\delta]$ at $0\lt\delta\le1/128$ and all fractional payments. The common penalty is above the maximum total. The designer sees each finite price list. The row factors are fixed across all words and translations and a column vector is fixed across all prices. All losses and ties are exact. The proofs count each of the $r$ nonnegative coordinates once, with arbitrary reuse, and impose no lift budget on a redesigned addition.

The [finite-menu gate construction (28)](../dense-mixtures/contraction.md) at `a0c320a9119cef4bd00340f5f7f9a1380935db55` supplies the finite premise. The [compactness test (33)](../dense-mixtures/limits.md) at `3fcecaa6ec80eed42559789a73c0970c77e2505b` requires a uniform projected diameter at fixed size. Take the width $`r=r_*(n)`$ of [equation (4)](mesh.md), allowing a quadratic number of extra factors within the same order. On the dyadic parameter grids of depth $b$, including all edge and payment parameters, there are just two possibilities for the **least** projected diameter.

| Full-box width | Behavior as $b$ grows at fixed $n$ |
|---|---|
| At most $r$ | One witness works for all grids at bounded diameter. |
| Greater than $r$ | The optimal diameter is $`2^{\Theta_n(b)}`$. The lower bound holds on every net of comparable or finer mesh. |

The upper estimate in the second case uses (28). The necessity of at least exponential growth with depth follows separately from [the semialgebraic mesh proof](mesh.md) for every width that works on all finite menus. At fixed $n$ even a single sequence with $`2^{o(b)}`$ diameter would eliminate the gap. Across balanced sizes this would rule out a continuum lower bound of order $`n^3/\log^c n`$ for every fixed $c$ if available at the budget (4) for all sufficiently large $n$. The argument leaves gains above $D\log D$ and below that budget open, where $D=n(n+1)/2$. No rate in $b$ is uniform in $n$.

## How to recognize the obstruction

* [Balanced decompositions, (6)–(10)](balance.md) give the exact least radius with any proposed row factors, after minimizing over all columns and additions. The test uses recombinations in a section of the nonnegative orthant. At a gap every successful design on the grid admits a unit word-loss witness with total projected imbalance $`2^{-\Omega_n(b)}`$. A set of at most $`(r+1)^2`$ independent unit columns must have least singular value this small. A subtable of at most $2r+1$ actual prices already requires exponential diameter with these row vectors. Each such small menu separately has bounded diameter if allowed to choose fresh rows, by the cardinality estimate in the mesh proof.
* [Stability of the positive lift, (14)–(15)](stability.md) shows that one fixed list of left sides, even with unboundedly varying right sides and fresh additions, suffices for full width. A finite collection of such lists suffices too. Any gap forces $`\Omega_n(b)`$ bits in some coefficient of every rational description of the reduced multiplier space and price map. The reduction matters when arbitrarily many free equations are permitted.
* [The two-payment example, (11)–(13)](example.md) demonstrates the distinction. On nested grids of denominator $N$ in a rectangular face of the box, nine-coordinate row prescriptions force exact diameter $2\sqrt2 N$ even with unchanged supports, a fixed span and converging entries on well-conditioned bases. One segment attains this with all losing columns. Redesign on the same face achieves the **minimum width four** at zero diameter. The example can be inserted in larger finite tests for eleven additional factors. It does not force a gap on the full box. The separate first-switch calculation shows where the unscaled gate polytope of the grid construction grows.

## Evidence and boundaries

The four proofs are pinned together at `cd5afc0ab8d590a131131b0a3ce87bf9fac01395`. Each implication is a mathematical argument. There is no independent verification here. In particular the finite premise and its original gate count are cited author results. The structural tests use the existence of exact factors on a tractable restricted family. Neither a lift of the full positive sum nor a solution on other objectives follows.

[Exact replay](checks.py) at that revision uses two selectors and two labels per part, contrast $1/128$, all $64$ words and five translations per word, including interior points. Independent score evaluation agrees with each common dot product. The rows on successive grids have the same supports wherever both are defined. The script also checks extrapolation at the fixed anchors, sign and word losses, the four ordinary corner columns and the reciprocal scale. Run `python3 -B checks.py` in this directory with Python 3.11 or later.

| Grid rows | Columns | Zero entries | Both word and translation lose |
|---:|---:|---:|---:|
| 15 | 320 | 296 | 2528 |
| 45 | 320 | 688 | 8528 |
| 153 | 320 | 1952 | 30896 |

[Lean 4.19](Diameter.lean) verifies the coordinate bound and the finite-sum inequality in (7) given the group support inequalities and balanced heights, the last algebra of (12), nonnegative realization of (13) and the first-switch slope inequality. All five `#print axioms` outputs list only `propext`, `Classical.choice` and `Quot.sound`. Separation, compactness, the semialgebraic argument, the generator bounds, the actual face, and the applications remain outside these lemmas. Replay from the repository root with the built dependency tree.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/finite-diameter
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Diameter.lean")
```

## Prior comparisons

[Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) ([journal](https://doi.org/10.1287/moor.2014.0694)) relate the cost of a polyhedral sandwich to nonnegative rank up to one. Here the outer set and the translated columns may change together. We fix the row list in the local criterion and then quantify over every such choice. [Peña, Vera and Zuluaga, v2, Propositions 1–2](https://arxiv.org/pdf/1905.02894v2#page=5) ([journal](https://doi.org/10.1007/s10107-020-01473-6)) characterize Hoffman constants by local systems and dual quantities. In (7) the numerator is the actual target support and the lifted total must balance across groups. The small-support reduction is elementary conic dependence. [Tarski–Seidenberg, Coste, Theorems 2.3 and 2.6](https://perso.univ-rennes1.fr/michel.coste/polyens/SAG.pdf#page=26) supplies projection for the fixed-list formula. The finite list comes from (33). The power comparison follows by comparing monomials. External priority remains open.

**Search coverage, 30 December 2026 UTC.** I searched the program, historical and public indexes lexically and semantically for shared rows, polyhedral sandwiches, nonnegative rank and compactness, additive diameter, Hoffman constants and semialgebraic growth. I checked the primary statements above and sampled references and later citations in the offline graph under both preprints and journal DOIs for the first two works. I also checked the [earlier Hoffman preprint](https://arxiv.org/abs/1804.08418v1) and [Seidenberg's 1954 bibliographic record](https://doi.org/10.2307/1969640). Local S2AG CS v2 is dated 10 November 2026 with citing papers from 2020, arXiv 316 updated to 29 December, and Crossref to arXiv July 2026. Historical coverage is sparse and the Seidenberg DOI had no local match. The shared queue has pending primary text and citation requests. I did not reconcile every journal revision.

**Next decision.** Test whether the reduced multiplier spaces and price maps of near-optimal finite witnesses can be chosen with $o(b)$ rational bits at one subcubic width along the depth grids. One may change the entire row list at every depth. A positive result would pass to the continuum. To exclude that width for real lifts requires the balanced obstruction for every redesign, beyond the literal clipping construction. The most direct falsification test starts with the small anchored menus from (9), requiring that their row vectors agree.
