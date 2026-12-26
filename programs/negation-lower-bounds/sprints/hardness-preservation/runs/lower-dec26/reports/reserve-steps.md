# A linear span for seed scores with short certificates and free counts

**Supervisor · [family](../../../../../OBLIGATIONS.md) · candidate.** The [one-reserve proof](partition-exchange.md) loses a logarithmic factor in its score estimate. Here a single random order supplies successive reserves. A swap can leave a word winning. In this case we keep the swap and never use the removed seed point again. This costs at most $k$ steps over the **whole** order. The resulting span has the order of the full weight rank when each certificate sees counts on $O(k)$ cells.

## Statement

Use the [fixed seed and parameters](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md). Write $`L=\log_2 n`$, $`\ell=\log_2 L`$, $m$ the least prime at least $`L^2\ell^3`$, $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log_2 m)`$ with $`m^c\le 2^{k/2}`$. A witness consists of the values at $`1,\ldots,k`$ of a polynomial of degree less than $c$ over the field of order $m$, with at least $`\lceil k/2\rceil`$ distinct values. For a set $X$ of one positions let $`h(X)=1`$ if it contains a witness.

Take a nondecreasing integer score $s$ with minimum zero and span $v$. Require strict increase across every edge where $h$ changes. Fix $`A\ge1`$. Before seeing the input, list up to $`n^A`$ signed CNFs with at most $`n^A`$ clauses in total, and up to $`n^A`$ partitions of the positions into at most $b$ cells each. The following condition is only imposed at winners $X$ of weights between $`m/32`$ and $`m/16`$.

* At each such $X$, some one listed partition and the answers to at most $u$ listed CNFs guarantee $`s(Y)\ge s(X)`$ for **every** $Y$ agreeing with $X$ on those answers and on the number of ones in each cell. This includes losing $Y$. The choice can depend arbitrarily on $X$.

There exist $`\beta,\kappa\gt0`$ depending on $A$ such that, eventually,

```math
1\le b\le\beta m/L,\qquad u\le\kappa k/L
\quad\Longrightarrow\quad
v=\Omega_A\!\left(\frac{mk}{k+b}\right). \qquad (1)
```

Thus for $`b=O(k)`$ the span is linear or larger. Total weight as score attains span $m$ with a single cell and no queries. In [the odd comparison problem](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/boundary.md#necessity), $`s=r_0+h`$ has span one greater than rank width for a nondecreasing normalized rank $`r_0`$. Its positive cuts are $`[2r_0+h\ge 2i+1]=[s\ge i+1]`$. It suffices that just the highest true cut at each indicated winner admit the stated certificate. There is no requirement on even comparisons.

## One sample for all blocks

Put $`t=\lceil4(A+1)L\rceil`$, $`r=\lfloor\epsilon m/L\rfloor`$ with $`\epsilon\gt0`$ sufficiently small in terms of $A$. We have $`k=o(r)`$ and $`L=o(c)`$. Take a polynomial with uniform independent coefficients and let $S$ be its image on the $k$ indices, without conditioning. Order the complement of $S$ by a uniform random permutation. Take its first $`f=\lceil m/32\rceil`$ positions as $B$, then consecutive disjoint blocks $`R_1,\ldots,R_J`$ of size $r$, with

```math
J=\left\lfloor\frac{\lfloor m/16\rfloor-f-k}{r}\right\rfloor
=\Theta_A(L),\qquad
B_i=B\cup\bigcup_{j\lt i} R_j,\qquad P=B_{J+1}.
```

Every word between $B$ and $`P\cup S`$ is in the specified weight range. With probability tending to one all the properties below hold at once.

**Supply of seed positions.** The expected number of equal pairs of evaluations is $`\binom{k}{2}/m=O(1)`$, so $S$ is eligible with high probability. Conditional on $S$, a specified set of $j$ positions is contained in $P$ with probability at most $`(|P|/(m-k))^j\le8^{-j}`$. If a witness has at most $`k/16`$ points outside $P$, deleting $`\lfloor k/16\rfloor`$ of its positions leaves at least $`7k/16`$ inside $P$. This costs at most

```math
2^{k/2}\binom{k}{\lfloor k/16\rfloor}8^{-7k/16}=o(1)
```

over all witnesses. Hence every winner contained in $`P\cup S`$ uses more than $`k/16`$ points of $S$.

**Short decision paths.** For block $i$ leave $`\Lambda_i=S\cup R_i`$ live and set the exterior ones to $`B_i`$. Given $`S,R_i`$, this exterior is uniform of size $`f+(i-1)r`$ on the complement of $`\Lambda_i`$, by symmetry of the ordering. Any $`j\le c`$ specified positions lie in $S$ with probability at most $`(k/m)^j`$ by assigning evaluation indices and using interpolation. Conditional on $S$, inclusion of any $a$ specified positions in $`R_i`$ costs at most $`(r/(m-k))^a`$. Splitting between the two sets gives a live inclusion bound $`q^j`$ with

```math
q=k/m+r/(m-k)\le 2\epsilon/L .
```

Use [the fixed exterior estimate (1)–(4)](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md) with both sign cutoffs $`512t`$, marked live cutoff and depth threshold both $t$, and $`2t\le c`$. For all possible live sizes the exterior bias lies in $`[1/64,1/8]`$. Choose $`\epsilon`$ so that $Q$ there is at most $`1/2`$. The probability some CNF in some block lacks a decision tree of depth below $t$ is at most

```math
J(m+1)^2 n^A\left((1024 e q)^t+2e^{-7t}+2^{1-t}\right)=o(1).
```

We only use marginal experiments, never a live inclusion bound conditional on earlier exchanges. The trees work on every completion.

**Many available replacements.** Put $`\tau=2^{-14}`$ and $`\theta=2^{-12}`$. Refine each cell deterministically into pieces of size at most $`\lfloor\tau m/k\rfloor`$. The number of pieces is at most $`B_*=b+\lceil2k/\tau\rceil`$. Put

```math
D=\left\lfloor\frac{\theta r}{16 B_*}\right\rfloor,\qquad
T=\lfloor kD/256\rfloor .
```

Choose $`\beta`$ so that eventually $`B_*\le\theta r/32768`$, hence $`D\ge1024`$ and $`T\le r`$. We need that for each block, partition and $`H\subseteq S`$ of size greater than $`3k/64`$, the pieces meeting $H$ contain at least $`kD/64-k`$ points of $`R_i`$ in total.

For a **single** block couple its marginal with an independent uniform $r$-set $R'$ of all $m$ positions. Discard its points in $S$ and refill uniformly without replacement outside $S$ and the retained points. Conditional on $S$ this gives the required uniform $`R_i`$ by symmetry. At most $k$ points were discarded. Apply [the piece estimates](partition-exchange.md#making-the-exchange-available-for-every-partition) to $R'$.

* For one partition the union of pieces with fewer than $D$ hits from $R'$ has mass below $`\theta`$ except with probability at most $`2^{B_*}\exp(-\theta r/8)`$. Given such an $R'$, the chance of at least $`k/128`$ evaluations in that union is at most $`(256\theta)^c`$ by counting $c$-subsets of indices.
* The chance of $`\lceil k/256\rceil`$ disjoint pairs of indices with their values in a common piece per pair is at most $`(512\tau)^{\lfloor c/2\rfloor}`$, by the same disjoint pair count. All three bounds sum to $`o(1)`$ even after multiplication by $`Jn^A`$.

Represent each point of $H$ by one evaluation. More than $`5k/128`$ representatives remain after the light pieces are dropped. They occupy at least $`k/64`$ other pieces, since pairing within each piece leaves at most one unpaired there. Thus these pieces contain at least $`kD/64`$ points of $R'$ before refilling. The asserted bound concerns only $`S,R_i`$, so a union bound suffices. No joint construction of independent auxiliary sets for all blocks is needed.

## Spend a seed point or increase the score

Fix such a sample. Start at the winner $`B\cup S`$. Start block $i$ with $`B_i\cup K`$, where $`K\subseteq S`$ consists of the seed positions still present. During the block the current winner has the form

```math
X=B_i\cup K\cup U,\qquad U\subseteq R_i,\qquad |U|=j\lt T.
```

Follow the decision paths for the answers chosen by its certificate. Their union queries at most $`ut\le k/128`$ positions for sufficiently small $`\kappa`$. The unqueried part of $K$ has size greater than $`3k/64`$. In the chosen partition the pieces it meets supply at least $`kD/64-k\gt T+k/128`$ reserve positions. So some unqueried $`z\in K`$ shares a piece with an unqueried $`w\in R_i\setminus U`$. Swap $z$ for $w$ to get $Y$. Counts and all queried bits persist, hence $`s(Y)\ge s(X)`$.

* If $Y$ wins, keep it. Remove $z$ permanently from $K$.
* If $Y$ loses, restore $z$. This crosses a boundary edge, so $`s(Y\cup\{z\})\gt s(Y)`$.

Both choices preserve a winner and add exactly one fresh reserve position. After $T$ such steps fill the rest of $`R_i`$. This cannot lower the score, reintroduce a retired point or destroy a win. It gives precisely the fixed exterior for block $`i+1`$.

There are at most $k$ retirements. Consequently $`v\ge JT-k`$. Here $`J=\Theta_A(m/r)`$, $`T=\Theta(kr/(k+b))`$ and $`JT/k\to\infty`$ uniformly in the allowed range. This proves (1).

## Scope and verification

A passing term with any count test and at most $u$ requirements, each an OR from the signed CNF list, gives such a certificate by choosing one answer per requirement. Terms, choices and partitions may change at every step. Many requirements, unrestricted shared comparisons and arbitrary overlapping linear measurements remain open. This gives no change in the full K3 or native HALF-CLIQUE negation bounds.

[Lean with Std](ReserveSteps.lean) checks the cumulative inequality from the stated step alternatives at trust zero with warnings fatal, using only `propext` and `Quot.sound`. The sample, switching, coverage and existence of exchanges remain hand arguments pending review. Run `python3 -B reserve_steps.py` in this directory. [Exact finite controls](reserve_steps.py) cover 219 refill laws, 1,710 conditional exterior laws for two blocks, and 4,096 histories with two permanent retirements and three fills. These checks do not establish the asymptotic estimates.
