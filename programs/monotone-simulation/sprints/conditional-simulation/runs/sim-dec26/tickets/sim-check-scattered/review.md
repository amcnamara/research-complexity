# Independent check of the scattered layer implication

**Confirmed for the original forward implication.** The same positive circuit works for every graph in the chosen band. The crucial choice is to select weights using an auxiliary completion. This leaves the selected set independent of the planted vertex set before the good event is imposed. A weight shift is used only to compare means.

I checked [transfer.md (9)–(10)](https://github.com/amcnamara/research-complexity/blob/8d3ee12e341647d62f4f35c76e17dc33753bbc5d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-scattered/transfer.md) and [variation.md (1)–(8)](https://github.com/amcnamara/research-complexity/blob/8d3ee12e341647d62f4f35c76e17dc33753bbc5d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-scattered/variation.md) of `sim-limit-scattered` at `8d3ee12e341647d62f4f35c76e17dc33753bbc5d`, with the proof dependencies below. The variation file agrees byte for byte with the cited `96353e2ec5bafdefe6999d9382f765616d216d72` copy. I read the pinned evidence via `git show` and matched all eight SHA-256 values in the review manifest. This decision covers structural nonuniform size only. It excludes the converse, subsequent extensions and any claim of priority.

**Exposure.** The statement-only test and disclosure were frozen before inspecting this parent. I had substantial related exposure through `sim-check-pivots`, including the earlier raw, crossover and mixtures reviews. I knew the read, anchor, switching, embedding and sampling techniques. My raw review excluded its scattered extension. I knew of the extension and may have seen statements or hints. This was my first deliberate check of this precise sum of positive gaps.

**Test.** I tried making the useful weights isolated, putting negative gaps between them, changing the acceptance baselines and concentrating nearly all the positive mass at one endpoint. I compared different data weights under a single law. The two failure modes were paying for the holes and accidentally conditioning the read estimate on a rare or biased event. I also tested the oscillating multiplier by adjoining one fresh bit.

## What is quantified

At each large order $t$ use labelled HALF-CLIQUE with threshold $`\lceil t/2\rceil`$, $`N=\binom t2`$, $`\ell=\log_2 N`$ and $`R=\ell^{3/2}`$. Fix polynomial bounds on mean actual size and mean total frozen description size. One finite input-independent law has one output per draw, binary AND and OR, at most $`q=\lfloor\ell\rfloor`$ unary NOTs including input inversions, all gates charged, free wiring, constants, sharing and fan-out. In a fixed topological order each NOT input has a positive unbounded-fan-in description of depth at most two at every earlier output prefix. Unreachable prefixes count. The final frozen positive continuation has unrestricted depth.

On each central weight $`\lceil N/3\rceil\le w\le\lfloor2N/3\rfloor`$, take the minimum mean acceptance over yes graphs minus the maximum over no graphs, denoted $`D_w`$. Both classes exist eventually by extending a threshold clique or taking subgraphs of the balanced four-partite graph. Put $`M=\sum_w\max(D_w,0)`$ and $`e(w)=[D_w\gt0]`$ on these weights, zero elsewhere. These are properties of the original law.

For constants depending only on the two bounds, put

```math
V=\lfloor t/128\rfloor,\quad s=\lfloor V^\beta/128\rfloor,
\quad v=128s,\quad n=\binom s2,\quad m=\binom v2.
```

If $`M\ge1`$, every band starting at $`l_0`$ with $`0\le l_0\le n-d+1`$, $`1\le d\le n+1`$ and $`(d-1)R\le cM`$ has a positive binary circuit of size at most $`n^B`$ exact for order $s$ with threshold $`\lceil s/2\rceil`$ there. There is no condition off the band. The law may vary with $t$ and the circuit with the band. The same $`c\gt0`$, $B$ and positive integer $`1/\beta`$ work throughout.

## Checking the variation bound

**Read only the transcript.** Keep $`F=\Theta(N)`$ coordinates free and fix all others. The masks below are unrelated to the planted vertices. A cost cutoff at a sufficiently large fixed power of $N$ loses at most $`N^{-6}`$ mass by Markov, hence at most $`2FN^{-6}`$ variation. Fix a surviving draw with output $y$. For the transcript $T$ record the NOT inputs, complementing when indexing a prefix by NOT outputs. Pad with constant tests. The prefix count is polynomial.

I checked the [adaptive encoding (14)](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/influence.md) and the [two mask construction](https://github.com/amcnamara/research-complexity/blob/28671e5f1665534ec0cc6654c357d9a27845a4c8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-advantage/bias.md). At product bias $`p\in[\rho,1-\rho]`$, the first nonfalsified term of each unresolved test is queried as a whole block, complementing a CNF for this purpose. Stop at the end of a whole block. For $r$ distinct queries of width at most $w$, answer path and block counts cost at most $`2q+r`$ bits. Positions, block boundaries and values cost at most $`(4w)^r`$ possibilities. On fixing those queries to satisfy the chosen literals, the first satisfied term is identifiable at each block after restoring earlier path answers. Earlier terms retain a falsifying bit. This decodes even across repeated tests and prefixes with zero blocks. With retention $`z\le1/2`$ each forced bit increases the restriction mass by at least $`\rho/(2z)`$. Thus the bound for depth at least $j$ is at most

```math
4^q\sum_{r\ge j}(16zw/\rho)^r.
```

Use $`z=\rho/512`$ first on individual bottom gates of width one. A union bound over all prefixes gives trees of depth at most $`w=C\lceil\ell\rceil`$ except on mass $`O(N^{-6})`$. The one or zero paths give DNFs or CNFs of width $w$ at the next level. Use $`z=\rho/(512w)`$ there on the adaptive list. Both bases are $`1/32`$. Always sample both masks, querying every final live bit on first-stage failure. Since $`4^q\le N^2`$, the distinct live reads $Q$ have mean count $`O(\ell)`$ and tail $`O(N^{-6})`$ past a sufficiently large multiple of $`\ell`$. The final retention $`\theta=\Theta(1/\ell)`$ is independent across coordinates.

Write $`K=|X|`$, $`r_e=\Pr(e\in Q\mid X)/\theta`$ at the fixed bias and draw, and $`\Delta_e y=y(X^{e=1})-y(X^{e=0})`$. Query membership is invariant under changing its own bit. A live bit that changes the transcript must be read. Thus $`0\le r_e\le1`$ and $`(1-r_e)\Delta_e y\ge0`$ since each frozen continuation is positive. Pairing the two values of each bit gives

```math
\theta p(1-p)\mathbb E\sum_e r_e f(K-X_e)\Delta_e y
=\mathbb E\left[y\sum_{e\in Q}(X_e-p)f(K-X_e)\right].
```

For $`|f|\le1`$, using $`f(K)`$ on the right costs at most $`\sqrt{p(1-p)\mathbb E|Q|}`$ in absolute value. Centered reads, set to zero after stopping, have zero cross moments by freshness. The difference is the expectation of $`(1-p)y`$ times the number of read ones times $`f(K-1)-f(K)`$. This last term needs cancellation.

**Independent leaf argument.** Condition on masks, fixed bits and the query leaf. The transcript and number of read ones are fixed. The remaining $a$ live bits are independent, with count $`J\sim\mathrm{Bin}(a,p)`$. Write $`K=c_0+J`$. The slice means $`u_j`$ of the residual output are increasing in $j$ by adding a uniform zero. Extend by endpoint values. For a fresh independent bit $`B_0`$ of bias $p$ let $`D=J+B_0`$. Then

```math
\mathbb E[(p-B_0)u_J f(c_0+D-1)]
=p(1-p)\mathbb E[u_J(f(c_0+J-1)-f(c_0+J))].
```

Given $`D=k`$, the extra bit has conditional mean $`b=k/(a+1)`$ by symmetry. The conditional coefficient of the multiplier is

```math
d_k=p(1-b)u_k-(1-p)b u_{k-1}
\ \ge\ (p-b)u_k\ \ge\ \min(0,p-b).
```

Both $`d_D`$ and $`p-D/(a+1)`$ have mean zero. The negative part bound therefore gives

```math
\mathbb E|d_D|\le\mathbb E|p-D/(a+1)|
\le\sqrt{\frac{p(1-p)}{a+1}}.
```

After division this proves the leaf bound (7) for arbitrary oscillations. I also checked the source derivation. Zero exterior masses make variation twice the total decrease, monotonicity of $`u_j`$ bounds each decrease of the tilted masses by the corresponding positive decrease of the binomial masses, and the adjacent binomial identity follows by expanding the two binomial coefficients, including the endpoints.

Except on probability $`O(N^{-6})`$, at least $`F\theta/2`$ positions survive and at most $`O(\ell)`$ are queried. Both counts are leaf measurable. Thus $`a\ge F\theta/3`$ eventually on these leaves and the correction before division costs $`O(\ell/\sqrt{F\theta}+FN^{-6})`$. This proves (4) with bound $`O(R)`$. For a full-weight multiplier on the left, average its own bit first. The same argument applies with $`(1-p)f(k)+pf(k+1)`$ in place of $`f(k)`$.

**Independent deduction of (1).** Use $`\rho=\sigma/2`$ for a fixed interior fraction $`0\lt\sigma\lt1/2`$. For the fixed draw let $`g(k)`$ be the layer mean. Integrate the read and remaining contributions to the signed derivative, grouping by $`K-X_e=k`$. Call these integrals $`A_k`$ and $`U_k`$, using factors $`r_e`$ and $`1-r_e`$, respectively. Then $`U_k\ge0`$. Uniformly choosing a distinguished bit and setting it first low and then high couples the two uniform layers. Hence

```math
A_k+U_k=(g(k+1)-g(k))\,F
    \int_\rho^{1-\rho}\Pr(\mathrm{Bin}(F-1,p)=k)\,dp .
```

The coefficient is the probability that the uniform order statistic of rank $`k+1`$ among $F$ points lies in the integration interval. The two binomial tails are exponentially small for $`\lceil\sigma F\rceil\le k\lt\lfloor(1-\sigma)F\rfloor`$, so the coefficient is at least one half there. Over **all** $`0\le k\lt F`$, the sum of $`A_k+U_k`$ is at most one by integrating the derivative of the product mean. This derivative identity follows by differentiating each bit law separately. Only the full output is differentiated.

Take $`f(k)`$ to be the sign of the increment on the interior and zero elsewhere. The integrated (4) applied to $f$ and to one gives $`\sum_k f(k)A_k\le C`$ and $`\sum_k A_k\ge-C`$ for $`C=O(R)`$. Thus $`\sum_k U_k\le1+C`$. Half the desired variation is at most $`\sum_k f(k)(A_k+U_k)\le1+2C`$. The source's test of just the decreasing steps also works by the same coefficient bound and telescoping. Convexity and the truncation loss give (1) for the original law.

## One placement and arbitrary holes

I recomputed the counts in the [outer join](https://github.com/amcnamara/research-complexity/blob/0e959d0021b1561318faa3af54f6bbe19707dc37/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/layer_gaps.md). For orders $`a\ge128b`$ let $`k=\lceil a/2\rceil`$ and $`l=\lceil b/2\rceil`$. Join a clique of size $`k-l`$ to the $b$ data vertices. An independent spare set may connect to any subset of $`k-2`$ fixed join vertices, too few to enter a threshold clique. Thus all settings preserve both labels. The fixed ones and optional counts are

```math
B(a,b)=\binom{k-l}2+(k-l)b,\qquad
F(a,b)=(a-k+l-b)(k-2).
```

The fraction of fixed ones plus all data is bounded above by $`(1/2+1/128)^2+o(1)`$. Fixed plus all optional ones have fraction at least $`(1/2-1/128)^2+1/2-1/128-o(1)`$. This leaves linear slack at both cutoffs, including both parities.

Use $`(t,V)`$ externally with counts $`B_{\rm out},F`$. Inside $V$ join a clique of size $`\lceil V/2\rceil-\lceil v/2\rceil`$ to a pool of $`b=\lfloor V/4\rfloor`$ vertices, isolating the rest. Denote these fixed ones by $`B_{\rm mid}`$. Independently choose a uniform subset $S$ of $v$ pool vertices and a product completion $X$ of all $`L=\binom b2=\Theta(N)`$ pool edges at a common bias $p$ uniform on $`[5/32,7/32]`$. Write $`H=|X_{E(S)}|`$. Require $`m/8\le H\le m/4`$, every outside pool vertex to have at most $`v/3`$ neighbors in $S$ and no outside pool clique larger than $`v/8`$. This event $G$ fails with probability at most

```math
2\exp(-2m/32^2)+b\exp(-v/72)+b^j4^{-\binom j2},
\qquad j=\lfloor v/8\rfloor+1.
```

This is smaller than every inverse power of $N$. A pool clique meeting the outside has size at most $`v/3+v/8\lt v/2`$, so the reduction works on the entire internal cube.

Take $`U=\lceil m/4\rceil`$. On $G$ the inner join $`(v,s)`$ can set $`H+U-B(v,s)-l_0`$ optional ones, since $`3m/8\le H+U\le H+U+n\le m/2+n+1\lt2m/3`$ eventually and the join has slack. Fix this placement and use an independent uniform vertex bijection to $S$. A band input of index $i$ has $`H+U+i`$ internal ones. Take one uniform outer count $`j\in\{0,\ldots,F\}`$ and a uniform subset of that size. With

```math
C=B_{\rm out}+B_{\rm mid}+|X|+U,\qquad W=C+j,
```

the ambient weight is $`W+i`$. The implemented selection is $`\mathbf1_G e(W)`$ for **every** input. Otherwise return zero. Since $`B_{\rm mid}+|X|\le\binom V2`$ and $`n+m=o(N)`$, all central $W$ are visited exactly once and all $`j-i`$ lie in a fixed interior interval when selected.

Fix all inner choices on $G$. For any yes and no inputs at indices $i$ and $a$, write $`y_i(j),z_a(j)`$ for their original means averaging the law and uniform outer subset. For $`J=\{j:e(C+j)=1\}`$, comparing $`y_i(j-i)`$ to $`z_a(j-a)`$ gives a difference at least $`D_{C+j}`$. Both arguments have exactly the same total weight. No baseline is compared across layers.

I counted crossings of each cut between consecutive outer counts $k$ and $`k+1`$. In the sum of changes from $`j-i`$ to $j$, its multiplicity is $`|J\cap[k+1,k+i]|\le i`$. Thus the cost is bounded by $i$ times the interior variation for that fixed yes input. The no input costs at most $a$ times its own variation. Consequently

```math
\sum_{j\in J}(y_i(j)-z_a(j))\ge M-O((d-1)R).
```

The two evaluations in a draw use the same outer subset. Only their marginal means entered this calculation. Divide by $`F+1`$ and pay the failure of $G$ unconditionally. This avoids normalizing by the probability of finding a useful weight. Even a single unit gap incurs no extra factor.

## Auditing the literal correction

The second use of the variation proof is on the pool with **fixed outer settings**. I rechecked the dependencies below under those pins. In particular, no uniform pointwise advantage premise from the raw theorem is imported.

1. **Scales and transcript support.** Choose an integer $A$ so that the combined mean cost including padding is at most $`V^{A-10}`$. Cut at $`V^A`$, replacing larger draws by zero at loss at most $`V^{-10}`$. Put

```math
h=4(A+8),\quad \lambda=\frac1{64h(h+2)^2},
\quad \beta=\frac{\lambda}{16},\quad \delta=V^{-\lambda}.
```

The ambient $q$ differs from $`\log_2\binom V2`$ by a bounded amount. Each actual transcript bit can be written as an OR over prefix paths. A term requires each earlier frozen test at its corresponding shorter prefix to have the prescribed bit, and requires the present test to accept. This is a signed constant-depth circuit of polynomial size, using De Morgan duals for failed tests. It does not recursively substitute actual transcript circuits.

I checked the [vertex restriction code](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/switching.md) and [thinning step](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/reached.md). For vertex width $r$, stop on completing a block reaching at least $r$ endpoints, with at most $`2r`$ endpoints and fewer than $`2r^2`$ distinct queries. Remove those endpoints from the live set. Satisfy the queried literals and complete the other exposed bits at the same bias. As in the product code the first satisfied term is recoverable. The recorded new endpoints together with all previous ones recover exactly its still unqueried internal edges. This works for a block with no new endpoints. The code has at most $`2^{9r^2}`$ choices and forced edges cost at most $`8^{2r^2}`$ in inverse probability. All other completion probabilities sum to one. Reducing a uniform live set of size $l$ in $b$ vertices by $j$ endpoints costs at most $`(2l/b)^j`$ for $`l\le b/2`$. Summing gives at most $`2^{16r^2}(2l/b)^r`$.

For fixed depth $D$ use $D$ stages down to $`U'=\lfloor bV^{-1/8}\rfloor`$. Each ratio is $`O(V^{-1/(8D)})`$. A sufficiently large **constant** $r$ handles the union over all gates and transcript bits, with failure at most $`2V^{-6}`$. Each successful path uses at most $`\binom r2`$ distinct variables, so even the whole tree has at most $`V^{1/100}`$ relevant edges eventually. Two distinct surviving edges require at least three vertices in the final uniform subset. The composite restriction uses fresh independent exterior bits at the same bias. The probability of transcript support at least two is therefore bounded by

```math
\eta\le 2V^{-6}+(qV^{1/100})^2(v/U')^3
=2V^{-6}+O(q^2 V^{2/100+3\beta-21/8}).
```

2. **Anchored continuation.** In the [two-anchor estimate](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/anchor.md), pin a distinguished edge and remove it from the coordinates. Conditional on its inclusion, $S$ contains its two endpoints and is otherwise uniform. For a fixed positive continuation and background, hardwire existing ones for addition. Use the positive dual for deletion. A term on a nonanchor set requires all internal edges and both anchor links of each vertex. This includes singleton sets. On the pure planted graph the term tests containment exactly. On the independent test, merging terms at AND can only reduce acceptance. The only pure losses are dropped unions of more than $h$ vertices.

With $`r=\lceil V^{1/(16h)}\rceil`$ petals the ordinary sunflower bound leaves at most $`\sum_{i=0}^h i!(r-1)^i\le V^{1/10}`$ terms after compression. The induction removes a vertex of a maximal disjoint family's union from sets meeting it. Dropped unions cost at most $`V^{A+1/5}((v-2)/(b-2))^{h+1}\le V^{-2}`$. Given the core edges, extra requirements of distinct petals are disjoint even at the two anchors. Compression errors on independent additions of bias $`\delta`$ cost at most $`\exp(-r\delta^{(h+2)^2})\le\exp(-V^{3/(64h)})`$ per replacement. The number of replacements is polynomial because each shortens the family. A union over gates suffices despite sharing. An empty final term forces independent acceptance except for these errors. Without it pure acceptance costs at most $`V^{-2}+V^{1/10}(v-2)/(b-2)`$. This gives the needed $`V^{-1/2}`$ slack in each direction, with no depth restriction.

3. **Joint charge.** I checked [reads.md (3)–(7)](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/reads.md) with $`\rho=1/8`$ in the mask argument and a sufficiently large logarithmic width. For $`f\in E(S)`$, let $`A_f`$ indicate that at one setting of $f$ the continuation frozen there at the auxiliary word varies on the other internal edges. Positivity detects this at the two extreme fillings. Let $Z$ be product noise of bias $`\delta`$ on the pool. Write $`X^+=X\cup Z`$, $`X^-=X\setminus Z`$ and

```math
D(X,Z)=C_{T(X)}(X^+)-C_{T(X)}(X^-)
```

for the difference with transcript frozen. Given the word and query history, $S$ remains uniform. Charge inclusion of $f$ at $`m/L`$ and apply the anchored comparison at each setting, keeping $f$ pinned. Query membership is invariant in that bit. Since each setting has probability at least $`1/8`$, the sum over the two settings costs at most eight times the expectation at the actual bit. Positivity then permits enlarging the noise to include $f$. In particular

```math
J_*=\mathbb E\sum_{f\in E(S)}r_f A_f
\le \frac m{L\theta}\mathbb E\!\left[|Q|(4V^{-1/2}+8D(X,Z))\right].
```

Bound $D$ above by the actual output difference plus the two indicators of changed transcript from $X$. For the former integrate the bounded acceptance function at $`(1-\delta)p+\delta`$ and $`(1-\delta)p`$ over the fixed bias interval. The common part cancels under substitution, leaving at most $`\delta/(1-\delta)`$ before normalization. This needs fixed pins and a fixed draw throughout the integral. For each transcript comparison separately the endpoint pair is an ordered product coupling. Uniform arrival times realize it. Conditional on the arrival time of one edge the others are fresh at that density. The expected number of changes is therefore bounded by the interval length times the maximum summed toggle probability. Both short intervals lie in $`[1/8,1/4]`$ eventually. Forced queries bound this sum by $`O(\ell/\theta)`$. Hence $`\mathbb E D=O(\delta\ell/\theta)`$. Split off the query tail, bounding $`|Q|\le L`$ on it. This gives $`J_*=O((m/L)V^{-\lambda}\ell^4)`$ without independence between $D$ and the number of reads.

4. **Before inserting the join.** Apply the [raw literal rule (9)–(11)](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/bands.md) to the entire internal cube. Discard to zero for two or more transcript positions or for one transcript position and two or more output positions. In the second case the transcript position has read weight one and witnesses off-edge variation on some side. Thus discard probability is at most $`\eta+J_*`$. On a rising output literal at $f$, replace by zero with probability $`r_f`$ and set $`u=r_f`$. On a falling literal replace by one and set $`u=-1`$ since the fall forces a transcript change. Both subtract $`u x_f`$ in expectation. Otherwise set $`u=0`$. The remaining nondiscarded functions are constant or computed by a positive frozen circuit.

At the completion, $`P=\sum_{f\in E(S)}r_f\Delta_f y`$ equals $u$ on nondiscarded constants and literals. On a remaining multiposition output every coordinate has a side with variation elsewhere and the transcript is constant, so $`|P|\le\sum_{f\in E(S)}r_f A_f`$. Discards cost at most $m$ each. Consequently

```math
\mathbb E|P-u|\le m(\eta+J_*)+J_*=o(1/N).
```

Indeed $`N=\Theta(V^2)`$, $`m=O(V^{2\beta})`$, $`2/100+5\beta-21/8\lt-2`$ and $`4\beta\lt\lambda`$. All these estimates precede the selection test.

5. **Restoring selection.** Remove $`\mathbf1_G`$ at cost at most $`\Pr(G^c)`$ on the bounded coefficient $u$. Replace $u$ by $P$ with the preceding absolute error. At fixed outer settings, draw, bias and full $X$, the multiplier $`e(W)`$ and all summands before restricting to $S$ are independent of $S$. Only now average incidence. By (4) for the full-weight multiplier at each fixed bias,

```math
\frac{|\mathbb E[\mathbf1_G e(W)u]|}{m}
\le \frac1L\left|\mathbb E\left[e(W)\sum_{f\ {\rm in\ pool}}r_f\Delta_f y\right]\right|
     +o(1/N)
= O(R/N)+o(1/N).
```

This step uses neither regularity of $e$ nor a conditional version of the joint charge. The distinguished edge is determined before permuting the inner vertices. Its mean is $`(H+U+i)/m`$ by edge transitivity. Subtracting the two conditional expectations cancels $`H+U`$ pointwise even with a correlated coefficient. The change in pair separation is therefore $`-(i-a)\mathbb E[\mathbf1_G e(W)u]/m`$, apart from the separately bounded truncations and discards.

## Uniform recovery and limits

The resulting distribution on positive circuits has pair gap at least

```math
\frac{M}{F+1}-C_1\frac{(d-1)R}{N}-o(1/N).
```

The error in the signed coefficient multiplied by $`|i-a|`$ has been absorbed into the term proportional to $`d-1`$. The other errors are uniform. Since $`F+1\le N`$, take $`C_1 c\le1/4`$. For sufficiently large orders the remaining separation is at least $`1/(2N)`$ even at $`M=1`$. Both movement and drift vanish for $`d=1`$, and the room calculation includes $`d=n+1`$ whenever allowed.

For $`b_*=\lceil256(n+1)N^2\rceil`$ independent draws, the probability of any deviation above $`1/(8N)`$ on the band is at most $`2^{n+1}\exp(-8(n+1))\lt1`$ by Hoeffding. Fix a common list. The minimum yes count is strictly above the maximum no count, so an integer threshold suffices. Use a constant for a one-label band. A prefix table for reaching each count uses a binary AND and OR per update. The total is $`O(b_*(V^A+1)+b_*^2)`$. Since $`n=\Theta(N^\beta)`$, a single exponent absorbs this and all constants. The choices of selector, bias, placement, coins and permutation are fixed in the list. No layer oracle or real arithmetic is charged as a free gate.

This confirms the implication under the stated hypotheses for the [obstruction register](../../../../../../OBLIGATIONS.md). It leaves open whether a proposed source supplies the required law and mass at one degree. In particular the implication alone supplies no diverging width from ordinary polynomial size. Reassess if the shallow descriptions, independence, total cost, or common band witness changes.

## Evidence and coverage

From the checkout root, use `python3 -B programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-scattered/stress.py` and `sh programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-scattered/check-lean.sh ../math`. The final argument is the path to a built Mathlib project.

* [stress.py](stress.py) checks 393,216 pairs across all subsets of 13 central weights with changing baselines. With at least two selected weights the total positive mass is $`1+2^{-24}`$. Of the pairs with positive mass, 296,934 have nonpositive unshifted sum before charging movement. Every cut load respects the bound. Twelve additional profiles test clusters and alternating weights at both ends just below, at and above an illustrative width-two cutoff. These are synthetic score tests, with no claim that these profiles come from small circuits or that the illustrative constant is admissible.
* The same script checks 2,692 extra-bit laws, 31,680 nested placement endpoints at trial sizes, and 30,720 restrictions on four of five vertices, including 5,632 discards. It checks 19,278 selected permutation cancellations. In 3,337 cases the incidence shortcut would fail with the internal weight condition retained. This supports the ordering in (13)–(14). These finite tests do not establish asymptotic rates.
* [Exchange.lean](Exchange.lean) checks the conditional row inequality, the finite exchange estimate given the two zero means and variance, and the variation deduction given the integrated inequalities. [check-lean.sh](check-lean.sh) also retrieves and checks the hashes of the two pinned Lean files. Those files cover the source's finite multiplier, variation, selected shift, pair and cancellation steps. All ten printed axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings fatal. The conditional distributions, switching codes, integration, anchoring, graph and circuit arguments and asymptotics remain hand proofs.
* I replayed the pinned `variation.py` and `shift.py` from the extracted sources. The relevant outputs include 1,024 path cases, 192 selectors, 8,840 threshold leaves, 34,992 shifts and 256,000 placement endpoints. Verification scope follows the assigned claim even where a script runs additional checks.

## Source comparison

[Filmus and Mossel v5, Lemmas 8.1–8.2](https://arxiv.org/pdf/1507.02713v5#page=38) couple neighboring layers and express influence using unsigned transitions. Here the quantity is the variation **after averaging** the output on each layer. The multiplier argument bounds the signed part despite an arbitrary-depth positive response. [Amireddy, Jayasurya and Sarma v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) turn negations into monotone queries. The depth-two hypothesis for the tests is additional here.

[Rossman, Lemmas 4.1–4.2](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=3) give the switching background. [Chen and Flum v1, Lemmas 4.4–4.5](https://arxiv.org/pdf/1606.08014v1#page=14) record Beame's vertex switching lemma and a bounded-depth iteration. [Cavalar, Kumar and Rossman v2, Sections 3.1–3.6](https://arxiv.org/pdf/2012.03883v2#page=14) develop clique sunflowers and monotone approximators. The pinned proofs supply the particular biased adaptive bound, two anchors and arbitrary background used above. [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) gives a band construction from an ordinary circuit with the width in the exponent. Here one degree works across admissible widths under a different premise.

I searched the shared program and cumulative indexes for positive layer gaps, slice variation, sensitivity, switching and limited negations. The programs and papers searches used vectors where available, with stale local history, artifact and DOI vectors falling back to lexical results. I checked titles and both citation directions for arXiv 1507.02713, 1606.08014, 2301.00136, 2012.03883 and 2612.00464, and DOIs `10.1007/s00440-019-00900-w`, `10.1007/978-3-030-58150-3_23`, `10.1007/s00453-022-01000-3` and `10.1016/S0020-0190(97)00131-2`. The local sources include S2AG CS v2 of 2026-11-10 with citing years from 2020, arXiv 316 with updates through 2026-12-25 and Crossref to arXiv from July 2026. Some lists were empty or truncated and the Kardeş preprint lacked a local S2AG match. I used the linked primary texts for the comparisons. Other editions and priority remain unresolved.
