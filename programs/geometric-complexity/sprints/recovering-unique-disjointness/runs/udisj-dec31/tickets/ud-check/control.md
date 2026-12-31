# Why tightening a supplied lift can fail

**Independent test of the existence step.** For every base pair there is a common addition costing $`o(n^3)`$ extra inequalities whose *supplied* positive lift defeats the following rule at $`k=\Theta(\log n)`$ and fixed $`\rho\ge1`$. The rule needs $`2^{k-o(k)}`$ groups even with fresh optimizers after tightening. A cheaper replacement lift removes all the added motion. This example gives no small base pair.

## Quantifiers

Start with $`R_0=C_n+Q_0`$ and real lifts of sizes $`b_0,a_0`$. Fix $`2\le k\le n`$, $`1\le h\le n`$ an integer and $`\rho\ge1`$. The new pair and lift below are fixed before the tests. In each group allow all of the following choices.

1. Embed the $k$ bits into any $k$ distinct positions, complement any of them and fix the other $`n-k`$ bits arbitrarily. Use the resulting correlation vertices $`c_B`$ for all column labels $B$.
2. Choose any one $`q\in Q`$ and any simultaneous preimages of $`c_B+q`$ in the supplied lift of $R$. Reduce each right side as far as possible while retaining them all. Call the output $T$.
3. Choose any prices $`w_A`$ and scales $`\lambda_A\gt0`$ on the output coordinates. Require the assigned normalized slacks on $T$, with $`0\le\delta_A\le\rho-1`$. We initially allow even prices that fail the corresponding exact test on $`C_n`$.

Write $`t=\lfloor\rho\rfloor+1`$ and $`s=2t-1`$. Each group then has at most $`(k+1)^{2h(s^2-1)}`$ rows. If the prices also give the exact required slacks on $`C_n`$ before translation, the simpler bound $`k(k+1)^{2h}`$ holds. Both bounds permit different choices in every group.

## A common addition with two intervals per direction

Partition the $n$ physical positions into $h$ bins of sizes differing by at most one. For each position $i$ and distinct $`j,\ell`$ in the same bin, both different from $i$, include the direction

```math
d=e_{ij}-e_{i\ell}
```

once for the unordered endpoints, where $`e_{ij}`$ denotes a unit pair coordinate. Choose either orientation. Their number is $`N=(n-2)\sum_U\binom{|U|}{2}\le n^3/(2h)`$ with $U$ ranging over bins. All preserve the sum $F$ of the pair coordinates.

Let $`m=\min_{R_0} F`$, $`K=\max_{R_0} F-m`$, and $`x=F(\pi_0(y))-m`$ for the original positive output $`\pi_0(y)`$. Set $`\gamma=(t-\rho)/\binom t2`$ and take $`M\gt0`$ with $`M\gamma\gt2(\rho-1)`$. Define

```math
H=\sum_d[0,MK d],\qquad Q=Q_0+H,\qquad R=R_0+H=C_n+Q.
```

The negative lift uses $`a_0+2N`$ inequalities via a product. In the positive lift keep the original variables and constraints and add, independently for every $d$,

```math
0\le u_d\le x,\qquad 0\le v_d\le K-x,\qquad
\pi=\pi_0(y)+M\sum_d(u_d+v_d)d .
```

For each original feasible point the sums $`u_d+v_d`$ range independently over $`[0,K]`$. Thus this lift represents all of $R$ with $`b_0+4N`$ inequalities. Arbitrary choices of preimages, even for large fibers of the old lift, satisfy

```math
x_B=F(c_B)+F(q)-m,\qquad
\max_B x_B-\min_B x_B=\binom{p+k}{2}-\binom p2\ge1,                     \qquad (1)
```

where $p$ counts the fixed ones. The free bits attain both extremes even after complementation.

## Motion after tightening

Fix one $d$ and omit its subscript. Write $`u_0,v_0,r_0,s_0`$ for the respective minima of $`u,v,x-u,K-x-v`$ over the chosen lifts. At **each** retained column fix the old variables and all other new ones. After tightening the two intervals are

```math
[u_0,x_B-r_0],\qquad [v_0,K-x_B-s_0].
```

Their sum has width $`K-u_0-r_0-v_0-s_0\ge\max_B x_B-\min_B x_B`$, since $`u_0+r_0\le\min_B x_B`$ and $`v_0+s_0\le K-\max_B x_B`$. Both endpoints are feasible in the tightened system. In particular a new optimizing dual cannot remove this width.

If two rows both meet some $B$ once and their normalized prices on $d$ are respectively at least $`\gamma`$ and at most $`-\gamma`$, move from this common column to the two endpoints in opposite directions. The two actual normalized support slacks sum to at least $`M\gamma`$ by (1). Their prescribed sum is at most $`2(\rho-1)`$, a contradiction. This argument uses one choice of preimages for the whole group.

## Why many rows conflict

Identify bit labels with their free positions. Within each bin partition the free labels by whether they are complemented, giving at most $`2h`$ classes. Write $`\sigma_i\in\{-1,1\}`$ for the orientation of a bit. A row's score relative to the empty column, divided by $`\lambda_A`$, is a multilinear quadratic in the logical bits. The empty and singleton evaluations force its linear coefficient to be one on $A$ and zero elsewhere. Its pair coefficient

```math
\theta^A_{ij}=\sigma_i\sigma_j(w_A)_{ij}/\lambda_A
```

vanishes unless both labels belong to $A$, by evaluating just those two bits. This uses only the required entries. Call an internal edge strong if $`\theta^A_{ij}\le-\gamma`$. In every $t$-subset of $A$ there is a strong edge. Indeed the score increase from empty on that subset is at most $`1+\delta_A\le\rho`$ by support on $T$. The sum of its pair coefficients is therefore at most $`\rho-t`$.

Suppose two rows $`A,A'`$ contain $i$, with strong edges $ij$ for $A$ and $`i\ell`$ for $`A'`$, where $`j\notin A'`$, $`\ell\notin A`$ and $`j,\ell`$ lie in the same class. The cross coefficients vanish, and $`\sigma_j=\sigma_\ell`$. Hence the normalized prices on $`e_{ij}-e_{i\ell}`$ have opposite signs and magnitudes at least $`\gamma`$. The common column $`B=\{i\}`$ gives the conflict above.

**General prices.** In a single class the family of row traces cannot shatter $`s^2`$ positions. Otherwise place that many labels in an $`s\times s`$ grid. For each horizontal and vertical line select a row whose trace on the grid is precisely that line. At most $`t-1`$ cells in it have no incident strong edge within the line, since any $t$ such cells would violate the preceding test. Thus strictly more than half the cells of each line have an incident strong edge. Some cell is active in both directions by counting. Its two selected rows conflict there.

By the elementary shattering bound, each class therefore has at most $`\sum_{j=0}^{s^2-1}\binom{k}{j}\le(k+1)^{s^2-1}`$ traces. For completeness, delete one label and split into the families from sets omitting and containing it. Their sizes sum to the sizes of their union and intersection. Sets shattered by the union stay shattered, and those shattered by the intersection also extend by the deleted label. Induction from zero labels bounds the original count by the number of shattered subsets. Encode subsets of size at most $`s^2-1`$ by sorted lists padded with zeros. Multiplying over the classes proves the first bound.

**Exact prices on the original hull.** If $`h_{C_n}(w_A)-w_A\cdot c_B=\lambda_A(1-|A\cap B|)^2`$ at zero and one hit, the score increase on any pair is at most one. Every internal edge has coefficient at most $`-1\le-\gamma`$. Among rows containing a specified $i$, the traces on each class must form a chain, since incomparable traces give exactly the two conflicting edges. There are at most $`k+1`$ members of a chain per class. Sum over $i$ to cover all nonempty rows.

## Scope and controls

Take $`h=\lceil\sqrt{\log_2 n}\rceil`$. The extra combined count is $`6N=o(n^3)`$. For fixed $`\rho`$ and logarithmic $k$, each group has size at most $`2^{O_\rho(h\log(k+1))}=2^{o(k)}`$. Covering $`2^k-1`$ rows requires $`L\ge 2^{k-o(k)}`$, too many for the [grouped bound](entropy.md) to force a growing positive cost on this test. A hypothetical base family of combined cost $`o(n^3)`$ would retain that order after the addition. No such premise is known here. The extra cost could also cross a budget with little room to spare.

**Replacement.** In a product lift of size $`b_0+2N`$ use independent $`[0,K]`$ variables and the same values for every chosen preimage, using a fixed decomposition $`q=q_0+z`$ with $`z\in H`$. Tightening then fixes those variables exactly. The new motion disappears at any scale, leaving the original problem on $`R_0`$. The example concerns the displayed inequalities, coordinate subcubes and a single translation per group. It imposes no restriction on arbitrary group polytopes, other column maps or full redesign.

**Simpler test of the first failed inference.** On the [moving cube](../../../../../../CONTROL.md#why-this-cannot-settle-the-problem), write $`q=\sum_j z_j((n+1)e_j-\sum_i e_i)`$, $`0\le z_j\le1`$. For a set of $k$ canonical singleton prices, the raw loss at $i$ is $`n(1-z_i)+\sum_{j\ne i}z_j`$. The sum over the set is at least $`k(k-1)`$, attained with the selected coefficients one and all others zero. So the least possible maximum loss is $`k-1`$. This obstruction alone is repaired by fixing an outside bit to one and replacing each tested single by its product with that bit. For $u$ hits the resulting score is $`2u-u^2`$ when the pin is one, and $`-u(u-1)`$ otherwise. The support is one and the added singles have zero price. The split intervals above address the additional freedom to change prices and reoptimize on the supplied lift.

[Segments.lean](Segments.lean) verifies the retained interval width and feasibility, the implication from opposite slopes and endpoint feasibility to a violated slack, and the grid count given strict line majorities. The lift construction, embedding, strong-edge test, shattering and size estimates are hand arguments. The [replay commands](entropy.md#what-this-proves) include this file. All three axiom reports used only `propext`, `Classical.choice` and `Quot.sound`.
