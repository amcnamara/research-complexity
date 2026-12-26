# HOST return on the fixed K3 family

**Accept the stronger root comparison.** [The exact layout and restrictions](family.md) give two distinct reasons for a lower bound. The [size accounting](charge.md) retains the gates saved by substitution. The [signal calculation](faces.md) explains precisely when a step demanding a constant first NOT on one whole child can fail.

| Input to the majority | What survives at every sufficiently large length | Reason |
|---|---|---|
| Fixed HALF-CLIQUE | A larger all-polynomial budget than $j$ and the exhibited NP-hard restriction | Opposite children expose $Q$ independent edges with no change of NOT allowance |
| Any independent monotone root, even a constant | Exclusion through $j$ using the same external seed estimates | Force OR or AND on independent children, with a correction gate if needed |
| One input bit | A signal of polylogarithmic size can prevent every unchanged-child restriction from making the signal constant | Each child need only expose a mask certifying both endpoint values |

The easy-root family need not be easy as a whole. We obtained neither an upper bound at $`j+1`$ nor a proof that all larger exclusions must use HC. The root projection proves hardness separately from the uniform membership assertion. The latter is taken from the source with the length convention noted in [NP attribution](family.md#np-attribution).

## Receiving decision

Before source matching, HOST predicted transfer at the actual triangular length, with no extra NOT from padding. Adopt [SYNTH's ambient comparison](../lb-synth/bound.md) at `533d860dced24293b086eba38cea5f084440c972` as well. With $`\ell(s)=\lfloor\log_2 s\rfloor`$, put

```math
r(s)=\ell(\ell(s)),\quad B(s)=\ell(s)-r(s),\quad
d(n)=1+\ell(r(n)+1),\quad L(n)=B(n)-d(n).
```

For K3, $`Q\le n\le32Q`$ eventually, hence $`B(n)\le B(Q)+5`$. After direct restriction at most two shared constants suffice. [SYNTH's composition](../lb-synth/Transfer.lean) allows two more. Both costs fit $`Q^{A+1}`$ for source size $`n^A`$ eventually. For each fixed $A$ take $n$ large enough that $`d(n)\ge D_{A+1}+6`$. The excluded budget $`L(n)`$ is then at most $`B(Q)-D_{A+1}-1`$. This also handles any slower diverging integer loss. The [edge-length witness](family.md#the-contribution-of-the-root) is another valid choice. This step uses no rounding of the base shift to a guessed constant.

At the matched conditional upper budget $`\lceil\log n\rceil-1`$, the gap is $`\log\log n+\log\log\log n+O(1)`$ for the displayed $d$. The opening gap using $j$ was $`2\log\log n+3\log\log\log n+O(1)`$. The improvement is a consequence of prior work. Exponent-dependent constants do not imply a fixed additive loss below $`B(n)`$ that excludes all degrees. No unrestricted class conclusion follows.

## Evidence and next decision

The margin in the seed test covers the inclusive tie in Kardeş. The [RESIDUAL argument](../lb-residual/seed.md) at `a9d9396ec32f6161ac736b03d9070f8dd0169a2f` independently addresses pinned seeds and gives stronger separation information. Its avoidance calculation overlaps the zero-certificate estimate here. Our proof uses a tail bound on disjoint equal pairs. No priority is attached to the avoidance estimate.

For the support and size results, compare [Kardeş, Lemmas 2.1 and 3.1](https://arxiv.org/pdf/2612.00464v1#page=4), [Cruz, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/), [Thompson, Lemma 5](https://zenodo.org/records/25165298), and classical [gate elimination](https://web.vu.lt/mif/s.jukna/boolean/chapter1.pdf#page=36). The ECCC endpoint was intermittently unavailable. The indexed Cruz statements and Thompson's full restatement were checked. These supply the closest operations. No novelty is claimed for restriction, gate elimination or OR repair alone.

The ticket started at `75b82c391860e11b841543cd38fea6d5519f0c3e`. Searches on 26 December 2026 covered disjoint OR, first negation, majority, monotone certificates, Harnik–Raz hitting sets and gate elimination in program, historical, formal, academic and web sources. Some semantic vectors and the historical index were stale. The academic snapshot included S2AG CS of 10 November, Crossref to arXiv through July and arXiv updates through 25 December. Citation checks in both directions resolved CKR under the preprint and journal IDs. Kardeş's arXiv and DOI queries and Thompson's DOI lacked resolved S2AG coverage. Literature priority remains open.

Three local Lean 4.19.0 files and finite Python checks are described in [signal verification](faces.md#checks-and-scope) and [circuit verification](charge.md#verification). This is a candidate handback without an independent verdict. The exact branch argument and the counterexample to mandatory first-signal constancy end this investigation early. Park optimization of a single constant root. A new test worth addressing would have to force a high cost even **after** the continuation has been corrected, or retain a hard target larger than either disjoint child. No such step is asserted here.
