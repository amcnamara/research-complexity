# One full draw and a reusable law from adaptive square-root panels

VALUE · `j20-value-panel-generation` · 21 December 2026 UTC · start `af2ebe653`

Let $`n=3m`$ and $`k=\lfloor\sqrt n\rfloor`$. A perfect matching $F$ of triples with fixed unknown signs $`\epsilon_e`$ specifies the law

```math
 P(x)=2^{-n}\prod_{e\in F}(1+\epsilon_e\chi_e(x)/2),\qquad
 \chi_e(x)=\prod_{i\in e}x_i,\qquad x\in\{-1,1\}^n.
```

Select at most $k$ sites before each fresh independent word and see only those signs. Allow arbitrary adaptation across words, private randomness and free computation. Charge a deterministic cap $T$ on words. For each parameter, require either one word whose unconditional law has TV at most $`1/8`$ from $P$, or a fitted law at that TV with probability at least $`2/3`$. There is no restriction on the fitted representation.

**Both costs are $`\Theta(k^3\log k)=\Theta(n^{3/2}\log n)`$.** Below this order the worst marginal TV of any sampler tends to one. At this order even exact recovery with high constant probability is possible. Thus the one-draw cost is of order $n$ times [adaptive detection](j20-value-matching-panels.md) at `42ee70940`. It retains the same logarithm even though a sampler can adapt its choices over a much longer history. Compare [the fixed triple experiment](j20-value-matching-draw.md) at `8f0501f2e` and [the weak three-site separation](j20-value-weak-matching-sampler.md) at `d64c99951`.

Partition the vertices into bins of size at most $`\lfloor k/3\rfloor`$. Use all unions of up to three bins as panels, $`O(k^3)`$ in total. Every triple lies in some panel. On each panel use $`C\log n`$ fresh words, rounding up, testing the product means at absolute threshold $`1/4`$ and using their signs. The true means are $`\pm1/2`$ on edges of $F$ and zero elsewhere. Hoeffding and a union bound over one designated panel per triple recover the whole table with probability at least $`31/32`$ for a sufficiently large absolute $C$. Default to uniform on inconsistency. One draw from this fitted law works by averaging.

For the lower bound suppose $`T=o(k^3\log k)`$. Use three known parts of size $m$ with two independent uniform permutations forming triples $`(i,\pi(i),\sigma(i))`$ and independent fair signs drawn once. Let $X$ be the sampler output, fixed by its full record including coins. We show that even a chosen output almost never meets the target sign alignment under this prior. The proof allows the sampler to concentrate on promising regions and to revisit the same edges arbitrarily often.

Before testing I knew the fixed-bias three-site result, the detection proof, the short-prefix comparison in `e212ce66e` and the supervisor's regrouping test. I predicted both costs above. Two facts require new arguments at this horizon. First, the short detection bound on the largest panel likelihood only applies over $`O(k\log k)`$ steps. Second, at the longer horizon a tested vertex may already have occurred with every pair of other vertices, preventing a direct sparse switching comparison. We extend the likelihood bound using the sum of squared coefficients along a fixed test. We replace the switching comparison by a weighted sum over sets of disjoint crossed edges.

## A long-history estimate

For each tripartite triple $e$ and orientation $`s\in\{+1,-1\}`$ put $`L_e^s`$ equal to the product of $`1+s\chi_e/2`$ over its first $`\tau`$ observations so far, where

```math
 \delta=0.001,\qquad \tau=\lfloor\delta\log k\rfloor,\qquad L_e^s\le k^\delta .
```

Logs are natural and $k$ is sufficiently large. The actual experiment does not stop. We claim that with probability $`1-o(1)`$ under every fixed tripartite matching and signs, simultaneously at every prefix, including time zero,

```math
 \sup_{|A|,|B|,|C|\le k}\sum_{e\in A\times B\times C} L_e^s
 \le C_0 k^3 \qquad(s=\pm1). \qquad (1)
```

Here and below constants are absolute.

### First restrict to fair sites

Fix a collection of sites having independent fresh fair signs conditional on the past. Other observations may be arbitrary, provided this conditional property holds. For now only consider triples on these sites. We extend [the trilinear bound (3)–(7)](j20-value-matching-panels.md#a-uniform-bound-on-regrouping) to the longer horizon on this restricted set. We use the same test net and directions, specifying the changes here.

Fix $s$. Pad the three parts with unqueried sites if necessary. At time $t$ the increment of the likelihood tensor is

```math
 (s/2)(D_{t,1}\otimes D_{t,2}\otimes D_{t,3}) H_t ,
```

with independent fair diagonal signs conditionally on the past. Unobserved entries can use fresh dummy coins. The predictable $`H_t`$ is the previous likelihood restricted to currently included triples with fewer than $`\tau`$ previous inclusions, zero elsewhere. Write $S$ for the largest trilinear norm of the likelihoods over all prefixes on any restriction to $k$ sites or fewer per part. As before, $`\|H_t\|_{\rm tri}\le S`$ by positivity and panel support.

Take the deterministic net in the cited proof. Each test triple $`x,y,z`$ has factors of norm at most one, support size at most $k$ and sup norm at most $`k^{-1/2+0.004}`$. The total number of tests is $`\exp(O(k\log k))`$. Passing back to unrestricted unit vectors on the supports costs $`o(k^{3/2})`$ by the same entrywise bound $`k^\delta`$, uniformly over time. At this fixed test define the predictable magnitude

```math
 f_t^2=\sum_{ijl}H_{t,ijl}^2 x_i^2 y_j^2 z_l^2,\qquad
 \sum_{t\le T} f_t^2\le \tau k^{2\delta}. \qquad (2)
```

The last bound holds on every path because each entry is active at most $`\tau`$ times. Partition times separately for each test. Call $t$ heavy when $`f_t\gt k^{-0.05}`$, light otherwise.

### Heavy times

There are at most $`\tau k^{0.102}`$ heavy times. Apply the proof of [the earlier estimate (4)](j20-value-matching-panels.md#a-uniform-bound-on-regrouping) at those updates. For precision, the following are the bounds used.

* Put $`p=\lceil k\log^2 k\rceil`$. For a fixed test, the heavy selection is predictable. The conditional moment summation in the cited (5) holds for the first $`\lfloor\tau k^{0.102}\rfloor\le p`$ selected terms, padding with zeros. Indeed for the next selected term sum the conditional moment bound over the disjoint possible next times, whose selection is decided before the fresh signs. This gives the same bound conditional on the previous selected record. Hence nonnegative terms of conditional $q$-norm at most $`qA`$ for integers $`1\le q\le p`$ have sum of $p$-norm at most $`4epA`$.
* Project each mode of $`H_t`$ onto left singular directions with singular value at least $`k^{1.47}`$. Each rank is at most $`k^{0.062}`$, each basis vector has sup norm at most $`k^{-0.469}`$. With high probability every cross-time inner product of signed columns in the same mode is bounded by $`k^{-0.4}`$, since the failure per pair is at most $`2\exp(-k^{0.138}/2)`$. By the cited (6) Gram argument this bounds cross-time block norms by $`k^{-0.338}`$. Here the entire heavy set has size at most $`\tau k^{0.102}`$, so its concatenated Gram norm is at most $`1+\tau k^{0.102} k^{-0.338}=1+o(1)`$. In each mode the signed projection lengths $`a_t`$ of the corresponding test vector thus obey $`\sum_{\rm heavy} a_t^3\le\sum_{\rm heavy} a_t^2\le1+o(1)`$. This is simultaneous for all tests and their associated heavy sets. The projected principal tensors therefore cost at most $`(1+o(1))S`$ in absolute contractions before the factor one half by Hölder.
* Each of the three telescoping remainders has conditional contraction $q$-norm at most $`C q(k^{0.013}+\sqrt q\,k^{-0.018})`$ by the cited (7). Thus their absolute sum costs $`O(p k^{0.013}+p^{3/2} k^{-0.018})=o(k^{3/2})`$ uniformly on the net by the same moment argument. The moment union bound follows by a constant enlargement and Markov with exponent $p$.

### Light times

Now let $`Y_t`$ be the centered signed contraction before the factor one half, set to zero at heavy times. On a light step it is the contraction itself because the fresh signs are fair. Conditional on the past, for integers $`q\ge1`$,

```math
 \|Y_t\|_q\le C q^{3/2} f_t .
```

This follows by the same three independent sign sums as in the cited (7), with operator norm bounded by Frobenius norm. We need cancellation over the many light steps. Set $`\lambda=k^{-0.48}`$ and on light steps truncate $`Z_t=Y_t{\bf1}_{|\lambda Y_t|\le p}`$, setting $`Z_t=0`$ elsewhere. Since $`C\lambda\sqrt p\, k^{-0.05}=o(1)`$, the conditional probability of any given truncation is at most $`e^{-p}`$ for sufficiently large $k$. The union over tests and times still costs $`o(1)`$.

We have for either sign, with $`\mathbb E_{t-1}`$ conditional expectation,

```math
 \mathbb E_{t-1}\exp(\pm\lambda Z_t)\le\exp(C'\lambda^2 f_t^2). \qquad (3)
```

The linear term in absolute value is at most $`\lambda^2\mathbb E_{t-1}Y_t^2/p`$ by centering before truncation. For $`2\le q\le p`$ the absolute Taylor term is bounded by $`(C e\lambda f_t\sqrt q)^q`$ using $`q!\ge(q/e)^q`$. Eventually this is bounded by $`C'' q\lambda^2 f_t^2 4^{2-q}`$ on light steps. For degrees above $p$, truncation bounds each next absolute term by $`p/(q+1)`$ times the preceding one. The tail therefore costs at most $p$ times the term at $p$, which is absorbed by the same quadratic bound. Heavy times are trivial.

By iterating (3) after subtracting $`C'\lambda^2 f_t^2`$ in the exponent each time and using (2), the probability that a fixed prefix has absolute truncated sum above $`k^{1.495}`$ is at most

```math
 2\exp(-k^{1.015}+C'\lambda^2\tau k^{2\delta}).
```

This beats the union over the net and all prefixes. Combining with the heavy steps and the all-ones initial tensor gives $`S\le k^{3/2}+(1+o(1))S/2+o(k^{3/2})`$. Thus $`S\le3k^{3/2}`$ with failure smaller than any fixed inverse power. Contraction with indicator vectors gives (1) on these fair sites with constant three.

### Return to the true matching

Fix the parameter. Pick a deterministic family of $`O(\log n)`$ subsets each selecting one site from each true block so that every triple on three distinct blocks occurs in at least $`1/54`$ of the subsets. This exists by independent uniform selections with success probability $`1/27`$ per triple, Chernoff and a union bound. Each selected set has independent fair signs in a fresh word conditional on the entire past. The preceding argument therefore applies on all these sets at once, including for strategies that use the other sites' past answers. Averaging their bounds controls the total of entries on distinct blocks by $`162 k^3`$ on every tested box. Triples in a box using two or more vertices of the same block number $`O(k^2)`$, each of weight at most $`k^\delta`$. This proves (1). These subsets are used only in the proof.

## A threshold with small crossing weight

For $`1\le l\le\tau`$ let $`L_{e,l}^s`$ be the terminal likelihood using at most the first $l$ inclusions. Say $e$ crosses at level $l$ on its $l$-th inclusion, and write $`E_l`$ for all such cells. On the event in (1),

```math
 \sum_{l=1}^\tau\sum_{e\in E_l}\sum_{s=\pm1} L_{e,l}^s
 \le 2 C_0 T k^3 .
```

Indeed each summand appears in the updated tensor on the current panel at its crossing time. Thus for at least one $l$,

```math
 \sum_{e\in E_l}\sum_{s=\pm1}L_{e,l}^s\le R_*=2C_0 T k^3/\tau=o(m^3). \qquad (4)
```

The level can depend on the finished record. Below we take a union over all levels.

We also need an estimate on much larger boxes. Fix $`u=1/4`$ and put

```math
 A_{e,l}(x)=\tfrac12\sum_{s=\pm1} e^{u s\chi_e(x)} L_{e,l}^s .
```

With probability tending to one under the actual law, simultaneously for all levels, all words $x$, and all boxes $B$ with side sizes at least $`r_0=\lceil m/\log^2 k\rceil`$,

```math
 \frac1{|B|}\sum_{e\in B} A_{e,l}(x)\le\cosh u+o(1). \qquad (5)
```

For fixed $`B,l,x`$ track the sum using the first $l$ observations up to the current time. It starts at $`|B|\cosh u`$. Every increment is bounded in absolute value by $`C k^{3+\delta}`$. Conditional on the fixed true parameter and past, only true edges have nonzero drift, so the total drift is at most $`C T k^{1+\delta}`$. Azuma bounds fluctuations above $`k^{5.8}`$ by $`\exp(-\Omega(k^{2.598}/\log k))`$ using $`T\le k^3\log k`$. This beats the $`\exp(O(k^2))`$ possibilities. Both the drift and the threshold are $`o(r_0^3)`$.

At a fixed record satisfying (5), on any remaining three equally sized sets of size $r$ the uniform perfect tripartite matching average satisfies

```math
 \mathbb E_{F'}\prod_{e\in F'}A_{e,l}(x)\le (\cosh u)^m \exp(o(m)).\qquad (6)
```

Expose a uniform edge by choosing one vertex uniformly from **each** remaining part, deleting those three and continuing. The unordered matching is uniform. For remaining sizes at least $`r_0`$ the conditional average of the next factor is bounded by (5). Each of the last at most $`r_0`$ factors costs at most $`e^u k^\delta`$, giving $`\exp(o(m))`$ in total. Iterated expectation of the nonnegative products proves (6), including $`r\lt r_0`$. Averaging also over the first part at each step avoids any hypothesis about individual slices.

## Joint likelihood after simultaneous crossings

Let $Q$ generate fair panel replies and include the strategy's random tape, giving the same choice rule at every history. Work at a fixed level $l$. For each crossed cell define the post-crossing likelihood $`V_e^s`$ by multiplying $`1+s\chi_e/2`$ on all later inclusions, strictly after crossing. Define at the end

```math
 B_e=\frac{e^u}{2}\sum_{s=\pm1} L_{e,l}^s V_e^s,\quad
 b_e=\frac{e^u}{2}\sum_{s=\pm1} L_{e,l}^s,\quad
 \lambda=\exp(2)/m^2,\quad
 Z_l=\sum_{\substack{J\subseteq E_l\\ J\ \rm disjoint}}\ \prod_{e\in J}\lambda B_e .
```

Disjoint means sharing no vertices. The empty subset contributes one. We claim

```math
 \mathbb E_Q\left[Z_l\exp\left(-\lambda\sum_{e\in E_l} b_e\right)\right]\le1. \qquad (7)
```

Use the same definitions at each prefix. In a new panel first update the post-crossing likelihoods for the already crossed cells. Each summand in the old partition sum has unchanged conditional expectation. Expand its signs, then use independence of products on its disjoint edges under the fresh fair word. This step does not need independence of arbitrary triples. Next add all cells newly crossing in this panel. Their initial $`B_e=b_e`$ may depend on the same observed signs as the updates. Pathwise, adding them increases the sum by a factor at most $`\prod_{\rm new}(1+\lambda b_e)\le\exp(\lambda\sum_{\rm new}b_e)`$ by relaxing disjointness for the additions. The normalizing factor compensates pointwise, proving the supermartingale assertion (7). The disjointness restriction on old subsets is retained. Without it the common panel can give dependent parity products.

## Testing one chosen word

For the prior experiment let $`H=\sum_{e\in F}\epsilon_e\chi_e(X)`$. Let $`G_l`$ be the event (4) for level $l$ together with the uniform bound (5), using the deterministic error from its proof. Their union has probability $`1-o(1)`$ under the actual law. At a fixed path generated under $Q$, evaluate the prior average of the full likelihood times $`e^{uH}`$.

Partition matchings by their exact set $`J=F\cap E_l`$, with $`h=|J|`$. For an edge in $J$ the sign average of its likelihood times its tilt is at most $`B_e`$. Each remaining edge contributes $`A_{e,l}(X)`$, since it never crossed. The proportion of uniform matchings containing $J$ is $`1/(m)_h^2\le\lambda^h`$ by the falling factorial bound $`(m)_h\ge(m/e)^h`$. After prescribing $J$, drop the remaining exclusions by adding the positive artificial weights $`A_{e,l}(X)`$ for crossed cells. The unrestricted residual matching average is bounded by (6). All of this is a fixed-path expansion under the reference, with the path-dependent likelihoods still present.

The resulting prior average on $`G_l`$ is at most $`(\cosh u)^m\exp(o(m)) Z_l`$. On this event $`\lambda\sum b_e\le\lambda e^u R_*/2=o(m)`$. Applying (7) gives

```math
 \mathbb E[{\bf1}_{G_l} e^{uH}]\le(\cosh u)^m\exp(o(m)).
```

The errors are uniform in $l$. Sum over the $`\tau`$ levels. Since $`\log\cosh u\le u^2/2\lt u/4`$, the probability of $`H\ge m/4`$ tends to zero. For a clean word, conditional on each parameter, the aligned products are independent signs of mean $`1/2`$, so the probability of this event tends to one. Averaging the parameter-specific event gaps proves that worst-case marginal TV tends to one. A learner as specified could always supply a marginal draw with TV at most $`(2/3)(1/8)+1/3=5/12`$. This proves both lower orders along every subsequence with vanishing cap ratio.

## Comparison and verification

[Scarlett and Cevher, Theorem 1](https://arxiv.org/pdf/1607.02413#page=4) gives active graph-selection lower bounds for degree-bounded pairwise Ising models under a total node budget. Here every pair is uniform, the width is capped per word, and a sampler need only produce one marginally correct word. An exact graph-recovery converse alone would not imply the marginal result. [The containment comparison](j20-synth-panel-prior.md) at `3946e4f00` addresses the cost of a local edge test. Its single-panel logarithm cannot just be multiplied by a number of trials with adaptive regrouping.

[CHECK](j20-check-matching-panels.md) at `d2311638e` independently reviewed the short-horizon panel bound. [The independent weak-sampler check](j20-check-weak-matching-draw.md) at `297ff71a6` motivated the product normalization after crossing. Its single-triple product needs the disjointness restriction and simultaneous update in (7). Independent review of the present long-history and generation proof and literature priority remain open. The result is specific to the stated panel width and fixed bias. A vanishing bias would require controlling losses relative to its shrinking alignment gap.

[Exact Python checks](j20-value-panel-generation.py) use small panels chosen to exercise several cells at once. They cover 1,024 adaptive paths with 2,048 new cells, 32 conditional comparisons and 32 residual matching averages. As an adverse control use four cells on a two by two rectangle with one common vertex in the other part, first products all positive. Their next products multiply to one. In the unnormalized product over **all** subsets the next expected value exceeds the current one by $`1/20736`$ at test price $`1/3`$ and tilt zero. The disjoint partition sum preserves the old-term expectation. [Lean](j20-value-panel-generation.lean) checks six scalar steps, including addition of a crossing and outcome-dependent compensation, at trust zero with standard axioms. The general proof is by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-value-panel-generation.py
file="$PWD/metrics/information-dec20b/j20-value-panel-generation.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
