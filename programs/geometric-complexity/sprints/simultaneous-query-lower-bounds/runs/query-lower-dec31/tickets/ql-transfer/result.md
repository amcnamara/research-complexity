# Which sign estimates suffice for the simultaneous grid?

**TRANSFER · candidate.** The grid milestone remains open. A square-root loss in a sign dimension bound would suffice. Allowing an additional logarithm gives an equivalent test if one also charges the dimensions surviving prescribed binary place values.

Every result below is for one fixed bank of $L$ scalar real linear measurements, one data-independent common list and linear decoder per request, all outputs together, exact on every matrix in the specified space. $s$ is the expected number of distinct indices on uniform signs, with success on every word. No entry access, coefficient bound, stability, integrality or restriction on changing basis is assumed. $S(u)$ and $T(u)$ minimize worst common list size on full real square data of side $u$ with cubic storage, for signs and the [sprint grid](../../../../SPRINT.md) respectively.

## Decisions

| Claim | Scope and status |
|---|---|
| [Opening reduction](https://github.com/amcnamara/research-complexity/blob/08fb2772a08f448efcea1af6ab6fe8ecd769cd3e/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/TRANSFER.md) | [Independent review](https://github.com/amcnamara/research-complexity/blob/02cadaaff157eb7a6bf079253bb2303d742d275f/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-check/review.md) confirms the rank drop, both representation directions, the factor two from the grid and the exact sign-block count. |
| [Rectangular mean to full square, (1)](square.md) | Put $`q=\max\{m,j,\lceil L/d\rceil\}`$ for a positive-dimensional space of $`m\times j`$ real matrices. At every $`n\ge128q`$, $`S(n)\le512 n^2s/d`$. Thus $`d=O(s\sqrt q)`$ is equivalent to the worst-case sign milestone and sufficient for the grid milestone. |
| [Shape and powers, (10)–(12)](shape.md) | The two maximum evaluation ranks suffice in place of the ambient sides, at constant loss. Pure tests such as $`d=O(sL^{1/6})`$ or $`d^3=O(s^2L)`$ would each suffice. The latter suffices even when restricted to banks with storage per data dimension at least both evaluation ranks. |
| [Grid criterion, (5)–(7)](digits.md) | Impose $b$ successive powers of two within each of $r$ disjoint row blocks, and count the dimension $e$ visible on their first rows under these constraints. Use $`q=\max\{2,r,j,\lceil L/e\rceil\}`$ for $`e\gt0`$. The grid milestone is equivalent to $`e=O(s\sqrt q\max\{1,(\log_2 q)/b\})`$ uniformly in the spaces and blocks. |
| [Fixed-power refinement, (8)](powers.md) | The same equivalence holds when raising only the maximum factor to any fixed exponent above $`3/4`$, given the rational rank input from AVZ, v1, Theorem 1.1. The elementary statements above have no such dependency. |

For a list of vector functions the sign data space is the inverse image of the singleton intersection. It has dimension $`d=\Delta`$. Conversely the data space of any exact scheme embeds in this recovered space, potentially strictly. Both a dimension and its projection after imposing the same row equalities are monotone under inclusion. The parameters $q$ in (1) and (5) decrease weakly as the corresponding dimension increases. Thus one can use the vector lists in these tests as well, charging a nonzero vector once. For (10), use the actual data space or explicitly restrict the recovered space before comparing its two ranks.

**Remaining step.** Prove one of the estimates in the table uniformly, or exhibit a family beating it by an unbounded factor in the scope of an equivalence. For the grid criterion it suffices to attack $`e=d`$ with $`b=\lfloor\log_2 q\rfloor`$. Cheap recovery on a single ordinary sign cube does not immediately lift at fixed cost to all integer requests. [The whole-answer count](powers.md#a-limit-of-counting-whole-answers) rules out that accounting at constant loss, even after varying the outer side. It leaves unrestricted sharing open.

For matching, $`\Delta=O(s\log_2(2L))`$ still implies $`T(u)=\Omega(u^2/\log u)`$ by the opening statement. [The prior mean amplification (12)](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-union/average.md) proposes the converse at a polynomially changed side. The new evidence concerns the power milestone, where that change matters. The [reviewed full-grid dictionary](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) still supplies the matching upper scale. There is no new unrestricted asymptotic price, faster full-grid design or physical conclusion here.

## Adverse controls and coverage

* [controls.py](controls.py) checks the dimension increment against all 2,304 signed copies of a padded two-dimensional example at each of five selections. Gains are $`2,2,2,2,1`$. A noncoordinate common output map works on two disjoint pivot supports where every two-coordinate choice fails. Omitting the second fill query fails 48 of 64 tests. The tiling and rounding checks cover $`1\le q\le5000`$.
* The six-word identity covers all 16 binary and 256 base-four targets in four coordinates. Of 196 and 50,176 cheap pairs respectively, 89 and 30,784 require nonzero wrap correction on the two retained coordinates. [shape.py](shape.py) tests the order of pivot restriction. A concrete order-three failure is in [the shape argument](shape.md).
* For any invertible mixing of the function columns, $A$ and the residual both multiply by that mixing on the right. The rank drop stays fixed. Cost can change. With the block decoder, add the sum of all its columns to each column. Apply the inverse $`I-\mathbf1\mathbf1^\top/(L+1)`$ to the readings. This makes every decoder vector active at every word. Exact tests on all data units change the active counts from $8$ to $32$, $4$ to $32$ and $10$ to $30$ on shapes $`4\times4,6\times2,3\times5`$. Each inequality applies anew with the actual list cost.
* [contraction.py](contraction.py) checks (9) on the tensor square of the seven-term Strassen identity, moving an extra factor of three to each digit leg. The 49 paths pass 1,024 coefficient tests for each of three alphabets. Dropping signs breaks 80 per alphabet. This small identity does not meet the exponent hypothesis of (8).
* [Formal coverage](formal.md) includes the singleton identity, fixed linear coefficients, the opposite inclusion, averaging over a movable family of spaces, finite dimension growth and cheap extensions. [Digits.lean](Digits.lean) covers the six-word correction and [Crop.lean](Crop.lean) covers projected injectivity. The eleven printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The cost assemblies, parameter substitutions and external premise remain outside Lean. The independent review stops at the opening statement.

## Attribution and replay

The [square proof](square.md#attribution-and-scope) identifies the earlier sign and bounded integer spanning arguments and the classical shattering result. The [power comparison](powers.md#comparison) credits the earlier digit tiles and signed-address activation. [Clifford, Grønlund and Larsen, v1, Theorem 3, p. 8](https://arxiv.org/pdf/1504.01836v1#page=8) bound simultaneous answers over finite fields in finite-bit cells. The present model allows exact linear readings over the reals with unrestricted precision. That result supplies no premise here.

The published program index, semantic public index and academic graph were searched for sign subspaces, matrix-vector storage, shattering, rank pencils and multiplication exponents. Snapshots included S2AG CS v2 of 10 November 2026, arXiv changes through 29 December and July 2026 Crossref links. I sampled references and citations for the preprint and available DOI identifiers, including arXiv 1504.01836, 0901.2529 and 2610.30054, and checked the linked primary statements. Several reference lists were empty locally, the AVZ source used is a preprint, and edition and citation coverage are incomplete. Priority remains open.

```sh
set -e
t=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-transfer
node graph/github_math.cjs "$t"/*.md
python3 -B "$t/controls.py"
python3 -B "$t/contraction.py"
python3 -B "$t/shape.py"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for f in Transfer Growth Digits Crop; do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/$f.lean"
done
```
