# Verification and comparisons

[Upper bounds](shared.md) · [Block obstruction](blocks.md) · [Rank obligation](../../../../../../OBLIGATIONS.md)

**Status.** Candidate. The linear removal bound and the separate upper bound through shift one use the same exact quadratic threshold. The block obstruction is a restriction on that method at large gaps. Independent review and priority are open.

## Replay

Run from the repository root with the sibling math checkout and its built mathlib dependencies.

```sh
p=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-shared
python3 -B "$p/lean_check.py"
python3 -B "$p/check.py"
python3 -B "$p/cube.py"
node graph/github_math.cjs "$p/shared.md" "$p/blocks.md" "$p/checks.md"
node --test graph/test_markdown_math.cjs
```

[The runner](lean_check.py) compiles the [pinned parent module](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/Factor.lean) in a temporary directory, then checks [Pullback.lean](Pullback.lean). Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust level zero and warnings as errors passed. All printed axiom lists contained only `propext`, `Classical.choice` and `Quot.sound`.

* `SharedParity.block` constructs real nonnegative factors for one shifted block. It composes the disjoint pair calculation, both directions of the threshold comparison, the common mask correction, the action traces for normalized centers, the edit repair and the rescaling in (3). Its inputs include a partition identity for Hamming distances, the cuts, a Lipschitz inequality for the mask map, edit and price inequalities, nonnegative action costs, the traces and the scalar shift budget. It has no hypothesis that the final matrix already has a factorization.
* `marginCuts` permits a column exactly at threshold. The two orientation cuts need only a margin on rows. `normalized` uses one action family and one root term per correction. `treeWidth` and `width` count the corresponding finite factor types. For $F$ corrections, $K$ actions and $m$ pairs per direction the width is
  $`2N+1+F(K+1)+7N+n(6m+4)+1`$.
* The application of those hypotheses is by hand. This includes the exact gate budget, the sampled edge partition and leaf probabilities, the size of the correction list, parity distances, actual state and action counts, tree feasibility, threshold cover, ordinary rank minor and residual comparison. The cube argument is also by hand. The formal check does not cover the MCSP endpoint or imply a circuit lower bound.

## Finite tests

[check.py](check.py) uses synthetic tables and integer equalities. Membership in the actual rejecting set for large $n$ is never computed.

* The test of six-bit vote strings checks 4,992 ordered pairs with gap one or gap two, in the latter case imposing the margin only on the row. Removing that condition permits counts three and two across the cut with just one disagreement.
* The greedy disjoint matchings are checked at $`n=4,8,12,16`$, including the one-coordinate marginals for nonsingleton groups. A one-bit tree with zero true mask gives a unanimous error in that direction.
* For four address bits, each row is an arbitrary labeling of the four prefix leaves, plus any shared parity and up to one flip. The base column is the dot product modulo two of the two prefix bits with the two suffix bits. Independent leaf parities reproduce it exactly. Every common mask leaves at least six errors before edits because its suffix agrees on only one leaf. The 32 columns include every parity translate of that column and its flip at the first address. Their tree prices after any common translation are at least five.
* The check covers 1,088 distinct rows and 4,352 descriptions, 12 different corrections and 139,264 description-column pairs at each of $`2/9`$ and $`2^{-80}`$. It tests the two slacks, normalized leaf and edit terms and (3). The toy tree shape is fixed. The [parent verification](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/checks.md) separately tests split budget allocations.

[cube.py](cube.py) checks cube cofilling on every closed cochain of positive degree in dimension three, 162 in total. It tests the label coboundary equations, the descending corrections, constant parity and both counting inequalities on all 3,489 admissible colorings among the $`3^9`$ assignments to a subdivided square. It also checks 32 reflected labelings of the three-dimensional skeleton in dimension five and 64 of the four-dimensional skeleton in dimension six. This tests the combinatorial argument separately from the asymptotic embedding into the table family.

## Size of the remaining problem

For a direct check that many accepted rows survive, take

```math
g(z)=\bigoplus_{i=1}^{\lfloor n/2\rfloor} z_{2i-1}z_{2i}.
```

Then $`g\oplus X\subseteq A\setminus X`$ for large $n$. The additional $`O(n)`$ gates fit the spare budget. To compare a translated center with any original center, intersect their two leaf partitions. At most $`2d`$ bits are fixed on each nonempty cell, fewer than the number of pairs. Fix the other free bits while retaining one intact pair. On those two bits the difference is their product plus an affine function modulo two. This has odd weight on the four inputs, so at least a quarter of the cell differs. The complete distance is at least $`N/4-2t\gt0`$ even after both edit sets. Translation is injective. In particular $`|A\setminus X|=2^{\Theta(n^2\log n)}`$. This is a cardinality check only. A single extra fixed translation can itself be included by applying the same proof with the raw tables on both sides translated by $g$, since the spare budget still ensures (1).

## External comparison and decision

* [Hrubeš, Computational Complexity 29, 6 (2020), Theorems 2.3 and 2.5, restated on page 13](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=13) gives $`R(A)\le O(C(f)+N)`$ and $`R(A)-2N-1\le\mathrm{sep}(f)\le R(A)`$ for the full Boolean function $f$ on $N$ bits. [Observations 3.7 and 3.8](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=14) explain the small-shift comparison. The lower bound by ordinary rank for these selected rows remains at the additive scale. The upper bound shows that a superlinear obstruction for the minimum must persist on the residual rows.
* [The parent translation argument](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/witness.md) permits $`2^{n/16}`$ masks by making a separate copy of the action terms for each one. Here only the sparse correction masks need copies. The votes and the charge for changing each column make that reduction possible. [Hoza, Lemmas 1.3 and 1.4](https://williamhoza.com/teaching/autumn2025-analysis-of-boolean-functions/total-influence-v3.pdf#page=1) give the usual decision tree sensitivity and average query bounds under uniform inputs. In (2) the different directions use separate, disjoint color classes. The shallow leaf and deep prefix counts justify that change.
* [Hrubeš and Talebanfard on separation](https://users.math.cas.cz/~hrubes/PDFs/Sep.pdf) and [Hrubeš on hard submatrices](https://doi.org/10.1007/s00037-025-00269-4) are relevant to the full problem. They do not designate this particular family as a witness. The [cube precedents](blocks.md#precedents-and-scope) apply to the adverse test only. The cube cofilling estimate is already known.
* Searches included the shared program and academic indices for shifted Hamming matrices, nonnegative rank, decision tree influence and related operations. The offline citation check covered the 2020 DOI and both arXiv and DOI records for Matdinov and for Dotterrer, Kaufman and Wagner. The snapshot included S2AG CS v2 dated 10 November 2026, arXiv metadata through 25 December and Crossref to arXiv through July. Source, field and year coverage are incomplete. There is no inference of novelty from missing citations.

**Next decision.** Remove the entire shared-parity family from lower-bound tests for the minimum. To differentiate the remaining rows, look for an allowed shared operation for which estimating a mask from disjoint pairs still leaves too many corrections, and test the best factorization at arbitrarily small shifts. An obstruction to (4) alone does not suffice.
