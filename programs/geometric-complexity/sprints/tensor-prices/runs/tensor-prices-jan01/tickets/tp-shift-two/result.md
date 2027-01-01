# The finite square for symmetric Boolean predicates

**Transfer decision · author candidate.** Rule out weight predicates as superlinear witnesses, even at the unit shift. A single full-cube matrix works for all of them. For Hamming distance $H$ on $N$ bits, the [count construction](counts.md) gives

```math
 r\big(H(x,y)-[|x|\ne|y|]\big)=O(N).
```

Here $`r=\mathrm{rank}_+`$ counts all nonnegative real outer products in an exact sum. The notation on the left means the matrix over all ordered pairs. On any accepting-by-rejecting cut of a nonconstant symmetric function, the two weights differ. Thus this **same** decomposition restricts to $`L-J`$, where $L$ is the distance table of that cut and $J$ is all ones. Add one product $`(1-e)J`$ and take two copies. For every $`0\lt e\le1`$,

```math
 R_2(e):=r\big((L-eJ)^{\otimes2}\big)^{1/2}\le C_0 N+1 .
```

One factor sees the whole row pair, the other the whole column pair. A tensor product of two decompositions is admissible under arbitrary sharing. We pay for every label, including those of very small weight. There is no free randomness, approximation, restriction to typical pairs or limit in the power.

## A named family and a matching lower bound

Take the **Thue–Morse sequence of the weight**. On input $x$ output one exactly when the number of ones in the binary expansion of $`|x|`$ is odd. Counting and taking digit parity give an explicit polynomial-time predicate in $`\mathrm{NP}`$. This tests many changes of answer along the weight axis. For $`N\ge4`$ it satisfies

```math
 N+1\ \le\ R_2(e)\ \le\ C_0N+1
 \quad\text{for all }0\lt e\le1 .
```

The accepting set contains layers one and two. The rejecting set contains layers zero and three. Each layer of weight strictly between zero and $N$ affinely spans its weight hyperplane, since single swaps give every difference of two basis vectors. A second weight completes the affine span. With $`s_i(x)=2x_i-1`$ both matrices of augmented signs $`(1,s(x))`$ on the two sides therefore have full column rank. Between them insert the diagonal matrix with entries $`N/2-e,-1/2,\ldots,-1/2`$, transposing the second sign matrix. This gives $`X_e=L-eJ`$ of ordinary rank $`N+1`$. Ordinary rank multiplies on the square and lower bounds the unrestricted product count. In particular the infimum of $`R_2(e)`$ is $`\Theta(N)`$.

**The common table itself needs linear cost.** Its ordinary rank is $`2N`$ for $`N\ge2`$. Let $U$ have the weight indicators as columns and $S$ the sign columns. Put $`v_i=2i-N`$ for $`0\le i\le N`$. Then $`Z=S-Uv\mathbf1^\top/N`$ has columns orthogonal to those of $U$ by symmetry within each layer. The columns of $Z$ sum to zero and the row differences on layer one span the coordinate-sum-zero subspace. Expanding the common table gives

```math
 U\left(I+(N/2-1)\mathbf1\mathbf1^\top-vv^\top/(2N)\right)U^\top
 - ZZ^\top/2 .
```

The middle matrix is invertible. The vector $v$ is perpendicular to the constant direction and has squared norm $`N(N+1)(N+2)/3`$, strictly greater than $`2N`$ for $`N\ge2`$. The two orthogonal summands have ranks $`N+1`$ and $`N-1`$.

## Why the two shift tests survive

The [dyadic square comparison](../tp-shift/finite.md#a-large-gap-already-at-two-copies) gives, for $`0\lt e\le1/2`$,

```math
 X_e^{\otimes2}=\tfrac12(L\otimes X_{2e}+X_{2e}\otimes L)+e^2 J^{\otimes2},
 \qquad R_2(e)^2\le4N r(X_{2e})+1 .
```

Here $L$ uses the two oriented mismatches for each bit. In particular at a dyadic step with $`r(X_{2e})\le2r(X_e)`$ the right side is at most $`8Nr(X_e)+1`$. The new one-copy bound makes even the first right side quadratic for every such $e$. At larger shifts one can simply tensor the unit construction after adding the constant. Only the lower bound from ordinary rank is being multiplied.

For the digit family the [moment comparison](../tp-shift/comparison.md#the-geometry-of-the-two-word-sets) has a simple witness. On the side containing weight $N$, mix that point with the uniform law at weight one if this side accepts and at weight zero otherwise. Choose the two probabilities to give mean weight $`N/2`$. Every sign then has mean zero. Orient this side as the rows and let $P$ repeat the law in every row. Then $`PL=(N/2)J`$ and

```math
 X_{e'}=\left(I+\frac{e-e'}{N/2-e}P\right) X_e
 \quad(0\lt e'\le e\le1).
```

The column map is identity in this orientation. The same nonnegative map can be used on both copies and cannot increase the count. A large-shift lower bound alone could therefore miss the infimum. The ordinary rank calculation covers each shift separately.

The [independent review of the opening result](../tp-check-powers/review.md) concerns the common row-image inequality, monotonicity on full cuts for $`N\ge3`$, the asymptotic comparison and the fixed-shift finite upper estimate there. The dyadic specialization and the present count theorem have no independent verdict here.

## Gate composition and the boundary

A symmetric Boolean gate of arity $m$ has full input distance minus output disagreement of width $`O(m)`$ by the [root specialization](counts.md#total-cost-and-specialization). Apply this to every gate of a formula with disjoint input leaves, allowing input negations. On each side substitute that word's child outputs into the gate factors. The output disagreement of every internal child cancels its one occurrence in its parent's input distance. Each leaf contributes its original bit distance. Unary negations preserve distance and constants can be folded into adjacent truth tables. After removing unary gates the tree has at most $`N-1`$ internal gates and at most $`2N-2`$ child ports. Pay two additional products per unused input bit. This proves the same linear bound per copy at every shift for read-once formulas of arbitrary symmetric gates. Reuse of a subformula can charge its disagreement twice and breaks this accounting.

The first adverse example was inner product modulo two. The [earlier binary gate calculation](https://github.com/amcnamara/research-complexity/blob/419a3888fa77884fb79a5a0592cc85f4a5811c9e/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-gram/transport.md#an-inexpensive-nonlinear-control) already prices it linearly. The new issue is an unbounded input count at a single gate. At the other extreme, subtracting the **absolute difference** of counts at unit shift has the [permutation obstruction](https://github.com/amcnamara/research-complexity/blob/4d94636c023e267f8c3f582a5a15621a51f85395/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/transfer.md#sums-of-parities). Its zeros are the pairs of nested sets. Summing columns along each permutation's prefix chain gives $`N!`$ distinct zero patterns, forcing at least $`\log_2(N!)`$ labels. With disagreement alone, two nested sets differing by two already give a positive entry. The whole prefix-chain argument loses its zeros. The dyadic mixture in (3) of the construction pays a unit at every distinct count without incurring that stronger requirement.

**Next decision.** The general explicit superlinear square question remains open. A distinct test would use a shared input whose role changes with the count, for example the bit at position $`|x|`$ with zero output at weight zero. Here equal weights can have opposite answers, so the common table no longer restricts to $`L-J`$. This is a possible **unit-shift** test only. A linear number of threshold gates can select the addressed bit, already controlling small shifts. A circuit lower-bound witness would also have to evade that control. The present result gives no general circuit bound or conclusion about other transfer models.

## Prior work and verification

* [Hrubeš, Theorem 2.3, page 6](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) relates the minimum one-copy rank over positive shifts to Boolean circuit size plus input length and gives nonexplicit hard functions. [Theorem 2.5, page 8](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=8) compares the minimum with separation complexity. These are context for the circuit test. Neither is needed for the count proof.
* The [reviewed threshold control](https://github.com/amcnamara/research-complexity/blob/a7d5ede1bc4903c2f753c98421448b65fd7a08c1/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-review-eight/review.md) already gives linear one-copy width for sufficiently small shifts here. Compute all $`[|x|\ge i]`$ and threshold the sum of their successive differences over accepting weights, using constants at the endpoints. This uses $`N+1`$ gates. The improvement is a **common exact full table at unit shift**, hence every shift and every choice of weight classes. There is no new small-shift circuit separation.
* [Hrubeš, 2012, Lemma 6](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) and the [prior parity fold](https://github.com/amcnamara/research-complexity/blob/5166a188f680c2e9bab9a9251c8bf4b05a683532/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/endpoint.md#two-elementary-products) supply the squared-distance comparison. [Batcher, 1968](https://doi.org/10.1145/1468075.1468121) supplies the bitonic merge. Both steps are proved directly in the construction. The [earlier full-cube tree](https://github.com/amcnamara/research-complexity/blob/3ac7fd3c4666e987337caa63d5821bc6addb690e/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/tree.md) approximates word disagreement. The count proof needs zero error and allows collisions at equal weight.
* [Hrubeš and Talebanfard, v1, page 4](https://arxiv.org/pdf/2105.11996v1#page=4) discuss the parity hull and separation. [Pashkovich, v3, page 3](https://arxiv.org/pdf/0912.3446v3#page=3) gives a factorial face count for the hull with the exact weight indicator vector. The theorem here factors only a specific distance table. It makes no claim about a description of that hull.

The initial revision was `e8c25ff822a6dd5cbdf7188d867d5cfe394af876`. Searches covered the program and historical indexes, semantic and lexical matches, academic graph and external papers on shifted Hamming rank, symmetric Boolean functions, cardinality, distance folds and sorting. The history index indicated staleness. The local graph includes S2AG CS from 10 November 2026 with citing years since 2020, Crossref-to-arXiv from July 2026 and arXiv updates through 29 December 2026. I searched both citation directions by the DOIs for [Hrubeš 2020](https://doi.org/10.1007/s00037-020-00196-6), [Hrubeš 2012](https://doi.org/10.1016/j.ipl.2012.02.009), Batcher, [Hrubeš and Talebanfard](https://doi.org/10.1007/s00454-022-00419-3) and [Pashkovich](https://doi.org/10.1287/moor.2014.0659), and by the two arXiv identifiers above. The graph lacks some outgoing references. Versions have not been reconciled line by line. Priority remains open.

[Formal coverage and replay](formal.md) document the Lean proof of the integer bounds, local algebra and square theorem given the local product estimate. [Exact tests](checks.py) check 72,704 cyclic cases, 90,804 unary merges and 69,137 local identities, including both residue transitions and distinct high digits. For four bits they construct separate sparse factors for the 256 full-table entries and tensor the lists at shifts $`1,1/2,2^{-90}`$, checking all 9,075 grouped entries for the digit cut. They also verify the orthogonal decomposition on all 21,840 entries for two through seven bits. These are identity tests, with no search for a minimum decomposition. Replay from the checkout root.

```sh
python3 -B programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift-two/checks.py
```
