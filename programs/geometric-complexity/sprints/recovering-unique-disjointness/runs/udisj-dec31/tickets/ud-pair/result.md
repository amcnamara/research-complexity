# What the two lifts must share across groups of inequalities

**PAIR · [faces](../../../../../../OBLIGATIONS.md) · author candidate, 31 December 2026 UTC.** [Sprint](../../../../SPRINT.md) · [finite tradeoff](partition.md) · [larger copy](repetitions.md) · [adverse family](intervals.md).

## Decision

Failure to recover an exact unique-disjointness table on $`k=\lceil24\log_2 D\rceil`$ labels forces a large **rank across groups of inequalities** for polynomial-size lifts. I obtain no general implication from that rank to a superlinear inequality count. The [reviewed counting bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` still gives $`\Omega(D\log D)`$ for the unrestricted problem here.

Take $`C_n+Q=R`$ on all binary singles and unordered pairs, $`D=n(n+1)/2`$. Use any real lifts with $a$ and $b$ inequalities respectively for $Q$ and $R$, including after redesign. Use the affine direction space of feasible slack vectors in each lift. At a cut of the inequalities, count its dimension modulo directions confined to the two separate sides. Let $`w_Q,w_R`$ be the respective minima over trees of the maximum cut dimension, with one leaf per original inequality and all internal vertices of degree three. Equations are free. No assumption on the dimension of auxiliary fibers, the bit lengths or the ordering of the inequalities is needed.

* **Charge.** For polynomial costs, $`a w_Q=\Omega(D^2)`$ and $`b w_R=\Omega(D^2)`$. Each side also pays order at least $`D^2`$ in the sum of prefix cut dimensions in every order. For a sufficiently small absolute $`c\gt0`$ and any polynomial list of partitions into groups of at most $cD$ inequalities, a single price on both sides forces order at least $D$ across the groups of **each** partition, even on the restricted preimages. See [equations (3)–(9)](partition.md). Cut dimensions are never added to the objective as extra inequalities.
* **Extraction.** If $a$ is polynomial and $`a w_Q`$ is below a sufficiently small constant times $`D^2`$, [equations (15)–(17)](repetitions.md) force $`b\ge2^{\Omega(n/\log^2 n)}`$. No upper bound on $b$ is needed. If $`u=16k\lceil\log_2(2k)\rceil`$, the finite test detects a deficit above $`ts(u+k-2)`$ from the tested $`t^2`$ dimensions. It recovers $`C_k`$ with one negative point, so $`b\ge D-\binom{k+1}2+\lceil(3/2)^k\rceil`$. This is an exact support test with one translation over all rows and columns. The price and embeddings may depend on the lifts. The smaller [pivot test](partition.md#4-turning-the-deficit-into-one-exact-table) uses only one right choice.
* **Sufficient widths.** If either width is $`O(\sqrt D)`$, the combined count is $`\Omega(D^{3/2})`$. Either width $`o(D/\log D)`$ suffices for a diverging improvement over counting. For a putative exception one can restrict to $`a+b\le D^2`$, so the polynomial-cost premise is harmless. The same argument gives the two unconditional inequalities $`b(1+w_R)=\Omega(D^2)`$ and $`a(1+w_Q)+b=\Omega(D^2)`$ by taking the large-cost cases directly. For the first use the positive partition test alone when $`b\le D^2`$, regardless of $a$.
* **Limit under redesign.** [Equations (10)–(14)](intervals.md) give a different target of dimension $N$ with $`O(N)`$ virtual cost, yet every polynomial-size pair for it pays the corresponding $`\Omega(N^2)`$ products and high simultaneous face charges on both sides. This uses [V2](../../../../../../LITERATURE.md#virtual-formulations) for the base family only. Thus choosing an efficient pair cannot generally ensure small width. The remaining implication would need further structure specific to the correlation hull. This example supplies no upper bound for it.
* **Signed computation.** The [separate triangular implication](partition.md#6-adverse-controls-and-interpretation) applies to the two lifts compiled from a signed graph with shared maxima. It gives width products for those lifts and no improvement to the unrestricted gate count. No class separation follows.

## Why this measures a shared resource

The moving cube has exponentially many different optimizers at cost $2n$. A natural segment lift has zero charge when the two slacks of each interval stay together. This remains true with arbitrary real directions for the segments. The [controls](partition.md#6-adverse-controls-and-interpretation) distinguish this argument from deleting an unrelated lift by fiat.

For a general pair, use two banks of binary data to move the mixed products away from all preassigned group images at once. Independent choices in disjoint batches leave room for further restrictions. Any move supported within a group now vanishes on the mixed readings of the common face. A deficit of negative directions leaves room to recover the products of free bits by taking disjoint repetitions. This time it is the positive lift that must pay the ordinary cost. If no such deficit occurs, the rank is charged to the actual quotient of the negative slack space. The high-width control shows why no cost can be charged afresh each time a different list is supplied.

## Checks and boundaries

[Crossing.lean](Crossing.lean) at `e3d4680005456b29e9ae5a303443d2be76fe344a` proves monotonicity on coordinate masks, the rank charge given the avoidance and containment hypotheses, pivot selection in one column and the common translated readings given the pivot equations. [Selection.lean](Selection.lean) proves the row atom bound including offsets and repeated coefficients, joint independence given the successive tests, and splitting a box over fixed summands. In the joint statement one may express each successive quotient by a linear map to the original space using a complement to its kernel. The seven printed declarations use only `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0 with trust zero.

[Exact replay](checks.py) at `e6b66e32bbf8064cf958b13deb02a01a3e6039e8` checked 3,072 coordinate masks, 8,748 selector words, 121 pivots (one above the first threshold), 23 independent negative motions and 1,344 translated slack entries. The small banks test (7) onward directly, outside the asymptotic sampling parameters. The interval checks included 4 hits in 65,536 masks for a line, 132 in 12,288 masks across planes and 56 nonzero determinant coefficients. The repeated-bit checks include 3,905 coefficient lists, the exact upper sum in (17) through $`k=16`$, and 10,000 mixed readings on 2,500 shared choices despite the two maps having disjoint useful positions. The [original controls](../../../../../../controls.py) passed for $`1\le n\le7`$.

```sh
d=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair
python3 -B programs/geometric-complexity/controls.py
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
(
  set -e
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for name in Crossing Selection; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$name.lean"
  done
)
```

The face geometry, selection probabilities including the basis union bounds, use of ordinary extension complexity, tree partitions, two-layer construction and asymptotics are hand arguments. The checks supply no independent verdict.

## Source comparison

[Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) ([journal](https://doi.org/10.1007/s00454-014-9655-9)) supplies the established ordinary lower bound once the smaller body is recovered. [Kashyap, v1, equation (4) and p. 18](https://arxiv.org/pdf/0711.1383#page=6) ([journal](https://doi.org/10.1109/TIT.2009.2023718)) gives the code cut dimension and branchwidth convention. Here the subspace is over the reals and comes directly from slack labels. [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) ([journal](https://doi.org/10.1137/25M180130X)) give the virtual size comparison. It imposes no small branchwidth in this argument. The adverse example depends on the distinct [Black et al. theorem and edition](intervals.md) and uses classical Vandermonde matrices in a deformed product. The three proofs link the precise local antecedents and revisions.

I searched program and historical records, the semantic index, the offline academic graph and external primary texts for face restrictions, crossing ranks, branchwidth, virtual size, deformed products, binary columns and disjoint supports. The local scope included arXiv 316 through 29 December 2026, S2AG CS of 10 November 2026 with CS endpoints and citing year from 2020, July Crossref links and selected December updates. Citation and reference checks under preprint and published IDs yielded S2AG incoming and outgoing counts of 13 and 0 for Kaibel–Weltge, 0 and 0 for Kashyap, 40 and 0 for Alexeev et al., and 2 and 0 for Sanyal–Ziegler. OpenAlex had 26 incoming matches on the Kashyap DOI. Hertrich–Loho returned 12 and 45 in S2AG via arXiv, with incoming OpenAlex records on the journal DOI. Black et al. returned 0 and 20 via arXiv. I did not identify a journal edition for V2 or reconcile all versions of the other sources. Outgoing records for older papers were especially sparse. Priority remains open.
