# Separate rank tests can miss a shared direction on four transitions

WILD · [Positive slack](../../../../../../OBLIGATIONS.md) · Author candidate

**Answer for the prescribed lists.** Some legal encoders and samples in [the complete Hamming control (21)](../hamming-width/sharp.md) at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d` admit **no simultaneous assignment on either parity** with its designated list and zero signed directions on the residual. All the weighted rank tests of [(17)](../hamming-width/rank.md) pass on these same supports. Even reallocating whole positions between parities fails. At least $`\Omega(D)`$ positions must actually serve both parity classes on the test or be changed or added.

**Limit.** Pooling the two lists permits an exact repair on the adverse families without changing any payment. Another sample of the same size from the same encoder handles all pairs in the tested classes with separate lists. The missing implication is from a failure of this particular assignment of supports to a cost after unrestricted sharing and redesign. I obtain no gain over $`D\log D`$ for the unrestricted problem.

## Exact cost and quantifiers

Use $t=p=q=m$, $`N=m^2`$, $D=3m(3m+1)/2$, $m$ a sufficiently large multiple of $17$ and $`128\le L=o(m)`$. The width is $O(NL)$, in particular $`O(D\log D)`$ at $L$ of order $`\log m`$. The sample, its repetitions, the gates and all numerical payments are fixed before any pair is selected. There is no error or run-time randomness. Each positive product counts once, including each physical copy. Every tuple may use all its permitted coordinates with arbitrary real coefficients. The same column data must work for every row.

For all binary $m$ by $m$ matrices $A,B$ the products pay Hamming distance exactly. Each slot has one positive side at every tuple. The odd-distance groups already give the true maps on odd pairs and zero on even pairs. For each parity, its own list of directed bit cuts must simultaneously give $`X\mapsto(A-B)X`$ for all pairs in that class. The signed directions on that list vanish at the other parity and those on the residual products vanish everywhere. All nonnegative factors, ties and zero entries are kept. No lower bound on a positive magnitude or the perturbation is used. The impossibility is invariant under every change of numerical payments preserving the permissions.

This is the supported identity [(3) in the finite test](../../reports/2026-12-30-075327-hamming.md#what-a-factor-has-to-carry) at `ff6899888e36814958d2dd2fe5b50cc579904cb4` with additional support requirements. The earlier bound of a factor two between unrestricted supported width and minimum perturbed nonnegative rank does not impose these requirements. No conclusion on the all-price positive lift or on signed scalar graphs follows without a transfer.

## Why the same slots fail

1. [The first example](encoder.md) hides fourteen disjoint changes from the sampled parities. [The alignment lemma](alignment.md) forces a nearly invariant subspace whose dimension is too close to half an odd multiple. This gives a loss $`\Omega(m/\log^2 m)`$ for that example. An even number of copies defeats this single-family argument.
2. [The stronger obstruction (15)–(23)](overlap.md) works at any repetition count. Four overlapping sets of neighbors force the kernels on adjacent words to approximate spaces with the full residue factor. Only two bits change on each tested pair. The four transfers from $000,011$ to $110,101$ through their common first bit have one shared rank budget near half the ambient dimension. After a controlled adjustment the four transfers together have rank at least $16/17$ of that dimension. This proves a linear deficit even allowing arbitrary low-rank errors separately in every block.
3. [The actual Hamming lists (24)–(27)](permissions.md) use twelve disjoint supports. The top-layer parity choices preserve both the full encoder distance and sparse detection. The first eleven changes give the four-transition contradiction. The twelfth pins the available counts under any reallocation between parities. If $`b_0`$ positions are shared on both classes, changed or added, then $`6L+3b_0\ge10^{-12}N`$. This counts a shared position only once. For each designated list separately, $`L+b_0\ge10^{-12}N`$ already follows on its own class.

## How the transfer fails

The [separate-list repair](permissions.md#repair-with-separate-lists) splits existing payments into $O(N)$ extra positions, preserving every distance value. It handles all within-class pairs at once, where each class is a coset of the space $`\mathcal K`$ of even combinations of the twelve change supports. Here these cosets are finer than tuple parity.

The [pooled repair](permissions.md#repair-by-allowing-the-same-slots-on-both-parities) instead uses the unchanged numerical factorization. In the two adverse cosets the physical raw positions can now serve both classes. The spare bit distinguishing them also switches sampled parities. There are enough such positions to cancel the cross contributions from the shared raw readings. Extending the new readings by zero outside the two families retains all true odd maps globally. Counting only raw changes at the spare bit would give a false obstruction to pooling.

[Resampling (28)](resampling.md) makes the second sample read the individual logical changes, giving all within-coset maps on the designated lists at the original reserved length. Moreover a uniform sample with replacement typically has no invisible nonzero word of weight at most $4N/L$. Thus the proof cannot simply search for another short hidden word after arbitrary redesign. Neither repair supplies all remaining even maps between cosets.

**Next decision.** Test a common direction constraint across cosets that have disjoint sampled signatures. In particular require the same sampled slots both to cancel the cross contributions of pooled raw readings and to transmit even differences between cosets. A lower bound must allow a different decomposition of that cancellation and keep the prescribed odd maps in the accounting. The two-coset repair above is a test any proposed inequality must pass.

## Prior work and attribution

* [Gál, conference version, Lemmas 3.2–3.3 and Theorem 3.4](https://web.vu.lt/mif/s.jukna/boolean/Gal-span-programs.pdf#page=4) relates supported matrix decompositions and rank tests to Boolean span program size. The target here is a matrix of linear maps, with bounded multiplicity per orientation and all four products sharing the same factors. No lower bound for general Boolean span programs is claimed.
* [Li and Özgür, v4, Definition 2 and Lemma 1](https://arxiv.org/pdf/1402.5326v4#page=5) bound the growth of a subspace under channel products from near-half-dimensional decoding. This is the closest comparison for the passage from shared kernels to small dimension losses. [Bresler, Cartwright and Tse, v2, Theorem 1](https://arxiv.org/pdf/1303.5678v2#page=3) assumes generic channel matrices. Here the matrices are differences of explicit shifts repeated on many copies. The coupled four-transition rank budget and the common Hamming products are additional requirements.
* The finite-orbit comparison is [Polishchuk and Ryan, v1, Theorem 3.1 and Corollary 3.3](https://arxiv.org/pdf/2612.00906v1#page=6), already applied in [the prior parity argument](../hamming-prior/parity.md) at `1dbc1111dd0bdb8559e6d00143515d72cba8a793`. Its needed form is proved again in [the alignment proof](alignment.md#a-multiple-of-the-odd-dimension). The claims of exact payment, XOR cost and sufficiency of the separate weighted tests on the full cube use [the earlier author comparison](../hamming-width/result.md) at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d`. The new impossibility proof does not require its weighted rank theorem.

Priority remains open. Program and historical searches included span programs, parity support, rank tests, subspace invariance and interference alignment. Offline title and citation searches covered the above preprints, their indexed published identifiers and the Gál journal identifier. Coverage included arXiv 316 through December 29, 2026, S2AG CS v2 of November 10, 2026 with CS citing records from 2020 and Crossref links through July 2026 with selected updates. I checked the linked primary texts. Recent and non-CS citation records are incomplete. Journal theorem numbering has not been reconciled across all versions. Requests for missing arXiv pages and citation records were filed in the shared queue.

## Verification

* The finite computation in [the overlap proof](overlap.md#a-fixed-finite-matrix-calculation) is a premise. [Elimination modulo 101](residues.py) gives both dimensions $289$ through length three. [A second implementation](transitions.py) solves over the rationals and checks all 820 words in each order modulo $103$. It also attains the critical rank $512$ of $544$ in an exact example.
* [Lean 4.19.0](Directions.lean) verifies the cyclic argument and the full rank bound for (23) over arbitrary finite-dimensional real copy spaces, after identifying the two equal-dimensional spaces by bases. Four axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The approach to (23), the algebra certificate, sampling, embeddings and repairs remain outside Lean.
* [Operators](operators.py), [first embedding](encoder.py), [permissions](permissions.py) and [resampling](resampling.py) check sample identities and finite analogues. These include 8,191 kernel combinations, 4,096 labels on the second geometry, 23 invertible comparisons, 96 orientation cases and 8,192 tests of twelve pairs of outputs. The small parameter examples isolate the algebra and do not instantiate the asymptotic probabilistic existence proof. All checks are author checks. There is no independent verdict.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/even-directions
for f in operators encoder residues transitions permissions resampling; do
  python3 -B "$d/$f.py" || exit 1
done
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Directions.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
