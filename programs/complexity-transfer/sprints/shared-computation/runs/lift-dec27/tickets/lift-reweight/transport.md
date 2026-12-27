# The signed rectangle comparison for every row law

**Additional candidate for small fixed positive projection and erasure rates.** The [norm obstruction](degrees.md) concerns an upper estimate on rectangle integrals. Here one set of rows defeats a comparison using the **actual integrals**, simultaneously for all row laws and all diagonal weights independent of the mask. A quantified extension allows some mask dependence. This strengthens the row quantifier in the [earlier signed obstruction](../lift-comparison/barrier.md) at `2cae18dc100fa240dd64a5212165c7b6a0f8dcab`. The earlier argument permits arbitrary mask dependence on one specified law.

## Model and statement

Let $J$ be a uniform mask of size $h$, independent of fair signs $y$ on $`L_J=[N]\setminus J`$. Write $`\pi`$ for this column distribution. A star enables both rails. On singletons the row set is $E$. Use the binary monotone formula which is the disjunction, over $`x\in E`$, of conjunctions of its $N$ required rails. Its rejected columns $B$ are exactly those offering no member of $E$. Take **any** row probability $`\mu`$ on any subset of $E$. Use arbitrary real weights with

```math
 T(x,J,y)=\sum_{S\subseteq L_J} w_{J,S} x_S y_S,
 \qquad x_S=\prod_{i\in S}x_i .
```

Let $`T(U,V)`$ mean integration on $`U\times V`$ under $`\mu\times\pi`$. Define $D$ by the sharp legal rectangle inequality

```math
 |T(U,V)|\le D\sqrt{\mu(U)\pi(V)},\qquad V\subseteq B ,
 \qquad (1)
```

required when $`x_i=a`$ on $U$ and $`i\in L_J,\ y_i=-a`$ on $V$ for some $`i,a`$. Subsets on each side are unrestricted within that rail. Summing over a partition into $s$ such rectangles gives $`|T(E,B)|\le D\sqrt{s\pi(B)}`$ by Cauchy–Schwarz. Thus this comparison seeks a **large** ratio of signed rejection to $D$.

There are fixed $`\delta_0,\eta_0,\beta\gt 0`$ such that for all fixed $`0\lt \delta\le\delta_0`$ and sufficiently large $N$ there is one set $E$ as follows.

* Its size $`m=\lceil 2^{\lfloor\delta N\rfloor}N^6\rceil`$ and the projection cap $`(1+o(1))2^{-j}`$ through $`j=\lfloor\delta N\rfloor`$ hold for the uniform law. It retains an obstruction of the form in [support.md](support.md) with possibly changed constants.
* Even with up to $`\lfloor\eta_0 N\rfloor`$ stars chosen after seeing a uniform word, acceptance is exponentially rare.
* For every $`0\le h\le\eta_0 N`$, every $`\mu`$, and **all** $`w_{J,S}=w_S`$,

```math
                           |T(E,B)|\le N^{O(1)}D . \qquad (2)
```

This includes arbitrary cutoffs, signed or unbounded coefficients and the [MERGE kernel](../lift-completion/kernel.md). The same bound holds for independent per-position stars of sufficiently small fixed positive rate, even allowing the weights to depend on the **number** of stars. For weights selected by querying the mask, see (13) below. All polynomial factors are uniform in $`\mu`$ and the weights.

### A sufficient condition on mask dependence

Here is the more general estimate proved below. The construction specifies a linear $`d_0\le0.001N`$. Extend the weights to values $`v_{J,S}`$ on **all** sets through $`d_0`$, agreeing with $`w_{J,S}`$ whenever $`S\subseteq L_J`$. For $`i\notin S`$ and $`k=|S|+1\le d_0`$ write $`e_{J,i,S}=v_{J,S}-v_{J,S\cup\{i\}}`$. Suppose that for every such edge

```math
 \mathbb E_J e_{J,i,S}^2
 \le \Lambda\, 2^{\beta k}
 \mathbb E_J\left[\mathbf 1_{S\cup\{i\}\subseteq L_J} e_{J,i,S}^2\right],
 \qquad \Lambda\ge1 .\qquad (3)
```

Then the right side of (2) can be taken to be $`N^{O(1)}\sqrt\Lambda D`$. Higher levels are arbitrary, including their mask dependence. For common low weights take $`v_{J,S}=w_S`$. The probability a set of size $k$ is live is at least $`(1-2\eta_0)^k`$ here. We take $`\eta_0`$ so small that $`1-2\eta_0\ge2^{-\beta}`$. Thus (3) holds with $`\Lambda=1`$, also after any shift constant within each mask. Only squared differences matter. More generally (3) allows families whose low differences keep enough of their squared mass on the masks using that edge.

## A support with scores on successive prefixes

We give the precise changes to the [block construction](support.md). In this proof $`P(N)`$ denotes a polynomial bound that may grow at each use. Set $`\zeta=1/16`$ and fix $`\gamma,\xi,F`$ there so the clipped log score has mean at least $`1-\zeta`$ under the corresponding sign tilt. For a sufficiently large **fixed** integer $L$ set

```math
 R=L^{-3/2},\quad T_0=\sqrt{16\ln L},\quad
               g(x)=F(T_0\textstyle\sum x_i/\sqrt w).
```

For $w$ large the conditional mean of $g$ with at least half the bits free has magnitude at most $`O_F(L^{-4})\le R/100`$ by the frequency estimate. The unconditional square estimate also holds for sufficiently large $L$. The change of log density per bit is at most $`H/\sqrt w`$ with $`H=O_F(\sqrt{\ln L})`$, since the floor was fixed before $L$. Choose $`r\ge1`$ and the minimum width $W$ as in the block proof for this frequency. Increase $W$ to at least $`10000r`$. Fix

```math
 \beta=\frac{1}{100r(1+L)},\qquad
 0\lt \delta_0\le\min(R/1000,1/(1000LW)),\qquad
 0\lt \eta_0\le1/(1000LW)
```

with the further survival restriction below (3). Take $L$ large enough throughout that $`LR\le1/20`$.

Use four disjoint quarters of $`n=\lfloor N/4\rfloor`$ bits each. At scale $j$ use quarter $`j\bmod 4`$. Within it place $`B_j=\lceil A\log_2 N\rceil L^j`$ disjoint blocks of width $`w_j=\lfloor n/B_j\rfloor`$, stopping with the last $`B_*\le n/W`$. Thus adjacent scales have disjoint variables and

```math
 B_*\gt N/(5LW),\qquad d_0=3rB_*+1\le0.001N .
```

Use the same positive densities and product of random list averages as in [support.md](support.md), with list size $`M_j=\lceil2^{R B_j}\rceil`$. We verify the changed estimates.

**Earlier scales.** When estimating the earlier logarithmic tilt in a current block, only scales $`j-4,j-8,\ldots`$ contribute. The parameter in the bounded differences calculation is at most $`H/(L^2-1)`$. Thus the conditional mean absolute distance of that tilt from one is at most $`R/100`$ for all sufficiently large $L$. At most $`2\delta N/w_j\le20\delta B_j`$ blocks have fewer than half their signs free. The conditional mean of a list summand given any prescribed pattern through $`\lfloor\delta N\rfloor`$ under all earlier densities is at most
   $`2^{20\delta B_j}(1+2R/100)^{B_j}\le2^{R B_j/2}`$.
   As before the list expectation is one. Chernoff with relative tolerance $`N^{-2}`$ and $`A R/2\gt 6`$ yields the simultaneous pattern estimate before trimming.

**Prefixes.** In each scale require a winning listed sign vector $`\sigma`$ such that, writing $`x_i`$ for block $i$ here,

```math
 \prod_{i=1}^{t}Q_{\sigma_i}(x_i)\ge N^{-C_0}2^{t/2}
 \quad(0\le t\le B_j),\qquad
 \prod_{i=1}^{B_j}Q_{\sigma_i}(x_i)\ge 2^{B_j/2} .\qquad (4)
```

Under its product law a fixed vector fails the threshold $`2^{t/2}`$ at a given prefix with probability at most $`e^{-ct}`$ for a constant $`c\gt 0`$, by the clipped log bound. Sum this for $`t\ge\log_2N`$, including the full prefix. For shorter prefixes use $`Q\ge\gamma/(2+\gamma)`$, choosing a fixed $`C_0`$ large enough. The miss probability is $`N^{-\Omega(1)}`$. As in the main construction, the other list averages have pointwise expectation one. Thus the expected product mass lost by requiring a winner at every scale is $`o(1)`$ after summing over scales. Trim and normalize. For each scale the list average of the full products of scores is at least $`2^{B_j/2}/M_j`$ on every retained word. This still gives the degree obstruction since $`R\lt 1/2`$ and $`B_*\gt N/(5LW)`$.

**Sample.** Take $m$ independent samples. Their maximum sampling atom is at most $`2^{-N+2N/W+1}`$. Forbid products of any two or four distinct sample indices with at most $`\eta_0 N`$ minus signs. Condition on all but the last index in a test and use the Hamming ball bound. The union bound succeeds since $`4\delta_0+2/W+H_2(\eta_0)\lt 1`$, with $`H_2`$ binary entropy. The uniform empirical projection cap holds simultaneously by the previous Chernoff argument. Thus we can take $m$ distinct words with these properties.

For every allowed mask the projections of $E$ are distinct. Also each nonidentity product word on the live sites is realized by at most one unordered pair of distinct rows. Two different pairs would violate the two-index or four-index test according as they intersect or are disjoint. Ordinary acceptance on every mask is $`p=m2^{-(N-h)}`$. Word-dependent acceptance is at most $`m2^{(H_2(\eta_0)-1)N}`$ by the Hamming ball bound.

## What the legal rectangles control

Rows of zero probability may be ignored. Remove the two heaviest atoms of $`\mu`$, or all if there are fewer. For each such row the rejected columns partition by first known disagreement into at most $N$ legal rectangles, so their total contribution to signed rejection is bounded by $`2ND`$. If the remaining mass $`\alpha`$ vanishes we are done. Otherwise let $`\nu`$ be the normalized law on the remaining rows. In the original law all three heaviest atoms have weight at least $`\alpha/m`$. We use the third atom in both estimates below.

For $`i\in L_J`$, $`S\subseteq L_J\setminus\{i\}`$, put $`g_{J,i,S}=w_{J,S}-w_{J,S\cup\{i\}}`$. On opposite signs $`y_i=-x_i`$ we have exactly $`T=\sum_S g_{J,i,S} x_S y_S`$. We need the following two bounds, extending the rejected-column calculation of [lift-comparison](../lift-comparison/barrier.md) to arbitrary row laws and vector tests.

```math
 \mathbb E_J\sum_{i,S\ {\rm live}} g_{J,i,S}^2
       \le P(N)mD^2/\alpha .\qquad (5)
```

For every function $f$ from the remaining rows to a finite-dimensional real Hilbert space with $`\|f(x)\|\le1`$,

```math
 \mathbb E_J\sum_{\substack{i,S\ {\rm live}\\ |S|\lt  d_0}}
       g_{J,i,S}^2\|\mathbb E_\nu f(x)x_S\|^2
       \le P(N)D^2/\alpha .\qquad (6)
```

Here and below the notation for live edges requires $`i\notin S`$ and $`S\cup\{i\}\subseteq L_J`$.

**Weak to squared estimate.** For any fixed row set $U$ with $`x_i=a`$ integrate $T$ over $U$ and set the result to zero outside the rejected columns with $`i\in L_J,\ y_i=-a`$. On the $`M\le4^N`$ equiprobable columns the $j$-th largest magnitude is at most $`D\sqrt{2M\mu(U)/j}`$. Indeed at least half of the first $j$ have the same sign and (1) applies to those entries. Thus the squared column norm is at most $`P(N)D^2\mu(U)`$ by the harmonic sum.

**All edges.** Apply this estimate to each of the three heaviest singletons and divide by its squared mass. For a given mask and $`i\in L_J`$, change variables on the opposite rail to the differences $`z_\ell=x_\ell y_\ell`$ for $`\ell\in L_J\setminus\{i\}`$. All three rows use the same function $`\sum_S g_{J,i,S} z_S`$. The difference word includes a minus at $i$, so at most two rows can give accepted columns at each $z$ by the pair property. Their three rejected squared norms together therefore count every squared value at least once. Pay a factor two for fixing the opposite sign. Parseval in $z$ and summation over $i$ give (5).

**Low edges with a row function.** First let $f$ be scalar with $`|f|\le1`$. Fix $`i,a`$ and integrate with weight $`f\mathbf1_{x_i=a}`$ under $`\nu`$, evaluating at $`i\in L_J,\ y_i=-a`$. The rejected part has squared norm at most $`P(N)D^2/\alpha`$. Indeed integrate the positive and negative level sets separately over heights in $`[0,1]`$, using the weak to squared estimate for sets of original mass at most $`\alpha`$, the triangle inequality and division by $`\alpha`$. On all columns in that rail the coefficients in the other signs are

```math
      g_{J,i,S}\,\mathbb E_\nu f\mathbf1_{x_i=a}x_S .
```

The full squared norm averaged over masks and summed over $i$ is at most the bound in (5) by Parseval. For each mask at most a fraction $`2p`$ on the opposite rail is accepted. By Cauchy–Schwarz, each squared coefficient of the accepted part is bounded by $`2p`$ times the full squared norm on the rail for that mask. We require at most $`2^{H_2(0.001)N}`$ coefficients there. Since $`2p m2^{H_2(0.001)N}=o(1)`$, this absorbs the extra factor $m$ of (5). Combine the two parts by the squared triangle inequality and then add the two signs to obtain (6) for scalars.

For vectors project onto a random vector of independent uniform signs in an orthonormal basis. The expected square of the projection of a fixed vector equals its squared norm. The expected maximum of the squared projections of the $`f(x)`$ is $`O(\log(2m))`$ by the sign tail bound $`2e^{-t^2/2}`$, a union bound and integration. Apply the scalar estimate with this random supremum in the normalization and average. This proves (6) with no polynomial dependence on the vector dimension.

### Extending low energies to the full cube

Let $`c_J`$ be the mean of the weights on all live subsets at mask $J$. From (5),

```math
 \mathbb E_J\sum_{S\subseteq L_J}(w_{J,S}-c_J)^2
 \le P(N)mD^2/\alpha .\qquad (7)
```

Indeed the squared edge sum on the subset cube dominates the centered sum by Parseval in the subset indicators. Each nonconstant character contributes at least twice its squared mass to the edge sum.

Use (3) and (6). For $`1\le l\le d_0`$ and $f$ as in (6),

```math
 \mathbb E_J\sum_{\substack{i\notin S\\ |S|\lt l}}
       e_{J,i,S}^2 \|\mathbb E_\nu f(x)x_S\|^2
       \le P(N)\Lambda 2^{\beta l} D^2/\alpha .\qquad (8)
```

The vector moments here are independent of the mask. Also

```math
 \mathbb E_J\sum_{|S|\le d_0}(v_{J,S}-c_J)^2
       \le P(N)2^{h+\beta d_0}\Lambda mD^2/\alpha .\qquad (9)
```

For each $S$, delete its erased positions one by one in increasing order, finishing at $`S\cap L_J`$. Bound the squared difference along this path including the final centered value by $`N+1`$ times the sum of squares. For fixed $J$ each visited edge or final set determines $`S\cap L_J`$, hence is counted at most $`2^h`$ times. Apply (7) to the final values and (3) followed by (5) to all the edge squares.

## Passing a polynomial through the multiplier

For a vector-valued polynomial $`F_0`$ put

```math
 W_J F_0(x)=\sum_S v_{J,S}\widehat F_0(S)x_S .
```

We use this operator only through degree $`d_0`$. Let $`\|F_0\|_{2,u}=1`$, $`\deg F_0\le l-1`$ and $`\sup_{x\in{\rm supp}(\nu)}\|f(x)\|\le U`$. For a scalar function of the mask we will use the following estimate in $`L^2`$.

```math
 \big\|\mathbb E_\nu\langle f,W_J(x_iF_0)-x_iW_J F_0\rangle\big\|_{2,J}
       \le P(N)U\,2^{\beta l/2}\sqrt{\Lambda/\alpha}\,D .
 \qquad (10)
```

For a term at $S$ missing $i$ the difference uses $`-e_{J,i,S} x_{S\cup\{i\}}`$, so apply (8) to $`x_i f/U`$. A term at $`S\cup\{i\}`$ uses $`e_{J,i,S}x_S`$, so apply it to $`f/U`$. In both cases Cauchy–Schwarz uses $`\sum_S\|\widehat F_0(S)\|^2=1`$. The case $`U=0`$ is immediate.

The same inequality holds with multiplication by $`x_i`$ replaced by a degree at most $r$ polynomial $`A(x)`$ of linear operators, provided each coefficient operator has norm at most one and $`\deg F_0+r\le l`$. The domain and target may differ. Indeed there are $`N^{O(r)}`$ coefficients. For each, move the constant operator onto $f$ by its adjoint and telescope the difference through at most $r$ successive sign multiplications. The intermediate polynomial still has uniform squared norm one, and the other multiplications on $f$ preserve its norm. All intermediate degrees before one multiplication are at most $`l-1`$. The resulting factor is polynomial since $r$ was fixed before $N$.

### A sequence of polynomial vectors and row functions

Write $`Q_\sigma=\|q_\sigma\|^2`$ on one block with

```math
 q_\sigma=\frac{(1+\sigma p_{\rm block},\sqrt{\gamma})}
                  {\sqrt{1+V+\gamma}} ,
```

where $`p_{\rm block}`$ is the degree $r$ projection of the odd function and $V$ is its uniform second moment. At scale $j$ and prefix length $t$, define a vector polynomial $`F_{j,t}`$ by taking the direct sum over list **indices** of the tensors

```math
             M_j^{-1/2} b_{\sigma,t},\qquad
 b_{\sigma,t}(x)=\bigotimes_{i=1}^t q_{\sigma_i}(x_i) .
```

The empty tensor is one. Each $`F_{j,t}`$ has uniform squared norm one by the product rule on disjoint blocks. It has degree at most $`rt`$. Appending the next block uses the operator $`A(x)`$ taking each component to its tensor with the corresponding $`q_{\sigma_{t+1}}`$. This has degree at most $r$. Each coefficient operator has norm at most one since each coefficient vector of each $`q_\sigma`$ has norm at most one by Parseval, and the components are orthogonal.

For each row fix one winning index at each scale as in (4), using the same choice for all prefixes and all masks. Define $`V_{j,t}`$ to be zero away from that index and there to equal $`\sqrt{M_j}\, b_{\sigma,t}/\|b_{\sigma,t}\|^2`$. Then

```math
 \langle V_{j,t},F_{j,t}\rangle=1,\qquad
 A(x)^* V_{j,t+1}(x)=V_{j,t}(x),\qquad
 \|V_{j,t}(x)\|\le P(N)2^{RB_j/2},
 \qquad
 \|V_{j,B_j}(x)\|\le 2^{1-(1/4-R/2)B_j}.
 \qquad (11)
```

The adjoint identity follows by cancelling the squared norm of the appended vector. The last two bounds follow from (4). We may use tensor products of the pairs at adjacent scales. Their variables are disjoint so the uniform squared polynomial norm stays one. The pointwise pairings, the adjoint identity for appending on one side and the product bounds for the row functions hold in the tensor product.

For each such pair $`(F,V')`$ track the scalar
$`\Phi_J(F,V')=\mathbb E_\nu\langle V', W_J F\rangle`$.
One append changes it by exactly the expression inside the norm in (10) with $A$ in place of $`x_i`$, $`F_0`$ the preceding polynomial and $f$ the new row vector. This uses the adjoint identity in (11). Erasing the last appended factor is the same comparison in reverse. Inserting or dropping a whole **empty prefix** pair costs zero, also in a tensor product, since its polynomial vector is constant and its pairing is pointwise one.

**Start.** Start at $`w_{J,\varnothing}`$ and build the first scale block by block. Both $`B_0`$ and the degree used here are $`O(\log N)`$, so the bound for each change in mask norm is $`P(N)\sqrt{\Lambda/\alpha}\,D`$.

**Moving to a finer scale.** Holding full scale $j$, append the next scale to completion and then remove scale $j$ in reverse order. Put $`b=B_j`$, so $`B_{j+1}=Lb`$. We may use $`l=r(1+L)b\le d_0`$ in (10). The unchanged full scale has at least $b$ blocks. The factor $`U2^{\beta l/2}`$ is bounded by

```math
 P(N)2^{-(1/4-R/2)b+RLb/2+\beta r(1+L)b/2}\le P(N)
```

by our choices. Thus every change has the same polynomial bound as before.

**Last scale.** At the last full scale replace $`W_J`$ by $`c_J`$ times the identity. For a unit polynomial in uniform squared norm the pointwise norm of the error is at most $`(\sum_{|S|\le d_0}(v_{J,S}-c_J)^2)^{1/2}`$ by coefficient Cauchy–Schwarz. Multiply by the bound for the last row vector in (11) and use (9). The extra factor beyond $`P(N)\sqrt{\Lambda/\alpha}\,D`$ is at most

```math
              2^{1-(1/4-R/2)B_*+(h+\beta d_0+\log_2m)/2}\le1
```

eventually, since $`h\le B_*/200`$, $`\log_2m\le B_*/200+O(\log N)`$ and $`\beta d_0\le0.03 B_*+1`$. The final pairing is exactly $`c_J`$.

There are $`O(N)`$ changes. The triangle inequality gives

```math
       \|w_{J,\varnothing}-c_J\|_{2,J}
                  \le P(N)\sqrt{\Lambda/\alpha}\,D .\qquad (12)
```

## Signed rejection and independent stars

Subtract $`c_J`$ from all weights at the mask. This changes the kernel by $`c_J\prod_{i\in L_J}(1+x_i y_i)`$, zero on the rejected columns for every row. The new integral on **all** columns under $`\nu`$ has absolute value at most (12) by averaging the signs. Its full squared norm is bounded by (7), using Parseval in $y$ for each row. By Cauchy–Schwarz its absolute integral over accepted columns is at most $`P(N)\sqrt{p m/\alpha}\,D`$. Since $`p m=o(1)`$, subtracting this term, multiplying by the actual remaining mass $`\alpha`$, and restoring the first two rows proves the claimed bound. This argument uses the accepted set of the stated disjunction in the pair test. The bound (1) was required only on rejected columns.

For independent stars with rate $`\rho\gt 0`$ sufficiently small, condition on $h$, of probability $`t_h`$. If $`D_{\rm all}`$ is the constant for the whole mixture, (1) gives $`D_h\le D_{\rm all}/\sqrt{t_h}`$ on each conditional test by restricting the columns to that count. Sum the conditional estimates for $`h\le\eta_0 N`$ after multiplying by $`t_h`$. The sum of the square roots is at most $`\sqrt{N+1}`$. For the tail use at most $`Nm`$ legal rectangles by splitting first by row and then by first disagreement, giving contribution at most $`\sqrt{Nm\Pr[h\gt \eta_0 N]}\,D_{\rm all}`$ directly by (1) on tail columns. This is negligible for instance if $`2\rho^{\eta_0}\lt 2^{-2\delta_0}`$ by a subset union bound. This proves (2) for these rates. Ordinary acceptance is at most $`m((1+\rho)/2)^N`$, exponentially small for sufficiently small $`\rho`$. The same conditioning permits the quantitative version with a common $`\Lambda`$ for the small counts.

## Weights chosen by querying the mask

With the same support, fix $h$ as above and suppose the entire array of low weights is chosen by a decision tree using at most $`q\le N/4`$ adaptive queries to the mask bits. The tree may know $h$. Only the entries on live sets must agree with its output. Then

```math
                    |T(E,B)|\le P(N)2^{3q/2}D .\qquad (13)
```

This includes all $`O(\log N)`$ queries with polynomial cost, and $`o(N)`$ queries with subexponential cost. It extends to independent stars as above. The bound uses one tree selecting the **whole** array. Different trees for different entries can collectively use many more positions.

In the construction require (4) for the products of $`\min(2,Q_{\sigma_i})`$ as well. The same proof already gives this stronger property since these are the exponentials of the clipped log scores. Condition on a possible transcript, with set $Z$ of sites found erased and $`z=|Z|`$. The unfixed mask bits are uniform with the remaining count of stars. All column atoms on this transcript have equal probability in the conditional law. Use just the subsets of $`[N]\setminus Z`$ in (3), (8), (9) and (10). For such a set of size $`k\le d_0`$, conditional survival is at least $`(1-2\eta_0)^k`$ since $`N-q-d_0\gt N/2`$ and the remaining erasure count is at most $`\eta_0 N`$. Hence the transcript weights extend with $`\Lambda=1`$ on this reduced cube. The first estimates (5) through (7) apply directly on the conditional domain, with the conditional rectangle constant. Every live subset is still in the reduced cube.

At each scale omit the at most $z$ blocks intersecting $Z$, keeping the order of the others. Each original prefix product after omissions is at least $`2^{-z}`$ times its clipped lower bound, since each omitted clipped factor is at most two. Use the same winning index. In (11) the row norm increases over the stated bound by a factor at most $`2^{z/2}`$ per scale. This also covers an empty remaining product. At most two scales appear at once, so the conditional signed bound costs at most $`P(N)2^z`$ times the conditional rectangle constant. The loss is paid in each summand of a telescoping sum, with no multiplication of losses across steps. For transcript probability $`p_t`$, the conditional rectangle constant is at most $`D/\sqrt{p_t}`$. Summing and using $`\sum_t\sqrt{p_t}\le2^{q/2}`$ proves (13).

This also illustrates a limitation of (3) on the original mask space. Fix distinct $`i,j`$ and $`1\le h\le\eta_0 N`$. Take

```math
             w_{J,S}=\mathbf1_{j\in J}\mathbf1_{i\in S} .
```

No finite $`\Lambda`$ works for (3) when $`d_0\ge2`$. Along the path from the empty set to $`\{j\}`$ to $`\{i,j\}`$ to $`\{i\}`$ all three live edge differences vanish identically. Thus (3) would force the two endpoints equal on every mask. But they differ when $j$ is erased and $i$ survives. One mask query suffices for (13).

## What remains

Arbitrary mask dependence beyond these conditions remains open here. The proof also uses the diagonal form of $T$ essentially in moving one sign through $`W_J`$. We have no obstruction here for an arbitrary matrix, and no subexponential formula for this support. The upper bound on a **method of charging partitions** is compatible with exponential formula size.

### Local checks

[Append.lean](Append.lean) verifies the two character terms, one coefficient Cauchy inequality, normalized tensor cancellation, the identity for the change of pairing in (11) and the final contradiction around the mask square. [masks.py](masks.py) checks ten rational tensor stages and 1536 multiplier changes, then computes (1) exactly for three kernels on four rows and 192 columns. It tests the centered kernel and failure of (3) in the one-query case. These tests illustrate local operations. The asymptotic theorem and its probability estimates are hand arguments.
