# From observation influence to a decoder using few coordinates

SYNTH · `i20-synth-junta` · 20 December 2026 · start `7b8c7f2ad` · for COINS `i20-coins-regular`

## What transfers

Use the finite model of [COINS's certificate argument](i20-coins-regular-cylinders.md) at `c64fba423`. The input word $X$ and message plus seed $J$ can have any joint distribution. Given them, the observations $Y$ are independent with fixed finite rows $`A_{X_j}`$. For fixed $J$, site $i$ and independent decoder tape $t$, the output is $`f_{i,t}(Y)`$ on a fixed finite alphabet. For a fresh draw of site $j$ **from its actual row** write $`Y^{(j)}`$. The hypothesis is

```math
 \mathbb E_{X,J,i,t}\sum_j
 \Pr(f_{i,t}(Y)\ne f_{i,t}(Y^{(j)})\mid X,J,i,t)\le M, \qquad (1)
```

where $i$ is uniform and $M$ fixed. A junta is a function of a specified subset of the observations. Specifying the subset can itself depend on the available auxiliary, site and tape.

- On one known product law with positive cells bounded below, (1) gives juntas of bounded size at every fixed mean Hamming tolerance. Under the comparison conditions below the same holds **simultaneously over hidden inputs** in the prior average, with one decoder. A supplied field $`C=C(X,J)`$ costing $`H(C\mid J,Y)=o(n)`$ may be used in those conditions. Thus arbitrarily slowly growing certificate sizes suffice for vanishing mean Hamming error.
- This applies to uniform type classes on a fixed number of known groups with nonzero state frequencies bounded below and a common observation. In that case an additional posterior argument gives **exact support** for the operational test. For arbitrary mixtures with a common observation, a vanishing left side of (1) suffices by the [predictable features theorem](i20-coins-regular-prediction.md) at `2dd90d30a`.
- Neither the rowwise junta theorem nor Hamming approximation alone proves the unrestricted support statement. Below, a redundant selector requires a growing number of observed coordinates without advice but is cheap to disclose. A separate threshold example blocks the direct comparison of the junta error with the certificate cost.

## Product estimates and a comparison test

[Keller and Lifshitz, v1, Theorem 1.2](https://arxiv.org/pdf/1703.10116v1#page=2) state Friedgut's theorem for balanced Boolean functions on the uniform cube. The balance, measure and input available to the decoder all need attention here. We give the finite product proof, allowing deterministic coordinates by restricting to the support.

Let $`\nu`$ be a product with all nonzero one-letter masses at least $`p_0\gt0`$. Decompose real functions orthogonally by subsets of sites using the commuting projections $`E_j`$ averaging out coordinate $j$ and $`D_j=I-E_j`$. Degree is subset size, $`P_{\le l}`$ denotes projection onto degrees through $l$, and $`N_r`$ multiplies degree $k$ by $`r^k`$. For a fixed $`r\gt0`$ with $`4r^2\le1`$ and $`3r^4\le p_0`$,

```math
 \|N_r u\|_4\le\|u\|_2,\qquad
 \|P_{\le l} u\|_2\le r^{-l}\|u\|_{4/3}. \qquad (2)
```

On one site write $`u=a+v`$ with $v$ centered and put $`h=rv`$. In the fourth moment expansion use $`4ah^3\le2a^2h^2+2h^4`$ and $`\mathbb E v^4\le(\mathbb E v^2)^2/p_0`$ to bound $`\mathbb E(a+h)^4`$ by $`(a^2+\mathbb E v^2)^2`$. For two groups of variables, apply the first-group estimate at each value of the second group after smoothing the second. Minkowski moves the resulting inner first-group $`L^2`$ norm outside the second-group $`L^4`$ norm as an upper bound. Apply the second-group estimate inside. Induction proves the first inequality, and self-adjointness, duality and the degree multipliers give the second.

For a letter indicator $f$, consider first $`F=f`$ with the known product law. Write $`D_j F=D_j a_j`$ where $`a_j=f(Y)-f(Y^{(j)})`$ is averaged over the fresh independent draw before applying $`D_j`$. Then $`|a_j|\le1`$ and $`\sum_j\mathbb E_\nu |a_j|`$ is at most the total influence. The projection bounds below apply with zero error terms.

### The mixed law and a cutoff

Now assume every row gives a common letter $`*`$ probability at least $`a\gt0`$. Given $`J,C`$, write $`\mu`$ for the mixed observation law. Assume for each large fixed $R$ that a known product reference $`\nu`$ as above and a known function $`0\le\phi\le1`$ satisfy

```math
 \begin{aligned}
 &\mu\{\phi\ne1\}\le e_R,\qquad \mu(y)\le B\nu(y)\quad(\phi(y)=1),\\[0pt]
 &\mu(y)\ge b_R\nu(y)\quad(\phi(y)\gt0),\qquad
 \sum_j\mathbb E_\nu(\phi(Y)-\phi(Y_{j\gets *}))^2\le e_R .
 \end{aligned} \qquad (3)
```

Require $`e_R\to0`$, $`b_R\gt0`$ and $B,p_0$ uniform in $R$ and length, with $`\nu`$ including the star on each site. One may exclude conditioning cells of total probability tending to zero. A bounded likelihood ratio in both directions suffices with $`\phi=1`$.

Take $`F=\phi f`$. Subtracting its value at the common reset before applying $`D_j`$ gives $`D_j F=D_j(a_j+v_j)`$ with

```math
 a_j=\phi(Y)(f(Y)-f(Y_{j\gets *})),\qquad
 v_j=f(Y_{j\gets *})(\phi(Y)-\phi(Y_{j\gets *})).
```

Then $`|a_j|\le1`$, $`\sum_j\|v_j\|_2^2\le e_R`$. The probability of disagreement with the forced reset under $`\mu`$ is at most the true conditional resampling disagreement divided by $a$, averaged over the hidden inputs. Indeed the replacement equals the star with conditional probability at least $a$ for every input. Thus

```math
 L=\sum_j u_j,\qquad u_j=\mathbb E_\nu |a_j|,\qquad
 \mathbb E_{J,C,i,t} L\le M/(a b_R).
```

This uses the actual input only in the estimate. The decoder can compute $`u_j`$ from its conditional table.

### Selecting sites

For $`S=\{j:u_j\gt \theta\}`$ we have $`|S|\le L/\theta`$. The high-degree mass of $F$ is bounded by $`2(L+e_R)/(l+1)`$ using $`\sum_j\|D_j F\|_2^2`$. The low-degree mass outside functions of $S$ is at most

```math
 \begin{aligned}
 \sum_{j\notin S}\|P_{\le l}D_j F\|_2^2
 &\le 2r^{-2l}\sum_{j\notin S}\|a_j\|_{4/3}^2+
       2\sum_{j\notin S}\|v_j\|_2^2\\[0pt]
 &\le 2r^{-2l}\sqrt\theta\,L+2e_R .
 \end{aligned}
```

The first bound uses (2) only on $`a_j`$. The last uses $`\|a_j\|_{4/3}^2\le u_j^{3/2}`$. Hence the sum of these bounds controls squared error of $`\mathbb E_\nu[F\mid Y_S]`$. On $`\phi=1`$, compare by $B$ in (3) and threshold at one half, costing at most four times the squared error. Else charge the full exceptional probability. Extend any undefined table on its selected alphabet by a constant.

Choose $R$ first, then discard large $L$ cells by Markov at any small prescribed cost, then choose $l$ large and $`\theta`$ small. The exceptional outputs may be constants. Combining the finitely many letter indicators by a fixed tie rule gives a bounded union of selected sets for each site and tape. Letting the accuracy improve slowly proves the Hamming statement. For a known product one uses the same proof without a common symbol, with $`B=1,e_R=0`$ and the independent replacement used above. Applying this last argument separately at each hidden input generally produces different tables.

## A test using conditional type classes

Suppose given $`J,C`$ the input is uniform over words with prescribed counts in each of a bounded number of known groups. Assume the nonzero frequencies are uniformly positive. The groups are conditionally independent. Work first in a group of length $m$ with frequencies $`\pi`$ on $s$ active states. Generate iid states from $`\pi`$ and observations by $A$. Use the product observation law with row $`\pi A`$ as reference. The true law conditions the states on their exact counts. Thus the observation likelihood ratio is

```math
 \frac{\Pr(\mathrm{counts}(X)=m\pi\mid Y=y)}
      {\Pr(\mathrm{counts}(X)=m\pi)}.
```

The denominator is of order $`m^{-(s-1)/2}`$ by Stirling's bounds. Use the maximum absolute deviation of the observation counts from $`m\pi A`$ in units of $`\sqrt m`$. Let $`\phi`$ equal one up to deviation $R$, taper linearly to zero by $`2R`$, and be zero thereafter. Under the true law conditional on any input of the specified counts, observation counts are sums of independent indicators with the specified means. Chebyshev and a finite union bound give exceptional probability $`O(R^{-2})`$. The sum of squared reset costs is at most $`R^{-2}`$.

Here are the details for the likelihood ratio at deviations up to $`2R`$ and $m$ sufficiently large for this fixed $R$. In the iid experiment the states given $y$ are independent with posterior vectors $`q_z(x)=\pi(x)A_x(z)/(\pi A)(z)`$ at the observed symbols. There are at least $`am/2`$ stars and $`q_*`$ has a uniform floor on all active states. The posterior mean counts differ from $`m\pi`$ by $`O(R\sqrt m)`$ since $`\sum_z(\pi A)(z)q_z=\pi`$. Condition on all nonstar states. The remaining star counts are multinomial with probability vector $`q_*`$. Their largest atom is $`O(m^{-(s-1)/2})`$ uniformly in $R$. With probability at least one half all nonstar counts lie within $`O(\sqrt m)`$ of their own means. The required remaining counts then differ from their star means by at most $`O((1+R)\sqrt m)`$. Each such multinomial atom has probability at least $`c_R m^{-(s-1)/2}`$ for $`c_R\gt0`$. These two estimates follow from the factorial formula and Stirling, using that within this window the empirical proportions stay above half the floor and the divergence from $`q_*`$ is $`O((1+R)^2/m)`$. For the maximum one can use the same estimate at a mode, whose counts are within $`O(s)`$ of the means by comparing one-count moves. This proves (3) for large groups.

For a bounded number of groups multiply the cutoffs and ratios. Small groups below the length threshold for a given $R$ may instead be disclosed in $C$ by sending their input letters. This costs bounded entropy for that fixed $R$, and on them the known product itself is the reference. Pass to a slowly growing $R$ so this remains sublinear.

**Exact support in this case.** On the central window, every state $x$ active in that group with $`A_x(y_i)\gt0`$ has conditional probability at site $i$ at least a positive constant depending only on $R$ and the fixed floors. In the numerator of the preceding posterior count calculation first fix $`X_i=x`$ at probability $`q_{y_i}(x)`$ bounded below. The remaining target counts move by one and at most one star is lost. Apply the same lower bound and divide by the uniform upper bound. Thus for a decoder with vanishing mean violation probability, the probability of a letter invalid for **any** such state is negligible at fixed $R$, apart from the exceptional window. Bob can test that finite condition. On disclosed small groups he can test validity directly.

Replace all flagged letters by the [always-valid fallback](i20-coins-regular-fallback.md) at `46090e802`. Check all compatible states even outside the central window. The cost is $`o(n)`$ extra conditional entropy and the mean fraction of changes vanishes by taking $R$ slowly to infinity. This posterior argument for support does not need the influence bound. Under each uniform input-type prior, with bounds uniform in the type, [the sparse audit and likelihood accounting, Steps 2–4](i20-coins-regular-audit.md#step-2-auditing-changes-and-replacing-a-few-input-groups) at `25fd12e7e` now apply. This gives the exact-support version of the operational test, leaving approximation of the allowed probabilities intact.

## Two limits and one vanishing-influence transfer

**Redundant selector.** Let $`m=2^l`$. A hidden uniform index $H$ has its $l$ bits each repeated $`2l^2+1`$ times in the input. Observe these through independent bit flips of probability one quarter. On $m$ other sites a fixed third state generates independent fair data bits. Take $J$ constant. Read the data bit at the address estimated by bitwise majority. One may repeat this same output at all sites to test mean Hamming error. This is a decoder example, with no product report target asserted.

The probability of a wrong address is $`l\exp(-\Omega(l^2))`$ by binomial concentration. For each control bit the chance of a changed output upon resampling is at most twice the error probability of that bit's majority, by comparison with the original true address bit. For the data part the sum of resampling influences is one half. This gives (1) uniformly on the indicated hidden inputs.

An unassisted Boolean decoder with certificates of size at most $k$ everywhere can be evaluated by a tree of depth at most $`k^2`$. At each step query an entire remaining one-certificate if a one is possible. If it fails, every compatible zero-certificate has lost at least one unqueried position since opposite certificates conflict. Stop when the output is forced. All observation words are possible here. Thus the whole tree uses fewer than $`2^{k^2}`$ distinct data indices. Unless $H$ is among those indices, its fair data bit is independent of the tree output given $H$. At $`k=o(\sqrt{\log m})`$ the approximation error is therefore at least $`1/2-o(1)`$, even averaging over independent tapes. The field $`C=H`$ costs at most $`\log_2 m=o(n)`$ bits and permits a one-query decoder with vanishing error. This defeats direct selection of a common small junta without the field. It does **not** defeat the allowed disclosure.

**Rate of the approximation.** On $n$ fair bits regard the word as a binary fraction and compare it to $`1/3`$. This Boolean threshold has total resampling influence at most two, since changing bit $j$ matters only when the first $`j-1`$ bits match the alternating expansion of $`1/3`$. Yet every Boolean approximation with certificates of size at most $k$ everywhere with $`2k+2\le n`$ has error at least $`2^{-2k-2}`$. Fix any tail and the alternating prefix of length $`2k+2`$. A certificate there misses at least one bit of each kind in the prefix. Flipping one or the other forces opposite threshold values without changing the approximation. This proves a mistake on at least one prefix for each tail. Therefore a junta error used as the new violation bound need not meet $`k=o(\log(1/\mathrm{error}))`$ in the cylinder argument. This is a failed quantitative premise, not an impossibility of support repair.

**Vanishing influence, arbitrary hidden rows.** If the left side of (1) vanishes, for every $`X,J,i,t`$ take the conditional modal letter as a deterministic feature of $`X,J`$ indexed by $`i,t`$. The discrepancy probability of the actual decoder from this mode is at most the disagreement of two independent outputs given those parameters. This is the sum of the variances of the letter indicators. Product variance tensorization bounds that sum by the total resampling influence, by summing the conditional one-site variances. Thus these features can be predicted by the actual decoder with vanishing mean error.

The [tape sampling step](i20-coins-regular-prediction.md#features-indexed-by-the-decoder-tape) uses the suggestion sent from this ticket and proved by COINS at `2dd90d30a`. Sample a constant times $n$ site and tape pairs at each fixed accuracy to preserve separation of all input pairs, apply their growing-alphabet prediction estimate, and choose a consistent representative after trimming. This gives a deterministic supplementary field of conditional entropy $`o(n)`$ recovering the modes with vanishing mean error. The recovered letters need **zero** observation queries with the field fixed. With a common observation and the same type-uniform operational hypotheses, the [exact-support application](i20-coins-regular-prediction.md#application-to-exact-support) therefore applies with fixed certificate size.

## Handoff and checks

COINS incorporated the tape extension and confirmed the product-comparison estimate was useful. The quantitative gap above was relayed separately. No general reduction for bounded positive influence under arbitrary hidden mixtures is claimed. A route to reopen it would be a cheap field guaranteeing (3) or a direct validity estimate avoiding the approximation-rate loss. These statements concern support, not an exact-block regularization theorem.

- `python3.13 -B metrics/information-dec20/i20-synth-junta.py` checks 6144 common-reset estimates with heterogeneous rows, 491 central erasure count posteriors and ratios, 4080 threshold certificate sets, and three selector majority tails in exact arithmetic.
- [Lean](i20-synth-junta.lean) checks the fourth-moment step and low-degree summation using `lake env lean --trust=0 -DwarningAsError=true` and the absolute path in the project Mathlib environment. Tensorization, count estimates and coding applications are paper proofs. Independent review and priority remain open.
