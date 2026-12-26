# Pulling parallel threshold switches back through a positive substitution

This proves the [review statement](statement.md). The key is to have **two ordered representations** of the same input. A particular test may be evaluated anywhere between them. All tests must use the same endpoints. Their intermediate words may differ.

## 1. Common lower and upper representations

Write $`D_i(y)`$ for the OR of the 32 row ANDs in block $i$, and $`D(y)=(D_i(y))_i`$. Choose one row $`R_i`$ and one column $`C_i`$ uniformly in every block, independently. Define two maps on the original input $x$, displayed here by their sets of ones per block.

| Value of $`x_i`$ | Lower map $`\ell_i(x_i)`$ | Upper map $`r_i(x_i)`$ |
|---|---|---|
| $0$ | empty | all positions except $`C_i`$ |
| $1$ | $`R_i`$ | all positions |

Each position is a raw bit or a constant. A full row suffices for acceptance. A missing column prevents acceptance. Consequently

```math
\ell(x)\le r(x),\qquad
D(\ell(x))=D(r(x))=x,\qquad
F(\ell(x))=F(r(x))=f(x).
\qquad (3)
```

For one additional signal $H$ with branch size bound $u$, we will construct a positive circuit $Z$ with

```math
H(\ell(x))\le Z(x)\le H(r(x))\qquad\text{for all }x.
\qquad (4)
```

It is enough that the **expected cost** of this circuit over the common choices be at most $`2(u+2)`$. There is no error in (4) on any choice. In particular, we do not need a union bound over the input words or signals.

## 2. Keeping the cost of conditioning small

Fix one affine test, writing $`w_p`$ for its weight at position $p$ and $t$ for the cutoff. Set

```math
W_i=\sum_{p\text{ in block }i}|w_p|,\qquad
Z_i=\sum_{p\in R_i}|w_p|+\sum_{p\in C_i}|w_p|.
```

The intersection counts twice. Order the blocks for this test by nonincreasing $`W_i`$, breaking ties before making the random choices. Mark a block bad if $`Z_i\gt W_i/2`$. For a block of positive weight, $`\mathbb E Z_i=W_i/16`$, so the probability of being bad is at most $`1/8`$. A zero-weight block is always good. The marks are independent within this test.

Scan this order with a walk starting at zero and adding two for a bad block or subtracting one for a good block. Let $M$ be its largest value including the start, and set $`k=\lceil M/2\rceil`$. Set aside the **first $k$ bad blocks** as $J$. There are at least $k$ such blocks since the walk never exceeds twice their number. For every prefix with $b$ bad and $g$ good blocks, $`2b-g\le2k`$. After setting aside $J$, it has at most half as many bad blocks as good ones. Match each remaining bad block to two previously unmatched good blocks preceding it, which is possible by that prefix inequality. Each of those good blocks has at least the weight of the bad block. Since $`Z_i-W_i\le W_i`$ on a bad block and $`Z_i-W_i\le-W_i/2`$ on a good one, this proves

```math
\sum_{i\notin J}(Z_i-W_i)\le0. \qquad (5)
```

For any integer $`h\ge1`$ stop the walk when it first reaches or exceeds $h$, or at the end. Before stopping, the conditional expected multiplier of two to the walk's value is at most

```math
\frac18\,4+\frac78\,\frac12=\frac{15}{16}.
```

After stopping the multiplier is one. By finite induction the expectation of two to the stopped value is at most one. It is at least $`2^h`$ on hitting, so $`\Pr[M\ge h]\le 2^{-h}`$. Thus

```math
\mathbb E 2^k
=1+\sum_{j=1}^n 2^{j-1}\Pr[M\ge 2j-1]
\le 1+\sum_{j=1}^n 2^{-j}\le2.
\qquad (6)
```

The order, the set $J$ and its size may all depend on the test. Only the rows and columns have to be common.

## 3. Freezing a test between the two representations

Fix the choices and fix any assignment to the original bits in $J$. Use the lower map there in both of the following trial words. On every remaining block take

* $`y^-`$ from the lower map at nonnegative weights and the upper map at negative weights,
* $`y^+`$ from the upper map at nonnegative weights and the lower map at negative weights.

Both words use only constants and uncomplemented raw inputs and lie between $`\ell(x)`$ and $`r(x)`$. Choosing between these maps uses the **fixed signs** of the weights. No input sign test is needed.

Bound the score of $`y^-`$ from above and the score of $`y^+`$ from below, term by term. Let the resulting sums be $U$ and $L$. At a position $p$ in a remaining block $i$ the bounds are

| Sign | Contribution to $U$ | Contribution to $L$ |
|---|---|---|
| $`w_p\ge0`$ | $`w_p[p\in R_i]`$ | $`w_p[p\notin C_i]`$ |
| $`w_p\lt0`$ | $`w_p[p\notin C_i]`$ | $`w_p[p\in R_i]`$ |

The fixed terms in $J$ enter both sums equally. In either row, subtracting the two bounds gives $`|w_p|([p\in R_i]+[p\in C_i]-1)`$. Hence

```math
\langle w,y^-\rangle\le U\le L\le\langle w,y^+\rangle ,
\qquad U-L=\sum_{i\notin J}(Z_i-W_i)\le0 .
\qquad (7)
```

If $`U\lt t`$, use $`y^-`$ and the zero branch of the test. Otherwise use $`y^+`$ and the one branch, including equality. On the entire face the chosen positive branch computes $H$ at the chosen word. Total monotonicity of $H$ proves (4) on this face. The test may change values on the original lower and upper representations separately.

## 4. Positive recombination and sharing

At each of the $`2^k`$ assignments just made, the branch circuit has cost at most $u$. Eliminate the assigned bits one at a time. For a bit $`x_i`$ let $`Z_0,Z_1`$ be the current two circuits in the other variables and use

```math
Z_0\lor(x_i\land Z_1).
```

On zero this returns $`Z_0`$. On one it includes $`Z_1`$, and $`Z_0`$ is still at most the upper bound at one since $`H\circ r`$ is increasing. Thus both bounds survive. No order between the two circuits is required. The total cost per signal is at most $`2^ku+2(2^k-1)`$.

By (6) and linearity of expectation some **one** choice of rows and columns gives total cost at most $`2\sum_j(u_j+2)`$. Use the original positive outer circuit once, with its direct raw inputs supplied by $`\ell(x)`$ and its other inputs supplied by the new circuits. By (4) its output lies between the two evaluations in (3), which agree. This proves (1). All random choices have now disappeared. This is a nonuniform existence proof.

In particular, charging shared gates just once in a given implementation is compatible with this result. One may always take $`u_j`$ to be the size of the entire supplied positive branch network if that is the only available bound. Copying its relevant part once per signal before the construction is then an explicit, possibly quadratic, upper bound. Nothing in the proof requires independent design of the branches.

## 5. Corrected cells give the parallel signals

Use the [cell construction](https://github.com/amcnamara/research-complexity/blob/8d5ea33795ebe3bda2521db72a8e184f67781e72/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/controls.md#a-positive-result-for-different-thresholds-on-different-parts-of-the-input) and [correction on each cell](https://github.com/amcnamara/research-complexity/blob/8d5ea33795ebe3bda2521db72a8e184f67781e72/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/result.md#using-the-new-comparison-on-each-cell), after [the two correction lists](https://github.com/amcnamara/research-complexity/blob/b871492035f821a02862a4017c1edd9c4b1bcbc2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior/cover.md#a-sufficient-condition). The details below include the price for each frozen branch. They require no monotonicity of the affine test.

Write $`A',B',G'`$ for the branches and guard on the substituted input $y$. The size is at most $`s'=s+1023n`$ because each of the $n$ block computations needs $`32\cdot31+31`$ binary gates, shared across all uses. Each positive branch costs at most $`s'-1`$. Remove unused inputs before the substitution. The cone of a one-output circuit has at most $`s+1`$ distinct inputs by counting incoming wires. A circuit on no relevant inputs is constant.

Fix a cell with masks $P,Q$ and test $T$. Use its two lists to form

```math
L(y)=A'(y)\lor\bigvee_w B'(y\cap w),\qquad
U(y)=B'(y)\land\bigwedge_z A'(y\cup z).
```

Each added disjunct is $`F(y\cap w)`$ since $`G'(w)=0`$. Each added conjunct is $`F(y\cup z)`$ since $`G'(z)=1`$. Thus $`A'\le L\le F\le U\le B'`$. Define

```math
H=Q\lor(P\land F).
```

This bit is increasing everywhere. Its branch for $`T=0`$ can be $`Q\lor(P\land U)`$, and its branch for $`T=1`$ can be $`Q\lor(P\land L)`$. Indeed outside the masks' intersection the output is already fixed by the masks, and outside the disagreement set the two bounds agree. On a cell point with $`T=G'`$ the chosen bound is exact. If $`T=0,G'=1`$ a listed $z$ is contained, so an insertion gives $`A'(y)=F(y)`$. If $`T=1,G'=0`$ a listed $w$ contains the point, so a deletion gives $`B'(y)=F(y)`$.

Wiring the fixed words uses constants only. A **single** branch uses at most $`K+1`$ frozen copies, $K$ gates for their conjunction or disjunction, at most $V$ gates for its two masks and two final gates, giving

```math
u\le (K+1)(s'-1)+K+V+2=(K+1)s'+V+1 .
```

Take one such signal per pair of masks. The positive outer circuit is

```math
F=A'\lor\left(B'\land\bigvee_i\bigwedge_j H_{ij}\right).
```

On the disagreement set a true point passes some row mask and hence the entire row, while a false point fails some column mask and hence the entire column. Elsewhere the branches agree. This uses at most $`2(s'-1)+(ab-1)+2=2s'+ab-1`$ gates beyond the $ab$ signals. Applying (1) gives (2).

## 6. Quantifiers and limits

Assume one polynomial bounds the resources on **every** source. Apply it to the substituted source of size $`s'\le1024(s+1)`$. Formula (2) is polynomial in $`s+1`$ with a fixed exponent, regardless of all choices of masks, weights and lists for that larger source. In fact it needs no bound on the weights. In the other direction, given a positive rewrite take $`P_1=Q_1=f`$ using a single shared circuit. This satisfies both coverage conditions and the cell is empty. Zero weights, any constant test and empty lists suffice. This proves every stated equivalence.

This is a test **after** substitution. It does not eliminate the switch from a general given cell circuit on the original inputs. Also, (7) depends on testing raw coordinates. An unrestricted increasing preprocessing map can simply compute $D$ before a threshold. The two endpoints then have identical decoded bits and there need be no slack for (7). A general reduction to majority can use such maps.
