# Private deletions for independently ordered slots

Use the [fixed polynomial image seed](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/result.md#exact-model-and-conclusion) $h$ at ambient length $n$. Fix $`t\ge1`$, $`\sigma\gt0`$ and a polynomial size bound. Each observer $`j\in[t]`$ supplies at most $`m-\sigma k`$ Boolean slots. It returns one bit $`F_j`$ by **any increasing readout** of its slots. For each slot separately assume some ordering of the $m$ positions such that

```math
\big(\forall d,\ |A_d\cap E|\le |A_d\cap H|\big)
\ \Longrightarrow\ f(E)\le f(H), \qquad (9)
```

where $`A_d`$ is the prefix of length $d$ in that order. This includes inclusion monotonicity. In decreasing order of nonnegative weights, ties broken arbitrarily, put $`a_{m+1}=0`$. Then

```math
\sum_{i=1}^m a_i [i\in E]
=\sum_{d=1}^m (a_d-a_{d+1})|A_d\cap E|. \qquad (10)
```

Here indices denote ranks. Thus any nonnegative weighted threshold satisfies (9), including ties at the threshold and zero weights. No discretization or common order is needed.

**Comparison.** For any positive binary circuit $g$ within the size bound in $n$ satisfying $`g\le h`$, there exist, at every sufficiently large length, words

```math
h(P)=1,\qquad h(N)=0,\qquad
g(P)=g(N)=0,\qquad F_j(P)\le F_j(N)\quad(j\in[t]). \qquad (11)
```

There is no size charge on the readouts or slots for this comparison. We will find a polynomial image for $P$. Only the auxiliary circuit needs a polynomial size bound.

## Which positions can be deleted

Use the [prefix conventions and estimates (1)–(8)](prefixes.md) with $u$ sufficiently small for both the [background construction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background) and the [control estimate (13)](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md#one-outcome-with-all-the-comparisons). Fix an integer $`T_0`$ large enough for (1)–(8), for $`\alpha T_0\ge2`$, and for $`\sum_{d\ge T_0} e^{-ud/32}\le1/2`$. For $`T\ge T_0`$ say a slot is protected at $T$ if both conditions hold in its own order, with $p$ its first point.

* On **every** set sparse from $T$, a one requires $p$.
* On **every** set dense from $T$, presence of $p$ gives a one.

These are deterministic tests on the slot, without sampling. Increasing $T$ weakens the requirements on sets, so can only remove protection. Let $`q_j(T)`$ count the positions other than the first points of protected slots for observer $j$. Counting distinct first points shows

```math
q_j(T)\ge\sigma k,\qquad
\#\{\text{slots unprotected at }T\}\le q_j(T)-\sigma k. \qquad (12)
```

To prove the assertion suppose it fails along an infinite sequence of lengths. Successively pass to a subsequence for each of the fixed number of observers. There are just two cases.

1. Some fixed $`T_j\ge T_0`$ has $`q_j(T_j)\ge\delta_j m`$ along a subsequence for a constant $`\delta_j\gt0`$. Keep that subsequence and handle **all** slots of this observer by local tests and list sampling.
2. For **every fixed** $`T\ge T_0`$ we have $`q_j(T)=o(m)`$. Set $`T_j=T_0`$ and handle only slots unprotected at $`T_0`$ by local tests and list sampling. Reserve the others for (8).

Earlier case decisions persist on further subsequences. In each case write $`q_j=q_j(T_j)`$. There are at most $`C_j q_j`$ slots to handle locally for some constant $`C_j\ge1`$. The $`q_j`$ positions from (12) are the candidates for deletion, so **no** protected first point at $`T_j`$ is a candidate.

## Increasing tests of the background

Work at sufficiently large lengths so $`D\ge T_j`$. For each locally handled slot impose the following tests on candidate $x$ using its rank $r$ in the slot. Only ranks at most $D$ are tested.

* For $`2\le r\le D`$ require at least one background hit among the $`r-1`$ preceding positions.
* For $`r=1`$ we have $`x=p`$ and an unprotected slot. If some set sparse from $`T_j`$ passes the slot without $p$, require **all** ranks $`2,\ldots,T_j-1`$ in the background. Also require at least $`\beta d`$ hits excluding $p$ in every prefix of length $`T_j\le d\le D`$.
* In the other case with $`r=1`$, impose no test. Here some set dense from $`T_j`$ containing $p$ fails the slot.

The first test has probability $`1-(1-u)^{r-1}`$. In the second test, each density failure has probability at most $`e^{-ud/32}`$ from the binomial law on $`d-1`$ points. The joint density event has probability at least $`1/2`$. All tests are increasing in the background, so even the second test has probability at least $`u^{T_j-2}/2`$. We use positive association under the product law, obtained by conditioning on the final bit and inducting as in [the short OR estimate](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md#select-a-short-list-from-each-vector).

Give each candidate the sum of $`1/r^2`$ over locally handled slots where its rank is at most $D$. The total charge is at most $`2 C_j q_j`$. Thus at least $`q_j/2`$ candidates have charge at most $`4C_j`$. Call these eligible and let $`J_x`$ be the conjunction of their tests for this observer. Each such conjunction reads at most $`4C_j D^3`$ positions, excluding $x$, since every contributing slot costs at least $`1/D^2`$. The negative logarithm of each test probability is at most $`M_j/r^2`$ for a fixed $`M_j`$, since

```math
\sup_{r\ge2} -r^2\ln(1-(1-u)^{r-1})\lt\infty .
```

Positive association gives a uniform lower bound $`v=\min_j\exp(-4C_j M_j)\gt0`$ for each $`J_x`$.

Independently of the row experiment, draw disjoint lists $`H_j`$ of length $`h_0=\lfloor\sigma k/(4t)\rfloor`$ successively, each point uniform among the remaining eligible positions for that observer. Each draw has at least $`q_j/4`$ choices. In particular

```math
\Pr[x\in H_j]\le 4h_0/q_j. \qquad (13)
```

For any fixed realization, the passing fraction in each list has mean at least $v$, hence probability at least $`v/2`$ of being at least $`v/2`$. Those events too are increasing, so they hold together with probability at least $`(v/2)^t`$.

## Choose private points with one map

Fix any required number $a$ of rows. Fix $L$ sufficiently large depending on the embedding parameters and $a$. Independently of the product background $R$, sample the images $`Y_i`$ of $L$ independent uniform polynomials of degree below $c$. Put $`U=\bigcup_iY_i`$. Use the [joint minimization](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/rows.md#one-common-minimization) with the [background](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background). With probability $`1-o(1)`$ it gives $`R\subseteq X\subseteq R\cup U`$, witnesses $`W_i\subseteq X`$ of size at most $k$ and disjoint private sets $`K_i\subseteq(Y_i\cap W_i)\setminus R`$ of size at least $`k/3`$. Each witness avoids the other private sets. In the interval formed by varying just these sets from $X$, the seed accepts exactly when at least one entire private set is present. Resolve all minimizations and witness choices using the original background and images alone, using empty sets on failure for the probability estimates.

Apply one independent uniform invertible affine map to all sets as in [the embedding, (5)–(7)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md). The lists have length $`\Theta(k)`$, the tests read only polylogarithmically many other bits, and the passing fraction hypothesis was checked above. The embedding works for every large subset of each successful row. With probability at least a constant $`\kappa\gt0`$ there are $a$ rows each with

```math
x_{ij}\in K'_i\cap H_j,\qquad J_{x_{ij}}(R')=1\quad\text{for each }j. \qquad (14)
```

This holds uniformly over the independent lists. Postcomposition preserves the seed. The control estimate [at (13)](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md#one-outcome-with-all-the-comparisons) applies unchanged, using the [fixed union transfer](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md) conditional on $`R'`$. The relabelled images and background have their original joint law, $`\log n=o(c)`$ and $`c\log m=O(k)`$. Thus with $`s=\lceil k/2\rceil`$,

```math
\Pr[g(R'\cup U')=1]\le m^c(2u)^s+O(m^{-2})=o(1). \qquad (15)
```

## No slot falls on its assigned comparison

The following bounds are unconditional, **before conditioning on (14)**. Outside events of probability $`o(1)`$ every $`W'_i`$ is sparse and $`R'`$ dense from $D$ for every slot, by (1) and the product bound. Thus ranks past $D$ cannot lose a comparison, even without a test.

For a local slot and row, the chance of at least two points of $`W'_i`$ among the first $D$ positions is at most $`\binom D2 k(k-1)/(m(m-1))=O(D^2/k^2)`$, by conditioning on all sets before relabelling. Independently, the chance that any of the first $D$ belongs to $`H_j`$ is at most $`4Dh_0/q_j`$ by (13). Over these local slots and rows the chance of any such pair and list meeting together is at most

```math
\sum_j L C_j q_j\cdot O(D^2/k^2)\cdot 4Dh_0/q_j
=O(D^3/k)=o(1). \qquad (16)
```

Now take $`x=x_{ij}`$ from (14). Compare

```math
E=W'_i,\qquad H=R'\cup(W'_i\setminus\{x\}). \qquad (17)
```

In a local slot with $`r(x)\le D`$, the only point of $E$ in the first $D$ is $x$. If $`r(x)\ge2`$, the earlier background hit therefore compensates for $x$ in every affected prefix. If $`x=p`$, use the two cases of the test.

* In the tested case choose the passing sparse set without $p$. Below $`T_j`$, $H$ contains every possible position of that set in the prefix. From $`T_j`$ through $D$ the density test suffices, and thereafter density of $`R'`$ suffices. Thus $H$ passes by (9).
* In the untested case choose the failing dense set with $p$. This set matches or exceeds the counts of $E$ through $D$ because $E$ has only its first point there. Beyond $D$, density dominates sparsity. Thus $E$ fails by (9).

It remains to justify the reserved slots in case 2. None has $`x=p`$. For any **fixed** $`T\ge T_0`$, those which are no longer protected at $T$ number at most $`q_j(T)=o(m)`$. Apply (8) to these with cutoff $`T_0`$, giving error $`o(1)`$. The remaining slots satisfy (8) with cutoff $T$ and $`M\le m`$. Thus the limsup of the probability of any reserved fall, summed over our fixed rows and observers, is at most

```math
O_{u,t,L}\left(1/T+\sum_{d\ge T} d e^{-ud/32}\right). \qquad (18)
```

The event of a reserved fall was defined using $`T_0`$. The lists, $L$ and $`\kappa`$ were fixed without reference to $T$. Sending $T$ to infinity now gives probability $`o(1)`$. In particular this argument requires no quantitative comparison between (18) and the embedding probability for tests at a growing cutoff.

## One losing word

The positive chance in (14) survives (15), (16), the prefix exceptions and (18). We have proved that for **every** selected row and observer the entire vector of that observer at $E$ is at most its vector at $H$ in (17). The deletion may differ by observer. Disable unselected rows and delete $`x_{i,f(i)}`$ on each retained row of $`X'`$ for any assignment $`f:[a]\to[t]`$. Each resulting word $`N_f`$ loses and contains $H$ for every row assigned to $j$ in (17), since no other private set meets its witness. All these words and witnesses have $`g=0`$ by (15) and monotonicity.

Take $`a=(t-1)2^t+1`$. Color each witness by its entire Boolean answer vector. Pick $t$ witnesses of one color, assigning one to each observer. Fill the remaining assignments arbitrarily. By [the common color argument, (1)–(4)](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md), any of these same-color witnesses and this one $`N_f`$ give (11), a contradiction on the chosen subsequence. This last step uses increasing readouts. It gives an order of **answers** on the common pair and need not give an order of all their data there.
