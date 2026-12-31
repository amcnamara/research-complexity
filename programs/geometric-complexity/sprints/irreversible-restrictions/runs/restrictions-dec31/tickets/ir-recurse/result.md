# What can be charged after a full redesign?

**RECURSE · signed · author handback.** **Open for $G$. Open for $V$.** A single descending path can be priced by a common real matrix problem even when every intermediate representation is replaced. A sufficient condition for growth comes from the number of output columns one surviving position can affect. Neither the condition nor the needed matrix lower bound is established for unrestricted minima. The [reviewed counting rate](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) of $`\Omega(D_n\log D_n)`$ is unchanged. No construction at that rate, independent review of this work or class conclusion is claimed.

## The child and the missing inequality

Use [the sprint's model](../../../../SPRINT.md). For $G$ homogenize by recession on the entire real price space. An acyclic graph can use arbitrary real signs, affine operations, depth, reuse and raw bypasses. One physical binary maximum costs one. For $V$ use any two real lifts of $Q$ and $`C_m+Q`$ with a nonempty polytope $Q$, arbitrary projections and possibly unbounded fibers. Count all inequality positions in the pair. The arguments for $V$ use common prices directly.

In both models, spend $`\ell=\lceil\log_2(2u+1)\rceil`$ labels on the integer $U$. For disjoint retained $u$-bit banks $x,y$, choose a sign vector $a$ and expose with the score

```math
             -(u+a\cdot x-U)^2+(u+a\cdot x-U)(z\cdot y),
             \qquad \|z\|_1\lt1 .
```

Drop the constant and reduce bit squares. Every retained word has a unique winning extension. One price on an open patch gives a **single** derivative graph for every smaller price, including all retained pair products. Substitute every strict winner at every consumer and keep each tie once. In the two lifts impose the two exposed faces by equations, removing only rows tight throughout their respective preimages. Both operations have zero repair cost.

Let $`t(u,L)`$ be the minimum over $L$ available real matrices of the worst sign's shortest list spanning all $`az^\top`$ as $z$ varies. One position supplies at most two available matrices and at most one selected matrix per patch. Subtracting the price identities on the patch forces the full span. With $`u=\lfloor n/5\rfloor`$, at each step recompute the available matrices from the current description and take the most expensive sign. [Equation (19)](subspaces.md#a-bound-that-survives-a-complete-reset) yields, separately for $`H=G`$ and $`H=V`$,

```math
          H(n)\ge\left\lfloor n/(2\ell)\right\rfloor\,t(u,2H(n)).
```

This pays for successive deletions down one path. Any same-cost or cheaper redesign works. A cost increase must instead be subtracted and the matrix budget rechecked. Cost $`O(n^2\log n)`$ on a sequence would imply $`t(u,\lceil C u^2\log(2u)\rceil)=O(u\log^2(2u))`$ on a sequence. Excluding this for every fixed $C$ would give the minimum advance. A lower bound $`t(u,u^4)=\Omega(u^2/\log(2u))`$ would give near cubic. The block example after (19) caps what this relaxation alone can prove at that scale.

## The short path test

At a putative strict record of cost $M$ and length $m$, fixing one label to zero is an admissible first step. If it saves $s$ positions and the rebuild costs an additional signed amount $e$, the next representation costs $`M-s+e`$. Add only $`s-e`$ to the next guaranteed deletion. Compare this total with $`M(1-f(m-k)/f(m))`$ for **all** $k$ labels consumed on that path. Maximize the margin over affordable choices. No old position name is used after replacement.

* [Register packing (7)–(9)](register.md) charges a set of positions by the least support of an image of the required rank after quotienting out the outside columns. A fractional packing shares each physical position with total weight at most one. If the packed retained ranks sum with weights to at least a fraction $`\eta`$ of residual cost, each rank at most $b$, a nonincreasing first step gives net fraction at least $`\eta/(2\sqrt b)`$. With $`k=O(\log m)`$, $`\eta m/(\sqrt b\log m)\to\infty`$ would beat $`Ak/m`$ for every fixed $`A\ge4`$. A fixed positive fraction at every large minimum would give $`2^{\Omega(m/\log m)}`$ by iteration.
* [Adaptive column test (13)–(16)](path.md) uses a polynomial alphabet at polynomial records. Suppose one linear map reads the mixed price block and each surviving position touches at most $b$ output columns across its slots. For an inherited graph, the first deleted span costs at most $s$ dimensions. Choose the group width using this dimension. For $`s\le u^2/4`$ the path saves at least $`s+u^3/(16b(u+4s))`$. Above that range retain $s$. Uniformly this gives $`u^{3/2}/(32\sqrt b)`$. With a fresh representation and a fresh map the credit is at least $`s-e+u^2/(8b)`$. Thus at the relevant records with $`u=\Theta(m)`$, $`b=o(m/\log^4 m)`$ in the inherited case would beat counting. A nonincreasing reset with $`b=O(\log m)`$ would give near cubic. Cubic would follow from net credit $`\Omega(m^2\log m)`$ at cubic record lows tending to zero. The single mixed block estimate falls short.
* **Worst legal changes.** [The packed score](redesign.md) can fall to $`O(m)`$ on an exact supplied graph after $`4D_m-4`$ added gates or on a lift pair after $`4D_m`$ added rows. A [generic basis relay](path.md#a-cheap-first-step-can-leave-dense-readings) at cost $`2D_{m-1}`$ forces dense readings even after a cheap first cut. The next cut can delete all those added gates, paying exactly their insertion cost. These changes defeat universal tests of supplied presentations. Their overhead is removable and can exceed the entire record allowance. They do not rule out one better affordable choice.

## Which proof step fails?

[The trace test (20)](subspaces.md#testing-cancellation-on-the-selected-list) would force near cubic given a common orthogonal projection retaining at least half the mixed dimensions, bounded group size and sufficiently few small positive eigenvalues on enough signs. Within each group the test already allows arbitrary exact cancellation. Optimizing a list inside a fixed dictionary is insufficient to secure this property.

| Evidence | Quantifier tested | Scope left open |
|---|---|---|
| [Shortest lists (23)](grouping.md) | For every common projection, almost all signs fail for all lists within factor $`1+1/128`$ of optimal and all groups of size at most $`u/4`$. | Unconditional polynomial dictionaries, longer lists than counting would allow. |
| [Transfer (32)](transfer.md) | If dictionaries with $`O(u^2\log u)`$ available and $`O(u\log^2 u)`$ selected exist, dictionaries with those orders can have the same failure even at any prescribed small positive threshold. | Conditional on existence. This counts eigenvalues. |
| [Target weight (41)](mass.md) | At list length $`\Theta(u^2/\log u)`$, the small eigenvalues can carry at least $`u/4`$ of the sign projection trace even with additive slack $`u/4096`$. | Unconditional example. The stronger weight conclusion uses the larger list scale. |

All three are real matrix tests. The available matrices in an actual graph have a triangular relation, and the selected positions must obey strict signs on a common patch. Rows of a lift must be tight throughout the corresponding face. No adverse dictionary has been shown to meet these requirements.

**Next decision.** Keep the full redesign inequality. Test whether the *feasible* lists of one affordable descendant, with a single decoding fixed before the sign, can realize all the short spans required at the counting scale. A concrete sufficient exclusion is a constant threshold, bounded group size and a partition with small-mode target weight at most $`u/8`$ on more than three quarters of signs, with list lengths bounded by the true deletion counts. Equations (20) and (40) would then force a deletion of order $`u^2/\log u`$. The first missing implication is from the actual signed or tight-row constraints to such a bound or a direct span obstruction. Repeating a rank count without feasibility does not resolve it.

## Prior comparison

[Golovnev, Hirsch, Knop and Kulikov, ECCC TR16-119, Section 3.1](https://eccc.weizmann.ac.il/report/2016/119/download#page=5) count the number of Boolean variables substituted. Each replacement may depend on the other variables. Thus a completion reading all retained labels is permitted in that model. In [Definition 2 and Theorem 2](https://eccc.weizmann.ac.il/report/2016/119/download#page=8) a disjoint Boolean gadget $g$ can isolate any chosen member of a set of at most $`k+1`$ inputs up to complement by fixing all other inputs outside the set. For the composition with such a $k$-stable gadget, a $k$-substitution drops gates plus $`\alpha`$ times inputs by at most $`k(\mathrm{gates}(g)+\alpha)`$. See also [MFCS 2016](https://doi.org/10.4230/LIPIcs.MFCS.2016.46) and [JCSS 2018](https://doi.org/10.1016/j.jcss.2018.04.005).

Here a label belongs to the optimizing word. The circuit inputs are the real prices. A deleted label changes mixed prices with **every** other label. There is no given composition into disjoint stable price gadgets, or guarantee of recovering the full scalar by reattaching one gadget per affected block. Also $k$ can grow logarithmically. The repair accounting survives. The Boolean bound supplies neither direction of the size claim.

One can quantify the difficulty with that particular repair. Suppose one unchanged smaller circuit is reused once via its $`D_{m-k}`$ price inputs, with arbitrary signed linear wiring, outside bypasses and $r$ additional maxima. Normalize as in (5). On setting all hinge outputs formally to zero, the raw terms of its internal gaps factor through the $`D_{m-k}`$ raw price readings at its interface. The other gaps contribute at most $r$ more rows. Injectivity of the full raw gap matrix therefore forces $`r\ge D_m-D_{m-k}`$. This only concerns that interface. A redesign can change internal raw rows as well. The dimension estimate alone gives no rate improvement.

The linear data comparison is with [Clifford, Grønlund and Larsen, Theorem 3](https://arxiv.org/pdf/1504.01836v1#page=8) ([FOCS](https://doi.org/10.1109/FOCS.2015.71)), which charges finite-bit cells for a finite-field matrix, and [Natarajan Ramamoorthy and Rashtchian, Theorem 2](https://arxiv.org/pdf/1910.11921v1#page=7) ([ITCS](https://doi.org/10.4230/LIPIcs.ITCS.2020.35)), on binary rank-one rigidity in the systematic model. Here one entry is an arbitrary real linear reading. The selected list may depend on the sign and must serve the entire real output space exactly, without depending on the matrix being read. The bit or redundancy bounds do not directly apply. Compare also [Guruswami and Kopparty, Theorem 5](https://www.math.utoronto.ca/swastik/subspace-designs.pdf#page=5) ([journal](https://doi.org/10.1007/s00493-014-3169-1)) on strong subspace designs over finite fields. Equations (26)–(27) treat arbitrary disjoint groupings of real coefficient columns. The projection kernel in (28) also changes with the sign. No explicit design construction is assumed.

The [register references](register.md#dependencies-and-replay) separate the earlier grid, compression and support arguments. The [historical price sections](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/permutation-masks/sections.md) and [two-bank estimates](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/size.md) concern shared subspaces and fixed readings. This test charges positions actually removed on one derivative. The historical sources and sprint are read at `81a9c69df9ff40ecefe28213ffb707354b12f65e`.

**Priority open.** Searches included semantic program and paper records, the offline academic graph by title and citation in both directions, and primary papers online. Terms included gate elimination and substitutions, supported subcodes, Jacobian rank, linear matrix-vector queries, rank-one rigidity and subspace designs. The S2AG CS v2 subset is dated 2026-11-10, with abstracts from 2018 and citing papers from 2020. Crossref to arXiv is July 2026 and arXiv release 316 has local changes through 2026-12-29. Some history search results were stale. Publication and preprint records did not all link. In particular the local citation search did not resolve the JCSS and ITCS editions, some outgoing lists were empty, and separate arXiv versions for the gate-elimination and design comparisons were not established. These checks support comparison only.

## Reproduction and pins

All results above are author deductions. The four Lean files check nine lemmas on Lean 4.19.0 using only `propext`, `Classical.choice` and `Quot.sound`. Coverage includes symmetric compression given its frame, averaging, column dimensions and the worst split, the coordinate filtration, the local parameter inequality's consequence and the final rank cancellation. The common-patch argument, derivatives, lifts, genericity, projection limits, probabilistic estimates and unrestricted rate implications remain hand proofs. The three Python programs give finite exact checks, including mixed projections whose limiting tail span jumps.

| Evidence | Published revision |
|---|---|
| [Register](register.md) and [Lean](Register.lean) | `1df88cf1ad6586c1c9a003e1f04c0fd7ede0c265` |
| [Redesign](redesign.md) and [checks](checks.py) | `bae864654b2b101f5b2cc7b54a35b0f6bc4a05aa` |
| [Path](path.md) and [Lean](Columns.lean) | `6644d776ce6a4e392acd92a97d43d1fca6f5bef7` |
| [Repeated restrictions](subspaces.md) | `84256cd220b5ec5739d76f49bfd178853459c594` |
| [Grouping](grouping.md), [Lean](Grouping.lean) and [checks](group_checks.py) | `e1fb35a2f938be4d9b967ca642ea94b7b5973d34` |
| [Transfer](transfer.md), [Lean](Tail.lean) and [checks](tail_checks.py) | `4eb044e7fac736417ac8263af92c1b40f9a5f608` |
| [Weighted test](mass.md) | `42260831cda000192a96ff956c4b7fc6a6c99262` |

From the repository root run

```sh
set -eu
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse
for f in checks group_checks tail_checks
do
  python3 -B "$d/$f.py"
done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Register Columns Grouping Tail
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
