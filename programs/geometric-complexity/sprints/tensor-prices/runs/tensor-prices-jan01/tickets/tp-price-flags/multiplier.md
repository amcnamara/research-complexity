# A cost for using one multiple of the violated word

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · author obstruction.** On the [prescribed lift](wires.md#actual-coordinates) there are actual marked facets, each with just one failing word sign, and actual open winners with the following property. Compare their two normalized readings at the failing word. Suppose the total signed payment on these pairs is that difference times a scalar allowed to vary on **every pair**. Charge the ordinary rank of the scalar table $P$ and the nonnegative rank of the excess $E$ over one. Then

```math
             \mathrm{rank}(P)+\mathrm{rank}_+(E)
                              \ge \exp(\Omega(r^{1/3})).              \qquad (1)
```

There is no bound on the factors, no sign restriction on the decomposition of $P$, and no accuracy cost. The same bound holds with the original prices or with the successful packed readings specified below. In particular small signed ranks at the old slots and small nonnegative excess **cannot** work by multiplying the coordinate differences in that word by a common low-rank table. Merely defining a quotient by dividing the total decrease by the difference need not give low rank. [The fourth-root upper bound](centers.md) would itself violate (1) if that operation were free.

For comparison this idea succeeds for a pure law. Write $J$ for its hit count and let the other input have negative word loss $`-d`$, with $`d\gt0`$ depending only on the word. Then

```math
           (g(J)+d)(J+d)=d+d^2+d\binom J2+3\binom J3 .
```

After division by $d$ this is one plus a nonnegative excess of polynomial nonnegative rank, by summing over pairs and triples. The multiplier also has polynomial ordinary rank. The failure below already occurs with polynomially few pure masks per law. We prove the rank statement first. It also gives a test for compressing the dependence of **physical** terms on a word and its accompanying vertex.

## Two tables with very different ratios

Use $q$ disjoint blocks of $`N=100m^2`$ letters each. A row $A$ and a column $X$ each specify one $`m`$-subset per block. Denote by $G$ the pairs with **exactly one** common letter in every block. Denote by $D$ those with at most one per block but at least one block disjoint. Set $`c=1/512`$, $`q=\lfloor cm/100\rfloor`$. Use sufficiently large $m$.

**Rank lemma.** For an arbitrary real table $P$ and nonnegative table $R$ on these indices, suppose

```math
 \begin{array}{ll}
      0\lt R_{AX}\le e^{-m}|P_{AX}| & ((A,X)\in G),\\[0pt]
      R_{AX}\ge |P_{AX}|/(2q) & ((A,X)\in D).
 \end{array}                                                        \qquad (2)
```

No upper bound is required on $D$ or outside these two sets. Then $`\mathrm{rank}(P)+\mathrm{rank}_+(R)\ge\exp(\Omega(m))`$.

### Scale a whole matching

The bipartite graph $G$ is regular of positive degree on equally many rows and columns. Thus it has a perfect matching by counting the edges from each set of rows and applying Hall's theorem. Take a matching $`\pi`$ maximizing the product of absolute $P$ entries. By simultaneous positive diagonal row and column scalings on both tables, arrange that

```math
            |P_{A,\pi(A)}|=1,\qquad |P_{AX}|\le1\quad ((A,X)\in G).
```

Indeed first scale the matched entries to absolute value one. On arcs $`A\to A'`$ of allowed exchanges $`X=\pi(A')`$ use the logarithm of the current absolute entry. No directed cycle has positive weight, by the choice of matching. Maximum path weights $`h(A)`$ ending at $A$, with free starting point and empty paths allowed, are finite and satisfy the arc inequalities. Multiply rows by $`e^{h(A)}`$ and corresponding columns by $`e^{-h(A)}`$. Both ranks and (2) are unchanged. From now on all terms refer to these scaled tables.

### Few large cross entries under independent sampling

Use [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, equation (6)](https://arxiv.org/pdf/1204.0957v3#page=10), with their parameter $`1/4`$. For each rectangle $U$ in one block, under uniform pairs of $`m`$-sets with zero and one common letters respectively,

```math
                 (3/4)\mu_0(U)\le\mu_1(U)+e^{-cm}
```

for large $m$. Restrict to a random $`(4m-1)`$-subset and average, as in [the earlier threshold argument](../../../../../universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary/blocks.md#2-a-threshold-bound-for-signed-matrices) at `d91094233`. The law in each layer is uniform by symmetry. Fixing all other block pairs in a rectangle on the product still leaves a rectangle in this block. Replace any specified disjoint blocks by single-hit blocks one at a time, averaging over the other pairs. For every rectangle avoiding $G$, its probability under each product pattern of zeros and ones is therefore bounded by

```math
                   q(4/3)^q e^{-cm}\le e^{-cm/2}.
```

Under independent uniform row and column, the probability of being both in such a rectangle and in $D$ has this same bound by conditioning on the pattern.

Suppose $`w=\mathrm{rank}_+(R)\le e^{cm/32}`$. In a decomposition into $w$ products every term $`a(A)b(X)`$ is at most $`e^{-m}`$ throughout $G$. Its strict superlevel set above $`e^{-m}`$ is a union of row prefixes in the columns sorted by decreasing $b$. Round the prefix lengths down to the nearest multiple of $`\lfloor M/L\rfloor`$, where $`M=(\binom{N}{m})^q`$ denotes the number of columns and $`L=\lceil e^{cm/4}\rceil`$. For large $m$, $`M\ge2L`$. The rounded set is a union of at most $`2L`$ rectangles avoiding $G$, one per positive rounded length. Its discarded part has independent product probability at most $`1/L`$. A union bound thus gives

```math
 \Pr\big[(A,X)\in D,\ R_{AX}\gt w e^{-m}\big]
        \le w(2L e^{-cm/2}+1/L)\le e^{-cm/8}.                       \qquad (3)
```

This argument never estimates the sum of the large entries.

### Select many compatible matched pairs

A random matched pair $`i=(A,X)`$ means a uniform row and its match. For a second independent matched pair $`j=(A',X')`$, both $`(A,X')`$ and $`(A',X)`$ have the independent product law. The matches themselves may have arbitrary dependencies within each pair. Write $`H_i`$ for the $q$ common letters of $i$, $`S_A=|A\cap A'|`$ and $`S_X=|X\cap X'|`$, viewing each tuple as its union.

Color all letters independently and uniformly red, blue or white. Keep match $i$ precisely when the common letters are white, the other row letters red and the other column letters blue. Its survival probability is $`p_0=3^{-q(2m-1)}`$. For two kept matches each cross intersection consists just of their common white labels $`H_i\cap H_j`$. Given two matches, their joint survival probability is at most

```math
                      p_0^2\,3^{S_A+S_X}.                            \qquad (4)
```

Indeed inconsistent color requirements give zero. Otherwise a repeated requirement occurs within the rows or within the columns, possibly both.

For fixed $A$ and a uniform independent $`A'`$, expanding the product of $`1+(t-1)\mathbf1_{a\in A'}`$ over letters $`a\in A`$ gives

```math
                 \mathbb E\, t^{S_A}\le \exp((t-1)qm^2/N)
                       \qquad (t\ge1).                              \qquad (5)
```

Any specified $s$ letters are included with probability at most $`(m/N)^s`$ by sampling without replacement in each block. Conditional on $i$, forcing $`H_i\subseteq A'`$ has probability $`(m/N)^q`$, and each remaining inclusion rate is at most $`m/N`$. The same argument applies on the column side because $`\pi`$ is a bijection. Hence by Cauchy–Schwarz the expected fraction of ordered pairs of indices surviving with $`H_i=H_j`$, divided by $`p_0^2`$, is bounded by

```math
 \mathbb E[\mathbf1_{H_i=H_j}3^{S_A+S_X}]
             \le(9m/N)^q\exp(8qm^2/N).                               \qquad (6)
```

Here the two squared factors are bounded using $`H_i\subseteq A'`$ and $`H_i\subseteq X'`$ separately. This estimate includes the diagonal.

For a cross pair in the event (3), another application of Cauchy–Schwarz, followed by (5) for $`t=81`$, bounds the corresponding expected fraction divided by $`p_0^2`$ by

```math
  e^{-cm/16}\big(\mathbb E\,9^{S_A+S_X}\big)^{1/2}
           \le e^{-cm/16}\exp(40qm^2/N).                             \qquad (7)
```

Count both orientations. Equations (6) and (7) show that the sum of the three bounds is at most $`e^{-q}`$ for large $m$. This comparison is after accounting for the very small chance of keeping each match.

Join two different kept matches by an edge if their white sets agree or either cross entry is in (3). Let $Z$ count kept matches and $Y$ count their ordered adjacent pairs plus all their diagonal pairs. Then $`\mathbb E Z=p_0 M`$ and $`\mathbb E Y\le e^{-q}(p_0 M)^2`$. Some nonempty coloring has $`Z^2/Y\ge e^q`$, by $`(\mathbb E Z)^2\le\mathbb E Z^2`$. It contains an independent set of that size. Indeed keep each vertex preceding all its neighbors in a uniform random order and use Cauchy–Schwarz on the sum of reciprocals of one plus the degrees.

Retain $`\lfloor e^q\rfloor`$ of these matched pairs. Every off-diagonal cross pair belongs to $D$ and has $`R_{AX}\le w e^{-m}`$. Thus $`|P_{AX}|\le2qw e^{-m}`$ there. The diagonal has absolute value one, so each row is strictly diagonally dominant. This submatrix is nonsingular by looking at a largest absolute coordinate of any putative null vector. This proves the rank lemma.


## Actual lists and their packed readings

Take $`m=\lfloor r^{1/3}\rfloor`$. The $`qN`$ labels fit into $r$ of the $`k=3r`$ positions. Identify each $X$ with the [mode 01 word](../../../../../objective-mixtures/MODEL.md) selecting its union. Use $`F_X`$ for the linear loss on pair arrays, and $`\mu`$ for mass. Put $`g(j)=(j-1)(j-2)/2`$.

**Marked list.** For each $X$ take all masks of size $r$ meeting $X$ once or twice, with family size $`L_X`$. Choose a mask $C$ of size $r$ missing $X$. Write $`e_I`$ for a mask's pair indicator and set

```math
    Z_X=2^{2k}\!\sum_{I:|I\cap X|\in\{1,2\}}e_I-e_C,\qquad
    F_X(Z_X)/\mu(Z_X)=-1/(2^{2k}L_X-1).
```

Every pair is contained in some positive mask, so all coordinates are positive. For a different selection $U$ in mode $01$, some positive mask gives strict loss. If $`U\subsetneq X`$, use one label of $`X\setminus U`$ and fill outside $X$. If $U$ contains an outside label and $`|U|\ge3`$, choose three of its labels including one outside, and add one from $X$ if none was selected. Complete outside $X$. If $`|U|\le2`$ avoid $U$ entirely, meeting $X$ once. These choices have room for large $r$ since $`|X|=qm=o(r)`$. The loss on the subtracted mask is at most $`r^2`$. All other modes have nonnegative readings since they use only singleton and pair sums with nonnegative signs. Thus only $X$ fails, up to unused word bits.

Each $`Z_X`$ is actually a **facet normal** of the specified $H$. The integer linear forms equating its coordinate ratios have one-norm at most $`2^{3k+1}`$, below the [protected threshold](wires.md#actual-coordinates) $`H_0`$. On the normal cone of the face exposed by $`Z_X`$ these forms vanish. Indeed they have a consistent weak sign on each containing vertex cone and vanish at a relative interior point of the face's normal cone. That cone therefore has dimension one. The full-dimensional coordinate summand now gives the assertion. The same equalities force every positive-scale nonzero successful packed prefix there to be proportional to $`Z_X`$, with positive factor by coordinate signs.

**Winner list.** For each $A$ take the equally weighted law on $q$ masks, the $`i`$-th consisting of $`A_i`$ and the same $`r-m`$ fillers outside all blocks. Write $`Y_A`$ for its pair array. Choose a winning vertex $`z_A`$ at this direction that wins on an open set of genuine prices. Existence follows by approaching the price by generic interior prices, using full span of mask arrays and the finiteness of the vertices. The readings are

```math
                  F_X(Y_A)=\frac1q\sum_i g(|A_i\cap X_i|),
\qquad F_X(Y_A)=0\ \text{on }G,\quad F_X(Y_A)\ge1/q\ \text{on }D .
```

Here the selected vertices are distinct. If two arrays differ in a coordinate, a rational value strictly between those entries at denominator $`2q`$ separates the prices by comparing that coordinate with the corresponding multiple of mass. This short form has consistent weak sign throughout any one vertex cone. The arrays are distinct because inclusion of a block label is recorded by its pair with a filler.

Even at **any** strict genuine exposure of $`z_A`$, on every successful nonzero prefix, its array $Y$ after division by its own mass satisfies

```math
                   |Y_{ij}-(Y_A)_{ij}|\le 2^{-2k}.
```

Compare each coordinate with multiples of mass by $`(Y_A)_{ij}\pm2^{-2k}`$. The two forms are strict at $`Y_A`$, so weak signs hold throughout the vertex cone. These inequalities persist on each initial reading by [the initial block property](wires.md#from-bits-to-an-increasing-circuit), including when an exposure is on an equality. After clearing denominators the one-norm is $`O(k^2 q 2^{2k})\le H_0`$. Nonzero genuine arrays have positive mass. Thus the word reading changes by at most $`O(k^2 2^{-2k})`$. The normalized loss stays nonnegative.

**Application.** Transpose the physical supports so winners index the rows. Let $`L_{AX}`$ denote the normalized winner reading minus the normalized marked reading at word $X$. Even if the successful readings are chosen separately per pair, we have

```math
                  0\lt L_{AX}\le e^{-m}\ \text{on }G,\qquad
                  L_{AX}\ge1/(2q)\ \text{on }D .
```

Suppose the total signed decrease is $`R_{AX}=P_{AX} L_{AX}=1+E_{AX}`$ with $`E\ge0`$. The rank lemma gives (1) since $`\mathrm{rank}_+(R)\le1+\mathrm{rank}_+(E)`$. In particular for **every** low-cost decrease on the actual supports, its total signed payment divided entrywise by this loss difference must have high ordinary rank. The high-rank quotient is only forced as an observable. The definition of [the paid cone](../tp-price-shrink/supports.md#price-at-a-prescribed-lift) charges the signed ranks on old slots, and does not generally charge this quotient.

There is one concrete way the cost is automatic. For the original normalized directions, suppose the signed slots are grouped by pair coordinate and each group's sum is required to be that coordinate's difference times its word coefficient times the common multiplier. Take a pair of common fillers. Its winner coordinate is always one. Its normalized marked coordinate is strictly below one since many positive masks miss it. Its loss coefficient is $`1/\binom r2`$ because the word selects neither label. The group sum is therefore $P$ scaled by nonzero column factors. Subadditivity of rank charges all of $`\mathrm{rank}(P)`$ in the signed slots. Further splitting these groups, including into differing digit positions, does not help if the same group identities hold. General changes have no such requirement.

## Physical responses with a common divisor

On **any** proposed joint factorization in the original model, choose one maximizing vertex $`z_A'`$ at each of the actual laws $`Y_A`$. Use any nonnegative row factors $`u_i(A)`$ and let $`f_i(z_A',X)`$ be their corresponding column factors. Their products sum to $`F_X(Y_A)`$. Suppose $`P_{AX}\gt0`$ and multiply all these column tables by $P$ entrywise. Then

```math
     \mathrm{rank}(P)
       +\sum_i\mathrm{rank}_+\big((P_{AX}f_i(z_A',X))_{A,X}\big)
                       \ge\exp(\Omega(r^{1/3})).                      \qquad (8)
```

Indeed the sum after scaling each table by the row weights is $`R=P F_X(Y_A)`$ entrywise. It vanishes throughout $G$. To apply the proof allow $`R=0`$ on $G$ in (2), requiring $`|P|\gt0`$ there. Every step above is unchanged. This gives (8) even when the common divisor depends arbitrarily on **both** indices. It covers the original lift slacks at word translations by the same multiplication as in [the response identity](responses.md#what-the-original-lifted-translations-must-do), using the full lift instead of the anchored face. Using $`P=1`$ gives the usual demand on nonnegative rank, which also follows directly by restriction to pure laws. On the multiple-mask example the new assertion permits arbitrary low ordinary rank of the common divisor, including signed decompositions.

The cost (8) is extra. In the physical problem a column factor may be an arbitrary function of the vertex and word together. No inference from (8) to a bound on the number of such factors has been established. The only external inequality used in the rank lemma is the cited rectangle estimate. The scaling and coloring argument is an author derivation with priority open.
