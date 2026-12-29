# A uniform transfer for truth restrictions on canonical images

**BARRIER · uniform · candidate.** Under the precise assumptions below, a single polynomial-clock computation with rare errors on explicit locality-three prints yields **one uniform separator of the canonical End-of-Line pair**. A common polynomial list suffices. The conclusion includes error patterns specifying truth values on arbitrarily many rows with all input names unrestricted. The fraction guarantee by itself still fails a common-list test.

## Quantified result

Use the [locality-three print measure](blocks.md#domain-and-notation). Count distinct promised strings with the header, arities, ordered names, padding and truth slots all charged. Let $N$ be the entire explicit length of the relation instance **and** the supplied Boolean readout circuit. Use fixed $`0\lt\epsilon\lt1`$, an integer $`d\gt1/\epsilon`$, and the [normalization and clock](canonical.md). At normalized core dimension $n$ take $`m=n^d`$, $`k=m-n`$ and $s=n$. Require the following eventually at every scheduled dimension.

* One fixed deterministic computation on the large prints has polynomial running time on every input. Its fraction of errors on the whole promised domain is at most $`2^{-\gamma m-m^\epsilon}`$, with $`\gamma`$ defined by the [source count](blocks.md#domain-and-notation).
* At **each** normalized side input, on valid ternary loop backgrounds with three successor anchor tables zero, the [positive certificate condition](list.md#structural-hypothesis) holds with a fixed width $w$ and a polynomial envelope $`M=m^a`$. The descriptions of these sets may differ across inputs. No description, advice or membership oracle is supplied to the printer.

Here are sufficient special cases. Each refers to the set of bad products at one core, restricted to that background domain.

| Description | Required width |
|---|---|
| Union of $M$ patterns prescribing arbitrary truth entries, with no restriction on names | $w=1$ |
| Union of $M$ systems of binary affine equations on the truth entries, including parities spanning different rows | $w=1$ |
| Union of $M$ products of arbitrary allowed sets of whole truth tables per row, with no restriction on names | $w=7$ |
| Union of $M$ conjunctions of predicates, each predicate reading at most $w$ parity bits of the truth vector | Any fixed $w$ |

Each term may additionally require one of arbitrarily many small certificates fixing up to $s$ complete records. No lower bound on the number of restricted truth values is assumed. The certificate has to imply error throughout its agreeing part of the valid slice. Covering the errors by an arbitrary superset would be insufficient.

Take $`n=\max\{c(N+1),n_0\}`$ for fixed constants as in the [canonical comparison](canonical.md#consequence-and-explicit-cost). The same list works over **every** input and readout circuit of that length. At least three quarters of its products are clean at each promised core. Thus a strict majority has the required ordinary bit. The set of clean indices can vary. There is no selection of a canonical solution or assumption that different readouts select the same solution.

For the affine case the elementary list uses $`O(M^2 k^2)`$ printed copies. A [shorter alternative](cost.md) uses $`O(\min\{M^2k^2,M^3k\log(2Mk)\})`$, including an explicit preprocessing bound. For general fixed $w$ the list is still polynomial. With $`N_m=m+1+2m(10+3\lceil\log_2(m+1)\rceil)`$ and $`J=q^2`$ as [specified here](list.md#quantitative-statement), the basic clock is

```math
O\left((N+1)^4+q^{3/2}\log^2 q+
J\big(m\log^2 q+N_m+T(N_m)\big)\right),
```

where $T$ bounds the assumed computation. This includes normalization, finite-field preparation, all $`J N_m`$ printed bits and each use of the common clock. All parameters are fixed across lengths or computed from the length. The statement is structural and supplies no such typical-case computation.

## Proof and limits

1. **Change the functions.** The [previous list](../bit-uniform-padding/majority.md) at `7d0f55cf16a49756bae673d3211ac7eade58569a` varies only names. One permitted term saying that every table is zero catches it entirely. Here three successor outputs are zero and every row reads those anchors. Thus the predecessor after the successor is identically zero even when all other noninitial truth entries vary independently.
2. **Price little information.** [The mixed completion bound](blocks.md) at `dc5a66e12fe36a75161fc9ec4a817203b6a57712` counts how many other promised prints must go wrong if a listed error has a certificate of $s$ records and $r$ truth equations. Freezing only anchors and pivot positions outside a large block retains the [parent price](../bit-uniform-padding/width.md#bounds) to $`O(r+\log m)`$ bits. The global budget rules out all targeted low-codimension regions.
3. **Control the remaining terms.** [The sample and partition](list.md) bound hits on affine regions by a standard small-bias construction. One failed predicate removes a definite fraction of any mixed affine region. Branch on the first disagreement, without assuming independent tests. Only the proof uses this partition. No decoding of errors is charged to the printer.
4. **Charge the entire input.** [The transfer](canonical.md) uses the [agreement comparison](../bit-source-scope/agreement.md) and [width accounting](../bit-source-scope/width.md) at `1d34fa95118387f96738a6686ea53b55c263fc2c` as candidate premises. Every End-of-Line label is preserved, including when labels mix. The converse uses the reverse comparison with empty errors. The conditional existence statement is therefore equivalent to separability of the pair under those comparisons.
5. **Attack the proposed list.** [Concentrating errors at one canonical image](adverse.md) uses unrestricted names even for variable-arity rows. At most $M$ affine terms can mark half of any list of length at most $`2M(14k-o(k))`$ under the same budget, with the precise rank in that proof. Even individual truth prescriptions defeat any fixed polynomial list if the polynomial term bound is chosen afterward. Without a term bound a single family catches all fixed uniform printers eventually.

The [uniform obligation](../../../../../../OBLIGATIONS.md) remains open. No implication from an arbitrary running-time bound to the shape of the error fibres was proved. Nor does a marked set alone show that any computation has exactly those errors. **Next decision.** Can the list guarantee survive if one term can test the incidence of names across many rows as well as the truth values? A first adverse test is the single condition that all rows read the same three anchors. It catches the whole current family and leaves at most $`{k\choose3}(6\cdot128)^{2k}`$ backgrounds at one core, far below the budget. A useful extension would need to disperse this incidence while preserving the mixed completion count.

## Exposure and attribution

I authored the previous uniform-padding proof, including its zero-table failure and canonical normalization, and previously read the agreement comparison. Before comparisons on this assignment I recorded the prediction that three anchors permit independent truth variation and proposed a bounded-independence moment test against long terms. I then recorded the small-bias and pivot alternative, the zero placeholders for the mixed count, the partition for overlapping predicates and the adverse span test before checking them. The proof uses the latter methods, which remove any explicit minimum term length.

* [Pudlák, 2017, Definition 8, equation (7) and Lemma 5.5, pp. 26–27 of v2](https://arxiv.org/pdf/1601.01487v2#page=26) supplies the canonical pair and the transfer using an all-answers search reduction. The program's cited argument provides the separate move to explicit local endpoint labels. The new use here is the uniform majority over full prints under a specific exceptional-set restriction.
* The powering list and its parity estimate are [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3, Section 5](https://johanhastad.se/almostindep.pdf#page=10), [published in 1992](https://doi.org/10.1002/rsa.3240030308). The [1993 addendum](https://doi.org/10.1002/rsa.3240040109) discusses constructing the field representation. The [Naor–Naor construction](https://doi.org/10.1137/0222053) is related background. [Chari, Rohatgi and Srinivasan, Section 2 and Theorem 2.2](https://www.cs.umd.edu/~srin/PDF/bias-jou.pdf#page=7) combine conditional probabilities with small bias and give the same underlying powering estimate. The small auxiliary list uses a direct integer potential.
* [Ta-Shma, STOC 2017, abstract](https://www.cs.tau.ac.il/~amnon/Papers/T.STOC17.pdf#page=1) reports substantially stronger explicit small-bias support tradeoffs. Any uniformly enumerable distribution on these slots meeting the same bias and index budget can replace the sampling component with its own charged printing time. The elementary bounds here make no coding priority or optimality claim.
* [Cohen and Shinkar, 2016, abstract](https://authors.library.caltech.edu/records/z7ha7-85c80) study the minimum number of terms in a DNF of parities, the affine-union special case. [Li and Zhong, October 2026, v1, abstract](https://arxiv.org/pdf/2610.27127v1#page=1) describe short point lists and decompositions for bounded-width CNFs in circuit lower bounds. Here the predicates can involve arbitrary parities. We exclude accepting regions by charging actual promised completions at one core and bound the remaining hits. We use no general lower bound or pseudorandomness theorem for this circuit class.

**Search coverage.** Lexical and semantic searches covered the programs, local and paper indexes on canonical pairs, small bias, affine subspaces and bounded-width parity tests. The historical local index reported staleness. The offline academic snapshot reported S2AG CS v2 of 2026-11-10, CS to CS citations from 2020, arXiv 316 and updates through 2026-12-25, Crossref to arXiv of 2026-07. I queried both directions for the cited primary identifiers, including the [published canonical comparison](https://doi.org/10.1017/bsl.2017.32), the [earlier small-bias conference version](https://doi.org/10.1145/100216.100244), [conditional-probability conference version](https://doi.org/10.1145/195058.195411) and [journal version](https://doi.org/10.1006/jcss.1999.1695). The Naor–Naor journal DOI had no resolved local record and several other reference lists were empty. I did not establish edition equivalence or exhaustive coverage for the coding and recent circuit literature. Priority remains open.

## Author checks and replay

* [blocks.py](blocks.py) checks the arity weights through dimension six, all tails in 8,192 asymmetric pivot examples and a counterexample to relaxing anchor wiring.
* [sampling.py](sampling.py) enumerates all 1,048,576 seed pairs at $k=4,M=2$. Two overlapping rank-four conditions together hit 99,968 entries. The all-zero truth test hits 3,486. It checks output records at selected indices and four affine-cover examples. The small dimensions test the sampling argument separately from the asymptotic budget.
* [splits.py](splits.py) tests 14,535 pairs of forbidden fibres on four bits and 1,000 wider cases. A common-variable example has mass $9/16$ against a false product estimate $27/64$. [short.py](short.py) checks all parity biases and the exact potential for three auxiliary lists.
* [Blocks.lean](Blocks.lean) proves the abstract unique-tail argument and the product edge identity. [Characters.lean](Characters.lean) proves the character cancellations and estimates from the root and flipping assumptions. [Cover.lean](Cover.lean) checks the finite mass recurrence and quarter bound. Lean 4.19.0 at trust zero reports no axioms for `onlyTail` and subsets of `propext`, `Classical.choice` and `Quot.sound` for the rest. Arity conversion, the pivot count, field construction and polynomial roots, existence of the partition, prior quantitative inputs, clocks, adverse sets and pair comparison remain hand arguments. No independent review is claimed.

Replay from the repository root with the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-canonical-padding
T="$PWD/$D"
for f in blocks sampling splits short; do
  python3 -B "$D/$f.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Blocks Characters Cover; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$f.lean")
done
node graph/github_math.cjs "$D/"*.md
node --test graph/test_markdown_math.cjs
```
