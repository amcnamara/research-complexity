# Detecting a hidden triple matching from square-root panels

VALUE · `j20-value-matching-panels` · 21 December 2026 UTC · start `d64c99951`

Let $`n=3m`$ and $`k=\lfloor\sqrt n\rfloor`$. Test independent fair signs against

```math
 P(x)=2^{-n}\prod_{e\in F}\left(1+\tfrac12\epsilon_e\chi_e(x)\right),
 \qquad \chi_e(x)=\prod_{i\in e}x_i ,
```

for an unknown fixed perfect matching $F$ of triples and unknown fixed signs. Before each fresh independent word, select a panel of at most $k$ sites, using previous observations and free private coins. Receive the signs on those sites. Computation is free. Charge a deterministic cap $T$ on words and require false positive and worst false negative probabilities at most $`1/3`$.

**Even with unrestricted adaptation the optimal cost is**

```math
 \Theta(k\log k)=\Theta(\sqrt n\log n). \qquad (1)
```

The lower bound permits a known tripartition and all signs known positive. Below this order the stopped experiment stays close to fair and with high probability no true edge reaches the stopping level. This answers a presence question. It gives no recovery or generation upper bound.

Before testing I knew [the single-triple detection bound](j20-depend-hidden-matching.md) at `8c9995ef7`, [its verification](j20-check-hidden-matching.md) at `c92b81eca`, and [the stopped likelihood argument for weak sampling](j20-value-weak-matching-sampler.md) at `d64c99951`. I predicted that regrouping candidate triples into new panels retains the logarithmic cost. With arbitrary bundles of independent triple queries one could instead pack the successive screening lists for a fixed pivot into groups of order $`k^3`$. Those lists have total size $`O(n^2)`$ at fixed bias and need only an iterated logarithmic number of rounds, yielding $`O(k)`$ groups. A real panel must induce its triples, sharing the same site signs within one word. The quantitative obstacle to regrouping is (3) below.

## Upper bound and containment control

For a uniform panel of size $k$, the number $D$ of contained edges has mean $`\mu=m(k)_3/(n)_3=\Theta(1/k)`$ with falling factorials. Since distinct edges are disjoint,

```math
 \mathbb E D(D-1)=m(m-1)(k)_6/(n)_6\le\mu^2.
```

Thus $`\Pr(D\ge1)\ge\mu/(1+\mu)`$. Using $`C k`$ independent panels for a sufficiently large absolute constant gives at least one contained edge except with probability at most $`1/12`$. Take $`C'\log k`$ independent words on each of these panels. Test each induced triple's empirical product mean in absolute value against $`1/4`$. Every such mean has expectation zero or $`\pm1/2`$ before taking the absolute value. By Hoeffding and a union bound over $`O(k^4)`$ tests, all classifications are correct except with probability at most $`1/12`$ for large enough $`C'`$. All panels can be fixed by private coins in advance. Ceilings are implicit.

If the reply instead reveals whether a panel contains any edge, the same random panels need one query each. Conversely, until the first hit an adaptive containment rule follows its empty-input path. For a uniform matching this path hits with probability $`O(T/k)`$ by the first moment and union bound. Thus noiseless containment costs $`\Theta(k)`$ here. [Balkanski, Hanguir and Wang, COLT 2022 extended abstract, pp. 1–2](https://proceedings.mlr.press/v178/balkanski22a/balkanski22a.pdf) use containment for learning a hypermatching, allowing arbitrary query sets. Their replies are stronger than site measurements for deciding if a given set contains an edge. [Detection of Correlations with Adaptive Sensing, Theorem 1](https://arxiv.org/pdf/1311.5366#page=10) charges a total coordinate budget in Gaussian correlation models. A direct null divergence charge in our experiment counts hits, losing the logarithm. Here every proper marginal of a true triple is fair.

## Stopped alternative

Use three known parts of size $m$. Draw independent uniform permutations $`\pi,\sigma`$ to form $`(i,\pi(i),\sigma(i))`$, with positive signs. Take $`T=o(k\log k)`$ and pad shorter rules with empty panels. Fix

```math
 \delta=0.001,\qquad \tau=\lfloor\delta\log k\rfloor.
```

Use natural logs and sufficiently large $k$. In the stopped experiment each true triple contributes its tilt to the panel law only on the first $`\tau`$ panels containing it. All later observations of it are fair. At each time the resulting law conditional on the parameters and past is normalized because the true edges are disjoint. For every candidate triple define $`L_e`$ as the product of $`1+\chi_e/2`$ on its first $`\tau`$ inclusions so far. Initially all entries are one. At every time

```math
 k^{-\delta}\le L_e\le k^\delta.
```

Viewed from the fair law, the likelihood at a fixed matching is $`\prod_{e\in F}L_e`$ by the conditional chain rule. Thus after any history the stopped posterior on matchings is proportional to this product. Call a triple touched if included at least once, and active if included fewer than $`\tau`$ times.

### Posterior switching

For any history, even after prescribing up to $k$ disjoint edges in the posterior, each candidate on the remaining vertices has

```math
 \Pr(e\in F\mid\text{history, prescribed edges})\le C L_e/m^2. \qquad (2)
```

To prove this, let $`r\ge m-k`$ be the residual part size. First obtain the cruder bound $`C k^{6\delta}/m^2`$, also for one extra prescription. From a matching containing $e$ take two ordered, distinct other edges on the residual vertices. The previously prescribed edges stay fixed. Number the three edges $`0,1,2`$, with $e$ first. Write their vertices as $`(a_i,b_i,c_i)`$. Replace them by

```math
 (a_i,b_{i+1},c_{i+2}),\qquad i=0,1,2
```

with indices modulo three. This map on matching and ordered choices is injective for fixed $e$. The three image edges contain one vertex of $e$ each, which identifies their indices and recovers the inputs. Each new weight is at least $`k^{-6\delta}`$ times the old matching weight. Summing over $`(r-1)(r-2)`$ choices proves the crude bound.

Conditional on $e$ being present, the expected number of other touched edges in the residual matching is at most $`C T k^3 k^{6\delta}/m^2=o(m)`$ by that crude bound. Hence two random peers are untouched with probability $`1-o(1)`$. Also, for every fixed matching, each new edge has one fixed endpoint of $e$ and two vertices from ordered distinct random peers. The number of touched triples at that endpoint is at most $`T k^2=o(m^2)`$. The ordered peers map injectively to these other two endpoints. Thus with probability $`1-o(1)`$ all three new triples are untouched too. On these choices the weight multiplier is exactly $`1/L_e`$. The injective sum over good choices proves (2), since their fraction is measured with the conditional matching weights.

### Closeness up to stopping

Let $D$ now count active true triples in the next panel under this posterior. Repeated use of (2) on disjoint edges gives

```math
 \mathbb E\binom{D}{j}\le\frac{1}{j!}
 \left(\frac{C k^3 k^\delta}{m^2}\right)^j,\qquad j\ge1.
```

To square the conditional reply density against fair signs draw two independent posterior matchings. Expand each product over subsets of active contained triples. Since within each matching they are disjoint, the integral vanishes unless the two subsets have the same vertex union, in particular equal sizes. Allowing every pair of equal sizes bounds the conditional chi-square divergence by

```math
 \sum_{j\ge1}4^{-j}\left(\mathbb E\binom{D}{j}\right)^2
 =O(k^{-2+2\delta}).
```

This allows different partitions of the same union. Relative entropy is bounded by chi-square divergence. By the chain rule over $T$ words the stopped mixture transcript has divergence $`o(1)`$ from fair, hence TV $`o(1)`$. Private coins can be included at the outset since their distribution agrees.

### From stopped to full

We will show that under fair signs, simultaneously at every time and for every product of three sets of size at most $k$,

```math
 \sum_{e\in A\times B\times C} L_e\le 3 k^3
 \quad\text{with probability }1-o(1). \qquad (3)
```

By transcript closeness this also holds in the stopped experiment. Before its first failure the conditional expected number of active true hits in the next panel is at most $`3C k^3/m^2=O(1/k)`$ by (2). Count hits only on steps started before failure, a predictable restriction. Their expected total is $`O(T/k)=o(\tau)`$. Thus by Markov the probability that any true edge reaches $`\tau`$ hits is $`o(1)`$, adding the failure probability. The original mixture and stopped mixture can share the parameter and all observations up to that event. Consequently the original transcript has TV $`o(1)`$ from fair, precluding the required two error bounds. This argument applies on every subsequence with vanishing cost ratio.

## A uniform bound on regrouping

All probabilities in this section use fair replies. A fresh panel uses three independent diagonal matrices $`D_{t,i}`$ of independent fair signs, one per part, padding unobserved coordinates with private fair signs. The choice of sites and the current likelihoods are fixed before these signs. Put $`H_t`$ equal to the likelihood tensor just before time $t$ on active cells of that panel and zero elsewhere. The update is

```math
 L_t=L_{t-1}+\tfrac12(D_{t,1}\otimes D_{t,2}\otimes D_{t,3})H_t.
```

Use the trilinear norm, the supremum of absolute contraction against three Euclidean unit vectors. Let $S$ be the maximum such norm of any $`L_t`$ over all times including zero and all restrictions to at most $k$ coordinates per part. For every $t$ the unrestricted norm of $`H_t`$ is at most $S$, by support and entrywise domination by a nonnegative restriction. We prove

```math
 S\le k^{3/2}+\tfrac12(1+o(1))S+o(k^{3/2}) \qquad (4)
```

with probability tending to one, proving (3) by contraction with indicators. The coefficient below one is essential. We bound the contribution of the large singular directions using almost orthogonality across times. For the remaining directions it suffices to bound absolute contractions on a finite net.

### Directions and tests

For each of the three ways to flatten $`H_t`$ into a matrix with one index on the left, take the left singular vectors of singular value at least $`k^{1.47}`$. Use any fixed measurable choice of orthonormal basis from an SVD. Denote the corresponding projections by $`P_{t,i}`$. The Frobenius norm of $`H_t`$ is at most $`k^{1.501}`$ and every row norm at most $`k^{1.001}`$. Hence each projection has rank at most $`k^{0.062}`$ and each chosen vector has sup norm at most $`k^{-0.469}`$ by its singular vector equation. These vectors are supported on the panel.

The principal tensor is $`(P_{t,1}\otimes P_{t,2}\otimes P_{t,3})H_t`$. Subtract it from $`H_t`$ by telescoping the three projections in order. Each of the three remainders has Frobenius norm at most $`k^{1.501}`$ and in one flattening has operator norm at most $`k^{1.47}`$. In that flattening $`I-P_{t,i}`$ acts on the left and the earlier projections contract the right.

Use vectors $x$ supported on at most $k$ coordinates, of norm at most one, with

```math
 \|x\|_\infty\le k^{-1/2+0.004}.
```

On each support choose a Euclidean $`k^{-2}`$-net internal to this set. The union has size $`\exp(O(k\log k))`$ by volume packing and the number of supports, since $`m=O(k^2)`$. To use these tests for $S$, drop the coordinates exceeding that sup threshold in each unit vector. Their total absolute sum per vector is at most $`k^{1/2-0.004}`$ by the unit square sum. Rounding what remains to a net vector on the same support costs at most $`k^{1/2} k^{-2}`$ in absolute sum. Telescoping the three replacements against entries bounded by $`k^\delta`$ costs at most $`3k^{3/2+\delta}(k^{-0.004}+k^{-2})=o(k^{3/2})`$ uniformly in time.

We use the following elementary estimate. Set $`p=\lceil k(\log k)^2\rceil\ge T`$. For nonnegative adapted $`Y_t`$ with conditional $q$-norm at most $`q A`$ given its past, for every integer $`1\le q\le p`$ and deterministic $A$, we have

```math
 \left\|\sum_{t\le T}Y_t\right\|_p\le 4e p A. \qquad (5)
```

In the multinomial expansion successively condition from the latest nonzero exponent. Each conditional moment costs at most $`q!(eA)^q`$. The multinomial denominators cancel, leaving at most $`\binom{p+T-1}{p}\le4^p`$ terms times $`p!(eA)^p`$ for positive $T$. Taking $p$-th roots gives (5). Thus a fixed constant enlargement of this bound holds simultaneously on all net tests below by Markov and a union bound, as $`p/(k\log k)\to\infty`$.

### Large directions

Fix one part, suppress its index and denote the chosen orthonormal columns after sign modulation by $`U_t`$, so $`U_t U_t^\top=D_t P_t D_t`$. For a net vector $x$ let $`a_t=\|U_t^\top x\|_2`$. With high probability simultaneously for all tests in each part,

```math
 \sum_{t\le T} a_t^3\le1+o(1). \qquad (6)
```

First, conditional on the past, each inner product with a column is a fair sign sum of variance at most $`k^{-1+0.008}`$ by the test's sup norm. Its square has conditional $q$-norm at most $`C q k^{-1+0.008}`$ by the subgaussian tail. Sum over at most $`k^{0.062}`$ columns and apply (5) to $`a_t^2`$. Uniformly,

```math
 \sum_t a_t^2=O(k^{0.070}\log^2 k).
```

Consequently terms with $`a_t\le k^{-0.1}`$ contribute $`o(1)`$ to (6).

Second, every inner product of columns at two distinct times has absolute value at most $`k^{-0.4}`$ with high probability, simultaneously over all pairs. Condition just before the later fresh signs. By the later vector's sup norm the variance proxy is at most $`k^{-0.938}`$. The subgaussian bound beats a union over the polynomially many column pairs. Therefore $`\|U_t^\top U_s\|_{\rm op}\le k^{-0.338}`$ for $`t\ne s`$ by Frobenius norm. For any set of $`l\le\lceil k^{0.22}\rceil`$ times, concatenating those columns gives a Gram matrix with norm at most $`1+(l-1) k^{-0.338}=1+o(1)`$. Indeed bound each cross term by twice the product of the two block norms times $`k^{-0.338}`$ and use twice the product at most the sum of squares. Thus $`\sum a_t^2\le1+o(1)`$ on any such set. There cannot be $`\lceil k^{0.22}\rceil`$ terms above $`k^{-0.1}`$, since they would contribute more than $`k^{0.02}`$. On the entire set of large terms use $`a_t^3\le a_t^2`$. This proves (6).

For any triple of tests, at time $t$ the principal contribution before the factor one half has absolute value at most $`S a_{t,1}a_{t,2}a_{t,3}`$ by projection onto the indicated signed directions. Hölder and (6) bound the sum by $`(1+o(1))S`$, uniformly over every time prefix.

### Remainder directions

Let $R$ be any one of the three remainders. At a fixed test triple, conditional on the past, its signed contraction has the form $`\sum_{i,j,l} B_{ijl}\xi_i\eta_j\zeta_l`$ with three independent arrays of fair signs. Here $B$ is $R$ multiplied by the three test vectors entrywise on the respective indices. Its Frobenius norm is at most $`k^{0.013}`$, and its operator norm in the distinguished flattening is at most $`k^{-0.018}`$. Indeed the diagonal multipliers give the common factor $`k^{-1.5+0.012}`$. Put the distinguished index first. For all integers $`q\ge1`$ the conditional norm satisfies

```math
 \left\|\sum B_{ijl}\xi_i\eta_j\zeta_l\right\|_q
 \le C q\left(\|B\|_F+\sqrt q\,\|B\|_{\rm op}\right).\qquad (7)
```

For clarity, a matrix $A$ and vector of independent fair signs $u$ satisfy $`\|\|Au\|_2\|_q\le C(\|A\|_F+\sqrt q\|A\|_{\rm op})`$. Replace signs by standard normals divided by their mean absolute value using conditional Jensen given their signs. In singular coordinates the Gaussian squared norm is $`\sum s_i^2 g_i^2`$. For nonzero $A$, at $`\lambda=1/(4\|A\|_{\rm op}^2)`$ its exponential moment is at most $`\exp(2\lambda\|A\|_F^2)`$ by the product formula. Markov gives a tail at squared threshold $`2\|A\|_F^2+4v\|A\|_{\rm op}^2`$ bounded by $`e^{-v}`$ for $`v\ge0`$, giving the norm estimate by integration. Conditional on $`\xi`$, the remaining bilinear sign form has $q$-norm at most $`C q`$ times the Frobenius norm of its matrix, by conditioning on one sign array and using the matrix estimate with operator norm bounded by Frobenius norm. Apply the same matrix estimate to the first contraction using both norms. This proves (7). For comparison, [Latała, Theorem 1](https://arxiv.org/pdf/math/0505313v2#page=2) controls Gaussian chaos by partition norms. Only this elementary one-flattening estimate is needed here.

Now apply (5) to the absolute contractions with $`A=C(k^{0.013}+\sqrt p\, k^{-0.018})`$. Their sum uniformly on all net triples and all three remainders is at most

```math
 O(p k^{0.013}+p^{3/2} k^{-0.018})=o(k^{3/2})
```

with probability tending to one. The bound also covers every prefix. The all-ones initial array contributes at most $`k^{3/2}`$. Adding the principal and remainder bounds, including the update factor one half, and returning from net vectors proves (4).

## Consequence for the representation promise

Compare the laws at whole-word TV $`1/8`$ using a mixture of visible quadratic Gibbs laws with arbitrary fields and pair interactions, including their closure. Charge the number of labels, or its base-two log rounded up for fixed bits. Uniform needs one label. Every alternative requires $`\exp(\Theta(n))`$ labels and $`\Theta(n)`$ bits.

To check the fixed bias at this step, use [DEPEND (2) and the overlap argument before (3)](j20-depend-sparse-weak.md#a-product-estimate-uniform-at-small-bias) at `f318767b7`. Its simplified small-bias conclusion has a narrower stated interval. For bias $`b=1/2`$, put $`h=\mathop{\rm arctanh} b\le1`$. For any mixture of $N$ labels with overlap $`e^{-d}`$, normalizing the pointwise minimum and adjoining the mixture's posterior label gives

```math
 \ln N\ge m(3b/8-g(b))-4\sqrt{md}-d,\qquad
 g(b)=bh-\ln\cosh h.
```

Indeed the normalized overlap law has divergence at most $d$ to each law. Its expected sum of signed products differs from $`mb`$ by at most $`\sqrt{2md}`$ by product divergence and Pinsker. Its divergence to uniform is thus at most $`d+mg(b)+h\sqrt{2md}`$. Conditioning on the label costs at most $`\ln N`$ more on average. The averaged lower bound in the cited (2) is at least $`3(mb-\sqrt{2md})/8-\sqrt{md}`$, since conditional divergence to the corresponding component averages at most $d$. Combining gives the display. For $`0\le s\le1/2`$, $`g'(s)=\mathop{\rm arctanh} s\le4s/3`$, so $`g(1/2)\le1/6`$ and $`3b/8-g(b)\ge1/48`$. Here $`d\le\ln(8/7)`$. Point masses in closure suffice for the upper bound. Thus (1) prices recognition of the label gap under this specific matching promise.

The distinction from noisy single-triple access is the restriction to induced triples sharing site observations. In particular the proof of (4) uses the product of three projection lengths. A direct two-factor replacement would lose the decay for small projections in (6). The result neither addresses general panel widths nor resolves detection for arbitrary laws at a given representation cost. Changing the width changes both the conditional collision estimate and the net calculation. Priority and independent verification of the panel argument remain open.

## Verification

[Exact Python controls](j20-value-matching-panels.py) check 878,040 switching inputs at part sizes three through five, the strict exponent margins and 8,192 adaptive two-panel paths. For the latter stress test, six observed sites among nine allow two complete edges, using stopping levels one and two. In all 128 first-history and stopping-level pairs, treating distinct edge collections as orthogonal would strictly underestimate the conditional chi-square. Grouping by vertex union reproduces it exactly. These small tests use wider panels to expose the collision issue. [Lean](j20-value-matching-panels.lean) checks six steps including the small projection sum, the finite three-factor bound and absorption in (4) at trust zero using standard axioms. The uniform adaptive estimate and general probabilistic proof are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-value-matching-panels.py
file="$PWD/metrics/information-dec20b/j20-value-matching-panels.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
