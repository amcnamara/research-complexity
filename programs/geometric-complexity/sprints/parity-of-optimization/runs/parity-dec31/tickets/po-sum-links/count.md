# A row using few rectangles forces almost the full exponent

**Claim.** Cover the disjoint pairs $`(A,x)`$ of subsets of $`[k]`$ by rectangles containing no pair with $`|A\cap x|=1`$. Charge the number of rectangles whose row side contains each $A$, with no restriction on the column incidence. If each row is charged at most $`h=2^{o(k)}`$, there must be at least $`2^{k-o(k)}`$ **distinct column sets**. The same holds with a bound on just the rows of weight $`\lceil k/2\rceil`$. One rectangle per row gives the opposite exponent.

This applies to every [simultaneous choice of sets](lists.md#the-two-implications), even without link stability and with arbitrary overlaps. In particular if the graph has $`g=2^{o(k)}`$ physical maxima, some single label requires $`2^{k-o(k)}`$ distinct sets on any simultaneous choice of high chambers approaching the subset prices. Here the label may depend on the choices. No such small graph is presumed to exist.

## Finite bound

Let $`n=\lfloor k/2\rfloor`$ or any prescribed complement size. Write $`C=[k]\setminus A`$. Take integers $`b\ge0`$, $`r\ge1`$ with $`h\le 2^b`$ and $`2r\le n`$. Replace each column set by its restriction $B$ to words of size $r$. Write $M$ for the number of distinct such families available across all rows. We need only the following property for each $C$ of size $n$.

* At most $`2^b`$ chosen families together contain every $`r`$-subset of $C$.
* For each chosen family $B$, every $`F\in B`$ has $`|F\setminus C|\ne1`$.

Then

```math
 d=2r-1+\left\lfloor\frac{b(n-2r+1)}{r}\right\rfloor,\qquad
 M\sum_{j=0}^{\min(d,k)}\binom{k}{j}\ \ge\ \binom{k}{n}.                            \qquad (1)
```

In fact each single $B$ can account for at most the displayed sum of rows where both the exclusion and the density requirement below hold.

## Determining a complement from few of its elements

Fix $C$. Some chosen $B$ contains at least $`2^{-b}\binom nr`$ subsets of $C$. Fix one. For $`S\subseteq C`$ put

```math
 D_B(S)=S\cup\{v:\exists F\in B,\ v\in F,\ F\setminus\{v\}\subseteq S\}.
```

We always have $`D_B(S)\subseteq C`$ by exclusion of exactly one outside element. This expression is increasing in $S$ and uses $B$ alone. We show that for some $`R\subseteq C`$ of size at most $d$, $`D_B(R)=C`$.

Write $`e(T)=|\{F\in B:F\subseteq T\}|`$ and $`L_j=\sum_{T\in\binom Cj} e(T)`$. For a set $T$ of size $`2r`$ in $C$, let $`t(T)`$ be the number of its elements lying in no member of $B$ contained in $T$. The density both above and below gives

```math
 2^{t(T)} e(T)\le\binom{2r}{r},\qquad
 2^b L_{2r}\ge\binom{n}{2r}\binom{2r}{r}.
```

Indeed the missed elements leave at most $`\binom{2r-t(T)}r`$ possible members. Deleting one point from a ground set of size at most $`2r`$ at least halves the number of possible $r$-sets, until it reaches zero. For the second inequality count each member inside $C$ with all its $`2r`$-supersets there. Using the integer inequality $`2^b(t+1)\le 2^b b+2^t`$ for $`t\ge0`$ now yields

```math
                     \sum_{T\in\binom C{2r}} e(T)t(T)\le b L_{2r}.                    \qquad (2)
```

The integer inequality follows from $`2^a\ge a+1`$ at $`a=t-b\ge0`$ and is immediate for $`t\lt b`$.

For $`S\subseteq C`$ of size $`2r-1`$ put $`m(S)=|C\setminus D_B(S)|`$. There are two counts of triples consisting of a member $`F\subseteq T`$, a set $`T\in\binom C{2r}`$ and a point $`v\in T\setminus F`$. Use $`S=T\setminus\{v\}`$.

```math
 r L_{2r}=(n-2r+1)L_{2r-1},\qquad
 \sum_{T\in\binom C{2r}}e(T)t(T)=\sum_{S\in\binom C{2r-1}}e(S)m(S).                    \qquad (3)
```

The second equality counts only triples where $v$ belongs to no member contained in $T$. This is equivalent to $`v\notin D_B(S)`$. Every member in $T$ then already lies in $S$. Since $`L_{2r-1}\gt0`$, equations (2) and (3) imply some $S$ with $`r\,m(S)\le b(n-2r+1)`$. Take $`R=S\cup(C\setminus D_B(S))`$. Monotonicity and exclusion give $`D_B(R)=C`$, as required. Counting pairs $`(B,R)`$ proves (1). The entire argument is a count on sets after all choices, without any distributional assumption.

## Application to the physical cost

For $`n=\lfloor k/2\rfloor`$, $`b=\lceil\log_2 h\rceil=o(k)`$, take $`r=\lfloor\sqrt{n(b+1)}\rfloor`$. Eventually $`1\le 2r\le n`$ and $`d=O(\sqrt{n(b+1)})=o(k)`$. The sum in (1) is $`2^{o(k)}`$ by the bound $`(e k/d)^d`$ from expanding $`(1+d/k)^k`$. The middle binomial coefficient is at least $`2^k/(k+1)`$. This proves the claimed exponent.

For the [chamber identities](switch.md) use a rectangle for each comparison and distinct positive word set. Its rows are those $A$ on which this set was chosen and the comparison gap is strictly positive at $`w_A`$. These rectangles avoid singleton intersections and cover disjoint pairs by evaluation. Each row meets at most $g$ rectangles, including when several chosen sets agree or several chambers coincide. This proves the gate assertion by dividing the lower bound by $g$. It also works with the rule of choosing different coefficients on either side of every link. With stable coefficients the label needs at least that many positive components meeting the prices by [propagation](components.md#two-facts-about-full-chambers). The [independent-coordinate example](components.md) shows how a single cheap comparison can already have this many components.

More locally, for any threshold $Q$ the number of rows of the indicated weight where a label with at most $Q$ different sets supplies at least $`2^{-b}\binom nr`$ disjoint $r$-words is at most $`gQ\sum_{j\le d}\binom kj`$ by the per-family assertion. This counts all such labels together. Thus outside these rows every supplier meeting that density must be expensive in distinct sets, and some supplier meets it if $`g\le2^b`$.

For example $`k=65536`$, $`h=k^2`$, $`b=32`$, $`r=724`$ give $`d=2831`$ and $`M\ge 2^{48707}`$ by exact integers. This sharper payment still gives no lower bound on physical size beyond what follows from an additional upper bound on the number of sets per gate.

## Comparison and verification

* [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) give $`(3/2)^k`$ for unrestricted rectangle count. [Sergeev, public preprint v1, Theorem 2](https://arxiv.org/pdf/2607.27014v1#page=4) reports an upper bound $`k^{O(1)}(3/2)^k`$ for the partial matrix, where intersections larger than one are free. The stronger exponent here charges **row incidence**. Theorem 1 of that version addresses the partition variant. The proof here uses neither upper bound.
* [Pinto, introduction](https://arxiv.org/pdf/1307.6363#page=1) defines local biclique cover number by charging both vertex classes. Here only one side has a frequency bound, and we lower-bound the catalog size given that bound.
* The [earlier shattering argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/count.md) at `3383abdb236b32a7d2bcea2534994f72bce66141` works with one bounded rectangle list serving an entire family of columns. Here each row may select a completely different small subfamily. The step from density on a single row to the uniform restriction on its possible identities is (2)–(3).
* [Counts.lean](Counts.lean) proves the finite conclusion `rowBound`, including the flag bijection, density, dyadic estimate, existence of the small determining set and count over a catalog. The application to the chamber identities and the asymptotic estimates are written deductions. [Exact replay](counts.py) checks both counts for all 32,767 nonempty graphs on six internal points, six families of triples on ten points, including stars, and the large integer example. Outside edges check the exclusion condition beyond a rectangle of disjoint pairs. Independent verification and priority are open.
