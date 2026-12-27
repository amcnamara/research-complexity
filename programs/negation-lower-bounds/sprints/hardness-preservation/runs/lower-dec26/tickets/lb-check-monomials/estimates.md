# Why one point per quota suffices

This is the per-slot argument for the [comparison review](review.md). The danger is a score just at threshold. A multiplicative estimate on the **whole** score would lose the sign of the comparison. The relevant inequalities compare contributions at matching levels, with exact accounting for every remaining term.

## Two proofs of the split

For [split (2)](https://github.com/amcnamara/research-complexity/blob/cbd4ec67a8a76535e53845d64e0587b5f46802d1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/split.md) take the finite family of nonempty supports $`e_i`$ of size at most $r$, discard zero weights and set constants aside. Equal supports can keep distinct indices. Fix a positive integer $s$. Here is an independent proof using the original weights, formalized in [Maximum.lean](Maximum.lean).

Maximize $`M=\sum_i d_i`$ on the set

```math
0\le d_i\le w_i, \qquad s L_v \le M,\qquad
L_v=\sum_{i:v\in e_i}d_i .
```

Zero is feasible. A maximum exists by compactness of the finite box and closedness of the inequalities. For $`M\gt0`$, use the tight vertices in the union of the supports as the cover $A$. If $`w_i\gt d_i`$ and none of its vertices is tight, increase just this coordinate by

```math
\min\left(w_i-d_i,\ \min_{v\in e_i}(M-sL_v)/s\right)\gt0.
```

All new left sides are at most the old $M$, contradicting maximality. Also $`|A|M/s\le\sum_v L_v\le rM`$. If $`M=0`$, a largest packing of disjoint supports has size less than $s$. Otherwise placing their minimum positive weight on every member of that packing and zero elsewhere would be feasible with positive total mass. Its union meets every support by maximality and has size at most $`rs`$. This includes the empty family.

I also checked the pinned proof. With unit vertex capacities, each successive greedy allocation is continuous in the common multiplier. A shortfall exhausts a vertex that stays exhausted. At the reciprocal minimum weight every fully served edge also exhausts a vertex. Total load bounds the number exhausted by $r$ times the allocation total. If the endpoint total is below $s$, take zero mass and that cover. Otherwise an intermediate value gives total $s$ at a positive multiplier, and dividing allocations by this multiplier proves the bound and preserves shortfalls. The total can decrease, as the [path test](checks.md) shows. Both proofs allow all choices to be fixed before the experiment. Neither depends on an encoding of the reals.

## Tails uniform in the weights

Use the density $`\rho`$ chosen in the [joint argument](review.md). At each split set

```math
\tau=\rho^r/4,\quad \alpha=\tau/2,\quad
D=\lceil16 r\tau^{-2}\ln m\rceil,\quad
B(X)=\sum_i d_i[e_i\subseteq X].
```

For $`M=0`$ everything below holds with the true test. Otherwise condition on the background $R$ and all other data before a uniform invertible affine permutation. This fixes any adaptive $W$ of size at most $k$. Write $`E=W'`$ and $`R'`$ for images. The scores and their splits are fixed in the target coordinates.

**Witness upper bound (4).** Assign each $`d_i`$ to one vertex of its support, order the resulting loads $`l_j`$ decreasingly with $`l_{m+1}=0`$ and denote prefixes by $`A_j`$. Every counted term contributes to a present vertex. By summation by parts,

```math
B(E)\le\sum_{j=1}^m(l_j-l_{j+1}) |E\cap A_j|,
\qquad \sum_{j=1}^m j(l_j-l_{j+1})=M.
```

Below $`q=\lfloor\alpha s\rfloor`$ the first sum costs at most $`q l_1\le\alpha M`$. If every remaining hit fraction is at most $`\alpha`$, those terms cost at most another $`\alpha M`$. This accounts for all real weights, even when the scale of the last positive term is arbitrarily small.

I checked the [prefix estimate](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/prefixes.md) at fraction $`\alpha`$ as follows. A violating prefix rounds up to a dyadic $`q\le b\lt2k/\alpha`$, retaining more than $`\alpha b/2`$ points. Each inverse map gives a distinct line in the grid $`A_b\times W`$. For sufficiently large $q$, counting ordered pairs of distinct hits gives $`N=O_\alpha(k^2)`$ such lines. For the sorted sides $`u\le v`$ we have $`uN=O_\alpha(k^3)=o(m^2)`$. Empty grids have no hits. When $`N^3\ge uv^2`$, apply [Stevens and de Zeeuw, Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3), the external incidence input. Interchanging axes if necessary gives

```math
bN\ll_\alpha b^{3/4}k^{1/2}N^{3/4}+N.
```

Indeed $`u\le b`$ and $`uv\le bk`$. Absorb the last term for large $q$. In the opposite regime $`N\le(uv^2)^{1/3}=O_\alpha((bk^2)^{1/3})`$. Since $`b=O_\alpha(k)`$, both estimates give $`O_\alpha(k^2/b)`$. Sum over dyadic lengths and divide by $`m(m-1)`$. Thus $`\Pr[B(E)\gt\tau M]=O_{\rho,r}(1/(ms))`$, with the same constant at every sufficiently large fixed or polylogarithmic scale used here. The prefix parameter $`8\alpha`$ in the earlier notation leaves the background law unchanged.

**Background bounds (6) and (7).** Now use the marginal product law of $`R'`$. Expose vertices $C$ with $`L_v\gt M/D`$, at most $`rD`$ by total load. The conditional mean is

```math
\mu=\sum_i d_i[e_i\cap C\subseteq R']\rho^{|e_i\setminus C|}.
```

It lies in $`[0,M]`$, increases in the exposed bits and has mean at least $`4\tau M`$. Hence the test $`\mu\ge 2\tau M`$ succeeds with probability at least $`2\tau`$ by splitting the mean at that threshold. At each exposure the remaining squared change bounds sum to at most $`(M/D)\sum_v L_v\le rM^2/D`$. The bounded differences inequality gives probability at most $`\exp(-2\tau^2D/r)\le m^{-32}`$ of falling below $`\mu-\tau M`$ (zero if deterministic). Averaging bounds the **joint** probability of test success and $`B(R')\lt\tau M`$. If $`s\ge D`$, there are no exposed bits and the lower tail holds outright.

## The two residual identities do different jobs

I checked [deletion (8)–(18)](https://github.com/amcnamara/research-complexity/blob/cbd4ec67a8a76535e53845d64e0587b5f46802d1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/deletion.md) for every $`N\supseteq R'\cup(E\setminus\{x\})`$. Both uses below are termwise in [Allocation.lean](Allocation.lean). Constants are carried forward and empty products contribute their full mass.

**Tree for comparison.** For each strict residual assign $`w_i-d_i`$ to just one $`v\in A\cap e_i`$ and remove $v$ from its support in the child $`P_v`$. Omit unused vertices. For constant term $a$ this gives

```math
P(X)=a+B(X)+\sum_{v\in A\cap X}P_v(X),\qquad \ell(P)=a+\tau M.
```

Each child has smaller degree and its entire subtree omits its parent label. At depth $i$ use $`s_i=D^{2^i}`$. The node counts obey $`n_0=1`$, $`n_{i+1}\le r s_i n_i`$, hence $`D n_i\le r^i s_i`$ by squaring the scale at each step. The union $Z$ of **all** labels per slot has size at most $`K=\sum_{i=1}^r r^iD^{2^i-1}`$. At constants take no children and zero portion. Over $`O(m)`$ slots and a fixed number of rows, the upper tails cost $`O(\sum_{i\lt r} n_i/s_i)=O(1/D)`$, and the lower tails cost $`O(m(1+K)m^{-32})`$. Outside these events every node has $`B(E)\le\tau M\le B(R')`$.

Thus $`P(N)\ge\ell(P)`$, with an extra $`\ell(P_v)`$ for any present root label $v$. If $`x\notin Z`$, induction compares all surviving summands and gives $`P(E)\le P(N)`$. For $`x\in Z`$ impose $`E\cap Z\subseteq\{x\}`$ in the local use. The only possible root contribution is from $x$ itself, and none of its child labels can occur. So $`P(E)\le\ell(P)`$ plus at most $`\ell(P_x)`$ if $`x\in A`$. Order the root by decreasing child level, breaking ties once. A hit of any earlier label in $`R'`$ pays for losing a later one. A quota strictly above the corresponding upper level cannot have passed.

**Chain for activation.** At a fixed scale $s$ instead remove the whole cover from each residual support. The residual evaluated on $`X\cup A`$ bounds the original residual above, with equality when $`A\subseteq X`$. Every surviving positive term has lost at least one variable. Iterate on this single polynomial, using at most $r$ splits. Sum the node levels, including the final constant, to give $`L_s(Q)`$. Require all covers present and all exposed-mean tests true, giving $`J_s(Q)`$. This reads at most $`r^2(s+D)`$ bits from the support of $Q$. Increasing events in product bits are positively associated by induction on bits (the two conditional expectations are increasing in the last bit). Thus even with overlap,

```math
\begin{aligned}
\Pr[Q(E)\gt L_s(Q)]&=O_{\rho,r}(1/(ms)),\\[0pt]
\Pr[J_s(Q)]&\ge \rho^{r^2s}(2\tau)^r,\\[0pt]
\Pr[J_s(Q),\,Q(R')\lt L_s(Q)]&\le r m^{-32}.
\end{aligned}
```

The first and last lines use union bounds along one chain. In the last line a failure with all covers present requires some successful mean test with a deficient portion.

**First vertex and equality.** If there is a first label $p$, use $`Q(X)=P(X\setminus\{p\})`$ from the original score. This keeps every term avoiding $p$. The chain tests therefore omit $p$. For an integer grid $`T_0\le s\le T`$ above the tail cutoff protect $p$ exactly if

```math
b\le \ell(P)+\ell(P_p)\quad\text{and}\quad
L_s(Q)\lt b\ \text{ for every grid point }s .
```

An empty root protects nothing. Grid inclusion makes protection decreasing even if the individual levels oscillate. Local deletion avoids a protected point. When deleting the first label at a feasible quota without protection, select a scale with $`L_s(Q)\ge b`$ before sampling and require its test. Excluding its joint failure gives $`P(N)\ge Q(R')\ge b`$. **Equality activates this test.** The other local cases follow from the tree.

For a reserved slot avoid $p$ but allow arbitrarily many labels in $E$. If $`p\in E`$, it survives and pays the quota. Otherwise a pass implies $`Q(E)\ge b\gt L_T(Q)`$, at cost $`O_{\rho,r}(1/(mT))`$. These cases give the deterministic implications used in [Quota.lean](Quota.lean) and the [joint argument](review.md).
