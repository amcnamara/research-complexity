# How many reference histories can a splicing test use?

**WINDOW · windows obligation · candidate.** Let $`M=|Y|\ge1`$, $`h=\log_2 M`$, $`s=1+h+\log_2 N`$. For every cap $`1\le r\le M`$, **one fixed deterministic local transition table** has a common $O(s)$-bit preparation and time

```math
O(Ns^2r^2)
```

for exact closure of all supplied positive histories under iterated timed assembly. Up to $r$ distinct supplied references may interleave arbitrarily in each batch. The number of changes is unlimited. Donors can range over the entire supply. The result holds separately with just the control restriction, with just the work-cell restriction, and with both together.

At $`h=\lfloor\sqrt N\rfloor`$, no universal $`N\,\mathrm{poly}(s)`$ time bound with this preparation budget survives when $r$ grows faster than every polynomial in $s$, even under both restrictions. Thus the distinction between polynomially and superpolynomially many **different** references changes the answer on that scale.

## How the upper bound works

[The guard proof](guard.md) gives all movement and timing costs. The work tape is binary, semi-infinite and initially zero beyond the contiguous preparation, with one head. The separate one-way input can pause. Both heads start at zero. There is one final bit. The public cap is encoded within the preparation, along with a modulus separating live prefixes of equal length. The preparation is chosen for $`N,Y,r`$ and shared by all paths. Its construction is free. Every physical step thereafter is charged. If a single start for $`N,Y`$ must meet every cap's time budget at once, the answer is negative, since the same deterministic histories would have to meet the time for one reference and the closure test for $M$.

Hold the old prefix residue and next block together as a pair. A list of Boolean residue tests separates any candidate pair from at most $r$ other pairs. For a whole group of these tests, store one flag per logical cell. Each sweep carries the flag and the two pair digits of one position. A flag differing from all the references forces a single donor along its tagged scan under the control rule. Under the cell rule, it instead forces one donor on all visits to the unchanged physical flag bit while successive scan tags reveal the pair. Either argument recovers the old prefix and the block from one donor. The old prefix is already live by induction. Its residue therefore suffices to recover its identity. Determinism recovers every step of the assembled history and permits iteration. Cross-batch transfers may be left unrestricted.

## Where the cost falls

| Evidence | Time | Work extent |
|---|---|---|
| [Grouped residues](guard.md) | $`O(Ns^2r^2)`$ | $O(s)$ |
| [All references via a short walk](saturation.md) | $`O(Ns(s+M))`$ | $O(s)$ |
| [Displaced residue tests](motion.md) | $`O(Ns^{5/2}r^{3/2})`$ | $`O(s+\sqrt{sr})`$ |
| [Displaced walk tests](motion.md), $`R\le\sqrt M`$ a power of two with nonnegative exponent | $`O(Ns^2 M/R)`$ | $O(s+R)$ |

The walk uses a common short description of test maps chosen to isolate every candidate from all different supplied pairs at its layer. Its existence uses an established expander bound. The elementary residue argument is independent of that ingredient. The displacement variant pays to move data and return, using the same elapsed time but different work positions on different words. A test value chooses both a physical mark position and a time slot.

[Two lower tests](lower.md) explain the distinction. Padding a variable $r$-subset with a fixed disjoint set gives $`T=\Omega(\sqrt r)`$ with unrestricted motion at the stated square-root scale. For a stronger test, group catalogues by preparation. Except for a small class, each member can drop any one word while retaining all its other words under that start. Its matrix of timed step records must then be $r$-disjunct. Otherwise the omitted word's history could be assembled from a covering set, using the immediately preceding donor as the reference at each cut. This satisfies both rules, including at batch boundaries.

Write $`J=\min\{r^2,M\}`$. Except for a fraction at most $`2^{-N+O(\sqrt N)}`$ of catalogues at this scale, every successful supply with $O(s)$ preparation has $`T=\Omega(J)`$ for common head trajectories, $`T=\Omega(J/(NW))`$ in the first $W$ physical cells, and $`T=\Omega(\sqrt{J/N})`$ without that extent limit. The fixed layout therefore matches the dependence on $r$ up to polynomial factors in $s$ when work extent is $O(s)$. For $`r\ge\sqrt M`$ the displacement result matches the unrestricted exponential rate. The best unrestricted time for intermediate caps remains open.

## Comparisons and consequences

* [The previous fixed tuple construction](../tape-window-local/proof.md) at `5b7b19e46e9be16c1ae653e65e457b0e142a6154` used $`O_r(Ns^r)`$ time with control depending on $r$. Its separate repetition argument charged changes. The [two-reference failure](../tape-window-local/switches.md) is excluded by the new tests. With one blank start for all catalogues, the [one-reference price](../tape-window-local/blank.md) is $`\Theta(N^2/(1+\log N))`$. With a fresh reference at every cut the [blank price](motion.md) has rate $`2^{N/2+O(\log N)}`$.
* The [December comparison](../tape-window/comparison.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e` aligns the circuit conventions. At $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$ for fixed $`0\lt\mu\lt1`$, circuit descriptions give $`h=O((S+1)\log(n+S+2))`$. For $r$ bounded by any fixed polynomial in $s$, an argument valid for this positive experiment cannot exclude all $`N\,\mathrm{poly}(S)`$ times. [Free prefix transitions](../tape-window-prefix/prefix.md) at `fe4311c77ac8d2d051f729d66e88a174732f4759` can supply even the live/dead decision. [Guessing and verifying](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md#L55-L65) can choose a different circuit per word. Here the same deterministic local steps suffice on the prepared positive experiment, but the constructed machines accept every word. Nothing supplies a sound test of unsupplied inputs or a cheap preparation for a named family from blank.
* [Thistlethwaite v1, §§3–4](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L97-L175) and [Khanukov v1.0.2, §§2–4](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L58-L128) use reference records for simultaneous substitutions. I checked the public source versions for these conventions. I do not attribute the growing reference pool experiment to those authors.

## Prior work and verification

The supervisor proposed the modulus tests, unchanged marker and padded support comparison. The arithmetic rows have close precedent in [Eppstein, Goodrich and Hirschberg, §2, Lemma 1](https://ics.uci.edu/~dhirschb/pubs/cgta.pdf#page=3). Their sieve takes suitable prime powers. Here the machine simply enumerates all small moduli and groups the rows into paid scans. The [classical bound reported by Shangguan and Ge](https://arxiv.org/pdf/1501.03566v2#page=2) prices the disjunct matrix once one has forced it from physical records. [Hoory, Linial and Wigderson, §3.3 and Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=31) give the background for saving random bits with walks and the spectral input used in [the construction](saturation.md). The application here is to amortizing the *preparation bits* of a deterministic tape experiment.

I searched the program, historical and academic indices and public sources for timed splicing, disjunct matrices, strongly selective families, cover-free families and residue tests. Historical vectors were stale. With S2AG CS dated 10 November 2026, Crossref links from July 2026 and arXiv metadata through 25 December, the sieve article had 23 citing S2AG items under both identifiers. The disjunct-matrix article had 15 via [its DOI](https://doi.org/10.1109/TIT.2016.2614726) and zero via its preprint lookup. The [expander survey](https://doi.org/10.1090/S0273-0979-06-01126-8) had 487. These lookups gave no outgoing reference coverage. The December deposit DOIs in the [program record](../../../../../../LITERATURE.md) were unresolved locally. Priority is open.

[Verification details](checks.md) separate the six Lean declarations, binary group replay, local motion tests and finite examples from the hand proofs. This result has no independent verdict. It limits a specified positive-path method. The unrestricted windows obligation and the circuit decision problem remain open.

**Next decision.** Test the gap between a set of records and a unit-speed path through them. At intermediate caps, a stronger motion lower bound would have to exploit the ordering of separating records in time and position. It must allow the displaced marks above, preserve arbitrary stalls, and explain how an obstruction for many catalogues can force a consequence on one named family.
