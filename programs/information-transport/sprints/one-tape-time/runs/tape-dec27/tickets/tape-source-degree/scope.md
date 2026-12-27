# Fixed degree permits a linear history on one work tape

**Decision for [source](../../../../../../OBLIGATIONS.md).** Yes. Every fixed binary degree admits a common deterministic history with a linear clock. Under the December catalogue bound, no common linear factor can cover unbounded feasible degrees. This separates the two regimes without a claim about exact decision of the whole circuit catalogue.

Let $`n=2^p`$, $`N=2^n`$, $`d=n-p`$. In December order there are $`2^d`$ consecutive rows of $n$ bits. The family $`\mathcal R(d,k)`$ allows an independent multilinear binary polynomial through degree $k$ in each lane, as a function of the row bits. The size threshold is $S$ and the full catalogue is $Y$. Write $`B(d,k)=\sum_{j=0}^k\binom dj`$ and $`\beta=3+2\sqrt2`$.

| Result | Assumptions and consequences |
|---|---|
| [Catalogue](rows.md) | Each family word costs at most $`7nB(d,k)`$ ordinary gates. At $`k=2`$ the threshold $`2^{21}n^3`$ covers every such word, including every cubic field donor under any invertible binary row transformation. |
| [Upper bound](tape.md) | For $`n\ge64`$ and $`1\le k\le n/32`$, one deterministic local transition table per length and degree accepts exactly the family in $`O(N\beta^k/\sqrt{k+1})`$ steps, with at most $N$ control states. It is sound for $Y$ whenever $`\mathcal R(d,k)\subseteq Y`$. This covers all sufficiently large lengths for any fixed $k$. |
| [Lower bound](converse.md) | In the full window $`2^{21}n^3\le S\le N/(64n)`$, every local machine with at most $N$ states accepting only words in $Y$ has probability at most $`1/N`$ of any accepting path within $`\lfloor N4^k/2^{18}\rfloor`$ steps on uniform distinct donors, for $`1\le k\le d/2`$. Completeness then forces slow accepting paths on all other donors. |
| [Closer comparison](converse.md#consequences-for-growing-degree) | For growing $`k\le n/32`$ the lower time factor is $`\Omega(\beta^k/k)`$ if the accepted set has the indicated smaller size bound. This includes exact family acceptance, or soundness in the catalogue with $`S\le N^{7/8}`$ eventually. The gap to the upper factor is $`O(\sqrt k)`$. |

At larger degrees with $`2k\ge d`$, the family is already too large for the December catalogue. In particular the lower bound does not posit a machine with contradictory promises. The result for growing $k$ has feasible examples. By the upper price and $`B(d,k)\le2^{n/4}`$, even $`k=\lfloor n/32\rfloor`$ fits some thresholds below $`N^{7/8}`$ for sufficiently large lengths.

## Why one work head changes the comparison

The supervisor proposed recursing on the grouped increments and ordering records by maximum bit position. A row visits the nodes indexed by initial segments of its low set bits. Each node has one free starting vector. Later visits supply consecutive differences in that list. A node whose maximum bit is $h$ is visited only $`2^{d-h-1}`$ times. Charging each round trip, even from the origin, leads to a finite sum bounded by a central Delannoy number. The counter, chunk storage, end marker, input stalls, blank binary tape and single answer are included. The transition table is fixed before any coefficients or hidden change of row basis. It can depend on length and degree. Its size in states is charged. There is no randomness, external position index or guessed donor.

The [earlier width comparison](../tape-source-carry/shared.md#a-fixed-word-for-every-law) at `62f51111af668bba28de96e2ac912706b2d21ded` shows why erasing the work tape is invalid. With just $N$ carried states, even free position tables and hidden identity donors already force a positive false acceptance probability in that model for large lengths. Every such donor is in the present family. Here the tape contains additional persistent bits, and two prefixes with the same state can have different work contents. The new count pays for retrieving those contents. In the opposite direction the [published repeated donor comparison](../tape-source-repeat/test.md#tape-and-control-costs) at `9cb6ebaf7bc2d657cb167f1d7cff7fbd2084be4b` supplies the local model and the bounded chunk observation. That result allows positive error on individual NO words and requires completeness for the original field donors. Here we impose zero false acceptance and require completeness for the binary degree family. These requirements concern different sets.

The lower bound uses the size of a freely prescribable part of an arbitrary projection. It then splices **all bits consumed by each color**, keeping the charged records unchanged. This accounts for all symbols even if a lane was observed only in part. This part applies even to nondeterministic histories. The [early circuit guess comparison](../../../../../../LITERATURE.md#what-the-recent-preprints-already-claim) is consistent with the result. Within the feasible window the new factors are bounded by a fixed polynomial in $S$. For example $`2^k\le B(d,k)`$ and $`nB(d,k)\le\log_2|Y|\le3nS`$ imply $`\beta^k\le(3S)^3`$. This cannot yield the uniform time gain required by [the program](../../../../../../STATE.md#sufficient-lower-bound). The exact upper history also prevents attributing a superlinear lower bound at fixed $k$ to these donors alone.

## The first missing promise

For any invertible binary row transformation the first excluded field power is $`X^{2^{k+1}-1}`$ when $`k\lt d`$. For $`k=2`$ this is $`X^7`$. The full December polynomial family requires maximum binary degree $`\lfloor\log_2 K\rfloor`$, where $K$ counts its coefficients. At that degree the binary family exceeds the entire catalogue throughout the admitted window for all sufficiently large lengths. See [the determinant and counting argument](rows.md#first-missing-field-power). Thus a consequence for the full source would have to use its additional coefficient relations. No finding here supplies a fast exact decision on that full promise or an efficient way to produce the slow words.

**Next decision.** Keep the obstruction for fixed binary degree. For growing degree the open quantitative question is whether one path pays separately at several widths near the best single width in the converse. An argument adding these charges would have to control reuse of the same crossings. For the sprint objective, reopen this route only with a reason the coefficient relations could force a gain beyond every fixed polynomial in the threshold.

## Source quantifiers

Choose the uniform law on distinct words of $`\mathcal R(d,k)`$ first. The bad fraction can depend on the local machine. In particular any list of $q$ sound machines fixed independently of the draw has a common exceptional fraction at most $`q/N`$ by a union bound. A law on such machines with zero probability of accepting each fixed NO word has sound support up to a null set, since there are finitely many words at the length. Averaging gives joint fast acceptance probability at most $`1/N`$ for an independent machine and donor. For fresh local random choices with zero false acceptance, retain the transitions of positive probability. Any finite path of the resulting machine has positive probability, so it is sound and the same exceptional fraction bound applies. These conclusions require the stated local model. Allowing positive error on NO inputs removes the soundness premise of the splice. The argument gives no efficient way of choosing a common slow input.

## Closest sources and attribution

* The single-lane family is the binary Reed–Muller code. [Abbe, Shpilka and Ye, Section II-B](https://arxiv.org/pdf/2002.03317v2#page=5) give the usual recursive split, and [equation (3)](https://arxiv.org/pdf/2002.03317v2#page=12) treats the derivative that lowers degree. We use these elementary facts for the increments in the given address order. [Kashyap and Thangaraj, equation (12) and Proposition 6](https://arxiv.org/pdf/1102.2734v3#page=6) study the optimal trellis in standard bit order. Their branch complexity does not charge the travel of a separate work head to retained bits.
* [Heijnen and Pellikaan, Theorem 5.10](https://ruudp.win.tue.nl/paper/29.pdf#page=22) and [Beelen, Theorem 3.1](https://arxiv.org/pdf/1807.01123#page=6) describe generalized Hamming weights. A restriction kernel is a subcode supported on the omitted coordinates. Thus these weights already control extremal projection ranks. The concave interpolation in [the proof](converse.md#uniform-bits-in-a-correlated-projection) is a direct weaker bound sufficient for this application. The [central Delannoy asymptotic](https://arxiv.org/pdf/math/0411128#page=2) is also classical.
* The local model and the counting and splicing method are due to Khanukov. See [Theorem 2 and its proof](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L57-L127), [v1.0.1](https://github.com/khanukov/mcsp-adaptive-splicing/releases/tag/v1.0.1), an external preprint. Compare [the earlier source tail](../tape-source/source.md) at `b4d74839b5684064ad282f93b98444c57bce51de`. The present donors can fail full projection uniformity within the cap. We count on free subsets but splice the entire consumed sets, changing both the width and the entropy loss. The other proposed contribution is the common local history with its sum of distances, which permits a comparison of the two degree dependences. **Priority remains open.**

On 27 December 2026 the program index searches included `row increments donor tape`, `multilinear polynomials recursive row degree` and `one tape projection rank cost of splicing`. The shared history search included `bounded degree multilinear polynomial Reed-Muller`. The nearest internal comparisons were the carry and repeated donor results linked above. Local vector coverage was stale.

The local citation search used S2AG CS v2 of 10 November, arXiv metadata through 25 December and the July 2026 Crossref to arXiv sample. Searching both arXiv and journal identifiers gave 97 citing and 54 referenced S2AG records for [the survey](https://doi.org/10.1109/TIT.2020.3004749), 22 and zero for [Beelen](https://doi.org/10.1007/s00200-018-0369-8), and 23 and zero for [Banderier and Schwer](https://doi.org/10.1016/j.jspi.2005.02.004) with two Crossref citations. The [trellis article](https://doi.org/10.1109/TIT.2012.2191935) had no returned S2AG edges on the DOI and no S2AG match by arXiv ID. The preprint's [archive DOI](https://doi.org/10.5281/zenodo.25208675) was absent from the local matches. These counts describe discovery coverage alone.


## Reproducing the checks

**Candidate, pending independent review.** The upper realization by local steps is a hand argument. The finite lower bound has a Lean proof in the imported machine model. Its interpretation for the usual polynomial family, the substitutions for the circuit catalogue, the asymptotic estimates and the probability corollaries here are hand deductions. Exact coverage is recorded with the [row](rows.md#verification), [motion](tape.md#scope-of-verification) and [converse](converse.md#formal-scope) proofs.

For a clean replay follow the [environment instructions](../tape-source/source.md#replay) with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Use release v1.0.1 linked above. Check the upstream sources against its `SHA256SUMS` and place them with the eleven local Lean files in a fresh scratch directory on `LEAN_PATH`. With the built libraries on that path too, run there

```sh
set -e
for name in Machine Counting Partition Encoding Finite Circuit Arithmetic Source Main \
    Asymptotic Transfer Grid RowTail Initials Catalogue Travel Control Volumes \
    RowDensity Price Profile Projection Lanes DegreeTail
do
    lean -j2 -t0 -DwarningAsError=true -o "$name.olean" "$name.lean"
done
```

All 13 upstream hashes matched. All modules compiled. Local files matched the replayed copies byte for byte. Of the 38 local axiom reports, 36 used `propext`, `Classical.choice` and `Quot.sound` and two omitted choice. In particular `DegreeVolume.degreeTail` has no remaining projection hypothesis.

Run `python3 -B controls.py` in this ticket directory. [The checks](controls.py) cover only combinatorial identities and numerical premises.

| Quantity checked | Range | Cases passed |
|---|---|---:|
| Record ranks, parent incidences and sum of travel charges | $`1\le d\le11`$ | 24,564 records |
| Individual monomials in the first increment | $`1\le d\le8`$ | 86,870 rows |
| Arbitrary unequal or equal splits of the projection profile | $`1\le d\le9`$ | 384,843 splits |
| State count | dyadic $`64\le n\le4096`$, $`1\le k\le n/32`$ | 254 |
| Price for the largest catalogue at $`m=2k`$ and for exact acceptance at $`m=\lfloor(2+\sqrt2)k\rfloor`$ | same lengths, $`9\le k\le n/32`$ | 208 each |
| Exclusion at the full field family's maximal binary degree | both endpoints of each nonempty interval of constant $`\lfloor\log_2 S\rfloor`$ at these lengths | 15,381 thresholds |
