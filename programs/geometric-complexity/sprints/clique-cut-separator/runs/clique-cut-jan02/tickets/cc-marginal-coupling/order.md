# One shared vector of mask statistics with every bit available

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · candidate for the [signed grid](../../../../MODEL.md). The [independent product](../cc-marginal/packed.md#matching-controls-on-the-product-family) at `125ae3fe26baeee2251eb28a328cbb9bd4f53d3f` pays two inequalities per reflection step. Its entire image is genuine. Equating pair readings on overlapping projections preserves those readings. When each projection covers only some entries, the missing step is enforcing a common interpretation on the union.

## Assumption and conclusion

For a finite nonnegative measure $q$ on the $r$-masks write $`Y(q)=\sum_A q_A v_A`$, where $`v_A`$ is the clique edge indicator. Impose arbitrary affine equations and $s$ affine inequalities on the full input bits and a common real vector $w$. They may use every variable jointly, including both fields. Count cube bounds separately if supplied. Accept a corner when **some** real $w$ works.

Assume completeness can be proved by one affine map
$`w(q)=w_*+\sum_A q_A u_A`$
on the fixed mass used below. That is, **for each generating measure** of such a genuine array, its vector works at every encoding. The map can be chosen after designing the system. It may have arbitrary dimension. An extra affine dependence on the bits can be substituted away. Examples include all joint event masses and orderings, arbitrary statistics of a mask, normalized moments on this slice and any linear combination of these, shared in any pattern. There is no requirement to compute them, recover the actual generator, or prove that arbitrary feasible vectors arise from laws. The assumption concerns a simultaneous choice for completeness alone.

Put $`\rho=3/2^{3/2}\gt1`$. For sufficiently large $r$, exclusion of forbidden corners forces

```math
                         3s\ge \rho^r.                              \qquad (1)
```

Otherwise some forbidden neighbor below has a feasible **single signed** vector. If nonnegativity of a particular moment is essential, the system has to enforce it.

## An order count

Let rows $X$ and columns $Y$ range over all subsets of $[m]$. Give the columns arbitrary scores. Say the order covers $(X,Y)$ if they are disjoint and the score at $Y$ strictly exceeds that of every column meeting $X$ exactly once. It covers at most $`3\cdot 2^{3m/2}`$ pairs.

Sort in decreasing order, breaking ties arbitrarily. For each row take the prefix before its first one-hit column, including the whole list if there is none. Partition the list into blocks of length $`2^{\lfloor m/2\rfloor}`$. Each block crossed with the rows that include the whole block is a rectangle with no one-hit pair. Such a rectangle contains at most $2^m$ disjoint pairs by [Kaibel and Weltge, v6, proof of Theorem 1, p. 3](https://arxiv.org/pdf/1307.3543v6#page=3). The final partial block per row contributes at most its length. This gives the bound since $`2^{\lceil m/2\rceil}+2^{\lfloor m/2\rfloor}\le 3\cdot 2^{m/2}`$.

For completeness, remove the last coordinate from disjoint pairs in a rectangle. The projections of pairs with the last bit absent on the column side still have one-hit crossings excluded. The same holds exchanging sides. The two cardinalities add to at least the original count. For any fixed projection at most two lifts occur, since the lifts with the last bit just on the row and just on the column would cross in one position. If two occur, the projection appears in both lists. Induction on families of disjoint pairs with such crossings excluded, starting from one empty pair, proves the estimate.

## A signed vector at the adjacent corner

Use the [two-swap trade](../cc-adversary/repairs.md#three-neighboring-arrays) at `e2fb753a16d674711b5401492d15a6cb9fa3ff22`. Partition $3r$ labels into $r$ data labels, $r$ markers and $r$ fillers. Pad row $X$ with the first $`r-|X|`$ markers to a cut $S$. Pad column $Y$ with the first $`r-|Y|`$ fillers to a mask $D$. Take a disjoint pair so $D$ misses $S$. Replace two distinct members of $D$ by two distinct members of $S$, using subscripts for the swaps applied. Write

```math
 M_D=\delta_D-\delta_{D_1}-\delta_{D_2}+\delta_{D_{12}},
 \quad V_S=\sum_{|A\cap S|\in\{1,2\}}\delta_A,
 \quad Q=K V_S-M_D,\quad K=2^{r+4}.
```

The trade preserves mass and singletons. Its edge reading has two positive units and two negative units. All rows have the same mass. In unnormalized units the loss sums mask weights times $`g(j)=(j-1)(j-2)/2`$ at $j$ hits. The base $`K V_S`$ is a genuine tie on $S$. Adding the trade gives a genuine positive neighbor, subtracting gives loss $-1$. Other cuts stay strictly positive on these neighbors. A cut with at least three outside labels can hit a one-hit mask at least three times. With fewer outside labels, a cut missing some member of $S$ can miss a one-hit mask altogether. A strict superset of $S$ can hit a two-hit mask three times. Each such base contribution outweighs the change.

Use $L=r+2$ levels numbered $`1,\ldots,L`$. Encode the base in the positive fields, then encode the negative trade by toggling the four appropriate units at level zero. At each selected level independently put the same bit on every edge in both fields. Denote that bit by $`(1-\tau_i)/2`$ with $`\tau_i\in\{-1,1\}`$. The levels do not overlap. The base entries are at most $`K2^{3r}`$, well inside $dJ$ bits. The tie and forbidden word differ in four bits. These are legal encodings of the same respective readings for all sign choices.

## How a failed inequality induces a fixed order

Fix any inequality, written as a nonnegative slack. Its coefficients on the two bits at edge $e$, level $i$ are $`p_{ie},q_{ie}`$. Write $f(A)$ for its linear witness part evaluated on $`u_A`$. Choose a level $i$ minimizing $`b_i=\sum_e|p_{ie}+q_{ie}|`$, with a fixed tie rule. Its score for any mask is

```math
        G(A)=2^i f(A)+\tfrac12\sum_e (p_{ie}-q_{ie})v_A(e).
```

Choose the signs so **every inequality** has some other level at which toggling both bits on a suitable subset of edges reduces its slack by at least $`b_i/2`$. Indeed at level $h$ the two available discounts, maximized separately over subsets, sum to $`b_h\ge b_i`$. Independent uniform signs fail the request for this inequality with probability at most $`2^{1-L}`$. We can assume $s\lt 2^r$, else (1) holds. A union bound gives one encoding convention for all rows and columns. Only the discount move depends on the tested inequality.

Suppose this inequality fails on the chosen bits and $w(Q)$. For any tight mask $A$ use

```math
                          Q+2^i(\delta_D-\delta_A).                  \qquad (2)
```

This is genuine. Its mass is unchanged, the sole negative atom is repaired and $`K\gt2^i+1`$ pays for the subtraction. For each changed edge flip one bit at level $i$. With $`x=v_D(e)-v_A(e)=\pm1`$, the two bit increments are $`(\tau_i+x)/2,(\tau_i-x)/2`$. Leave unchanged edges alone. The total slack change including the witness is $`G(D)-G(A)`$ plus an error of magnitude at most $`b_i/2`$. Also take the other level's discount. The resulting corner still encodes (2), so the same slack must now be nonnegative. Consequently $`G(D)\gt G(A)`$. This holds for all one-hit columns with one fixed score per inequality.

Free equations cannot rescue the signed point. For any tight $A$ use the change (2) at levels one and two separately and together. All three resulting measures are genuine. The changes add in the bits and in the witness. An affine equation holding on these three points holds on the unmodified signed point by subtraction. Thus each forbidden example requires a failed inequality. On $m=r$ the $3^r$ disjoint pairs must all be covered by the $s$ orders. The order count proves (1).

## How much freedom is left

Suppose an additional $b$ unrestricted real coordinates can vary after specifying the common vector. Eliminate their equations first. This leaves equations on the observed variables and at most $b$ free directions. Project the $s$ inequalities by nonnegative dependencies on those directions. An extreme ray has support of size at most $b+1$, since a nullspace of dimension at least two on its support would allow perturbations in both directions. Each support gives at most one such ray. Farkas' lemma therefore gives (1) with $s$ replaced by $`\sum_{j=1}^{b+1}\binom{s}{j}`$. In particular polynomial cost needs $`b=\Omega(r/\log r)`$. This also bounds the dimension of the deviations from any prescribed additive section in a choice of feasible witnesses at genuine inputs.

Neither an arbitrary section selected from the observed bits nor an unrestricted private lift satisfies the affine completeness assumption automatically. In particular accepting **some** realizing law per input may be strictly weaker. No unrestricted bound on $p$ follows. The result uses no promise at a fractional input. There is no rounding tolerance, and it makes no decision in the free gap. Any full system must also handle zero, negativity and all other encodings.

## Checks and attribution

[Order.lean](Order.lean) proves the flip decomposition, discount choice, strict comparison and equation implication using Lean 4.19 at trust zero. Axioms reported are `propext`, `Classical.choice` and `Quot.sound`. [order.py](order.py) checks 3,500 legal changes including joint repairs at $r=4$, 40,500 price cases and 160 order counts. The counting proof, simultaneous choice, projection and asymptotics are manual.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-coupling
python3 -B "$D/order.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Order.lean")
```

Compared [Kaibel and Weltge](https://doi.org/10.1007/s00454-014-9655-9), the above 25 February 2016 preprint version and [the simultaneous bit observations](../cc-adversary/reservoir.md) at `5a1c3017222ecbd6267711dcd65498134c97ef32`. The earlier observation argument restricts the span of projected normals. Here each physical inequality can read all bits independently and the restriction is on a simultaneous choice of witnesses. The prefix count and signed comparisons are deductions here. Shared-index searches covered marginal consistency, unique disjointness, order and threshold covers. Checked references and citations for both publication identifiers in the offline S2AG CS v2 snapshot of 10 November 2026, Crossref to arXiv July 2026, arXiv updates through 29 December and available OpenAlex snapshots. Citation coverage is partial and the S2AG reference list was empty. The full-text search ran out of temporary space after returning the exact paper. Title and identifier searches worked. Priority and independent review are open.
