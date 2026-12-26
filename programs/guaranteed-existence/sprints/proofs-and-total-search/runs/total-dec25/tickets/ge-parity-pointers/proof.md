# Directed edges with separate budgets for the two pointers

**Decision.** The number of additional block rows per pointer is linear in the number of sites, even with arbitrarily many labels. The $`t-1`$ lower bound for reading an imbalance does **not** carry over unchanged. For the least possible worst-case pointer budget $`q_*(t)`$ in the model below,

```math
\max\!\left\{1,\left\lceil\frac{t-5}{4}\right\rceil\right\}
\ \le\ q_*(t)\ \le\ \left\lceil\frac t2\right\rceil
\qquad(t\ge2).
```

The upper bound uses exponentially many labels. Already with zero additional rows, checking agreement on one edge can cost all $t$ rows from one end. The lower bound works by testing the two ends together.

## Input and observations

Use the [normal relation and fixed tags](../ge-parity/proof.md) at `33aba738ae8456e3ed9201c0da2484d273d98b7f`. On $t$ sites take arbitrary two-bit targets $`b_i`$ and two-by-three binary blocks $`B_{ij}`$ with $`B_{ii}=0`$. There are $`N=tm`$ input bits, where $`m=2+6(t-1)`$. Each candidate $z$ has three bits at each site. Use binary arithmetic for the residual and the following exact test.

```math
r(z)=b+Bz,\qquad
V_z=[\forall i,\ (z_i\ne0)\Longleftrightarrow (r_i(z)=0)].
```

The number of valid tags is odd by the parent parity identity. That identity only supplies existence here.

Use $L$ fixed vertex labels, each carrying an arbitrary fixed tag, with repetitions allowed. There is a distinguished vertex $`*`$ with no predecessor, always a proper source. Its successor has the same budget as any other pointer. Each successor and predecessor separately gets the full $`2t`$-bit residual of **its own** tag and may adaptively probe at most $q$ block rows of $B$, each $`m-2`$ bits. A probe also determines that row's target using this residual. Each pointer names a vertex or null, using $`\lceil\log_2(L+1)\rceil`$ bits. Only mutual choices give edges. In- and out-degree are thus at most one. All proper sinks and all additional proper sources must return their own tag, valid on the original input, with no further access. Isolated and balanced vertices have no requirement. No error, randomness or other input-dependent values are allowed. Trees can be nonuniform, with unrestricted computation and no limit on finite $L$.

## Why one endpoint cannot do the consistency check cheaply

Take two extra labels $u,v$ with tags $w$ all zero and $z$ all $001$, respectively. Let $u$ name $v$ as successor exactly on $`V_w`$, and $v$ name $u$ as predecessor exactly on $`V_z`$. Leave both other pointers null. This disjoint component has one edge if both tests pass, otherwise none. When present its **extra source** and sink both decode correctly. It can be appended to any valid graph.

Fix all targets to $01$. The residual at $u$ is fixed and valid. For $t\ge2$ choose each row to map the tag $z$ to $01$ using a single off-diagonal block. Now $v$ is valid too. Zeroing any one row reverses that fact and leaves every other row and the entire observation at $u$ unchanged. Thus on the first input any exact tree for the actual imbalance at $u$ from its residual must probe every row. Both individual pointers use zero probes. This is a local obstruction to simulation. It does not by itself produce a distinguished source.

## Zero rows cannot suffice globally

Assume $t\ge2$ and $q=0$. Supply each label with the following fictitious residual at its tag. Write $`s_i=[z_i\ne0]`$. Set the first residual to zero exactly if $`s_2=1`$, the second residual to zero exactly if $`s_1=0`$, using $01$ for their nonzero values. Set remaining residuals to zero. Validity would imply both $`s_1=s_2`$ and $`s_2=1-s_1`$, so no tag is valid.

Nevertheless, at any three tags these observations are jointly realizable on **one real input**. In row $i$ the answer depends only on the punctured word $`z_{-i}`$. Repetitions agree. Up to three distinct points in a binary affine space are affinely independent, since two distinct nonzero difference vectors are independent. Thus the prescribed two-bit values extend to an affine function of the punctured word. Use its constant and coefficients in that row, independently for every row.

Compute the entire graph on fictitious answers. At any given vertex the two local choices and the reciprocal checks at their named neighbors see at most three tags, even with nulls, repeated tags or self-loops. Realize just those tags. Its two degrees and its validity test are unchanged on the realizing input. Hence the distinguished vertex is a proper source and every other vertex must be balanced. This is impossible in a finite graph. The realizing input can vary with the tested vertex. The argument does not assume a global fictitious input of the promised form.

For $t=1$ the source already sees the target, so it can point to one of two fixed answer labels according to whether the target is zero. Both point back as predecessor and have no successor. This gives $`q_*(1)=0`$.

## The signed transfer with two residuals

For each ordered pair let $`E_{uv}`$ be the indicator that both pointers agree on $`u\to v`$. For a label $v$ write $`w_v`$ for its tag. On every input,

```math
1=\sum_{v\ne *}V_{w_v}\sum_u (E_{uv}-E_{vu}).
```

Indeed every nonzero imbalance away from the distinguished source has a valid tag, including every extra source with negative sign. Balanced vertices contribute zero even if invalid. Multiplication by the **local** validity test happens before distributing the difference. This avoids treating an individual incident edge at a balanced vertex as a certificate of validity.

Each resulting occurrence uses the two tag residuals of one edge and at most $`2q`$ rows. Refine to fixed residuals and an exact transcript of the two trees, including the union of their observed rows. A nonempty piece with the local validity factor one is a cylinder in the following sense. It fixes $r(w),r(z)$ for the two tags, possibly equal, and the observed rows, with $`V_w=1`$. Here $w$ is the tag whose validity multiplies the edge. Every completion has the same transcript by determinism. No other observations are fixed.

## Two disjoint groups of rows

Assume $`t\ge4q+6`$. Partition the sites into $A,C$ with at least $`2q+3`$ sites each. In order $00,01,10,11$ use the parent's centered integer rows

```math
h_0=(-3,1,1,1),\qquad h_a=(1,-1,0,0)\ (a\ne0),\qquad
H_J(u)=\prod_{i\in J}h_{u_i}(r_i(u)).
```

Each row sums to zero and equals one on every permitted local value. Define an integer weight on inputs, with the last sum over **ordered** distinct tags,

```math
D=2-\sum_u\big(H_A(u)+H_C(u)\big)
       +\sum_{u\ne v}H_A(u)H_C(v).
```

Over uniform inputs each single product has mean zero, by averaging a target. The two groups use disjoint input rows including their targets, so every cross product also has mean zero. The total weight is $`2^{N+1}`$. The argument is an exact integer calculation.

Now condition on any consistent cylinder from the transfer. Its constraints factor by input row. Thus the two groups remain independent. Each group has at least three unobserved rows. For a third tag $`u\notin\{w,z\}`$ choose a site where $u$ differs from $w$ and one where it differs from $z$. In either group there is a free row $i$ avoiding both sites. The punctured input $`u_{-i}`$ then differs from **both** punctured observed tags. As in the three-point argument, the value of a uniform affine row there is uniform conditional on its values at the two observed tags, even if these coincide. Equal fiber sizes follow by translation in the space of affine maps. The contrast at this row averages to zero, independently of the remaining factors. Thus only $w,z$ survive in either group's conditional mean.

If $w=z$, the two single products at $w$ equal one and no ordered distinct pair survives. For distinct tags write $`a=H_A(z)`$ and $`c=H_C(z)`$. These are fixed, while both products at $w$ equal one. The conditional mean becomes

```math
2-(1+1+a+c)+(1\cdot c+a\cdot1)=0.
```

Thus every signed occurrence has zero weighted sum. Testing the identity gives a contradiction to the total weight. This proves $`t\le4q+5`$. The same calculation by clearing powers of two works in odd characteristic. The zero-row argument handles the small sizes for which this inequality alone gives no positive lower bound.

## A graph using half the rows per pointer

Let $`k=\lfloor t/2\rfloor`$ and split the input by whole rows including targets into a prefix $a$ of $`km`$ bits and suffix $c$ of $`(t-k)m`$ bits. Fix a table $`F(a,c)`$ selecting any valid tag for each full input, which exists by oddness. This is a nonuniform existence comparison. There is no efficiency claim for finding or storing that table.

Use one source, one middle vertex $`M_p`$ for every possible prefix $p$, and terminal vertices $`T_{p,z}`$ for each prefix and tag, carrying tag $z$. Give the source and middle vertices the all-zero tag. On input $(a,c)$ use these choices.

* The source names $`M_a`$. The predecessor of $`M_p`$ is the source if $p=a$, otherwise null.
* The successor of $`M_p`$ is $`T_{p,F(p,c)}`$. This pointer reads only the suffix rows, using $p$ from its own fixed label.
* The predecessor of $`T_{p,z}`$ is $`M_p`$ if $p=a$, otherwise null. This test reads the prefix rows and recovers their targets from the supplied residual at $z$. All terminal successors are null.

Only the two edges of $`*\to M_a\to T_{a,F(a,c)}`$ survive. In particular no middle vertex for a wrong prefix becomes an extra source. The terminal rejects the proposal from every wrong prefix. The other terminals are isolated. The sole output is valid. The graph uses

```math
L=1+2^{km}(1+8^t),\qquad q=\max\{k,t-k\}.
```

Two more labels suffice to include the earlier extra-source component without changing $q$. This upper bound is strictly below $`t-1`$ for $t\ge4$. Labels have $`O(t^2)`$ bits, and an explicit selection table takes $`3t\,2^N`$ bits. The construction prices the pointer observations with unrestricted graph size. It does not give a succinct reduction or a separation of ordinary search classes.
