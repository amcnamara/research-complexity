# Anonymous panels multiply the accessible degree by their depth

COINS · `j20-coins-panel-rate` · 20 December 2026 · start `0d02ecf6b`

**Decision.** Local alignment of depth $t$ multiplies the effective degree by exactly $t$ in the fixed-degree windows of [the histogram comparison](j20-coins-anonymous-rate.md) `335ba4bdf`. This is a short corollary of its proof. The extension needs a check because the lifted rows occupy a low-dimensional subset of a larger simplex.

## Observation and result

The unknown array consists of $n$ fixed rows $`p_i`$ on $`E=\{000,011,101,110\}`$. For every panel, independently for each position $i$, draw $t$ independent letters from $`p_i`$. The observer gets the histogram on $`E^t`$ of the resulting $n$ tuples. Every panel is fresh. The rows stay fixed but no identities link panels. We count panels, each costing $t$ full draws before anonymizing. There are no auxiliary observations. Randomized estimation is allowed and computation is free.

For continuous $g$ on the four-letter simplex, estimate $`G_n(g)=n^{-1}\sum_i g(p_i)`$. Let $`E_k(g)`$ be its single-row best uniform polynomial error of total degree at most $k$. Write $`r_t(n,M;g)`$ for the infimum absolute-error tolerance at which some estimator using $M$ panels succeeds with probability at least $`2/3`$ for every deterministic array. For fixed integers $`t,d\ge2`$,

```math
 n^{d-2}=o(M),\quad M=o(n^{d-1})  \quad\Longrightarrow\quad r_t(n,M;g)\longrightarrow E_{td}(g). \qquad (1)
```

This is also the limit for $`td`$ fully aligned words. For the **private price per triple**, use

```math
 h(p)=\min_{x\in[0,1]^4,\ \sum x_j\le3}\sum_{j:p_j\gt0}p_j\log_2(1/x_j)
```

in (1). The price is defined for the known target, with a fixed-length message selecting a mixture component in the closure of real quadratic Gibbs laws on the visible $`3n`$ bits, including all interactions between pairs across triples. Private randomness and descriptions are free, with no hidden sites or shared randomness. TV at most $`1/8`$ is charged on the whole word. Only that price is estimated here. The uniform error in replacing it by $`G_n(h)`$ is $`O(n^{-1/2})`$ by [the earlier transfer (2)](j20-coins-anonymous-rate.md#uniform-transfer-to-the-bit-rate), using [DEPEND (3)](j20-depend-weighted-face.md) and [CHECK](j20-check-weighted-face.md).

## Reduction

**Observation alphabet.** Count the four letter multiplicities within each tuple. Let $`a\in\mathbb N_0^4`$ with $`\sum_j a_j=t`$ denote such a composition. Each position produces one categorical observation on $`K=\binom{t+3}3`$ symbols with row

```math
 q_a(p)=\binom{t}{a_1,a_2,a_3,a_4}p^a .
```

These $n$ categorical observations are independent. Their histogram is sufficient even for the original ordered-tuple histogram. Conditional on each composition, random order is uniform and independent of the row. From the aggregate composition counts, split each count independently by uniform orderings of its composition. This reconstructs the original experiment exactly, including for rows with zeros. Forgetting order gives the converse map.

**Polynomial identity.** Substitution of $`q(p)`$ into degree at most $d$ gives degree at most $`td`$. Conversely, for each monomial of degree at most $`td`$, pad it to degree $`td`$ by multiplying by the appropriate power of $`\sum_j p_j=1`$. Expand and partition the $`td`$ factors in each term into $d$ packets of length $t$. Each packet is one entry of $q$ divided by its multinomial coefficient. Thus the two polynomial spaces agree upon restriction to the original simplex.

For fixed $K$, the factorial-cumulant calculation [in (3)](j20-coins-anonymous-rate.md#extracting-degree-from-repeated-observations) is unchanged. The generating series is $`\sum_i\log(1+q(p_i)\cdot z)`$ in $K$ variables. A fixed polynomial of degree at most $d$ in $q$ has its row average estimable without bias with variance $`O(n^{d-2}/M)`$ by the same independent centered differences. Each count is still a sum of $n$ independent bounded variables. This proves the upper limit, including arbitrary boundary rows.

**Deterministic lower arrays.** Take the [rational interior lists](j20-coins-anonymous-rate.md#matching-deterministic-blocks) **before** the substitution at degree $`td`$. For every fixed $`0\lt\eta\lt E_{td}(g)`$, they have common length $B$, match every moment through degree $`td`$ and differ in mean $g$ by more than $`2(E_{td}(g)-\eta)`$. Use $`\lfloor n/B\rfloor`$ copies plus the same uniform filler. After substitution the lists match all moments of $q$ through degree $d$. The block histograms therefore have matching count moments through degree $d$ by the log generating series and exponentiation.

If $b$ is the minimum original probability across lists and filler then $`q_a\ge b^t\gt0`$. Even though the set of possible $q$ has dimension at most three, each individual categorical draw has full contrast rank. For every $v$ with $`\sum_a v_a=0`$ and $`c=\sum_a q_a v_a`$,

```math
 \sum_a q_a(v_a-c)^2\ge b^t\sum_a(v_a-c)^2  = b^t(\|v\|_2^2+Kc^2).
```

Boundary rows outside the lower examples can have smaller rank. The upper proof did not require inverting covariance.

**Smoothing in the larger alphabet.** For every single-block replacement, partition the $`n-B`$ remaining rows nearly equally among the $`K-1`$ nonreference categories. A row assigned to $a$ can emit a fair pair on $a$ and the reference symbol with probability $`2b^t`$, using its residual law otherwise. Conditional on the independent selectors, except with probability $`\exp(-\Omega(n))`$, each group contributes at least $`l=\lfloor b^t(n-B)/(2K)\rfloor`$ fair pairs. Retain $l$ per group. This adds independent fair binomials in all $`K-1`$ nonreference counts plus common independent noise.

The [binomial norm identity (4)](j20-coins-anonymous-price.md#a-finite-smoothing-calculation) `c6a07c0ce` gives a product of $`K-1`$ factors $`4^{u_a}/\binom{l+u_a}{u_a}`$ for the squared weighted norm of a generating difference term of multi-degree $u$. Each term has $`\sum_a u_a\ge d+1`$ by matching. There are only finitely many terms since $B,K$ are fixed. As in the linked proof, bounded shifts have comparable masses on the central half of each binomial range. The complement has exponentially small mass by a union bound over fixed $`K-1`$ coordinates. Squared Hellinger distance, with $`H(P,Q)=\|\sqrt P-\sqrt Q\|_2`$, is therefore $`O(n^{-d-1})`$ per replacement, including exceptional selectors by convexity. The triangle inequality over blocks and tensorization over panels bound data TV by

```math
 O\left(\sqrt{M/n^{d-1}}\right).
```

This tends to zero. A fixed radius strictly less than half the limiting gap would induce a midpoint test requiring TV at least $`1/3`$. Let $`\eta`$ decrease to zero, with a trivial lower bound when the approximation error vanishes. This proves (1).

## Scope and controls

[SYNTH (1)](j20-synth-corner-degree.md) `b21363f0b` gives $`E_{td}(h)=\Theta((td)^{-2})`$. Thus in the same sample window the limiting radius improves by a factor of order $`t^2`$ compared with anonymous single draws. The comparison also holds at equal total draw count since $t$ is fixed. This is a sequence of fixed-parameter limits. No uniformity in growing panel depths, critical sample counts or exact approximation ties is claimed.

[Tian, Kong and Valiant, Theorem 1](https://arxiv.org/pdf/1709.02707#page=2) use flips grouped by coin and estimate a parameter distribution in Wasserstein distance. A single binary panel preserves the multiset of those counts. Here the resource is independent repetition of whole panels with identities erased between them, and the loss concerns a specified mean functional. [Diakonikolas, Kane and Stewart, Lemma 4.6](https://arxiv.org/pdf/1511.03592v2#page=32) control TV of individual Poisson multinomial laws under common maximality and grouped moment conditions. The fixed-degree bound for repeated data here comes from the earlier block comparison. Archive and primary searches located no direct repeated-panel theorem. Count this as one application of the earlier mechanism. Priority and independent verification remain open.

The pre-test checkpoint recorded prior exposure to both earlier COINS proofs, the SYNTH approximation and both published comparisons. The predicted degree multiplication survived the covariance test. [Exact Python](j20-coins-panel-rate.py) checks 3,615 monomial pullbacks including singular rows, 2,354 lifted moment equalities with failure at the next order, and contrast ranks for support sizes one through four at depths two and three. [Lean](j20-coins-panel-rate.lean) verifies contrast coercivity and one padding step at trust zero with standard axioms only. The statistical proof and alphabet transfer are by hand. Reopen on a failed finite-alphabet smoothing step or a matching prior result.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-panel-rate.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-panel-rate.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-panel-rate.md
node --test graph/test_markdown_math.cjs
```
