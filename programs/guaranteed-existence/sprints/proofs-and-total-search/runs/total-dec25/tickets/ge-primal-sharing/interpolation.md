# Varying the core size closes the single-source escape

Use the [columns, fixed cuts and fair core laws](average.md) there. We now also admit columns with many large sources or sinks and a small graph left over. In particular this handles the connected column of degree $m$ in (6) of that note. The thresholds change. We give a second version allowing extra literals on full stars, followed by a comparison for arbitrary degree.

## Test

Choose integers

```math
d\ge4,\qquad 4\le r\le 2^d,\qquad m\ge 10^5 d^2 r^2,
\qquad t=64dr^2.
```

Write $`E_{j,s}`$ for uniform labels with $j$ transitive prefix positions, $s$ independent fair core positions and a transitive suffix. All earlier parts beat later parts. Use the following functional.

```math
\begin{aligned}
h&=\lfloor m/(2r^2)\rfloor,\qquad s_i=hi^2,\quad 1\le i\le r,\\[0pt]
w_i&=\prod_{a\ne i}\frac{a^2}{a^2-i^2}
=(-1)^{i-1}\frac{2(r!)^2}{(r-i)!(r+i)!},\\[0pt]
\Psi&=\sum_{i=1}^r w_i\sum_{j=0}^d(-1)^j\binom dj E_{j,s_i}. \qquad (7)
\end{aligned}
```

The product runs over the other indices from one to $r$. Factoring the difference of squares gives the factorial form, so $`|w_i|\le2`$. These are the Lagrange interpolation weights at zero. For polynomials $P$ of degree less than $r$, $`\sum_i w_iP(s_i)=P(0)`$. In particular the weights sum to one. This evaluates a polynomial at zero and does not assume that a tournament with an empty core is a useful test of $F$.

Each inner sum is a chain of $d$ differences. Partition $`m-s_i`$ into $d$ blocks as equally as possible. The argument in [equations (1)–(2)](average.md) uses no equality of block sizes. Each block has at least $`b=\lfloor m/(2d)\rfloor`$ labels. Consequently for every literal column $W$,

```math
|\Psi(W)|\le 2r,\qquad
\Psi(F)\ge1-2rh2^{1-h}\ge\tfrac12, \qquad (8)
```

since $`h\ge m/(4r^2)\ge 25000d^2`$ and $`s2^{1-s}`$ decreases for integers $`s\ge2`$.

## Admitted triangle columns

Say a label is active if some remaining edge uses it. For a consistent triangle column $W$ on $m$ labels **any one** of the following conditions gives $`|\Psi(W)|\le4^{-d}`$.

1. A matching has at least $`8d`$ edges.
2. Some vertex reachable from a directed cycle has outdegree at least $t$.
3. Every outdegree is less than $t$.
4. There are sets $H$ of vertices of outdegree at least $t$ and $G$ of vertices of indegree at least $t$ such that deleting $`H\cup G`$ and its incident edges leaves fewer than $r$ active labels.

All degrees here count required literals in the graph before deletion. Neither set in the fourth condition has to be reachable. In particular $`H=\{y\}`$ and $`G=\varnothing`$ work in the earlier example above a triangle. Taking both empty also covers all triangle columns on fewer than $r$ active labels.

**First three cases.** The matching bound is $`2r2^{d-8d}`$ by independent endpoint swaps. Otherwise take an inclusion-maximal matching. Its endpoint cover has fewer than $`16d`$ vertices. Every vertex of either degree at least $t$ belongs to that cover, since a vertex outside has all its neighbors in the cover. A large outward vertex constrained to stay outside the prefix costs at most

```math
(1-s_i/(2m))^t\le e^{-8d} \qquad (9)
```

per branch by marking neighbors as in the [reachability estimate](average.md). This bounds the joint probability of realizing the column and staying outside the prefix. Reachability makes the latter event necessary. With all outdegrees below $t$ the cover and its outneighbors contain at most $`16dt`$ labels and include every edge head. The pivot bound there gives $`2r((16dt+d)/(bd))^d`$. The ratio is at most $`1/32`$ by $`bd\ge m/2-d`$ and the parameter assumptions. All three bounds, including $`2r2^d e^{-8d}`$ for reachability, are at most $`4^{-d}`$.

**Removing sources and sinks.** Use a single random permutation for all core sizes at fixed $j$. Except for a contribution of at most $`32d e^{-8d}`$ per branch, on success every member of $H$ lies in the prefix and every member of $G$ lies strictly after position $`j+s_r`$ in one-based indexing. Indeed (9) handles each member of $H$. If a member of $G$ is in the first $`j+s_r`$ positions, every one of its $t$ marked predecessors has to be there too. This costs at most $`((j+s_r)/m)^t\le(3/4)^t\le e^{-8d}`$. Use the cover bound and a union bound. If those position requirements conflict there is no remaining contribution.

Fix the ordered prefix and the entire ordered tail after $`j+s_r`$. On the required positions all edges incident to the deleted vertices are decided. The same is true of other edges incident to any fixed position. In the middle $`N=s_r`$ positions, suppose $`u\lt r`$ labels are active in the remaining graph. For a specified subset of $k$ of them to land in the core, with the others in the middle part of the suffix, the probability is

```math
\frac{(s)_k(N-s)_{u-k}}{(N)_u},
\qquad (x)_a=\prod_{b=0}^{a-1}(x-b). \qquad (10)
```

Conditional success depends only on that subset, fair comparisons and the relative order of its complement. Use the same conditional payoffs even for impossible subsets, whose factors are zero. Summing gives a polynomial of degree at most $u$ in $s$. At zero the entire order is transitive, so the value for a triangle column is zero. Thus the inner contribution at fixed $j$ cancels over $i$. The discarded errors sum in absolute value to at most $`2r2^d\,32d e^{-8d}\le4^{-d}`$. This proves the fourth case. In particular no factor for enumerating the possible positions of the large sources is needed.

## Combining with the fixed chain and varying the star hypothesis

Take $`L=\log_2 n`$, $`d=\lceil L^2\rceil`$, $`r=d`$ for sufficiently large $n$. Use the [same fixed halving rule](average.md) with new stopping threshold $`10^5d^2r^2`$. Thus $`m=\Theta(L^8)`$. Denote the averaged composition of the fixed cuts followed by $`\Psi`$ by $T$. A column that loses its triangle contributes zero. For the rest allow on one common chain, separately per triangle column,

* at most $K$ surviving pivots in each fixed step, for a constant $K$, or
* any of the four conditions on the residual, with **no** restriction on the fixed steps.

Equation (4) there applies with $`\Psi`$ replacing $`\Lambda`$. For the first kind the factor $`2r`$ and the lost final $`O((\log L)^2)`$ in the exponent are absorbed in $`O_K(L)`$. For the second use the proved $`4^{-d}`$ bound. Thus

```math
T(F)\ge\tfrac12,\qquad |T(W)|\le 2^{-L^2/2+O_K(L)}. \qquad (11)
```

This retains all full outward fans with arbitrary refinements, so the strict inclusion argument for [equation (5)](average.md) still applies. For bare stars at unit coefficient the triangle mass alone must be at least $`2^{L^2/2-O_K(L)}`$. In the absence of a fixed chain, (8) and the four tests alone give $`4^d/2`$. For example $`r=4`$ permits $`d=\lfloor\sqrt{m}/(4\sqrt{10^5})\rfloor`$ and includes the single source above a triangle.

**Near the minimum degree.** Now allow arbitrary star refinements for which, after factoring out the global star, each consistent multiplier uses fewer than $r$ labels. This includes **all** refinements at total degree at most $`n-1+\lfloor(r-1)/2\rfloor`$. Keep the triangle hypotheses of (11). The same lower bound holds for **total** mass.

To see this, write the star part as $`\sum_v S_v M_v`$, with $`S_v`$ the global star and $`M_v`$ the signed sum of its multipliers. A column forcing both kinds of violations can be assigned to either group once, respecting the respective conditions. In a transitive tournament with winner $v$, $`M_v=1`$ by the original identity. Subtract the bare stars and put $`D=\sum_v S_v(M_v-1)`$. If $P$ denotes the mass assigned to the stars, then

```math
|T(D)|\le 2r\,2^{1-h}(P+n). \qquad (12)
```

Fix a pivot sequence for the initial cuts and expand the differences into signed branches for the cancellation argument. A transitive final set gives a transitive whole tournament in every branch. If the winner is a discarded vertex when the final set is transitive, the same winner beats the whole final set whatever its internal edges. Each surviving multiplier is a function of fewer than $r$ final labels. At any fixed $j$, averaging over $i$ with the weights in (7) gives the transitive expectation, by (10) with no requirement that the constant term vanish. The sum of the star errors consequently vanishes. If all discarded labels are below the final set, this reasoning still applies for $`j\ge1`$ after fixing the ordered prefix, since it supplies the winner.

Only $`j=0`$ with the whole final set above all discarded labels remains. For a fixed pivot sequence this is the unique branch taking the first evaluation at every step. Any given retained vertex wins with probability at most $`2^{1-h}`$, since it must lie in the fair core and win every incident comparison there. Each multiplier occurrence has magnitude at most one before applying its coefficient. Sum the weights and the charges for the extra bare stars to obtain (12), with no factor exponential in the number of fixed cuts. Now $`P\ge n`$ by testing transitive orders with each winner. As $`F=D+\sum_W c_W W`$, (11)–(12) and the triangle inequality give the claim. The same argument works whenever $`\log_2 r=O(\sqrt L)`$ under the parameter assumptions, since then $`(\log_2 m)^2=O(L)`$.

**No degree cap.** There is also an unconditional comparison of costs that does not rely on (7). For any signed identity group its star columns together and call the triangle sum $A$. Then pointwise

```math
F=F A=A-\sum_v S_v A. \qquad (13)
```

Indeed the star part vanishes wherever $`F=1`$, and both sides vanish wherever $`F=0`$. For each signed occurrence of a triangle column $W$ keep one copy and up to $n$ copies of $`S_vW`$ with the opposite sign. Each product adds at most $`n-1`$ literals, keeping the triangle. Delete conflicts and repeats and merge identical columns. This preserves the coefficient domain for integers and reals. Appending the $n$ bare stars gives mass at most $`n+(n+1)\sum_W|c_W|`$. Thus on the unrestricted problem the two star conventions agree up to a polynomial factor, including their leading exponent on this scale.

In particular the lower bound continues to hold for arbitrary star refinements if each triangle column **and each consistent product** in (13) qualifies in (11). Conditions 1, 2 and 4 on a residual persist under adjoining a full star. If its center is retained it is another eligible member of $H$ in condition 4, and otherwise nothing is added to the residual. A triangle cut away still dies. Hence one may use just those three residual conditions, without testing products separately. Low outdegree and bounded pivot count by themselves need separate checks on the products. A retained center can change a cut with no cross comparisons into one that survives every pivot. Applying (13) at the original degree cap without charging the added literals would also be invalid.

[Lean](Interpolation.lean) verifies evaluation of the placement counts by interpolation, cancellation for general payoffs with zero empty-core term and a related first-place test. The probabilistic reduction, factorial estimate on weights, graph arguments and asymptotics are hand proofs. The [exact checks](interpolation.py) compare interpolation with direct placement and test the constants.
