# One ordinary equality check separates private guessing from deterministic replay

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Candidate hand proof · Independent review and priority open

**Yes, even for two halves in their given order.** There is a fixed uniform machine with one initially blank work tape, private binary choices and one erased equality submission. On every path it halts within $`n(\log(n+2))^{O(1)}`$ paid steps for $`n\ge1`$. It has exactly one accepting path when

```math
\bigoplus_{i=0}^{n-1} z_i
\left(\bigoplus_{e\ge0,\ 2^e\le i} x_{i-2^e}\right)=1
```

and none otherwise. Both reply indicators have factorization norm at most two on every partition. Apply the [deterministic movement bound](../tape-online-replies/movement.md#movement-theorem) at `c5d406f07184d9442e08a01a52454af20279c827` with query cap $`Q=n^2`$ and price bound two. Under independent fair pairs, outside a set of mass $`2^{-\Omega(n/\sqrt{\log n})}`$, an exact deterministic machine either makes $`\Omega(n^2/(\log n)^{3/2})`$ work moves or pays more than $n^2$ appends for a larger query. Thus the separation is between an unambiguous verifier and an exact deterministic decision with the same input order, oracle and single delayed answer.

## How the comparison is enforced

The [machine and cost convention](certificate.md#the-machine-and-the-quantifiers) allow a one-way input with pauses and a permanent marker, one work head with unit motion and one invisible append-only word. All scans, tape returns, stays, control operations, choices and appends are charged. The length is learned from a paid copy pass. No candidate gets to choose its own length or alignment.

* [Effective matching](certificate.md#a-length-dependent-matching). Emit one true copy per outgoing lag in source order and guess the incoming copies in destination order. The word length determines $n$, hence the fixed permutation of occurrences.
* [Ordinary halves](certificate.md#ordinary-comparison-in-the-given-order). Instead order both halves by lag. For each lag $l$ write the first $`n-l`$ data bits in order in the first half. In the second half guess those bits while scanning requests starting at position $l$ and XOR the products into the verdict. A single comparison forces every guess. Every incorrect guess sequence fails, even when it produces the desired parity.
* [Grouped copies](certificate.md#fewer-guesses-by-reusing-a-window). The stronger guess bound comes from using each checked copy for several lags. Write overlapping windows in natural order, guess in exactly that order and store the guesses in transposed order by repeated physical scans of scratch cells. Padding and overlaps are checked too. The position permutation is performed by tape motion inside the verifier. The oracle still compares identical offsets.
* [Affine control](certificate.md#a-relaxed-affine-comparison). Allowing simultaneous linear constraints permits guessing the $`n-1`$ nontrivial convolution bits directly. This comparison distinguishes checking sums from checking copies.

## The two prices

For any split of a matching, test local edges on each side and list the crossing endpoints in fixed edge order. Use vector zero on local failure, and the coordinate unit vector indexed by that list on success. For the two resulting vectors $u,v$, the YES and NO entries are

```math
\langle u,v\rangle,\qquad \langle(1,u),(1,-v)\rangle .
```

Their maximum row norm times maximum column norm is respectively at most one and two, irrespective of how the query was produced. YES has price one whenever a satisfying word exists. Unused constant cases have prices zero or one. A simultaneous affine condition $`Lx+My=b`$ over the binary field has the same bounds with labels $`Lx`$ and $`b+My`$.

More precisely, for a matching with $k$ crossing edges put $`d=2^k`$, $`a=1-1/d`$, and let $f$ count sides having at least one entirely local edge. The exact NO price follows from [the earlier sharp comparison](../tape-online-replies/prices.md#exact-comparison-including-local-failures) at the same revision. After deleting repetitions its matrix is $`J_d-I_d`$ plus one all-ones row or column for each possible failing side. All valid labels occur because the edges are disjoint. Unmatched positions only duplicate rows or columns. Thus the exact NO price is $`2a`$ except in these cases.

| Local failure sides | Label count | NO price |
| --- | --- | --- |
| $`f=1`$ | $`d=1,2`$ | $`1/\sqrt{1-a^2}`$ |
| $`f=2`$ | $`d=1,2,4`$ | $`(a+2\sqrt{d+2})/(4-1/d)`$ |

## How many guesses are necessary?

The [path lower bound](lower.md#statement) holds even with ambiguous acceptance. For every fixed $`0\lt\eta\le1`$ and $`0\lt\epsilon\lt\eta/4`$, off $`2^{-\Omega_{\eta,\epsilon}(n)}`$ of the independent fair positives, **every** accepting path using at most $`n^{2-\eta+o(1)}`$ steps needs more than $`(\eta/4-\epsilon)n`$ binary choices. Acceptance through NO or without a call has exponentially small fast mass no matter how many guesses are used. These conclusions also hold for the single affine control. A fast matching acceptance on the typical positives must compare linearly many edges across a suitable split as well.

| Test and allowed elapsed time | Lower bound on typical positive paths | Upper bound on every path |
| --- | --- | --- |
| Ordinary halves, $`n\,\mathrm{polylog}(n)`$ | Any fixed constant below $`1/4`$ times $n$ | $`O(n\log n/\log\log n)`$ guesses |
| Ordinary halves, $`O(n^{1+\delta})`$ for fixed rational $`0\lt\delta\lt1`$ | $`\Omega_\delta(n)`$ | $`O_\delta(n)`$ guesses |
| One simultaneous affine test, $`n\,\mathrm{polylog}(n)`$ | $`\Omega(n)`$ | $`n-1`$ guesses for $`n\ge2`$ |

The grouped upper bound is tight for [fresh literal copies charged per polylogarithmic local summand](lower.md#the-literal-copy-cost-and-its-limit). The gap for unrestricted ordinary equality at near-linear time remains open.

**First use of determinism.** In the [earlier replay](../tape-online-replies/visits.md#exact-form-of-a-class) a fixed record and one input projection determine that side's submitted fragments. With private choices the projection can produce many labels. Joint unambiguity still permits the correct label for one side to vary with the other side's input. On fast paths a slab partition with small pieces costs only $`o(n)`$ recorded bits before the guesses. A coloring gives linear mixed rank. Each compatible label gives a monochromatic product by soundness, and private choice counts bound how many such products can touch each projected input. [The cover estimate](lower.md#treating-the-two-replies-separately) prices that multiplicity, including overlaps. It does not presume that an arbitrary guessed circuit must compute a deterministic local history.

## Provenance, tests and next decision

The supervisor suggested literal lag copies and testing their alignment before inferring a physical advantage. [Clifford, Jalsenius and Sach, §4.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15) supply the lag pattern with a different output schedule. The [earlier two-color rank](../tape-online-mask/rank.md#two-colors-on-many-parts) at `1bf3bfb56edb6797f34d62b24c02155bc8231bd6`, [SCALE slab records](../tape-scale-queries/queries.md#group-visits-as-in-the-single-output-proof) at `e5c3c1fbbb425c9c9680c17c0b348546336f9c27` and [paid sweeps](../tape-online-price/sweeps.md) at `3fc7cee8ebf2699d30c5900f57aa85710a4cfa03` are the geometric inputs.

* [Pitassi, Shirley and Shraibman, ITCS 2023, Definitions 6–10 and Lemma 15](https://morganfshirley.com/papers/equality-oracles.pdf#page=9) relate equality communication to covers and bound a binary factorization parameter by rectangle incidences. [Cheung, Hatami, Hosseini and Shirley, author text pp. 7–8, (7)–(8)](https://morganfshirley.com/papers/gamma-2-separation.pdf#page=7) combine equality-protocol bounds for unambiguous collections. Here the private bits are paid on an actual path, the partition depends on its visits, and soundness permits a cover even with ambiguity.
* [Kuželka, Theorem 1](https://arxiv.org/pdf/2609.32959#page=2) studies numbers of accepting paths of a one-tape machine on unary inputs with a different tape convention. Here even **one** accepting path can require a large number of private choices. This is a different quantity.
* Searches covered unambiguous equality, limited nondeterminism, slab snapshots and binary factorization, using the shared program index, older history and primary texts. Program vectors were available, older history vectors stale. The academic graph used S2AG CS v2 of 10 November 2026, citing years from 2020, Crossref links from July and arXiv metadata through 25 December. Reference and citation checks included ITCS 2023, the journal identifier of the factorization separation and the accepting-path preprint. Earlier references and alternate editions were incompletely indexed. No priority conclusion follows.

[Labels.lean](Labels.lean) checks the weighted cover inequality with [toolchain, command and axioms](lower.md#checked-part). Rerun `python3 -B slots.py` and `python3 -B covers.py` in this directory. The [slot audit](certificate.md#audit) and [cover audit](lower.md#finite-tests) check the finite accounting, including wrong guesses, padded windows, empty visits, repeated pieces and overlapping labels. The physical description, mixture induction, rank estimate and asymptotics remain hand arguments.

The recommended next decision is to review the charged transpose schedule and the two inclusions needed for label incidence and sound mixing. A stronger unrestricted guess bound would need to account for reuse of encoded guesses. The result separates the models for this specific parity. It supplies no transfer to raw circuit membership or to the general class objective.
