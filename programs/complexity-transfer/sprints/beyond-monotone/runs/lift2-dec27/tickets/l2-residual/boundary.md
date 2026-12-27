# A linear weight gap even if each label can name almost the whole expander

**Claim.** Consider [the list version](lists.md) on a simple connected **bridgeless** source $H$ of order $n$, maximum degree at most $`\Delta`$ and edge expansion at least $`\alpha\gt0`$. Each set $`S_i`$ of possible answers misses at least $`h\ge1`$ vertices. The word length is $P$. For constants $`C,c\gt0`$ depending only on $`\Delta,\alpha`$,

```math
 W\ge C^{-1}\min\{n,\exp(c h)\}.\qquad (10)
```

In particular $`n=O_{\Delta,\alpha}(W)`$ if every list omits at least $`C'\log(2n)`$ vertices for a sufficiently large fixed $`C'`$. This even permits a different omitted set per coordinate. There is no locality assumption on either party's map. Below I give the transfer to the checked pieces, where a linear fraction of vertices can be allowed as possible answers.

The proof uses the randomness of the active cut space as in [the earlier spectral test](../l2-mass/spectrum.md), here on the individual positions of a product encoding. A single-defect test measures passages from a positive conditional density to zero. A projection estimate pays for the boundary even for positions that are very rare on rows.

## One law for both tests

Use the line graph distance on edges. Choose an integer $`s\ge 2/\alpha+1`$ and $`R=2s+2`$. Mark edges by independent fair bits and delete a marked edge only if there are no other marks at distance at most $R$. Write $D$ for the surviving slope set. For $B$ an upper bound on the size of a radius-$R$ ball depending only on the constants, every edge is deleted with probability at least $`\delta=2^{-B}`$. For a fixed edge set $F$, greedily select from it at least $`|F|/B'`$ edges at pairwise distance greater than $`2R`$, where $`B'`$ bounds those larger balls. Their deletion events are independent. Thus

```math
 \Pr[F\subseteq D]\le\exp(-\tau |F|),\qquad \tau=\delta/B'.\qquad (11)
```

Every realization has edge expansion at least $`\beta=\alpha/2`$. Consider an originally connected shore of size at most half. If it loses one boundary edge its original boundary was at least two by bridgelessness. If it loses $`j\ge2`$, the inside endpoints are mutually at distance greater than $`2s`$. Within the shore, disjoint radius-$s$ balls around them each have at least $s$ vertices, by paths to another endpoint. Its original boundary was at least $`\alpha sj\ge 2j`$. Sum over the original connected components of an arbitrary small shore. In particular $D$ connects the graph.

## Projection pays for a positive bit

Write $X$ for uniform independent address bits and $`f(X)=A_i(X)`$, $`p=\mathbb E f`$, $`S=S_i`$ at a fixed position. Given $D$, denote by $`\pi_D X`$ the binary vector on $S$ of parities of incident edges in $D$. It is uniform since $S$ is proper and $D$ connected. Define

```math
 g_D(z)=\mathbb E[f(X)\mid\pi_D X=z],\qquad
 Z_D(z)=[g_D(z)=0].
```

If a column has a zero at $i$ then its demand restricted to $S$ must be in this zero set. Otherwise there is a row with a one and no defect anywhere on its list. For uniform odd demands the restriction is uniform. Hence the column probability of one is at least the density of the support of $`g_D`$, which in turn is at least the fraction $`q_D`$ of assignments on the edges in $D$ that extend to some row with $`f=1`$.

In fact $`\mathbb E_D q_D\ge p^{1-\delta}`$. For $`p\gt0`$ let $Y$ be uniform on rows with $`f=1`$. In bits, the entropy deficit of the projection satisfies

```math
 \log(1/q_D)\le |D|-H(Y_D)
 \le\sum_{e\in D}\big(1-H(Y_e\mid Y_{\lt e})\big) .
```

Here the order is fixed on all edges. The first bound uses support size. The second follows by the chain rule and conditioning on all preceding bits instead of only those in $D$. Average using the marginal survival bound and nonnegative deficits. The right side averages at most $`(1-\delta)\log(1/p)`$ by the chain rule again. Apply convexity of $`2^{-x}`$. The case $`p=0`$ is immediate. With $`p_i`$ restored this gives

```math
 W\ge\sum_i (p_i^{1-\delta}-p_i)
 \ge\delta\sum_i p_i^{1-\delta}(1-p_i).\qquad (12)
```

The final inequality is the tangent bound $`1-p^\delta\ge\delta(1-p)`$. This estimate alone gives no lower bound on the number of useful positions.

## One defect measures a boundary

Now for each vertex $u$ take the demands of $X$ on the same $D$, flipped at $u$ alone. There must be a directed difference, and each witness lists $u$. For a given $i$ and $`u\in S`$, a difference requires $`f(X)=1`$ and $`Z_D(\pi_D X+e_u)=1`$. Thus, writing $z$ for a uniform vector on $S$,

```math
 n\le\sum_i \mathbb E_D b_{i,D},\qquad
 b_{i,D}=\sum_{u\in S}\mathbb E_z g_D(z)Z_D(z+e_u).\qquad (13)
```

There is no independence requirement between the different witnesses. Suppress $i$ again. Resample each bit of $z$ with probability $`1-\rho`$ to an independent fair bit, writing $`z'`$ for the result. Let

```math
 \Phi(\rho)=\mathbb E_{D,z,z'}g_D(z)Z_D(z')
           =\sum_{D}\Pr[D]\sum_{T\subseteq S}c_{D,T}\rho^{|T|},
 \qquad c_{D,T}=\widehat g_D(T)\widehat Z_D(T).
```

Use uniform real Walsh coefficients, so the character on $T$ has eigenvalue $`\rho^{|T|}`$ by independence. For $`0\le\rho\le1`$,

```math
 0\le\Phi(\rho)\le\min(p,1-p)\le 2p(1-p),\qquad
 \Phi(1)=0,\qquad -2\Phi'(1)=\mathbb E_D b_{i,D} .\qquad (14)
```

The zero set has density at most $`1-p`$ since $`0\le g_D\le1`$. At first order in $`1-\rho`$ only one resampled bit matters and a resampling flips with probability half.

For every $T$ we have $`\widehat g_D(T)=\widehat f(\partial_D T)`$, where $`\partial_D T`$ is the active edge boundary. This follows by lifting the character through $`\pi_D`$. These frequencies are distinct for a fixed $D$, since equal cuts on a connected graph have equal or complementary shores and all sets here omit a common vertex outside $S$.

For any fixed integer $`j\ge1`$, separate shores at half the order. Then

```math
 \begin{aligned}
 \mathbb E_D\sum_{0\lt |T|\le n/2}|T|^j|c_{D,T}|
    &\le C_j\sqrt p(1-p),\\[0pt]
 \mathbb E_D\sum_{|T|\gt n/2}|c_{D,T}|
    &\le \exp(-\tau\beta h/2)\sqrt p(1-p).
 \end{aligned}\qquad (15)
```

Indeed apply Cauchy-Schwarz over masks and sets. The squared norm of the $Z$ factor is at most $`1-p`$ by Parseval. For the first squared $g$ factor, any nonempty frequency $F$ can occur at most once per mask and requires $`F\subseteq D`$. The size of its small shore is at most $`|F|/\beta`$. Hence its squared coefficient receives weight at most $`(|F|/\beta)^{2j}e^{-\tau|F|}`$, bounded independently of the order. For the second squared factor the complementary shore has at least $h$ vertices, giving weight at most $`e^{-\tau\beta h}`$. All contributing frequencies are nonempty. Their squared row mass is at most $`p(1-p)`$. This proves (15).

## Very small row probabilities

Using (15) with one derivative would pay $`\sqrt p`$, which (12) need not cover. Instead fix an integer $`j\ge2`$ with $`j\delta\ge1/2`$. Put

```math
 B_h=1+n\exp(-\tau\beta h/(2j)).
```

Using $`|T|\le n`$ on the large shores, (15) gives a bound on the **whole** absolute moment,

```math
 \mathbb E_D\sum_T |T|^j|c_{D,T}|
 \le C'_j B_h^j\sqrt p(1-p).
```

For $`0\lt p\lt1`$ choose the step $`a=p^\delta/(j B_h)`$. Take constants $`d_0,\ldots,d_{j-1}`$ such that

```math
 a^{-1}\sum_{r=0}^{j-1}d_r F(1-ra)=F'(1)
```

for every polynomial of degree less than $j$. These exist by interpolation at $`0,-1,\ldots,-(j-1)`$ in the variable $`(x-1)/a`$. Applied to $`\Phi`$, the expression on the left has absolute value at most $`O_j(p(1-p)/a)`$ by (14). For a monomial of degree $m$ its error as an estimate of the derivative is at most $`O_j(a^{j-1}m^j)`$ by Taylor's formula on $`[0,1]`$. Indeed all evaluation points are there and the derivative of order $j$ is bounded by $`m^j`$. Summing errors against the absolute moment gives

```math
 \begin{aligned}
 |\Phi'(1)|&\le C_j''\left(p(1-p)/a+a^{j-1}B_h^j\sqrt p(1-p)\right)\\[0pt]
 &\le C_j''' B_h p^{1-\delta}(1-p).
 \end{aligned}\qquad (16)
```

The last step uses $`(j-1)\delta+1/2\ge1-\delta`$. A constant row bit contributes zero to (13). Sum over positions and use (12) through (14). We obtain $`n\le C B_h W`$, which implies (10) since $`n/(1+n/r)\ge\min(n,r)/2`$ for $`r\gt0`$. The order of interpolation is fixed by the expander constants, regardless of the circuit size and budget. No Fourier norm assumption on any circuit gate has been used.

## Matching dependence up to constants in the exponent

For $`1\le h\le n/2`$ partition into groups of sizes $h$ and $`n-h`$, with $b$ crossing edges. Use a position per group and crossing assignment. The row marks its assignment in both groups. In each group the column accepts a crossing assignment exactly when the sum of its bits on crossing slopes equals the sum of demands in the group. Internal active edges contribute twice and cancel. Exactly one group accepts any fixed boundary assignment. A directed difference therefore certifies a defect somewhere in the named group, with both lists missing at least $h$ vertices. The row weight is two and the column weight is $`2^b`$. Thus

```math
 W=2^b-2\le 2^{\Delta h}-2 .
```

For every $`1\le h\lt n`$ one may instead take all raw tuples, with singleton labels and gap at most $`2^\Delta n`$. Using raw tuples also when $`h\gt n/2`$, these constructions and (10) bound the **least gap over arbitrary word encodings** between constant multiples of $`\min(n,\exp(c h))`$ and $`\min(n,\exp(C h))`$ respectively. The transition to a linear gap is at logarithmic omission up to constants. The small-gap encodings here are abstract products. No embedding of all of them into the fixed host promise or inexpensive procedure to choose a correct answer inside a large list is asserted.

## Which graphs and which answer lists

The host itself is bridgeless since every cut in a connected four-regular graph is nonempty and even for a proper nonempty shore. For an arbitrary bounded-degree expanding **source** $H$ we can always get the following version. There is a fixed set $K$ of at least $`n/(1+\Delta/\alpha)`$ vertices such that a list at each input may name any vertices whatsoever provided it misses at least $`C'\log(2n)`$ vertices **of this set**.

Delete the bridges and contract the connected components left to a tree, weighting each node by its order. A weighted centroid has all its complementary branches of weight at most half, by moving toward any heavier branch until none remains. Each such branch has weight at most $`1/\alpha`$, since its boundary has one edge. There are at most $`\Delta |K|`$ branches at the central component $K$, proving the size estimate. Every internal edge of $K$ lies on a cycle there. Extending a cut of $K$ by assigning each branch to its attachment side preserves the boundary and does not decrease the smaller side. Thus $K$ has expansion at least $`\alpha`$.

Restrict the product to rows zero outside the internal edges of $K$, and to slopes on those edges with all demands outside $K$ zero. Every defect is in $K$. All odd demands in $K$ remain available by the offset argument for the original charge. Each list can be intersected with $K$. The restricted gap is at most the original one. Applying (10) there proves $`n=O_{\Delta,\alpha}(W)`$ under the stated omissions, for sufficiently large $n$. A useful consequence is that for lists of size at most a sufficiently small fixed fraction of $n$, the same bound holds even without specifying the omitted vertices **for all sufficiently large orders**. A shorter proof in this regime follows.

### Fractional lists at every scale

Suppose every list on a bridgeless expanding graph has size at most $`n/3`$. The tree packing of [the independent projection argument](lists.md#independent-projections) then gives at least two edge-disjoint blocks, so $`W\ge\sum_i(\sqrt{p_i}-p_i)`$ using two of them. In (15) use the first estimate with $`j=1`$. There are no large shores, hence (13) and (14) yield

```math
 n\le C\sum_i\sqrt{p_i}(1-p_i)\le 2C W .\qquad (17)
```

This simpler proof needs neither the entropy argument nor interpolation. By the central component argument it works for **every** sufficiently large bounded-degree expanding source if the lists have size at most $`n/[3(1+\Delta/\alpha)]`$.

### The actual lifted pieces

In [the pinned proof](../l2-uniform-host/proof.md#split-the-degree-once) a set of $t$ skeleton vertices gives an expanding socket graph $`B_S`$ of order $`L_0 t`$, where $`L_0=\max(4,\Delta_0+1)`$ for skeleton degree bound $`\Delta_0`$. The maximum socket degree is three. The [ambient two-address graph](../l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set) gives the connected induced piece $`U_S`$ of order between $t$ and $`A t`$ for a fixed construction constant $A$. No expansion of $`U_S`$ is required.

Pull back any candidate product on $`U_S`$ along the very same tuple and tree simulation in that proof. Its two maps are separate and every defect is at a tuple of a defective socket. Send each list to the sockets named by its tuple vertices and discard the other vertices. This cannot increase list size. Restrict the Index addresses at the sockets to two symbols and allow every pair of data bits there, filling unused table entries with zeros. This leaves the full two-address product on $`B_S`$ with its fixed auxiliary charge. The gap only decreases under pullback. Therefore (17) implies $`t=O(W)`$ whenever each original list has size at most $`\eta |U_S|`$ for a sufficiently small **fixed** $`\eta\gt0`$ depending only on the construction. More generally the omitted-core condition on the induced socket lists suffices. No change of host or charge is involved.

At depth $d$ of [the counter](counter.md#loss-per-eliminated-not), every such successful piece thus has order at most $`C_0(w_d+1)`$ with a uniform constant. Enlarge $`C_0\ge1`$ to cover the small exceptions. At any fixed exponent $`a\gt1`$ choose

```math
 k=\left\lceil\log\left(\frac{4C_0 L}{(a-1)\log P}\right)\right\rceil .
```

Here $L$ is the **host weight span** of the counter. Each final piece of maximum degree at most four has at most $`2^{2C_0(w_k+1)}`$ rows. Its image DNF costs at most $`P2^{2C_0(w_k+1)}=O(P^{(a+1)/2})`$. Thus even these list refinements cannot force one expensive decoded product through that comparison at a saving $`\log\log P-O_a(1)`$. The proof covers a size test on a single product. It places no restriction on a small circuit's choice of producers, or on methods that use a different answer set for each visit to an input and in total need more labels there.
