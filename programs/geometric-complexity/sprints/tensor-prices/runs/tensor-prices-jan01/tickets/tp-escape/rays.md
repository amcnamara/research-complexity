# Paying the losing entries on segments with a moving background

ESCAPE · [cover](../../../../../../OBLIGATIONS.md) · author candidate. The [all-law construction](flags.md) leaves a gap between exact agreement on contacts and exact values at losers. Here we close it for the [boundary test](checks.md#what-the-previous-promises-miss) and larger families, using a different body. The key operation extracts two summands by minima of linear forms, then charges the cost of **both** changing optimizers.

Use the [direct table](../../../../TRANSFER.md#1-the-actual-table) with $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$ and $`d=\binom{k}{2}`$. For pair frequencies $w$ let $`N(w)=\mathbb E[\xi\xi^\top]`$ with $`\xi`$ the mask incidence vector. The diagonal consists of singleton marginals, linear in $w$. For integer $`h\ge1`$ write $`B_h`$ for the optimum $`a+b`$ restricted to rows with $`\mathrm{rank}\,N\le h`$ (the **tips**). We add the entire segments from these tips to a background, allowing both endpoints to vary independently within the specified families.

* For **any one fixed background** of rank above $h$, the total price is at most $`B_h+O(2^h)`$. For lower rank use $`B_{2h}`$. For $`h=1`$ the price is $`\Theta(k^2)`$ in either case.
* Let $`m=\lfloor r/(2(h+1))\rfloor\ge1`$. For a **moving family** of backgrounds of affine dimension $`m^2`$ built from signed matchings, the price is at most $`B_h+O(k^2+(1+m^2)3^{h+1})`$. This is also $`\Theta(k^2)`$ for $`h=1`$. One body handles all backgrounds in this family.
* Substituting [layers (1)](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md) at `73eda8e451684e494278509b412b321342d633b1` gives polynomial cost for $`h=O(\log k)`$. Only that substitution uses the earlier author candidate. It already pays segments to uniform and certain equal-disagreement backgrounds. The bounds here allow, for example, an arbitrarily ill-conditioned fixed background.
* The single polyhedral minimum used to extract a fixed background can itself require $`2^{\Omega(h)}`$ inequalities, even with additive error of order $`1/h^2`$. Section 4 isolates this limitation. It puts no lower bound of that size on $`B_h`$ or on the price of the segments.

## 1. Composing exact payments

Work with coefficient bodies on pair space, so a point $q$ scores $`q\cdot w`$. These are physical by negating the corresponding pair slots. Conversely a physical body maps linearly into this space since the total mass and singletons are linear in $w$. Projection cannot increase the cost. Every image vertex has a vertex preimage and all readings agree. For an arbitrary point of a coefficient body, fix one convex decomposition into vertices and interpolate the column factors. This preserves each loss with the same row factors.

Suppose bodies $P,Q$ of lift costs $`a_P,a_Q`$ pay the full joint table exactly on backgrounds $c$ and tips $v$, respectively, with widths $`b_P,b_Q`$. Use a finite list of polytopes $`R_j`$ of linear forms with lift costs $`t_j`$. Assume

```math
 m_j(w)=\min_{z\in R_j} z\cdot w,\qquad m_j(v)=0,\qquad
 z\cdot c=\beta_j(c)\quad(z\in R_j),\qquad
 c=\sum_j A_j\beta_j(c)
```

for fixed coefficient vectors $`A_j`$ and **every** allowed background and tip. Thus $`Y=\sum_j A_j m_j(w)=\lambda c`$ on $`w=\lambda c+(1-\lambda)v`$, $`0\le\lambda\le1`$.

Take $`p\in P,q\in Q`$ and constants $`C_j`$ large enough that $`L_j=C_j-(p-q)\cdot A_j\ge1`$ throughout. Use the body

```math
 U=\left\{q-\sum_j z'_j : p\in P,\ q\in Q,\ z'_j\in L_j R_j\right\}.
```

Scale each right side and each affine constant of the lift of $`R_j`$ by $`L_j`$, including in the projection. This is linear because $`L_j`$ is affine in the endpoint variables. Division by $`L_j`$ proves exactness even with unbounded fibers. The image is bounded by compactness of the polytopes. The new lift costs at most $`a_P+a_Q+\sum_j t_j`$.

Maximizing first over the scaled polytopes gives support $`h_P(Y)+h_Q(w-Y)-\sum_j C_jm_j(w)`$. Fix a preimage for each new vertex $u$ and set $`z_j=z'_j/L_j`$ there. For every word $x$ the **actual** joint loss is

```math
 S_U(w,x,u)=\lambda S_P(c,x,p)+(1-\lambda)S_Q(v,x,q)
             +\sum_j L_j(z_j\cdot w-m_j(w)).                 \qquad (1)
```

Indeed the $`m_j`$ terms couple the two scores through $`(p-q)\cdot Y`$, and the target loss is linear. Use one allowed decomposition per row, including arbitrary unused endpoints at zero mass. Scale the two sets of row factors by their masses. The last summands are ordinary minimum slacks, with width at most $`t_j`$ each by LP duality using fixed preimages of $`z_j`$. Their multipliers $`L_j`$ are column factors. Thus the new width is at most $`b_P+b_Q+\sum_j t_j`$. The identity includes all ties, all losing vertices and either endpoint, with no rounding or observation of the opposite index by either side.

Compare [rare labels, Section 3](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-rare.md) at `6aeaefb62312b59e40f7c6ef1b18e0cc3ee74936` for composing a moving optimizer with piecewise linear maps. Here each minimum can have an arbitrary lift and contributes its lift size once to each cost.

## 2. Small singular blocks

Set $`s=h+1`$. Choose a linear map $F$ taking mask incidences to $`\mathcal A^s`$ with $`\mathcal A=\{0,1\}`$ or $`\{-1,0,1\}`$. Suppose $`F N(c)F^\top=\beta(c) C`$ on backgrounds for a fixed positive definite $C$. Use the linear forms

```math
 w\longmapsto \mathrm{tr}(Z F N(w) F^\top),\qquad
 Z=Z^\top,\quad \mathrm{tr}(Z C)=1,\quad
 0\le y^\top Z y\le s/\lambda_{\min}(C)
                   \quad(y\in\mathcal A^s).                    \qquad (2)
```

This is a polytope with lift cost at most $`2|\mathcal A|^s`$. The tests on units and sums of two units bound every entry. Each form takes value $`\beta(c)`$ on a background and is nonnegative at every law by averaging the tests. At any tip, take a unit vector $b$ in the kernel of $`F N(v)F^\top`$. The choice $`Z=bb^\top/(b^\top C b)`$ satisfies every bound by Cauchy–Schwarz and attains zero. Positive semidefiniteness of $Z$ is never a lift constraint.

For a fixed $c$ of rank above $h$ take an $s$-coordinate principal block of full rank, possible by a Gram representation. Take $C$ equal to that block, $`\beta=1`$, and $`A_1=c`$. A point at zero and one row factor suffice for this background. Apply (1) with the binary alphabet. When $`\mathrm{rank}\,N(c)\le h`$ the whole row has rank at most $`2h`$, proving the alternative bound.

**Pure tips.** Rank one means a pure mask because the moment rank is the dimension of the span of supported masks and all masks have the same positive size. If the background too is pure, use the minimum over its $r$ singleton coordinates. All read one at that background and some coordinate reads zero at each other pure tip. Omit the identical tip since the background is already an endpoint.

For completeness, the pure table has a quadratic exact payment. Compare the sharper unit penalty in [exchanges](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-exchanges.md) at `d2c91f170f979105177944a36cfa63fa5bd1a495`. Use a cube with prediction bits $z$ and score $`k\sum_i z_i(2\xi_i-1)`$ on mask $`\xi`$, using mass for the constant. This costs $`2k`$ inequalities with deficit $`k\sum_i |\xi_i-z_i|`$. Extend the word loss $g$ to arbitrary bit vectors by the same integer hit formula. It stays nonnegative. Its linear and pair coefficients $`l_i,l_{ij}`$ have magnitude at most one. Then

```math
 g(\xi)-g(z)=\sum_i (\xi_i-z_i)
   \left(l_i+\sum_{j\lt i}l_{ji}\xi_j+\sum_{j\gt i}l_{ij}z_j\right).
```

Pay $`g(z)`$ as a column constant. For each of the two oriented mismatches at $i$, add one unit to each of the $k$ signed terms inside its payment. The results are nonnegative. For each earlier $j$ split by the row bit $`\xi_j`$, giving at most two rank-one terms with the required row and column bits of the mismatch fixed. The rest need one each. Together this pays the joint loss with $`O(k^2)`$ terms. Conversely for any body, subtract the zero-word column at a fixed vertex from the pair-word columns there. Their ordinary rank on pure rows is $d$ by [the triangle](flags.md#1-a-triangular-contact-family-for-every-body). This proves the lower order for both pure-tip claims.

## 3. A moving family with many independent parameters

Use $s$ replicas of two banks with $m$ slots each. Each slot has labels $+,-$ of which exactly one occurs on a background mask. Supply $`r-2ms`$ fixed filler labels and leave the other labels unused. This fits since $`4ms+r-2ms\le2r`$.

Choose any random signed perfect matching between the two banks on slot indices. Use this **same** matching in every replica. Conditional on it, draw independent fair signs in every left slot in every replica. A right slot takes the matched left sign times the edge sign. Let

```math
 p_{ij\tau}=\Pr(i\text{ matched to }j\text{ with sign }\tau),
 \qquad H_{ij}=p_{ij,+}-p_{ij,-}.
```

The pair frequencies depend affinely on the $`m^2`$ entries of $H$. Opposite banks within a replica have joint probability $`(1+ab H_{ij})/4`$ for the chosen labels of signs $a,b$. Distinct slots in the same bank or different replicas give $`1/4`$. All remaining entries are fixed. The map is injective. Flipping one sign on a permutation containing any prescribed edge changes only that entry of $H$, proving the dimension. Even a deterministic matching gives moment rank at least $`ms+1`$ by flipping the independent left signs.

Take the difference of the two label bits at one fixed slot across the $s$ replicas. Its moment block is the identity on all backgrounds. For each $i,j$, take the positive label bit in left slot $i$ minus that in right slot $j$, again across replicas. Its moment block is $`(1-H_{ij})I_s/2`$. Indeed the differences have mean zero conditional on the matching and different replicas are conditionally independent. These $`1+m^2`$ scalars recover $c$ linearly, including its constant part. Use (2) with $`C=I_s`$ and the ternary alphabet. This handles arbitrary tips of rank at most $h$ with no slot assumption on them.

**Paying every background with the zero body.** Use singles, pairs and one constant as row factors. These pay every mode except $01$. For that mode discard unused labels. If the word selects a filler or both labels of a slot, remove one such guaranteed hit (both labels for the slot). The remaining loss counts hit pairs among the remaining selected labels and is paid already.

Otherwise there are $u$ selected left slots and $v$ selected right slots, at most one label per slot. Write $`z=u+v`$. The mean loss is

```math
 1-\frac z2+\frac14\binom z2+
 \frac14\sum_{\text{selected pairs in opposite banks of one replica}} ab H_{ij}.
```

Deduct $`\min(u,v)/4`$ from the first three terms, leaving a nonnegative column constant. Eight times the remainder is $`(z-3)^2-1+|u-v|`$, nonnegative even at $`z=3`$ by parity. Restore this deduction with the signed sum using the $`2m^2`$ row factors $`p_{ij\tau}`$ (fix one representing law for each price). For each selected slot of the smaller side, sum over its possible mates and edge signs. The coefficient of that probability is $`(1+\tau ab)/4`$ if its mate is also selected in the same replica, and $`1/4`$ otherwise. Each probability distribution sums to one for the given slot. Each selected pair is counted once. All these coefficients are nonnegative and the same row factors are reused across replicas by adding column coefficients. This proves the claimed quadratic background width. Combining with (1) and (2) proves the moving-family claim.

The [marked pairing construction](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/marked.md) at `4d7f91a0d9891f1b020d1850af9ed9b85a89b26b` also uses bipartite matchings, to bound a triple contact count. Here the matchings specify laws and the payment includes all actual entries. Uniform signs averaged over independent edge signs give the pair moments of independent transversal choices on the slots. More generally the fixed-background result applies directly to the transversal test in [checks.md](checks.md), for every tip at once.

## 4. The expense of a separate scalar minimum

Take $`4\le l\le r`$, $`h=3l-1`$. On $`3l`$ active labels take an $l$-subset, adding the same $`r-l`$ fillers outside and no other labels. Call these masks $A$ by their active subsets. Take $c$ uniform on these masks. Its moment rank is $`3l`$ by the span of single exchanges and one mask, since the filler coordinates are determined by the active sum.

Suppose a polytope $R$ of arbitrary linear forms has minimum $`m_R(c)\ge1`$ and $`|m_R(v)|\le\delta`$ on all tips of rank at most $h$. For $`0\le\delta\le1/(8l^2)`$ we claim

```math
 \mathrm{xc}(R)=2^{\Omega(l)}.
```

For the exact case even $`m_R(c)\gt0`$ suffices by scaling, and the explicit bound is $`(3/2)^{\lfloor l/2\rfloor}`$. These tests use only certain endpoints. The exponential dependence in (2) is therefore needed in the worst case for **one such minimum**, even with arbitrary lifts, hidden coefficients, or no accuracy requirement on the rest of the segment.

For an active $l$-subset $B$ let $`v_B`$ be uniform among the masks with $`|A\cap B|=2`$. Its rank is at most $h$, by the extra vanishing relation $`\mathbf1_B-(2/l)\mathbf1_{\text{active}}`$. Take a minimizing $`z_B\in R`$ there. Write $`z_B(A)`$ for evaluation on the pure price. Each such reading is at least $`-\delta`$ because each pure row is itself a tip.

**Exact test.** When $`\delta=0`$, the form vanishes on the whole two-hit layer by nonnegativity. It is strictly positive at each disjoint $A$. Indeed, if it vanished there too, average its readings under permutations within the three $l$-sets $A,B$ and their remaining complement. This gives a quadratic $`p(x,y)`$ in the hit counts on $B$ and the complement, since every reading uses at most two bits and the count on the first group is $`l-x-y`$. It is nonnegative at every integer pair with $`x,y\ge0`$, $`x+y\le l`$. It vanishes at $`(2,0),(2,1),(2,2)`$ and $`(0,0)`$, forcing $`p=(x-2)(a x+b y)`$. Testing $`(1,0),(3,0)`$ forces $`a=0`$ and $`(0,1),(3,1)`$ then forces $`b=0`$. This contradicts its average $`z_B(c)\ge1`$. No invariance of $R$ is assumed.

Use $`\lfloor l/2\rfloor`$ positions with two labels each, and two private banks of $l$ labels each. For the row and column subsets of positions take both labels at every included position and fill to size $l$ from the respective private bank. Disjointness gives a positive reading and a single common position gives zero. The matrix of readings has nonnegative rank at most $`\mathrm{xc}(R)`$ by minimum slack duality at the pure rows. The [Kaibel–Weltge rectangle bound](https://arxiv.org/pdf/1307.3543v6#page=3) now gives the explicit claim.

**With error.** Normalize the matrix column by column,

```math
 W_{AB}=\frac{z_B(A)+\delta}{z_B(c)+\delta}.
```

It is nonnegative and has width at most $`\mathrm{xc}(R)+1`$ by the same duality, adding the row term $`m_R(A)+\delta`$ before column scaling. Each column has uniform mean one and maximum $`O(l^2)`$. To see the maximum bound take the orthogonal projection onto degree at most two on this slice with counting inner product. The rank is at most $`1+3l+\binom{3l}2`$. Permutation invariance gives constant diagonal equal to the rank divided by the slice size. Every entry is bounded in magnitude by that diagonal by Cauchy–Schwarz. Projecting the nonnegative column back to itself gives the bound.

Fix $B$ and average the column conditional on $`|A\cap B|=t`$. As before this gives a quadratic $`p(t)`$. Then $`p(2)\le2\delta`$. Interpolating at $`0,1,2`$ gives

```math
 p(t)=\frac{(t-1)(t-2)}2p(0)-t(t-2)p(1)+\frac{t(t-1)}2p(2).
```

For $`2\le t\le l`$ this is at most $`l^2(p(0)+p(2))/2`$. At one use $`p(3)\ge0`$ to get $`p(1)\le p(0)/3+p(2)`$. Thus the mean-one condition forces $`p(0)\ge2/l^2-2\delta`$.

In the doubling test restrict to $`4j-1\le\lfloor l/2\rfloor`$ positions with $j$ largest possible and subsets of size $j$ on both sides. For sufficiently large $l$, $`j=\Theta(l)`$. Randomly permute all active labels **in common** after the padding. Each fixed disjoint pair maps uniformly onto the disjoint layer and each single hit uniformly onto the two-hit layer. Hence the expected value of half the disjoint mean minus the single-hit mean is at least $`1/l^2-3\delta`$. Fix one permutation attaining at least this value. This averaging chooses a submatrix, with no averaging of its factors needed.

By [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, equation (5)](https://arxiv.org/pdf/1204.0957v3#page=10) with error parameter $`1/2`$, the same difference of uniform means on any nonnegative rank-one summand is at most its maximum on those pairs times $`2^{-\Omega(j)}`$. Here each maximum is $`O(l^2)`$ since the summands are dominated by $W$. Summing forces $`\mathrm{xc}(R)+1\ge2^{\Omega(l)}`$ as claimed.

## Scope and comparison

Compare [Fawzi, v1, Theorems 1 and 2](https://arxiv.org/pdf/1811.09649#page=2) on approximating the trace-one positive semidefinite body. Our test asks for one scalar minimum at particular binary moments. It imposes neither a homothetic sandwich nor a Gaussian width approximation. Section 4 uses the two rectangle results cited there, independently of the approximation theorems for matrix bodies.

I extended the [index checks](checks.md#replay-and-source-comparison) by moment rank, polyhedral minima, isotropic noise and polyhedral approximations of the semidefinite cone. I checked the statements above and sampled graph links under arXiv 1811.09649, 1204.0957 and DOIs [10.1287/moor.2020.1077](https://doi.org/10.1287/moor.2020.1077) and [10.1287/moor.2014.0694](https://doi.org/10.1287/moor.2014.0694). The local semantic index warned of staleness. Both reference lists were empty in the offline CS graph. Edition and citation coverage remain incomplete. Priority and independent review are open.

To extend the exact upper bound one needs an affordable decomposition and exact endpoint payments on a family covering the remaining rows, or a way of paying their joint values without such a decomposition. Several minima with signed recombination need not be a single minimum. Section 4 does not charge those representations. The results on these segments leave the unrestricted $`B(n)`$ and the virtual price open.
