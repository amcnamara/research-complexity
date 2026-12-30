# Conflicting selectors in the signed derivative

**Necessary condition.** A graph at counting cost needs almost the full space of mixed prices carried by labels used on many selectors. Even **after summing** those labels with their actual signs, nearly every tested cell in nearly every mode needs a response of nearly full rank across *each* separation of the three price groups. This strengthens the mixed row rank test in [paired-chains, Sections 2–5](../paired-chains/reuse.md) at `b0756cfbadd5e33e413c54979c9e52bd39c4b310`. It does not give a super-counting bound. Section 5 identifies the obstruction.

## 1. One objective space

Use exactly the [paired projection and independent coordinates (2)–(3)](../paired-chains/control.md), including [the exposed prefix face](../payment-cuts/chains.md) at `d6ccfbb2e904e947e8e6b5252310d4389e23e07e`. Take binary logs, $`D=n(n+1)/2`$, $`B=\ell=\lceil\log n\rceil`$ blocks, even $`h=\Theta_A(\ell^3)`$ chains per block, $`E=h/2`$ pairs, $`z=\Theta_A(n/\ell^4)`$ as there, $`m=hz`$, and **both** partners in **every** pair have $`p=\lfloor z/\ell\rfloor`$ anchors and $`q=z-p`$ items. Keep all threshold products within each matched pair. Payload $s$ has $`k_s=(s-1)m`$ selectors (modes) $`\alpha\to s`$. Thus

```math
 M=\sum_{s=2}^B k_s=\binom B2m,\qquad T=Ep^2,\qquad
 L=(B-1)T=\Theta_A(D/\log^6 D),\qquad MT=\Theta_A(D^{3/2}/\log^6 D).
```

Write $`X_{\alpha e i},Y_{\alpha e j}`$ for the two length scores less their values at zero. The offset $`a_\alpha`$ includes both zero-length values for all pairs. For $`0\le i,j\le p`$ let $`C_{seij}=\sum_{a\le i,b\le j} w_{seab}`$ on the positive threshold indices. The border of $C$ is zero, as are the two private scores at length zero. With endpoint prices $`e_0,e_1`$, the scalar is

```math
 F=\max\left\{e_0,e_1,\max_{\alpha\to s}
 \left(a_\alpha+\sum_{e=1}^E\max_{i,j}
 \{X_{\alpha e i}+Y_{\alpha e j}+C_{seij}\}\right)\right\}.             \qquad (1)
```

Here the outer mode maximum ranges over all payloads too. In particular the same selector supplies **both** lengths in every pair. The private positive scores and the $L$ interior entries of $C$ are independent. Take successive differences on private anchor prices and double differences on mixed prices. The mode and endpoint offsets are independent as well. Near any parent tag keep each item choice strict at every length. In that chart these changes have a common linear section. All tests below fit by taking sufficiently small common units. One may also apply a fixed generic perturbation in the full chart. This is a restriction of the real objective, with no independent table per selector.

## 2. A family of crossed prices

Fix a cell $`v=(s_*,e_*,i_*,j_*)`$ with both lengths positive and **any** mode $`\beta\to s_*`$. For every block and pair choose an arbitrary permutation $`\pi=\pi_{se}`$ of positive lengths. Call $`(i,\pi(i))`$ matched within that table. Give these entries price 24. Split the other interior entries across all tables, omitting $v$, into two almost equal sets of sizes $a,b$. Price each by an independent bit times 8. If $v$ was omitted from these unmatched entries give it price 8. Thus

```math
 a+b=(B-1)Ep(p-1)-\mathbf 1_{\{j_*\ne\pi_{s_*e_*}(i_*)\}}=(1-o(1))L.
```

Take endpoints $`0,-1`$, every mode offset $`-2`$, and every unspecified **positive** private length price $`-40`$. In each payload reserve $`2p`$ different modes other than $`\beta`$ for the next two tests. This fits since $`k_s\ge 2p+1`$ for large $n$.

* On the first $p$ reserved modes use one fixed column $j$ per mode. In every pair set $`Y_j=-2`$. At each entry $`(i,j)`$ of the first set use an independent private bit to set $`X_i=-2`$ when on. The matched row stays disabled. The pair earns 4 exactly when some private bit and its table bit are both on, and zero otherwise.
* On the next $p$ use one fixed row $i$ per mode. Put $`X_i=-2`$ and use independent $Y$ bits on the second set of entries in that row. Again a pair earns either 4 or zero.
* On all remaining modes except $`\beta`$, for every pair and positive $i$, use independent bits to set $`X_i=-8`$ and $`Y_{\pi(i)}=-8`$ respectively when on. The pair earns 8 exactly when the two sets intersect under $`\pi`$. Even two active but unmatched lengths earn at most $`8-16`$. This gives each private side
  $`N=(M-2p(B-1)-1)Ep=\Theta_A(D/\log D)`$ bits facing the other.

Compare two executions. Mode $`\beta`$ starts disabled. In the second execution change just its two indicated positive scores at $`e_*`$ to $`(3-C_v)/2`$ each. Its total score goes from $`-2`$ to 1, and its unique selected positive pair is $v$. This change is independent of every bit. A hit in any test above gives some other mode score at least 2 in **both** executions. Without any hit the winning endpoint gives way to $`\beta`$. A common sufficiently small perturbation preserves every strict separation, including across sums of pairs. When some other modes tie for first, the same list of other alternatives with the same scores is present on both sides. Resolve all nonidentical ties generically and coherently. Hence the difference of mixed gradients is exactly

```math
 e_v^* K,\qquad K=
 \mathrm{DISJ}(X_1,Y_1)\,\mathrm{DISJ}(X_2,C_2)\,\mathrm{DISJ}(Y_3,C_3),       \qquad (2)
```

where $`e_v^*`$ reads mixed coordinate $v$, disjointness is 1 for no intersection and 0 otherwise, and subscripts distinguish the bit lists of lengths $`N,a,b`$ respectively. All three groups vary independently. In particular, scores offered by different selectors never combine into a hit.

## 3. Measuring simultaneous interaction

Regard a real response on this grid as a tensor on three spaces of dimensions

```math
 d_X=2^{N+a},\qquad d_Y=2^{N+b},\qquad d_C=2^{a+b}.
```

For a tensor $H$ let $`\sigma(H)`$ be the minimum of $`\sum_i \dim U_i/d_i`$ over three subspaces $`U_i`$, one on each side, such that $H$ belongs to the **sum** of their three slice spaces. For example the first space is $`U_X\otimes\mathbb R^{d_Y}\otimes\mathbb R^{d_C}`$. This cost is invariant under separate invertible linear maps. Adding subspaces gives subadditivity. Using just one side bounds the cost above by the rank of that flattening divided by its row dimension. Every nonzero scalar multiple has the same cost.

**Fact.** $`\sigma(K)=1`$. Each disjointness matrix is a tensor power of the invertible matrix with rows $`(1,1),(1,0)`$. Changing coordinates on one end of each edge gives the rectangular matrix multiplication tensor

```math
 H=\sum_{u,w,t} e_{uw}\otimes e_{ut}\otimes e_{wt},
 \qquad (u,w,t)\in [2^N]\times[2^a]\times[2^b].
```

Each flattening has orthogonal rows of equal norm. If $`P_i`$ is orthogonal projection on $`U_i`$ in its own factor, then $`\|P_iH\|^2=(\dim U_i/d_i)\|H\|^2`$. The commuting complementary projections have product killing $H$ for any slice cover. Decompose orthogonally into the eight joint projection spaces. Each occupied space is counted at least once by $`\sum_i\|P_iH\|^2`$. This proves the lower bound, and a full side attains it. This elementary use of flat marginals is related to [Christandl, Lysikov and Zuiddam, Example 24 and Lemma 28](https://arxiv.org/pdf/2012.14412v3). The proof here keeps the sum of fractions and applies directly over the reals.

## 4. Charge after cancellation

Take one arbitrary signed affine graph with $G$ physical binary maxima exact in open neighborhoods of all the probes. For bounded uniform absolute error on **all** real prices, first divide evaluations along each ray by its scale and take the limit. Dropping the affine constants gate by gate gives an exact homogeneous graph for (1) with no extra labels. A graph for full correlation support would also restrict to this test. Take the one-sided directional derivative at an exposing objective of the prefix face and substitute the projected prices. At a strict comparison keep the selected derivative and at equality take their maximum. This direction of restriction needs at most the original labels.

Normalize in any topological order to gaps $`s=Uw+Nh+c`$, hinges $`h=[s]_+`$ and scalar $`l^\top w+o^\top h+c_0`$, where $w$ now denotes the entire input, and $N$ here denotes a strictly lower triangular matrix. Fix **one** generic baseline with branch bits $t$ and matrix $S$ of gap derivatives in the mixed coordinates. At an execution with bits $u$ put

```math
 A=o+N^\top\mathrm{diag}(u)A,\qquad z_g=(u_g-t_g)A_g .
```

Write $`Z_{\beta v g}=z_g^+-z_g^-`$ as a tensor over the bit assignments, taking the second execution minus the first. For the finite grid and baseline avoid every proper affine tie hyperplane of every branch substitution using a common generic shift. A persistent tie has identical local affine values and derivatives and can use a fixed slot. For any mixed direction $x$, the hinge derivative change from baseline solves $`R=\mathrm{diag}(u-t)Sx+\mathrm{diag}(u)NR`$. Applying the adjoint and differencing the two executions gives

```math
 \sum_g Z_{\beta v g} S_g x=x_v K .                                    \qquad (3)
```

This is the [parent switch identity](../paired-chains/reuse.md#2-a-common-matrix-of-gap-slopes) twice. It includes every direct affine bypass and every signed path after reconvergence. The adjoint may depend on distant decisions. The baseline need not itself answer a query.

Partition the physical labels into $r$ nonempty blocks $J$ in any way. Measure each block by its **net** tensor-valued linear map

```math
 H_{\beta v J}(x)=\sum_{g\in J} Z_{\beta v g} S_g x.
```

Fix $`0\lt\eta\lt1`$. Call a block high at $`(\beta,v)`$ if for some $x$ its net response has $`\sigma\ge\eta/r`$. All the low blocks together have cost less than $`\eta`$ in every direction. Consequently the high sum has cost at least $`1-\eta`$ whenever $`x_v\ne0`$. All three flattenings meet the corresponding rank fractions **in the same direction**.

**Distinct payments.** Choose one allowed $`\beta`$ for each $v$. Let $`V_J`$ be the span of the mixed covectors of $`H_{\beta v J}`$ (one row per bit assignment) over the chosen tests where $J$ is high. Then all $L$ cells can be assigned to blocks high at their test, with at most $`\dim V_J\le |J|`$ assignments to $J$. Indeed, the covectors of the high sum at each test span $`e_v^*`$, since their common kernel is contained in $`\{x:x_v=0\}`$. Express each coordinate covector in the concatenated bases of the high blocks at that cell. Stacking gives an identity matrix as coefficients times basis rows. Cauchy–Binet gives $L$ independent rows whose coefficient minor is invertible. A nonzero determinant term makes the assignment. With singleton blocks this selects $L$ **different** labels with independent baseline slopes and each assigned $`Z_{\beta v g}`$ has rank at least $`\eta d_i/G`$ on every side $i$. Ignoring $t$ bits of one side repeats rows and costs a factor $`2^t`$ in rank. A polynomial budget therefore permits only $`O(\log n)`$ ignored bits per side at fixed $`\eta`$.

## 5. Many selectors even after signed summation

Say $J$ is wide if it is high for some cell on each of more than $b_0$ different selectors. Let $W$ be the union of all wide blocks, **fixed over the entire experiment**. For each $`\beta`$, let $`U_\beta`$ span the baseline rows of all other blocks high anywhere on that selector. Then

```math
 \sum_\beta \dim U_\beta\le b_0 G,\qquad
 \sigma\left(\sum_{J\subseteq W} H_{\beta v J}(x)\right)\ge1-\eta
 \quad (x\perp U_\beta,\ x_v\ne0).                                    \qquad (4)
```

The sum is over whole blocks. Each nonwide block pays its size at most $`b_0`$ times. Its contribution either vanishes in these directions or is low. Equation (3) and subadditivity prove (4). There is no deletion of unfavorable signed terms inside $W$.

In particular, with $`G=O(D\log D)`$ and $`b_0=o(n/\ell^7)`$, we have $`b_0G=o(MT)`$. Among the $MT$ selector-cell tests, at most $`b_0G`$ have $`e_v^*\in U_\beta`$. On every other test (4) is nonvacuous. Taking $`\eta=1/\ell`$ forces near-full simultaneous ranks on the **combined** wide response. Also let $V$ span all mixed covectors of that combined response and $`E_s`$ be the full $T$-dimensional coordinate space of payload $s$. By the kernel argument $`E_s\subseteq V+U_\beta`$ for every $`\beta\to s`$. Thus

```math
 \sum_s k_s\left(T-\dim(V\cap E_s)\right)\le b_0G.
```

Beyond the first $`\epsilon B`$ blocks, $`k_s=\Omega_A(\epsilon n)`$. Their total deficit is $`o(L)`$ for fixed positive $`\epsilon`$. Letting $`\epsilon`$ tend to zero gives $`|W|\ge\dim V\ge(1-o(1))L`$. This holds for singleton blocks, or after first combining arbitrary groups of labels. The argument works after any affine redesign, with transported price directions and probes chosen after the graph.

**Uniformity over the matchings.** There are two useful choices of the quantifiers. Include any finite family of contexts, each specifying one entire grid per selector and cell, for example all permutations and assignments of the reserved modes. Use the same generic shift, baseline and graph throughout.

* Defining high on a selector by existence of a high test in **any** context makes (4) hold with one $W$ and the same exceptional spaces for **every** context. The proof and budget are unchanged.
* Alternatively put any probability law on the contexts, purely to measure frequency. For each block count the expected number of selectors with some high test in the drawn context. Use the same cutoff $`b_0`$ on this count for the fixed set $W$, and form $`U_\beta`$ separately in each context. Then (4) holds pointwise with $`\sum_\beta\mathbb E\dim U_\beta\le b_0G`$ in place of the deterministic budget. This follows by summing the block costs before taking expectations. The estimate on $`\dim V`$ holds with $V$ spanning the net over all contexts, since the same per-selector deficit is bounded by every corresponding exceptional dimension. For example $`b_0=M/\ell^9`$ costs $`O_A(MT/\ell)`$ exceptional tests in expectation at counting size. Under uniform contexts the wide blocks each have high tests on more than a $`1/\ell^9`$ fraction of all context-selector pairs.

**Missing implication.** Exponential flattening ranks of the combined responses need not be purchased separately for different cells. A shared final decision can transmit an interaction to many earlier labels. To gain over counting by this route one needs a family of refinements on which the *actual net sum* of the widely used blocks fails (4) in directions surviving the narrow spans, or another obstruction to simultaneous reuse. [One counting-cost graph](routing.md) answers every permutation, bit choice and sentinel on this same price space. The actual rank demand therefore coexists with counting cost on these tests. [A baseline transformation](baselines.md) shows why one label per cell can transmit even the full tensor and states when this can be imposed by redesign. [Signals.lean](Signals.lean) checks the subadditivity step of (4) given the net decomposition and individual bounds. The tensor, span and counting arguments are on paper.
