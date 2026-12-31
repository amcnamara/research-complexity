# Exact verification of the simultaneous query bound

**Supervisor verification · queries-dec31 · 31 December 2026.** The upper bound in [CONSTRUCT](../tickets/slq-address/proof.md) now has an end-to-end Lean proof. This closes the formal gap recorded at [hour three](2026-12-31-195917-hour-03.md). It verifies the existing rate. The independent [CHECK verdict](../tickets/slq-check-address/review.md) applies to its original parent. The formalization here is additional supervisor work, reviewed against main at `a5212dfa01c92cd1208273cc42be64cbfc9664af`.

For [the minimum worst-case number of distinct readings in (1)](../../../SPRINT.md), the theorem `SlqQuery.rate` gives

```math
 L=\lfloor\log_2 u\rfloor\gt 2^{20}
 \quad\Longrightarrow\quad
 L\,T(u)\le 2^{20}u^2,\qquad T(u)\lt u^2.
```

The sufficient threshold is very large. The conclusion is asymptotic. `SlqQuery.below` proves that for **every** positive real $`\epsilon`$ there is a threshold beyond which **every** integer size satisfies $`T(u)\lt\epsilon u^2`$. `SlqQuery.refutation` negates the positive-constant quadratic lower bound. The two lower bounds $`\Omega(u^{3/2})`$ and $`\Omega(u^2/\log u)`$ and a strict saving below the latter scale remain open.

## How to check the statement

Start in [SlqQuery.lean](SlqQuery.lean). The following definitions specify the object being minimized.

* `Index u` is `Fin (u^3)`. A store assigns one real square matrix to each index. A request is a vector of length $u$ of integers in $`[0,u^4)`$. A policy maps a request to a finite set of indices.
* `recovers` quantifies the coefficients before the real input matrix. They may depend on the request, index and output. Each reading is the double sum of measurement entries times input entries. Only indices in the one selected set are used, even when the output coordinate changes.
* `spans` requires that for every request $a$ and every real test vector $z$, the matrix $`az^\top`$ lies in the real span of the selected matrices. `model` proves equivalence for each fixed dictionary and policy. Matrix units identify the coefficients of the linear maps. The reverse direction chooses expansions of the unit outputs before the input arrives.
* `budgets` asks for one dictionary and one policy covering **all** requests at the given budget. This implements the two inner optimizations in (1). A family of choices with cost at most $s$ exists precisely when every request can be covered with at most $s$ indices from that dictionary. An uncovered request disqualifies that dictionary at any finite budget.
* `T` takes the infimum of the feasible natural budgets. `fallback` embeds the coordinate dictionary and charges all $`u^2`$ entries. `attained` proves the infimum is a genuine minimum at every size. `optimalPolicy` gives exact recovery at that minimum.

The passage from typed tables to actual indices also matters. `indexed` embeds the set of all slot and label pairs into the cubic dictionary, fills unused entries with zeros, and takes the image of the selected pairs. Distinct slots give distinct indices because the slot is part of the pair. The sum therefore converts to a sum over a finite set with exactly the claimed cardinality. An identical matrix at different indices can incur multiple charges.

## The missing step was one choice shared across supports

Each stage has many overlapping sets of words. A word must carry **one** binary vector, shared wherever it occurs. The required rank is over the reals. The parent uses a binary-field union bound and odd minors. [SlqSpanning.lean](SlqSpanning.lean) supplies a direct real argument with the same dimensions.

Let $`T_1,\ldots,T_J`$ be finite subsets of any common index set, and let $D$ be the required dimension. Assume

```math
 J(2^D-1)\lt 2^{|T_j|}\quad\text{for every }j.
```

There exists an assignment of a binary vector in $`\{0,1\}^D`$ to each index such that the vectors in **each** $`T_j`$ span $`\mathbb R^D`$. Furthermore, one can choose $D$ indices in each set that represent every real target by linear combinations with that same choice of indices.

Here is the argument checked in Lean. Expose the indices one at a time. A real subspace of dimension $a$ contains at most $`2^a`$ binary vectors. More generally this holds for a translate. To prove it, split a nonsingleton set of binary points along a coordinate on which two points differ. In each part all differences belong to a common subspace of dimension at most $`a-1`$. Induction proves the assertion.

For a support with $k$ indices exposed and current rank $a$, put $`q=2^{D-a}`$ and charge

```math
 2^k(q-1).
```

If the next index belongs to the support, average uniformly over its $`2^D`$ possible vectors. The chance of leaving the rank unchanged is at most $`1/q`$. If the rank grows, the new $q$ is halved. For $`a\lt D`$, the expected new charge divided by $`2^k`$ is at most

```math
 \frac{2(q-1)}q+\left(1-\frac1q\right)(q-2)=q-1.
```

At full rank the charge stays zero. Supports missing the new index are unchanged. By summing before choosing the vector, **one** choice keeps the total from increasing, with arbitrary overlap among the sets. The initial total is $`J(2^D-1)`$. Even one failed final support would cost at least $`2^{|T_j|}`$. This proves simultaneous spanning. The file uses integer sums in `halve`, `fill` and `simultaneous`. Finally `chooseRows` extracts a basis in each support and constructs the expansion for any target.

## Realizing the word systems

[SlqComplete.lean](SlqComplete.lean) instantiates the preceding lemma twice and discharges `SlqAssembly.LocalData`. The length and dimensions are those used in the [reviewed signed recursion](../tickets/slq-check-address/review.md#why-all-carries-and-outputs-survive).

```math
 t\ge 2^{16},\qquad 2t\le 2^d\le 4t,\qquad
 m=\lfloor t/64\rfloor,\qquad M=m+2d,\qquad
 R=2^m-2M-2,\qquad J=\binom{M}{m}2^m.
```

A column is a pair of subsets $`(F,H)`$ of the $M$ positions with $`|F|=m`$ and $`H\subseteq F`$. Its middle word has symbol three on $H$, two on the rest of $F$, and one elsewhere. `labels` counts these pairs. Equality of the middle words recovers both sets, so distinct columns have the required vanishing cross terms.

| Family | Support in column $`(F,H)`$ | Vector dimension | Target of the inverse map |
|---|---|---|---|
| Row words | All subsets of $F$, of count $`2^m`$ | $R$ | Each standard basis vector |
| Digit words | The $d$-subsets of the complement of $F$, of count $`\binom{2d}{d}\ge 2^d`$ | $t$ | The vector of binary place values |

The subset is the set of positions carrying symbol two in the row or digit word. Within each family, this same subset always receives the same binary vector. `slack` proves the strict size condition for both families. `supportFamily` proves the support counts, index matching and the two real reconstruction equations. No tensor identity or list estimate enters the choice of bases.

`SlqComplete.data` supplies this information to the [previous assembly proof](SlqAssembly.lean). It checks the pruned product identity on word indices, the exact number of charged paths, signed expansion of every intermediate integer, composition, padding and both budget and coverage inequalities. Only terminal labels are stored. `SlqComplete.full` now gives an actual common table under the stated size threshold without a local existence hypothesis.

## Exact adverse tests

[check_spanning.py](check_spanning.py) tests the new choice argument separately.

* All 256 subfamilies of the three-bit cube obey the one-step inequality. Equality with positive deficit occurs 64 times. An integer determinant of magnitude two also exhibits real spanning where the binary-field rank test fails.
* On nine cyclic supports of six indices each, the initial total is 63. A single failure would cost 64. Choosing one vector at a time gives totals $`63,57,46,27,20,12,0,0,0,0`$. Every final support has real rank three.
* Without sufficient size, separate spanning tests are inadequate. Demand rank two on all ten pairs of five indices. Every pair by itself admits a basis. Even allowing entries from $`\{-1,0,1\}`$ gives only four nonzero real directions. All 59,049 joint assignments fail at least one pair.

The finite cases test the mechanism. The universal claim rests on the formal proof.

## Reproduction and limits

Run from the checkout with the existing Lean 4.19.0 and Mathlib dependencies.

```sh
r=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31
python3 -B "$r/reports/replay_query.py"
python3 -B "$r/reports/check_spanning.py"
```

[replay_query.py](replay_query.py) builds the eight modules from source in a fresh directory. It loads five earlier sources by exact Git revision and three new ones beside the script. It uses `--trust=0`, treats warnings as errors and checks the reported theorem dependencies. All 37 printed axiom reports used only `propext`, `Classical.choice` and `Quot.sound` or a subset.

| Input | Pinned revision | Contribution |
|---|---|---|
| CONSTRUCT · `SlqFixed` and `SlqTables` | `3c37c6027079c26f98b873eb820c34210e9ec46d` | [Fixed counts](../tickets/slq-construct/FixedCounts.lean) and [radix expansion](../tickets/slq-construct/Tables.lean) |
| CONSTRUCT · `SlqAddress` | `52d3832efddadcbab801a26b948cb0cea38712a3` | [Signed composition and final selection](../tickets/slq-address/Address.lean) |
| CHECK · `SlqBudget` | `abd149c26812e2b05651285c69e6307c2260ebcd` | [Uniform path and storage budget](../tickets/slq-check-address/Budget.lean) |
| Supervisor · `SlqAssembly` | `b8bca3020934a17561ba9287f2a2fecfe3d11648` | [Composition from local word systems](SlqAssembly.lean) |

The [original attribution](../tickets/slq-address/evidence.md#attribution-and-closest-theorem) applies. CONSTRUCT and [TENSOR](../tickets/slq-tensor/proof.md) supplied parallel batching arguments after the historical [RECURSE sign tables](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md). The partial product is due to Schönhage, in the form given by Coppersmith. [Keewoo Lee v2, Lemmas 5.1–5.2 and Section 5.3](https://arxiv.org/pdf/2612.07975v2#page=7) supplies the fixed weights, product pruning and simultaneous binary extraction. CONSTRUCT re-encodes the signed addresses on fresh factors. No priority claim is made for the application or the real spanning proof.

The formal result concerns exact reals with unrestricted computation and precision. It does not verify the separate [sensitivity variant](2026-12-31-bounded.md) or either geometric transfer. The [two transfer verdicts](../tickets/slq-check/review.md) remain separately scoped. There is no upper bound here on signed maxima or cancelling lifts, and no class conclusion.
