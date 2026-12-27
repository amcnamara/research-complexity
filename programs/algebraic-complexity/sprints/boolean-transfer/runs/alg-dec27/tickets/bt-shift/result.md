# Parity at every positive shift

**SHIFT · candidate hand proof.** Take parity on $N\ge3$ bits. Put **all** odd words on the rows and **all** even words on the columns. Let $M$ count disagreements in both directions and $J$ be all ones. For exact nonnegative rank over the reals,

```math
 1.75527N-3\lt\mathrm{rank}_+(M-\epsilon J)\le4(N-2)
 \qquad(0\lt\epsilon\le1).
```

This is one pair of bounds for shift one, each sequence tending to zero from above, and the minimum over positive shifts. The prefix factors at a single position partition the columns, so the smaller shifts need no extra summand. The [first checkpoint](https://github.com/amcnamara/research-complexity/blob/fc9bf87576c14670cd93f5d9fbb7410968206995/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-shift/parity.md) paid one extra. See [the improvement](tradeoff.md) and the [lower certificate](parity.md#a-finite-certificate). The argument counts distinct excluded vertices using the two factor spaces of the **same** decomposition. Arbitrary restriction preserves the upper bound. The lower proof uses the full input sets.

## What changes with the representation

For $`M-\epsilon J=UV`$ limit the ordinary rank of $U$ to $N+1+d$, for any integer $d\ge0$. Put $`k=\min(d+1,N-2)`$. The [dimension tradeoff](tradeoff.md#four-costs-with-the-same-order) gives minimum width $`\Theta(k2^{N/k})`$, uniformly in all parameters. The same order holds for the fewest inequalities with at most $d$ extra **real** variables, even when only the Boolean answers matter. It also holds for an exact hull lift under the same budget. For a projection required to satisfy the shifted distance inequalities, minimum inequality count equals the restricted width exactly.

At $d=0$ the exact width is $`2^{N-1}`$ for every positive shift. At zero the two disagreement terms per bit suffice with affine generators on both sides. Thus the affine restriction can turn linear cost into exponential cost as soon as the shift is positive. A linear number of additional independent functions restores linear width. A linear Boolean XOR chain realizes parity. Consequently dimension control of this kind cannot be assumed for free when testing arbitrary circuit implementations.

The [error controls](sensitivity.md) separate three assumptions. With affine row-side generators the exponential cost survives entrywise absolute error below $`\epsilon(D-1)/(D+1)`$ for the largest odd $D\le N$, and $2N$ terms suffice at that error. With only the ordinary rank cap, the order in (3) survives error at most $`\epsilon/(64N^{3/2})`$. For arbitrary factors, (6)–(7) correct a signed error of rank $p$ and entry magnitudes at most $\delta$ using at most $4p$ extra terms and $`\delta\sqrt{2p}`$ of the available shift. A strictly positive remainder is essential.

**Decision.** Retain [the shift implication](../../../../../../STRATEGY.md) and park parity as a target for superlinear unrestricted width. The example supplies no unrestricted circuit lower bound beyond the linear scale. A distinct next test would be whether the shift spent in the signed correction can be reduced at linear width for errors arising between two nonnegative low-width matrices. A bound using only ambient dimension would miss the low error rank in (7). No successor has been issued.

## Attribution and comparison

* [Hrubeš, Theorems 2.3 and 2.5, 2020](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) concern the minimum of ordinary shifted ranks and separation, up to the stated linear overhead. Lemma 3.9 uses an unspecified sufficiently large addition. [Hrubeš and Talebanfard, v1, Proposition 4](https://arxiv.org/pdf/2105.11996v1#page=3) give the obstruction for parity in the original coordinates.
* [Gillis and Glineur, 2012](https://doi.org/10.1016/j.laa.2012.06.038) and [Dewez, Gillis and Glineur, Section 4](https://doi.org/10.1016/j.dam.2020.09.028) treat restricted rank and polyhedral face counts. [Ashburn, v2, 18 December 2026, Lemma 2.3 and Proposition 1.4(c)](https://zenodo.org/records/25365350) supply the unshifted precedent for excess dimension. The current count uses the whole inverse image of the affine space for each orientation, with its dimension fixed by the factorization. It concerns question (3) in that deposit's Section 6. It does not settle the conjecture for the unshifted full cube.
* [Conforti and Pashkovich, v2, Section 2.1](https://arxiv.org/pdf/1305.3782v2#page=4) and [Emdin et al., v3, equation (1)](https://arxiv.org/pdf/2203.01082v3#page=2) are prior parity constructions. [Mikhalev and Oseledets, v4, Theorem 4.2](https://arxiv.org/pdf/1502.07838v4#page=5) gives the column selection in the error control. The applications and distinctions are detailed in the proofs.
* The initial prediction for SYNTH was that the threshold and perturbation deposits would miss ordinary all-shifts rank. The relay left the decision unchanged. [Lee, 30 November 2026, Theorems 1.1 and 1.4](https://zenodo.org/records/24668142) concern products over individual tensor coordinates. Theorem 1.8(3) further restricts the weak-parity mixture. For signs $u,v$ given by the two sides' parities, $`1+\theta uv=\sum_{b=\pm1}\mathbf1_{\{u=b\}}(1+\theta bv)`$ has at most two nonnegative terms for $`|\theta|\le1`$. [Xie, 15 September 2026, Theorem 1.1](https://zenodo.org/records/22783087) considers monotone arithmetic circuits on arborescence coefficient perturbations with $`2^{-aN}\le\epsilon\le1/2`$. Neither supplies the missing lower bound. This ticket makes no claim about affineness in edge labels after a syndrome map.

The initial local revision was `e6cdacf44cc920e48bc3516375ea41f61ba6613d`. The search included the program index, the older local index (flagged stale), public semantic and lexical retrieval, academic titles and citation links, the primary papers and online follow-ups under shifted Hamming distance, restricted nonnegative rank, parity lifts, auxiliary variables and rectangular maximum volume. The S2AG CS snapshot is dated 10 November 2026 with citing years from 2020, Crossref links July 2026 and arXiv updates through 25 December. Reference and citation checks included preprint and published IDs for Hrubeš–Talebanfard, Gillis–Glineur, Conforti–Pashkovich, Emdin et al. and Mikhalev–Oseledets, plus the journal DOI for Hrubeš. Coverage was incomplete, including the two Ashburn identifiers, the Gillis–Glineur S2AG match and the Emdin et al. conference identifier. The three Zenodo PDFs matched their record checksums. These deposits were compared at statement level. No unreviewed deposit is needed as a theorem. **Priority and independent verification remain open.**

## Replay and coverage

From the repository root with the pinned Lean 4.19.0 and adjacent Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-shift
for f in replay blocks sensitivity
do
  python3 -B "$d/$f.py" || exit 1
done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for f in Witness Conversion Repair
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Prefix replay](replay.py) checks every pair at $3\le N\le10$ at shifts $1$, $1/4$ and $`2^{-N^2}`$, both midpoint orientations, the finite vertex counts and the rounded slope. [Block replay](blocks.py) checks $3\le N\le9$ at every effective budget, including fractional witnesses of violation $\epsilon/k$. [Sensitivity replay](sensitivity.py) tests the shell formula through $N=10$, a signed correction at $N=6$ and a perturbed affine space at $N=8$. These are exact finite checks, with no numerical rank optimization.
* [Witness](Witness.lean) checks the single-flip identity and exclusion injection, including nonnegative combinations. [Conversion](Conversion.lean) checks absorption given Farkas identities and positive surplus, telescoping and the distribution and necessity of the margin. [Repair](Repair.lean) checks the two-sign payment given coefficient bounds and the threshold implication given the shell identity. The nine declarations use only `propext`, `Classical.choice` and `Quot.sound`. Polyhedral geometry, the dimension counts, block construction, selection, norm estimates and the complete theorems remain hand arguments.
