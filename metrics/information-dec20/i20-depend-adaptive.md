# Select higher-order witnesses from the revealed data

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Certificate transfer](i20-depend-contrast.md) at `be749de2c` · [Coarse pinning](i20-depend-pinning.md) at `87f82b25a` · [Product input](i20-mix-order.md) at `94e8cc516`. Author proof with partial formal checks. Independent verification and priority are open. Class obligations are unchanged.

## A sample-dependent criterion

A random partial observation can determine which sites to test, even if no fixed grouping captures many of the interactions. We use stability in **mean TV under actual conditional resampling**. A witness is allowed to be wrong on some completions. The number of candidates considered does not enter the cost.

Take $n$ visible sites with alphabets of size at most $q$. The target $P$ can have zeros. For a $d$-set $B$, with $`d\ge2`$ fixed, let $`p_B(x)`$ denote the full row on $B$ given $`x_{B^c}`$ for a word $x$ in the support. Call a row strong if it admits two distinct letters per site defining a binary face, indexed by $`u\in\{0,1\}^d`$, on which

```math
\min_u p(u)\ge s\gt 0,\qquad \left|\sum_u(-1)^{|u|}\log p(u)\right|\ge b\gt 0 .
```

There is no floor outside the face. Define the free set $S$ by retaining each site independently with fixed probability $`p\in(0,1)`$. For a fixed supported word $x$ and support $B$ use the drift

```math
D_B(x)=\mathbb E_{S\mid B\subseteq S} \ \mathbb E_{Y\sim P(\cdot\mid X_{S^c}=x_{S^c})} \mathrm{TV}\big(p_B(x),p_B(Y)\big).
```

The inner law draws all free sites jointly from the true conditional. Every history in this definition has positive probability. No worst-case influence condition is imposed.

Let $Q$ be a mixture of $K$ laws given by arbitrary factors on at most $`d-1`$ visible sites each. This includes unrestricted interactions across the eventual groups and limits of positive laws. The label is the only hidden variable. Computation and the duration of any search for candidate groups are unrestricted. Fix $`\theta\gt \epsilon\ge0`$, $`\theta\le1`$ and $`\alpha\gt 0`$. Put

```math
N=2^d,\quad \gamma=\theta-\epsilon,\quad t=\min\{s/2,sb/(4N)\},\quad \eta=\gamma t/24,\quad \delta=\gamma\eta/32 .
```

**Theorem.** Suppose with target probability at least $`\theta`$ there are at least $`\alpha n`$ distinct $d$-sets $B$ with strong $`p_B(x)`$ and $`D_B(x)\le\delta`$. Then

```math
\mathrm{TV}(P,Q)\le\epsilon \quad\Longrightarrow\quad \log K\ge\Omega_{d,q,s,b,\alpha,p,\gamma}(n).
```

In particular, the premise requires no predetermined packing, no compatibility of faces across words and no bound on how many sets meet a site. Under this drift test we will deduce bounded incidence at each word. With only the strength test the implication would fail even given a large matching.

## First observation and the overlap obstruction

A strong row remains of floor at least $`s/2`$ on the same face and absolute contrast at least $`b/2`$ after a TV perturbation at most $t$. Each cell changes by at most $t$ and the total log contrast changes by at most $`2Nt/s`$. In particular a strong row is at distance greater than $t$ from every product across a nontrivial split of its sites. A product positive on that face has alternating sum zero because both log factors miss a site.

Given a mask $S$ and supported pin $`z=x_{S^c}`$, let $R$ be the conditional law of the free sites. Accept a free $d$-set $B$ when there exists a strong reference row $`v_B=p_B(x')`$ at some supported word $`x'`$ in this cell such that

```math
\mathbb E_{Y\mid z}\mathrm{TV}(p_B(Y),v_B)\le\eta . \qquad (1)
```

Select the reference and its face by a fixed rule using the whole **table** and the pins. This is a function of $`S,z`$ alone. The sampled free values are unavailable. Write $`R_B`$ for the marginal on $B$. By convexity $`\mathrm{TV}(R_B,v_B)\le\eta`$. More importantly,

```math
\mathrm{TV}(R,R_B\otimes R_{S\setminus B}) =\mathbb E_{Y\mid z}\mathrm{TV}(p_B(Y),R_B)\le 2\eta . \qquad (2)
```

This follows by disintegrating against the common exterior marginal. The joint-versus-product distance is also the finite two-group absolute regularity coefficient, related to [McDonald, Shalizi and Schervish, Definition 2.1](https://arxiv.org/pdf/1103.0941#page=2).

If a distinct accepted set $C$ meets $B$, marginalize the two laws in (2) onto $C$. This places $`R_C`$ within $`2\eta`$ of $`R_{C\cap B}\otimes R_{C\setminus B}`$. Both parts are nonempty, since the sets have equal size. Hence $`v_C`$ is within $`3\eta\lt t`$ of a split product, a contradiction. **All accepted sets in a cell are disjoint.** This eliminates competition between candidates before any label or likelihood comparison.

### From a count at the actual word to many accepted sets

Fix a supported $x$ satisfying the count premise. For each qualifying $B$, conditional on $`B\subseteq S`$, a failure to accept requires the inner expectation in the drift definition to exceed $`\eta`$, since $x$ itself provides an eligible reference otherwise. Markov gives failure probability at most $`\delta/\eta=\gamma/32`$. Thus each qualifying support is accepted with unconditional probability at least $`p^d/2`$ over masks at this $x$.

At any one site the acceptance events for incident sets are disjoint. Consequently at most $`2/p^d`$ qualifying sets at $x$ meet a site. Greedy packing gives a family of $`h\ge\alpha n p^d/(2d)`$ disjoint qualifying sets. This family depends on $x$ and is used **only** to prove a probability estimate. The actual selection rule still uses only pins.

The number from this family entirely free is binomial with mean $`hp^d`$, so is at least $`hp^d/2`$ except with probability at most $`\gamma/8`$ for sufficiently large $n$. The expected number free but rejected is at most $`hp^d\gamma/32`$. With probability at least $`1-\gamma/8`$ it is at most $`hp^d/4`$, regardless of dependence between rejections. Put

```math
r=\left\lfloor\frac{\alpha n p^{2d}}{8d}\right\rfloor .
```

Averaging over $x$, the probability of a first cell with at least $r$ accepted sets is at least $`\theta-\gamma/4`$. Mark such cells successful. In each take exactly $r$ accepted sets in a fixed order. Nothing depends on which family demonstrated success.

## Second observation and the entropy charge

In each successful cell reveal every free site outside the selected groups. Then keep a uniform $m$-subset of those $r$ groups and pin the remaining groups. In unsuccessful cells reveal everything. The first mask and a uniform permutation of the group indices can be generated independently of the word. For each fixed realization the observations form a partition into sections because the group list uses only the first pins. In particular the choice does not leak a function of the unobserved letters. Conditioning a competitor on a final cell simply restricts its factors. Histories with zero competitor probability carry zero overlap.

At a final cell within a successful first cell, let $`u_B`$ be the conditional marginal on a retained group $B$. Averaging (1) over the further pins and using convexity shows that the expected $`\mathrm{TV}(u_B,v_B)`$ conditional on the first cell and the list of retained groups is at most $`\eta`$. Indeed these further observations concern only other sites, so $`u_B`$ averages the same full conditionals over its remaining exteriors. Thus the expected fraction of retained groups whose face loses the floor $`s/2`$ or contrast $`b/2`$ is at most $`\eta/t=\gamma/24`$.

Let $k$ denote the sum of the [MIX scores](i20-depend-pinning.md#setup) of the final conditional marginals, zero on unsuccessful cells. Each retained good group contributes at least

```math
k_0=\frac{s}{4N}\left(1-\frac1{\cosh(b/4)}\right)\gt 0.
```

Use $`\mu(x)=\min(P(x),Q(x))`$ and let expectations with subscript masks average both observation choices. For every $m$, given $`\mathrm{TV}(P,Q)\le\epsilon`$,

```math
\mathbb E_{\mathrm{masks}}\sum_x\mu(x) k(x)/m \ge k_0(\theta-\gamma/4-\epsilon-\gamma/24)\ge k_0\gamma/2 . \qquad (3)
```

Indeed removing $`P-\mu`$ costs at most $`\epsilon`$ in successful mass, and the lost fraction on success costs at most its original target expectation. No conclusion about the distribution of the hidden component given the selected groups is required.

### Why further pinning pays for the remaining dependence

For a fixed partition above form $V$ by keeping each target cell mass and replacing the conditional law within by its product of final marginals. Use singleton cells for failures. A positive target word has positive $V$ mass. As in [the common-overlap inequality](i20-depend-pinning.md#a-bound-with-one-common-overlap),

```math
\sum_x\sqrt{V(x)Q(x)}\,e^{k(x)}\le\sqrt K,\qquad 2\sum_x\mu(x)k(x)\le\log K+2+D(P\Vert V). \qquad (4)
```

For the first bound apply the product lemma to each positive component section, sum with geometric cell weights and use Cauchy–Schwarz. For the second apply Jensen with the normalized overlap and use its domination by both laws, as in the cited inequality. This extension needs only the partition property. Using a matching chosen by inspecting the entire word inside (4) would lack that justification.

Write $`e_m=\mathbb E_{\mathrm{masks}}D(P\Vert V)/m`$. Conditional on a successful first cell and the sites outside the groups, the residual law is a fixed law on $r$ blocks, each of size at most $`q^d`$ in alphabet cardinality. The final free subset is uniform at each $m$. Its average conditional total correlation per free block at $m$ equals $`(m-1)(g_m-g_{m-1})`$, with $`g_m`$ the average entropy per free block given the pins. This is the [harmonic profile identity](i20-synth-depend.md#the-section-lemma). It holds separately in every such history, with the same first-stage selection for all $m$. After averaging,

```math
\sum_{m=l}^r\frac{e_m}{m-1}\le d\log q\qquad(2\le l\le r).
```

Combining (3) and (4), dividing by $`m(m-1)`$ at each size and summing gives

```math
\left(\frac1{l-1}-\frac1r\right)(\log K+2) \ge k_0\gamma\log(r/l)-d\log q .
```

Take $`l=\lfloor r\exp(-(d\log q+1)/(k_0\gamma))\rfloor`$. For large $n$ this is at least two and a fixed fraction of $n$, and the right side is at least one. This proves the assertion.

## Examples and failure tests

### A positive target with no fixed useful packing

Let $`M=2^L`$. Use $`dM`$ visible binary data sites in $d$ groups indexed cyclically by $`0,\ldots,M-1`$, plus an $L$ by $L$ visible array of binary selectors. With probability $`1-1/M`$ each row repeats one independent fair digit, and with probability $`1/M`$ the array is uniform. Call an array coherent if all its rows are constant. Interpret the first column as a shift $j$. This is uniform in either case. Given the array, independently for each $i$ give the tuple

```math
(X_{1,i},\ldots,X_{d-1,i},X_{d,i+j\bmod M})
```

probability $`2^{-d}(1+\lambda\pi)`$ per word, with parity sign $`\pi`$ and fixed $`0\lt \lambda\lt 1`$. This defines a strictly positive joint table. Each designated support is strong for $`s\le(1-\lambda)/2^d`$ and $`b\le2^{d-1}\log((1+\lambda)/(1-\lambda))`$.

On data sites any other $d$-set has a split full conditional once the array is given. A fixed data support therefore has probability at most $`1/M`$ to be strong. Every fixed disjoint list contains at most $M$ data supports and at most $`L^2`$ supports meeting selectors. Its expected number of strong groups is at most $`1+L^2=o(M)`$. Nor can a bounded number of exterior pins certify a designated data support throughout the pinned section. Leaving any first-column digit free permits a different shift, and all data completions have positive mass.

For a supported initial word $x$ put

```math
h(x)=\mathbb E_S P(\mathrm{incoherent}\mid X_{S^c}=x_{S^c}).
```

Averaging over $P$ gives $`\mathbb E h\le1/M`$. Except on mass $`o(1)`$, the initial array is coherent and $`h(x)\le M^{-1/2}`$. At any such word, conditional on a designated data set being free, the chance of an entirely free selector row is at most $`L p^L`$. Otherwise a coherent new draw must have the original shift. The chance of drawing an incoherent array is at most $`h(x)/p^d`$ by dropping the mask restriction in its nonnegative numerator. Thus **simultaneously** for every designated tuple,

```math
D_B(x)\le L p^L+p^{-d}M^{-1/2}=o(1).
```

The theorem gives exponential mixture size at every fixed TV error less than one. The result uses no extra labels in the competitor for the selector array. Its entries are visible to both laws.

### Candidate multiplicity and post-selection

* **A hidden common sign creates many misleading marginal gaps.** Given a fair hidden sign, let $n$ visible signs independently agree with it with probability $`5/6`$. This is a two-component independent mixture, exact at zero TV. Every one of the $`\binom n2`$ unconditional pair marginals is $`(26,10,10,26)/72`$ in lexicographic order. Thus many strong marginals, even with a large disjoint subfamily, cannot substitute for (1). Picking them before checking their residual dependence would assign a false cost.
* **Full strength and a matching still need stability.** In $`P(x)=2^{-n}(1+\lambda\prod_i x_i)`$ on signs, every $d$-set has the same full floor and absolute gap as the designated data tuples above. Uniform has TV $`\lambda/2`$. Given a free $B$, whenever another site is free, the exterior parity of the fresh draw is uniform, since summing over $B$ cancels the global term. Thus the mean drift is exactly $`\lambda(1-(1-p)^{n-d})/2`$. Keeping only absolute gap sizes would miss these sign changes.
* **One shared site inside every candidate.** The [star example](i20-depend-contrast.md#what-fails-without-the-hypotheses) has linearly many incident supports with a fixed gap and matching size one. Two components suffice. Its hub floor collapses. Here it is the combination of strong rows and actual resampling stability that makes a count enough. The preceding proof does not identify a count with a packing unconditionally.

### The active-mass margin matters

A visible selector can gate an entire hard phase. For example use $L$ copies of a common visible bit, equal to one with probability $`\theta`$, and $M$ independent data tuples with the preceding parity law in phase one, uniform otherwise. Take $`L\to\infty`$ and $`L=o(M)`$. In the active phase each tuple has drift at most $`p^L`$, because any pinned copy reveals the phase. This singular law is allowed. At TV tolerance below $`\theta`$ the theorem forces exponentially many lower-order components. For tolerance at least $`\theta`$ a mixture of two product laws reproducing the selector and using uniform data suffices. In particular the criterion accommodates a rare inactive phase without charging it an exponential penalty.

## Verification and scope

[Lean](i20-depend-adaptive.lean) checks the overlap contradiction using finite marginal sums, triangle inequalities and the two distance bounds, in unhalved units. Pinned Lean 4.19.0 at trust zero reports standard axioms only. The packing, adaptive entropy bound and limiting examples are handwritten. [Exact tests](i20-depend-adaptive.py) cover 5,967 candidate cells and 1,674 further pinning tests on five six-bit laws. The tests include positive and singular shifts, independent pairs, a two-component hidden-sign mixture and a global parity tilt. They check acceptance, split distance, disjointness and further averaging without dividing by null histories. The small shifts exercise conditional selection and do not assert that their drift already meets the asymptotic hypothesis.

Unlike [short certificates](i20-depend-contrast.md), this test needs stability of the **row**. A signed gap alone on a guaranteed event can allow larger changes in the nuisance marginals. Conversely, the visible random shift has no short certificate for its data tuples. A weakening to stability of suitable lower-dimensional summaries of the conditional table remains open.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20/i20-depend-adaptive.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-adaptive.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
