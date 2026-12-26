# Matching bounds for clipped answers

Let $`N=\binom V2`$, $`1\le q=O(\log N)`$ and use the [pointwise middle-third law and costs](marked.md#transfer-to-exact-positive-bands). Put $`\ell=\log_2 N`$ and

```math
a=\min(q,\lfloor\log_2\ell\rfloor),\qquad
C=2^a-1+\ell\sqrt{q-a}.
```

Fix $`1\le D\le \ell^b`$ for any fixed $`b\ge0`$. If the continuation is a positive combination of weight cuts and answers exact on intervals of at most $D$ weights, clipped to zero below and one above, then

```math
\gamma_N=O(DC/N). \qquad (11)
```

This includes comparisons using any number of correlated synthetic ranks. Conversely, if positive answers of width $D$ exist at every start and all large orders with one polynomial degree, such a comparison attains $`\Omega(DC/N)`$ with polynomial **worst-case** cost. No separate ordinary-size assumption enters either implication. Ordinary polynomial HC size itself supplies the answers at $`D=1`$ by [known-weight complementation](../sim-limit-advantage/groups.md) at `28671e5f1665534ec0cc6654c357d9a27845a4c8`.

## Provisional labels and product inputs

Use the [parent provisional model](../sim-limit-advantage/hidden.md#continuations-covered) at that revision. For each draw and fixed transcript $t$, denote the label-zero and label-one responses by $`U_t,V_t`$. The actual response uses the true label. Require $`U_t`$ increasing, $`U_t\le V_t`$ and

```math
x\le z,\quad |z|\ge |x|+D
\quad\Longrightarrow\quad V_t(x)\le U_t(z).
```

These properties hold for the specified clips. For a clip starting at weight $l$ with $`d\le D`$ layers, its provisional responses are $`[W\ge l+d]`$ and $`[W\ge l]`$ at weight $W$. Positive composition preserves the comparison. Only for the final placement step do we require that on each fixed weight and label the two provisional responses have constant-depth signed descriptions of polynomial mean total size over all prefixes, weights and labels. These are just constants for the clipped construction.

After the truncation of [the transfer](marked.md#transfer-to-exact-positive-bands), use its pool of $`L=\Theta(N)`$ positions with all other pins fixed. Include any extra descriptions in the truncation. For a draw define

```math
U(x)=U_{T(x)}(x),\quad h(x)=V_{T(x)}(x)-U(x),\quad
g_e(x)=(1-b_e(x))\Delta_e U(x).
```

Here $T$ is the actual transcript and $`b_e`$ is the marking probability in [(5)](marked.md#conditional-bias-and-a-replacement-for-the-read-set). If the transcript changes across that bit, $`b_e=1`$. Otherwise $U$ increases weakly on the edge. Thus $`g_e\ge0`$ even though $`\Delta_e U`$ may be negative. Averaging the product input at $p$ uniform in $`[5/32,3/16]`$ gives

```math
\mathbb E \sum_e g_e(X)=O(C). \qquad (12)
```

Indeed the mean of the sum of the unweighted differences at each $p$ is the derivative of $`\mathbb E_p U(X)`$. Its integral is at most one. The marked sum has mean of magnitude $`O(C)`$ by [(9)](marked.md#use-the-moments-before-selecting-a-prefix) with response $U$. The shorter density interval has fixed positive length and the absolute bound there follows from that on $I$. The draw and pins do not change with $p$.

## A short path of unmarked increments

The marked set need not leave any conditional product law on the unmarked positions. We can still use a rising path. Starting at $`x_0`$ with at least $D$ zeros, let $`x_i`$ go to $`x_{i+1}`$ by changing one zero at $`e_i`$ to one. For any such path of length $D$,

```math
h(x_0)\le \sum_{i=0}^{D-1}g_{e_i}(x_i)
      +h(x_0)\sum_{i=0}^{D-1} b_{e_i}(x_i). \qquad (13)
```

If the total marking is at least one this follows immediately. Otherwise every step has marking below one. The transcript is then fixed on the path and all $U$ increments are nonnegative. Their sum is at least $`h(x_0)`$ by the provisional endpoint comparison. Each residual multiplier is at least one minus the total marking. This proves (13). The factor $`h(x_0)`$ in the second term will allow us to absorb that cost.

Fix $p$ and the draw. Take $`X_0=X`$ from the product law, restrict contributions to the event $`\mathcal A`$ where $`\big||X|-pL\big|\le L^{2/3}`$ and at each step use fresh randomness to choose a uniform remaining zero. Paths on $`\mathcal A`$ have at least $`L/2`$ available choices throughout. For each $`0\le i\le D`$ and every nonnegative function $`\phi`$,

```math
\mathbb E_p[[\mathcal A]\phi(X_i)]\le 2\mathbb E_p\phi(X). \qquad (14)
```

To see this, condition on the initial weight $j$. The new word is uniform on weight $`j+i`$ by symmetry. For binomial masses $`\pi_j`$, the ratio $`\pi_j/\pi_{j+i}`$ on the initial window is a product of at most $D$ factors

```math
\frac{(k+1)(1-p)}{(L-k)p}=1+O(L^{-1/3}),\qquad j\le k\lt j+i.
```

Thus it is at most two eventually, uniformly in the indicated parameters. There is no weighting by the initial label in this change of measure.

Conditional on the path so far, the next edge is uniform among the remaining zeros. The first sum on the right of (13), restricted to $`\mathcal A`$ and averaged, is bounded by

```math
\frac{4D}{L}\,\mathbb E_p\sum_e g_e(X)
```

using (14). To bound the second sum put $`R(x)=\mathbb E[|Q|[|Q|\gt C_1\ell]\mid X=x,p,\text{draw}]`$ for the marked set of (5). By [(6)](marked.md#conditional-bias-and-a-replacement-for-the-read-set),

```math
\sum_e b_e(x)\le (C_1\ell+R(x))/\theta,\qquad
\mathbb E_p R(X)=O(L N^{-6}).
```

The same uniform-zero average, keeping $`h(X_0)`$ on the first term and using $`h(X_0)\le1`$ and (14) on the second, costs at most

```math
\frac{2D C_1\ell}{L\theta}\mathbb E_p h(X)
+O(D N^{-6}/\theta).
```

The coefficient of $`\mathbb E_p h`$ tends to zero. The probability of missing $`\mathcal A`$ is at most $`2\exp(-2L^{1/3})`$. After absorption and integration, (12) therefore gives

```math
\mathbb E h(X)\le O(DC/N). \qquad (15)
```

This bound only used the order conditions on the provisional responses.

## Put both labels at the same weight

Now take the [paired pool placements](../sim-limit-advantage/hidden.md#force-both-labels-at-the-same-weight) and [fixed-weight hiding argument](../sim-limit-advantage/hidden.md#hide-the-placement-keeping-the-weight-index) at `28671e5f1665534ec0cc6654c357d9a27845a4c8`. They hold on the shorter interval used here. To recall the parameters, plant on $`v=4\lfloor V^{1/6}/4\rfloor`$ vertices a graph with a clique on $`v/4`$ vertices or a bipartite graph of the same edge count as the original internal sample. Join the pool to a forced clique of size $`\lceil V/2\rceil-v/4`$ and isolate the rest. Both words are in the middle third, with the intended HC labels except on probability $`o(1/N)`$.

The number of possible prefixes is still polynomial because $`2^q=N^{O(1)}`$. Form the composed provisional responses at each total weight by expanding the frozen paths and using the supplied descriptions. This keeps constant depth and polynomial total size after truncation. The same switching estimate leaves at most $`V^{1/100}`$ relevant positions per description on an intermediate set of order $`\Theta(V^{7/8})`$ with failure $`O(V^{-6})`$. Select the actual weight index before thinning to $v$ vertices. Two surviving positions for either response cost $`O(V^{2/100}(v/V^{7/8})^3)=o(1/N)`$. Given the final subset, exterior and internal count, the event of at most one relevant position for each chosen description is determined without revealing the internal arrangement. A uniform original slice and either uniformly relabelled replacement have the same one-position marginals. Therefore the mean difference of the two placed responses is at most $`\mathbb E h(X)+o(1/N)`$. Pointwise success makes it at least $`\gamma_N-o(1/N)`$ including truncation. This proves (11). An unrestricted positive continuation without the provisional conditions instead has the [exact band necessity (10)](marked.md#transfer-to-exact-positive-bands).

## A single construction on both sides of the crossover

Use the [nested tests](../sim-limit-adaptive/depth.md#one-ordered-family-in-a-single-draw) at `dc9018452b80c90e65647525126fa18dd97fe2f2` and the [fresh comparison](../sim-limit-advantage/groups.md#compare-at-the-selected-index) at `28671e5f1665534ec0cc6654c357d9a27845a4c8`. Always reserve **at least one** NOT for the fresh comparison. More precisely, take

```math
s=\min(q-1,\lfloor\log_2\ell\rfloor),\qquad
k=2^s,\quad K=\max(1,k-1),\qquad u=q-s .
```

Then $`k\le\ell`$, $`1\le u=O(\ell)`$ and $`k\sqrt u=\Theta(C)`$. Indeed through the crossover $`u=1`$ and $`k=2^{q-1}`$. Above it $`k=\Theta(\ell)`$ and $`u=q-a\ge1`$.

A family of nested tests has indices $`1\le j\le K`$. For each slot sample a uniform input position and an independent integer uniform in $`[1,2(K+1)]`$. Use one if the integer is at most $`K+1-j`$, the sampled bit up through $`2(K+1)-j`$, and zero thereafter. Use the same choices for each index within the family, independently across slots. Each test is an OR of $`2^k`$ ANDs of $k$ slots. Its acceptance probability at weight $W$ is

```math
p_j(W)=1-(1-z_j^k)^{2^k},\qquad
z_j=\tfrac12(1+W/N-j/(K+1)).
```

When $`s\ge1`$, find the bucket $T$ counting true tests in one family with $s$ NOTs by the positive prefix comparisons of [(17)](../sim-limit-adaptive/depth.md#one-ordered-family-in-a-single-draw). Then use $u$ fresh independent families, each time asking the test at $`j=\min(T+1,K)`$. The guard uses only the complemented bucket bits and the fresh family. OR over bucket indices $t$ the AND of $`[K-T\ge K-t]`$ and the test at $`\min(t+1,K)`$. By nesting the least qualifying $t$ controls the OR. Freezing any prefix therefore leaves a depth-two test. When $`s=0`$, omit the search, set $`T=0`$ and use index one directly. In this case $`q=k=K=u=1`$.

At any fixed central word, choose an index $j$ nearest to the density in the grid $`j/(K+1)`$. When there is a search the event $`T=j-1`$ has probability bounded below by a positive constant. Over the interval of synthetic weights $`W-D`$ through $`W+D`$ the derivative of $`p_j`$ is $`\Theta(k/N)`$. For growing $k$ the slot parameter is $`1/2+O(1/k)`$ there and between the chosen point and the preceding one when available. Hence $`2^k z_j^k=\Theta(1)`$ and differentiating gives the estimate. Integrating across the grid spacing gives the bucket probability, using $`1-p_1(W)`$ for the first bucket. For bounded $k$ the arguments remain in a compact subinterval of $`(0,1)`$ and the same bounds hold with constants. With no search the useful index is always used.

Conditional on the bucket and word, the real count is binomial with parameters $`u,p_j(W)`$ at the selected index. Use fresh randomness to draw $u$ independent uniform quantiles and store for each index the first integer weights at which its probabilities reach them, with missing mark $`N+1`$. The synthetic count of marks at or below $W$ therefore has the same binomial law independently of the real count. A common finite denominator for the finitely many rational probabilities gives a finite law. Compare the synthetic count to the real one with fair ties. This has mean $`1/2`$ and after the transcript and tie mode are fixed is a weight cut $`[W\ge L_0]`$. Use the mark of rank the real count in inclusive mode or one greater in strict mode, with sentinels of ranks zero and $`u+1`$ at weights zero and $`N+1`$.

By a fair independent coin take a positive HC answer clipped on $`[L_0-D,L_0-1]`$ or $`[L_0,L_0+D-1]`$. Below its band a clip is zero, above it one. Trim at the ends, extending to a full band before masking if necessary. An empty intersection uses the appropriate constant. On yes words the signed advantage is the probability $`W\lt L_0\le W+D`$. On no words it is the probability $`W-D\lt L_0\le W`$. These are nonnegative in every bucket. At the useful bucket they are the two one-sided increases of the comparator mean with the **real** distribution kept at $W$.

In either direction the increment of one synthetic slot probability is $`\delta=\Theta(Dk/N)`$. At $W$ the counts of the other $`u-1`$ slots on the two sides agree with probability at least $`1/(6\sqrt u)`$ by the [collision estimate (5)](../sim-limit-advantage/groups.md#exact-price-of-ties-and-coincident-switches). For a specified changing slot exclude any additional change in the others, at probability cost at most $`(u-1)\delta`$. On the retained equality event the comparator gains half a vote regardless of the real bit at that slot. These single-change events are disjoint, so the useful conditional gain is at least

```math
\frac{u\delta}{2}\left(\frac{1}{6\sqrt u}-(u-1)\delta\right)
=\Omega(Dk\sqrt u/N).
```

This uses $`u^{3/2}\delta=o(1)`$ uniformly, including $`u=1`$. The constant useful-bucket probability proves the required lower order.

Each family costs $`O(K k 2^k)`$ binary gates even without sharing between indices, with $`2^k\le N`$. Counting and bucket selection cost polynomially many positive gates using both sides of each charged NOT. There are at most $`k(u+1)`$ branch answers, each using one band circuit and positive thresholds. All randomness precedes the word. Even describing each frozen test separately at every prefix costs only polynomial size because $`2^q`$ is polynomial. One degree suffices for all budgets below any fixed multiple of $`\ell`$.

## Checks

[Clips.lean](Clips.lean) verifies nonnegative residuals, (13), absorption and the fair two-placement identity. Four printed axiom sets are within propext, Classical.choice and Quot.sound under the [pinned setup](range.md#why-record-the-offset). [clips.py](clips.py) checks 3,040 paths with 816 full and 24 strictly fractional hit charges, including 212 falling steps across all paths. It verifies 288 slice ratios and 2,520 signed gains across native orders 8, 12 and 16, widths one through three and budgets from one through the integer part of the logarithm of the input count. It imports the [parent exact probabilities](../sim-limit-advantage/groups.py). These checks cover discrete identities and small controls. The asymptotic, switching, representation and sampling arguments remain hand proofs.
