# A countertest on the physical rows of a full sum

**Test of the proposed upper bound in [the block obstruction](blocks.md#3-the-quantitative-obstruction).** It would be enough to bound the mean negative mass below one by a fixed gap in an affordable presentation. Here the same projected full sum permits either zero or large mass. The large value on a supplied system survives all changes of optimal certificates, arbitrary endpoint lifts and even entrywise regrouping of a bounded number of physical rows. The example separates this from regrouping by **ordinary rank**, or changing the lift.

## 1. Paid inequalities on two layers

Use the horizontal zonotope on the singles

```math
        L=M\sum_{i\lt j}[0,e_i-e_j],\qquad
        H=K+(\{0\}\times L),\qquad p=\binom d2 .
```

Here $`M\gt0`$. Use [the two-layer lift](boundary.md#3-which-costs-survive), with $L$ represented by one interval per generator on the lower layer. On the upper layer use the product of vertex weights for $`C_d`$ and $t$ equal copies of each interval of $L$ scaled by $`1/t`$. Use separate variables and homogenize all bounds by the weight of their own layer. There are at most $`2^d+2+2p(1+t)`$ inequalities. Every row slack vanishes identically on one layer, since the lift factors are bounded. Every vertex is on one layer, by the convex combination formula with separate variables. Thus even if using adjacent lifted subedges above a crossing, a positive rise must traverse the full height. Additional free lines are immaterial.

A crossing labelled $X$ goes from $`(0,q)`$ to $`(1,c_d(X)+q)`$ by (3). Exposing the edge alone forces a unique point $q$ on $L$ since no nonzero horizontal vector is parallel to this edge. The upper layer then forces exactly $`c_d(X)`$ in its correlation factor. These statements hold for all representative choices. In particular the common additions cancel in the **output**.

At $`z_A`$ of (9) both layers have winners since $`A\ne\varnothing`$. Each weighted difference in (10) has just one sign. Thus for **every** optimal certificate and every endpoint choice, the total negative part before grouping equals the entire lower support slack

```math
                        F_A(q)=h_L(w_A)-w_A\cdot q.                     \qquad (14)
```

Each interval's two coefficients are forced. Comparing on its layer with just that variable free, their signed difference is fixed by its price. At least one bound per interval has slack at a maximizer there and hence zero multiplier. For zero price take an interior value. This also shows that at most $p$ lower rows have a nonzero payment. The explicit weight bounds have zero multipliers by optimality on both layers.

On a singleton hit $`|A\cap X|=1`$, every upper payment comes from an interval and is at most $`M/t`$. Indeed the correlation point is optimal by (9), and a maximizing point with this same correlation component makes every positive correlation slack carry zero multiplier. The interval prices are in $`\{-1,0,1\}`$. A partition into blocks of at most $s$ physical inequalities can mix at most $`p(s-1)`$ positive terms with the negative ones. Consequently the remaining total negative part is at least

```math
                          F_A(q)-p(s-1)M/t .                           \qquad (15)
```

This estimate is pointwise, even if the partition is chosen separately at each entry. Such adaptive partitions need not give the rank hypothesis in (13).

## 2. What simultaneous columns cost

For distinct $`\ell`$-sets $`A,A'`$, any $`q\in L`$ satisfies

```math
                  F_A(q)+F_{A'}(q)\ge M|A\setminus A'|^2 .              \qquad (16)
```

Decompose $q$ into interval contributions once. Every pair with one index in each of the two set differences sees opposite unit prices. The two deficits on that interval sum to $M$, and all other deficits are nonnegative. This proof even tolerates an older common summand in (16), by fixing any decomposition into old and new parts and discarding the old deficits.

For fixed $X$ there are $`L_1=\ell\binom{d-\ell}{\ell-1}`$ singleton-hit rows. Suppose the locations can be chosen afresh within each of $g$ groups, one per column per group. At most $g$ of these hit rows have deficit strictly below $`M/2`$, by (16). Averaging (15) on the singleton layer gives the uniform lower bound

```math
             M\left(\frac{1-g/L_1}{2}-\frac{p(s-1)}{t}\right).          \qquad (17)
```

At either layer size in [Section 3 of the numerical test](blocks.md#3-the-quantitative-obstruction), any polynomial $g$ gives $`g/L_1=o(1)`$ since $`4\ell\le d`$ and $`\ell/\ln d\to\infty`$. Take $`M=8`$ and $`t=8ps`$. The mean is at least $`3-o(1)`$, well above one at polynomial **additional** cost when $s$ is polynomial.

**Realization on the original tagged pair.** Use the right inverse into $`\ker u`$ in [the transfer](boundary.md#3-which-costs-survive) to install $L$ as the negative body and add it to $`U_n`$ for the positive body. This gives the full sum. In the positive lift split the vertex weights into those on the list $S$ and those on its complement. Homogenize the lower and upper copies of the same addition separately by the two weight sums. The output is the full sum because the weighted Minkowski combination of two copies of a convex body is that body. Restrict to the first exposed face. The remaining upper words are exactly the disjoint cube from [the published per-list projection](../uw-cones/cones.md#2-a-disjoint-cube-for-every-list) at `daed91481a9abedefc45f6af4e24ad3a5c002c0e`. Under the projection the lower weights all map to the apex and the upper weights map to base vertices with repetitions. Eliminated weights carry identically zero slacks. Winning weights on either layer at a singleton hit can be kept fixed while maximizing the intervals, so all estimates persist. The total budget used here is at most $`2^n+2+2p(2+t)`$. This is a test of a proposed universal property of supplied lifts. It does not exhibit a polynomial pair for the full problem.

## 3. How to erase the charge

* **Allow larger groups of low rank.** In the supplied lift group each lower interval with all its upper copies, including the bounds of both signs. At a crossing the interval selected below is also selected above, since an exposing price is strict on every nonzero generator. Their weighted slacks agree in total at every test price. Hence each such block is the zero matrix, even for arbitrary dual choices. All remaining terms are nonnegative. In particular partial sums of many physical terms can have rank zero.
* **Change the lift.** In a direct product of the pyramid and the common summand, use identical interval coordinates at both ends. Their differences vanish, and at the apex all weighted slacks of the pyramid vanish because it maximizes every $`z_A`$. This works with the projected tagged product as well.
* **Allow a fresh edge per entry.** On singleton hits (3) supplies a crossing inside the maximizing face itself, even with previous refinements. Then both endpoints have zero weighted slack. The common column needed in (10) has been lost.

Thus neither the supplied row charge nor its failure passes to all redesigns. In the first two escapes the remaining vertex weights can still be exponential in number. There is no conflict with (13). [Blocks.lean](Blocks.lean) checks the separated-sign identity and the loss from mixing over a specified set of blocks. [blocks.py](blocks.py) verifies (16), separated and recombined payments and sample regroupings on three and four labels. The extension and quantifier arguments are manual.
