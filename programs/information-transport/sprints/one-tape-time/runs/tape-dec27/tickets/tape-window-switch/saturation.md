# One short preparation can cover every reference

There is another implementation of the [group of scans](guard.md) for large caps. It allows references from **the whole supply at every cut**, under either rule separately. Its time is $`O(Ns(s+M))`$ with $`M=|Y|`$, $`s=1+\log_2 M+\log_2 N`$. Space and common preparation are still $O(s)$. Combined with the residue tests this yields

```math
O\big(Ns^2\min\{r^2,M\}\big).
```

Use a fixed branch on one prepared bit, for example choosing the residue method for $`r^2\le M`$ and this construction otherwise. The table remains independent of all parameters. At $`h=\lfloor\sqrt N\rfloor`$ the [lower tests](lower.md) match the dependence on $r$ up to polynomial factors in $s$ for machines using $O(s)$ physical cells, even without a common position schedule.

## What the tests have to distinguish

Use the same prefix modulus, padded blocks and $b$ as before. At batch $i$ let $`A_i`$ be the set of the $`2b`$-bit pairs on the supplied paths. It has at most $M$ members. These sets are defined by the input words and prefix residues, independently of the tests. We need, for each $i$ and **every** pair $`x\in\{0,1\}^{2b}`$, an output bucket that contains $x$ and misses $`A_i\setminus\{x\}`$. The tests need not separate every pair from every $M$-set simultaneously. The common preparation is allowed to depend on this one catalogue.

Put $`k=\lceil\log_2 M\rceil+6`$. A seed $z$ of $`2b+k-1`$ bits defines $k$ binary scalar products with successive windows of the seed,

```math
H_z(x)_j=\sum_{\ell=0}^{2b-1} x_\ell z_{j+\ell}\pmod 2,
\qquad 0\le j\lt k .
```

These are Toeplitz matrices after reversing the input coordinates. For distinct $x,y$ fix the last nonzero coordinate $t$ of their binary difference. In row order, $`z_{j+t}`$ is a fresh fair bit appearing with coefficient one in the output difference. All other contributing bits have lower indices. Thus for a uniform seed the collision probability is $`2^{-k}`$. For any fixed $`(i,x)`$ the fraction of bad seeds is at most $`M2^{-k}\le 1/64`$ by the union bound. Goodness means simultaneous avoidance of every distinct supplied pair at that layer.

## Correlate the seeds to save advice

Independent seeds for a linear number of trials could take quadratic space. Instead arrange the seeds as vertices of a bounded-degree graph. Pad by at most one bit, so the vertex is two strings of equal length $m$ and the vertex set is $`(\mathbb Z/2^m\mathbb Z)^2`$. Drop the extra bit before testing. Use the eight labeled moves

```math
(u,v)\mapsto(u\pm(2v+e),v)
\quad\text{or}\quad
(u,v)\mapsto(u,v\pm(2u+e)),\qquad e\in\{0,1\}.
```

The external ingredient is the Margulis–Gabber–Galil spectral bound for these exact generators, including multiplicities. See [Hoory, Linial and Wigderson, Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69) and the [Isabelle theory, definitions of the moves and lemma `mgg_numerical_radius`](https://isa-afp.org/browser_info/current/AFP/Expander_Graphs/Expander_Graphs_MGG.html). For the symmetric normalized transition matrix $P$ the upper eigenvalue on the complement of the constants is at most $`\lambda=5\sqrt{2}/8`$. We use this theorem by citation. It is unnecessary for the residue construction.

Here is the walk estimate. For a bad set $B$ of density $`\alpha\le1/64`$, let $D$ project onto its coordinates. For any real vector $w$ supported on $B$, the squared norm of its constant projection is at most $`\alpha\|w\|^2`$ by Cauchy–Schwarz. Thus $`w^TPw\le(\alpha+\lambda)\|w\|^2`$. Taking entrywise absolute values of $w$ also bounds the absolute quadratic form, since $P$ has nonnegative entries. Hence $`\|DPD\|\le\alpha+\lambda\lt15/16`$. For uniform initial vertex, the chance that all vertices through $t$ steps are bad is

```math
\frac{\mathbf 1_B^T (DPD)^t\mathbf 1_B}{|V|}
\le\alpha(15/16)^t ,
```

where $V$ denotes the vertex set. There are at most $`N2^{2b}`$ demands $`(i,x)`$. Take $`t=16(2b+p+1)`$ for $`p=\lceil\log_2(N+1)\rceil`$. Since $`(15/16)^{16}\lt1/2`$, the probability of failing any demand is less than one. Choose a single successful walk as part of the preparation. It has $`2m+3t=O(b)`$ bits. There is **no random step in execution** and no stored list of the $`A_i`$.

## Compute and measure on the tape

Keep the walk description read-only. Use the same walk afresh for every batch. The following extra operations fit on the constant number of tracks of the $b$-cell layout.

1. Copy the starting vertex to scratch. For each next vertex read the next three move bits using an index mark. An add or subtract with shift and low carry or borrow, dropping overflow, realizes a move in $O(b)$ steps. Traversals and direction choices are public and can be padded uniformly. The move list has $O(b)$ entries each of constant width.
2. Each of the $`t+1`$ seeds gives a $k$-bit output in $`O(b^2)`$ steps. For example, copy the seed to a shift register in a fixed number of tracks. With $x$ laid out as two $b$-digit tracks, align the first $`2b`$ seed digits with them. Compute a parity by one sweep. Write it at a flagged output position. Shift the register by one, advancing the output flag, and repeat for all $k$ rows. A shift through several adjacent length-$b$ tracks takes a constant number of sweeps, ferrying each track boundary bit in control. Even copying the initial vertex into this layout one digit per sweep costs only $`O(b^2)`$ per seed. The shifts here are temporary and do not alter the current walk vertex.
3. Enumerate **every** $k$-bit bucket value. Use $`[H_z(x)=v]`$ as the flag of bucket $v$. Generate and measure in groups of $b$ as in [the residue implementation](guard.md). Equality, increment and placement of one flag take $O(b)$ steps. There are $`2^k=O(M)`$ values, so generating and measuring the groups takes $`O(b^2+bM)`$ steps per seed. Endpoints, counters, marks, overflow and unused slots are handled by fixed sweeps. In particular the algorithm never jumps to the matching bucket.

The binary simulation preserves every measured triple and every marked flag. The schedule is common on all inputs. Time over the batches, including digitwise updates, is

```math
O\left(\left\lceil\frac{N}{b}\right\rceil
 (t+1)(b^2+bM)\right)=O(Nb(b+M)).
```

If the assembled pair is absent from $`A_i`$, take a good vertex for this demand and the value it assigns to that pair. Its flag differs from **every** supplied path. The control argument or the cell argument forces a supplied witness, contradicting absence. The same reasoning works for any subsupply, since we included demands even for pairs in $`A_i`$ against all *other* supplied pairs. Prefix induction and exact iteration are unchanged.

This preparation never encodes which buckets are allowed. The machine still accepts all words. The cost grows with $M$ even when the prefix residues alone have a short description. The construction therefore coexists with the exponential obstruction for a fresh reference at every cut.
