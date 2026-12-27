# Compiling one bit from the whole traversal

Let $`N=2^{u^2}`$, $`k=\min\{j:j!\ge N\}`$ and $`v=k+3`$ at $`u\ge2`$. Write $`M=v!`$, $`W=(k+1)!`$. Use the definition of $\Delta$ and the independent-order formula $`D=2p(1-p)`$ from [the lower bound](lower.md). This construction uses at most $`2m=O(\log u)`$ calls with every address determined by the labelled path. It works with an optional cap $`q(u)\ge2`$ computable in polynomial time on unary input. With the cap,

```math
m=\Theta(\min\{q(u),\log u\}),\qquad
\left|D/\Delta-1\right|=O(m^{-1/2})\quad(\Delta\gt0).
```

The constants in the asymptotic error are uniform in the table. In particular any such cap tending to infinity suffices. At all sizes $`D=0`$ exactly for $`\Delta=0`$.

## Comparison slots

Use the [permutation comparison list](../logic-path-fidelity/compiler.md) at `867341d17871d6552ca64d5765f11ceae3d906cc`. Only the indexed list is reused. On a uniform index below $W$ its two queries at size $u$ disagree with probability $`p_0`$ satisfying

```math
|p_0-\Delta|\le e_u\Delta,\qquad
0\le e_u\lt1,\qquad e_u\le(W/N)^{-1/2+o(1)} .
```

Here $`W/N\ge k+1`$. This is a prior candidate input. Its proof centers the sign on each orbit, bounds correlations of the indexed permutations on the resulting subspace and makes any incomplete graph block compare with itself. Some small sizes use exact lists or a finite certificate. All pairs compare relabellings. Use `fidelity(u).pair(i)` to evaluate a single index in polynomial bit time.

Take $`n=\lceil\sqrt W\rceil`$. Add $`n^2-W`$ comparisons of the empty graph to itself. A uniform point of the resulting square has comparison bit $Y$ of mean $`\mu=(W/n^2)p_0`$. Thus

```math
|\mu-\Delta|\le e\Delta,\qquad e=1-(W/n^2)(1-e_u)\lt1 .
```

In particular $e$ tends to zero polynomially in $u$. We use $\mu$ only for analysis.

## One finite probability space

Choose the largest integer $`m\ge1`$ satisfying the cap, if any, and

```math
m L\le M,\qquad L=n^2\,8^{m-1}\,(2m^2).
```

Indeed $`M/n^2=(k+2)(k+3)W/n^2=\Theta(k^2)`$ exceeds two even at $`k=4`$, using $`n^2\le4W`$. Also $`u\lt k\le u^2+1`$, so the exponential times cubic cost gives the asserted order of $m$. Uniform traversal ranks are the integers from zero to $`M-1`$. Divide them into full blocks of length $L$ and reject the final incomplete block. Its relative mass $\delta$ is below $`1/m`$. Within each full block the index bijectively specifies

* a uniform start on the square $`(\mathbb Z/n\mathbb Z)^2`$,
* $`m-1`$ independent letters from an alphabet of size eight,
* an independent uniform integer $j$ from zero to $`2m^2-1`$.

The eight moves add $`\pm2y`$ or $`\pm(2y+1)`$ to $x$, or exchange the roles of the two coordinates, modulo $n$. Multiplicities and loops count. Starting at the chosen point, follow the letters and use the comparison bit at all $m$ points, indexing $`(x,y)`$ by $`nx+y`$. Compute the whole list of pairs before the first call. Let $X$ be the fraction of unequal pairs. Output one exactly when

```math
\frac{j}{2m^2}\lt\min\left(g(X),\frac{CX}{2m}\right),\qquad
g(x)=\frac{1-\sqrt{(1-2x)_+}}{2},\qquad z_+=\max(0,z).
```

Use the rational certificate $e$ from the comparison list to set

```math
C=\max\left(m,\left\lfloor\frac{2m-1}{1+e}\right\rfloor\right).
```

For $`h=mX`$ hits the test is $`j\lt\min(m^2,Ch)`$ and $`(m^2-j)^2\gt m^3\max(0,m-2h)`$. Ties reject. The limit of $C$ slots per hit keeps the error below one even at the smallest walk lengths. Every address, letter and threshold comes from one rank. There is no rejection sampling, advice, use of the second path or extra random tape.

### What the walk supplies

By [Hoory, Linial and Wigderson, Construction 8.1 and Theorems 8.2–8.3](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69), the symmetric transition on the square has all nonconstant eigenvalues at most $`5\sqrt2/8\lt0.9`$. Uniform stationarity gives $`\mathbb E X=\mu`$. For each unit eigencomponent of the centered observable the variance multiplier in the sum is

```math
m+2\sum_{j=1}^{m-1}(m-j)\lambda^j\le19m .
```

For $`\lambda\ge0`$ sum the geometric tail. For $`\lambda\lt0`$ pair successive odd and even powers, giving a nonpositive sum even with a last unpaired odd term. This uses only the upper spectral bound. Orthogonality now gives

```math
V=\mathop{\mathrm{Var}}\nolimits X\le 19\mu(1-\mu)/m. \qquad (3)
```

### Inverting disagreement without losing sparse inputs

First consider a full block before applying the per-hit limit and threshold rounding. Put $`a=\mathbb E g(X)`$, $`Z=(1-2X)_+`$ and $`z=(1-2\mu)_+`$. Two independent copies use the **same** mean $a$. Therefore

```math
\left|2a(1-a)-\min(\mu,1/2)\right|
=\tfrac12\left|(\mathbb E\sqrt Z)^2-z\right|
\le\tfrac12\left(|\mathbb E Z-z|+\mathop{\mathrm{Var}}\nolimits\sqrt Z\right).
```

If $`\mu\le1/4`$, then $`z\ge1/2`$ and $`\mathbb E Z-z=\mathbb E(2X-1)_+\le8V`$. Indeed on $`X\gt1/2`$ one has $`X-\mu\ge1/4`$. Also

```math
\mathop{\mathrm{Var}}\nolimits\sqrt Z
 \le \mathbb E(\sqrt Z-\sqrt z)^2
 \le \mathbb E(Z-z)^2/z\le8V .
```

This gives at most $`152\mu/m`$ even for a single flip on one orbit. For $`\mu\ge1/4`$, both terms inside the parentheses are at most $`\mathbb E|Z-z|\le2\sqrt V`$. The error here is at most $`4\sqrt{19/m}\,\mu`$. This handles a comparison list whose mean overshoots $`1/2`$.

Since $`g(x)\le x`$ and $`1-C/(2m)\le e+1/m`$ by the floor formula, limiting the threshold reduces the mean by at most $`(e+1/m)\mu`$. Rounding up to a multiple of $`1/(2m^2)`$ costs at most $`\Pr[X\gt0]/(2m^2)\le\mu/(2m)`$ in the mean. Losing the incomplete block costs at most $`\delta a\le\mu/m`$ when comparing the final $p$ to $a$. The map $`p\mapsto2p(1-p)`$ is 2-Lipschitz on the unit interval, and clipping $\mu$ at $`1/2`$ only decreases its distance to $\Delta$. A finite bound is consequently

```math
|D-\Delta|\le
\Delta\left[e+(1+e)\left(2e+5/m+\max\{152/m,4\sqrt{19/m}\}\right)\right]. \qquad (4)
```

The constants in (4) can be loose at small sizes. There is a second bound. We have $`g(x)\ge x/2`$ and $`C\ge m`$. The upper threshold $`Ch`$ is integral, so rounding cannot cross it. Consequently $`(1-\delta)\mu/2\le p\le C\mu/(2m)`$ and $`p\le1/2`$. Since $`p\le D\le2p`$ and $`C(1+e)\le\max(m(1+e),2m-1)\lt2m`$, we obtain

```math
\frac{(1-\delta)(1-e)}{2}\le \frac{D}{\Delta}
\le \frac{C(1+e)}m\lt 2\qquad(\Delta\gt0).
```

This gives a relative error strictly below one at every size. If $`\Delta=0`$ all queries compare equal bits. Otherwise $`\mu\gt0`$, and some start gives at least one hit. The independent threshold $`j=0`$ accepts that walk, while $`j=m^2`$ always rejects. Any accepting path identifies an actual pair of differently answered relabellings.

## The independent-input premise

[Mendo, v5, Section 2, Theorems 1 and 2](https://arxiv.org/pdf/1612.08923v5#page=5) ([journal version](https://doi.org/10.1016/j.spa.2018.11.017)) starts Algorithm 1 with i.i.d. Bernoulli inputs of parameter $`b\in(0,1)`$ and independent auxiliary uniforms. For $`F(b)=1-\sum_{i\ge1}c_i(1-b)^i`$ with nonnegative coefficients summing to one the algorithm gives an exact bit of mean $`F(b)`$. For the square root its expected input count is $`1/\sqrt b`$, with unbounded support.

Applying that square root here would first require coins of mean $`b=1-2\Delta`$. Even an exact independent graph comparison gives a coin of mean $\Delta$. Its agreement indicator has mean $`1-\Delta`$. The sign product has expectation $`1-2\Delta`$ but can be negative. Exact doubling from i.i.d. comparison coins cannot include the fair endpoint and any interior parameter below it in an almost surely halting factory. A finite stopping event returning zero with positive probability at the smaller parameter also has positive probability at the fair one, by common support on finite strings including independent auxiliary randomness. This comment concerns that factory interface. It does not assume the fair endpoint is attained at a finite graph size.

There is also no room to decode even two fresh independent uniform graphs per path at large $u$, since $`M\lt k(k+1)(k+2)(k+3)N\lt N^2`$. That counting observation alone would not exclude independent **bits** obtained some other way. Here the walk gives dependent bits and (3) suffices. The two independent traversals enter only when squaring the resulting common mean.

## Interface and inclusive test

[traversal.py](traversal.py) uses `evaluate(v, arcs, source)` with the row-major matrix callback `source(u, g)`. Require exactly $`v-1`$ arcs, distinct starting vertices for those arcs, one vertex missing from the destinations and a traversal from there visiting each vertex from 1 to $v$ once. Every spanning directed path has a unique word and trivial automorphism group. Its lexicographic rank among *all* permutations is uniform under uniform relabelling. The decoder checks for a legal size and otherwise rejects. Set $`V(0)=0`$, $`V(1)=2`$ with no calls and $`V(u)=k(u)+3`$ thereafter.

By minimality $`k!\lt kN\lt 2^{2u+1}N`$ using $`k\le u^2+1`$. Thus $V$ strictly increases. It is polynomial-time computable on unary sizes in both the forward direction and by scanning $`2\le u\le v`$ for the inverse. All factorials have polynomial bit length, and the walk uses modular and integer arithmetic. Rank, unrank and relabelling conventions are those of [the path code](../logic-path/encoding.py) at `07a08d8508a93024be3a53e7e99bbe3aa02a86b1`. Compose the fixed polynomial overhead with the charged source calls bounded using a monotone majorant of the supplied polynomial clock on at most $`v^2`$ bits. The code deciding the queries uses neither the description nor the bound.

Zero and one vertices admit no source disagreement. For every unary bound $b$, a source disagreement at some $`u\le b`$ therefore exists iff a path disagreement exists at some $`v\le V(b)`$. Every graph outside the path type and every gap in the size map is constantly zero on its orbit. This proves both decision polarities, including equality at the upper bound. The two successful orders need not be related by a specified swap.

Run `python3 -B checks.py` here. The [controls](checks.py) enumerate every one of the 5,040 orders at $`u=2`$ and aggregate their response functions to check all 65,536 tables. Exactly 1,024 are invariant. On the others the signed relative error ranges from $`-7/27`$ to $`-11/81`$. The controls also check all three-vertex adjacency matrices for path recognition, off-size inputs and invalid paths, inverse moves through side 16, all thresholds through 32 observations, size and rank budgets through $`u=64`$, and selected query transcripts through $`u=15`$.

### Finite effect of the per-hit limit

Run `python3 -B finite.py` to check all $12!$ orders at $u=4$. The [test](finite.py) groups them by start and letter, counts the thresholds exactly, and evaluates the reference by orbit enumeration. There are two complete blocks and 14,486,400 unused orders. At $m=2$ the root test alone accepts four of eight thresholds for either one or two hits. With $C=2$ it accepts two for one hit and four for two. The last two columns report signed $D/\Delta-1$, rounded to four decimals.

| Table | $\Delta$ | Orders accepting with limit | Root alone | With limit |
|---|---|---|---|---|
| One flip on a free orbit | $`23/786432`$ | 6,784 | +0.9370 | −0.0315 |
| One balanced free orbit | $`3/16384`$ | 43,008 | +0.9600 | −0.0194 |
| Loop at the first vertex | $`3/8`$ | 85,983,232 | +0.0512 | −0.2145 |
| Mixed by arc count | $`109231/393216`$ | 63,616,128 | +0.2495 | −0.1708 |

On the free orbit of the directed path the balanced bit compares the names at the first two positions. The mixed table uses total arc count modulo three to choose constant zero, the first loop bit or the arc from the first to the second vertex. The limit improves the two sparse cases and can increase the absolute error on dense tables. The original small-size issue motivated the limit. Both variants satisfy the asymptotic guarantee.
