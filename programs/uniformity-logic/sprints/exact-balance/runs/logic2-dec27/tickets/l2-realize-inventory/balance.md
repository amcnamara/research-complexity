# Equal inventories under conditioning

Here is a finite counting lemma for the [named-ball question](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md). It uses **one** family of hidden variables shared by the copies. Taking independent copies with the correct expectations need not preserve the counts after revealing a single outcome.

## Premises

A bit set $E$ has consistent probability laws on every subset of size at most $L$. Write $C$ for a linear subspace of the full bit space over the field of two elements. Assume that for every $`F\subseteq E`$ of size at most $L$ the support is a nonempty coset $`P_F`$ of the restriction $`C|_F`$. For the application these are the uniform laws from the moving parity defect. They do not have a common legal extension.

A site is one candidate time interval, called a slot below. There are $m$ slots. We can choose **any nonempty subset** of them to activate. At each activated slot $i$ we can replace the shared bits $x$ by $`x+g_i`$ for some fixed $`g_i\in C`$. The number $n$ of outputs, their names and the finite set of unlabelled types stay fixed. Assume the following properties.

1. At each active slot there is a disjoint block of output names. For a name $v$ in that block, its complete output is a fixed function of $`(x+g_i)|_{F_v}`$ with $`|F_v|\le B`$. Include any padding used to ensure legality in $`F_v`$. Its **unshifted** function, associated type map and set $`F_v`$ can depend on the absolute slot, but must be fixed independently of the other activations. The other outputs are deterministic after choosing the schedule. Those constants can depend on the whole activation pattern.
2. Use the bit law on the union of the observed dependence sets, then apply the indicated functions together. Assume that this produces the required local support on all observations, apart from the inventory condition to be proved. In particular repeated observations in different slots use the same underlying bits. Require $`Bk\le L`$ for level $k$.

A fixed finite type means a function of the complete observed value. In the application the value contains actual graph names and the type forgets the names. The set of possible types is independent of $n$.

**Claim.** For fixed $B$ and fixed type alphabet there is a choice of activations and shifts giving one nonnegative integer inventory $`(h_T)`$ of total $n$ with
```math
\sum_v \Pr[T_v=T\mid A]=h_T
```
for every event $A$ of positive mass on at most $`k-1`$ complete outputs, including the certain event. It suffices that $`m\le n`$ and
```math
m\ \ge\ C_0 (1+|E|)^{3B}\log^2(2n)
```
for a large enough constant depending on those fixed parameters. As usual $`k\ge1`$. The group balancing and the slot choice use existence arguments only.

## Few shifts suffice

Take all subsets $F$ of size at most $B$ and write $p$ for their number. Choose $t$ independent uniform elements of $C$ with $t$ least such that $`2^t\gt 2^B p`$. On any fixed restriction, failure to span its image is witnessed by some nonzero linear functional of that image vanishing on all $t$ restrictions. Each has probability $`2^{-t}`$ and there are fewer than $`2^B`$ such functionals per restriction. Thus some choice spans on **all** restrictions at once. Its span $G$ has size

```math
q\le 2^t\le 2^{B+1}p,\qquad G|_F=C|_F.
```

There is no need to span on the set used for conditioning. Only the dependence set of an individual output is translated at a time in the count. In particular the number of shifts is independent of $k$ for a fixed source and observation map.

## Disjoint groups of slots with equal sums

For each proposed slot form a vector with the following integer entries, computed for its active block **before** translating.

```math
w_i(F,z,T)=
\#\{v\text{ in block }i:F_v=F,\ \text{type at local pattern }z\text{ is }T\},
\quad z\in P_F .
```

All entries are bounded by $n$. One can include all binary patterns by arbitrary completion on impossible inputs, or restrict to the indicated cosets. The dimension $D$ is at most the number of types times $`2^Bp`$. Geometry, boundary effects, routing and the multiplicities of positions determining the same type are all included. Equalizing the number of simulated letters alone would not establish equality of these vectors.

Select disjoint nonempty slot sets $`I_g`$, one for each $`g\in G`$, with a common vector sum $w$. For $`q=1`$ just take a single slot. For $`q\ge2`$ put

```math
r=\lceil 2D\log_2(2n)\rceil,\qquad m\ge 4qr^2.
```

The claimed bound ensures this since $`p=O_B((1+|E|)^B)`$. Assume at least one possible type. Among the subsets of size $r$ of slots, the number of different vector sums is at most $`(rn+1)^D\le 2^r`$ by $`r\le n`$. A single fibre therefore has size at least

```math
2^{-r}\binom mr
\ \ge\ (m/(2r))^r
\ \gt\ r!(q-1)^r .
```

Use the classical sunflower argument of [Erdős and Rado, *Intersection theorems for systems of sets*](https://www.renyi.hu/~p_erdos/1960-04.pdf#page=2). For precision, the uniform bound used here follows by induction. A maximal disjoint family either has $q$ members or its union of at most $`r(q-1)`$ points meets every set. Some point then belongs to more than $`(r-1)!(q-1)^{r-1}`$ sets. Remove that point in those sets and apply induction, adjoining it back to their common core. The base of singletons is immediate. So the fibre contains $q$ sets with the same pairwise intersection. Delete their common core, subtracting the same vector from each sum. These petals are disjoint and nonempty because the original sets were distinct and equicardinal. **Discard** the core and every unused slot. The ability to omit slots is essential to this proof.

## Conditional identity

Activate the petals and translate each slot of $`I_g`$ by $g$. Let $`d_T`$ count deterministic outputs of type $T$ outside them. Inside the blocks include even constant functions, using the empty set if appropriate. For each $F$ choose any $`z_F\in P_F`$. Set

```math
h_T=d_T+\sum_F\sum_{g\in G} w(F,z_F+g|_F,T).
```

This is a nonnegative integer. The inner sum is independent of the choice in $`P_F`$. Any other value differs by the restriction of some member of $G$, so translation merely reindexes the sum.

Now fix $A$ determined by the complete outputs on up to $`k-1`$ names. Write $U$ for their combined dependence set. For each $F$ the joint law on $`U\cup F`$ exists, since $`|U|+|F|\le Bk`$. Condition this law on the specified event, using the already fixed translations at the observed names. For **every** output with dependence set $F$ the joint probability with $A$ is exactly the one given by this same law. This includes outputs already in $A$ and those whose variables overlap its observations. This follows by restriction, even if the output functions differ.

For each possible value $z$ of the unshifted bits in $F$ after conditioning, the number of outputs of type $T$ among those with that dependence set inside the active blocks is exactly

```math
\sum_{g\in G}\sum_{i\in I_g} w_i(F,z+g|_F,T)
=\sum_{g\in G} w(F,z_F+g|_F,T).
```

Indeed $`z\in P_F`$, and every translated local pattern remains possible there. Taking conditional expectation on this one union and then summing over $F$ gives the asserted identity, with the deterministic term added. Summing over types gives $n$, for instance by taking $A$ certain. No expectation of a rounded count enters the proof. The argument uses no distribution on the union of all the different $F$.

For a fixed source the number of groups is bounded independently of the side. The number of copies per group can grow with the side. The proof uses at most $`qr`$ active slots, polynomial in $`1+|E|`$ times $`\log(2n)`$. It is not a constant-copy argument for arbitrary backgrounds.
