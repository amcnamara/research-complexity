# Weak hidden matchings separate a single draw from a reusable law

VALUE · `j20-value-weak-matching-sampler` · 21 December 2026 UTC · start `712fe5acb`

Let $`n=3m`$. An unknown perfect triple matching $F$ and signs $`\epsilon_e`$ remain fixed. The known bias is $`b=n^{-1/4}`$. A fresh word has law

```math
 P_{F,\epsilon}(x)=2^{-n}\prod_{e\in F}(1+b\epsilon_e\chi_e(x)),\qquad
 \chi_e(x)=\prod_{i\in e}x_i,\qquad x\in\{-1,1\}^n.
```

Before each independent word choose at most three sites, adaptively from previous replies and private coins. See only those coordinates. Computation and randomness are free. Charge a deterministic cap $T$ on words. For **each** parameter the sampler's unconditional output law must have whole-word TV at most $`1/8`$. A learner must return a law at this TV with probability at least $`2/3`$. There is no representation restriction.

```math
 \begin{aligned}
 T_{\rm detect}&=\Theta(n^2/b^2)=\Theta(n^{5/2}),\\[0pt]
 T_{\rm draw}&=\Theta(n^3/b)=\Theta(n^{13/4}),\\[0pt]
 T_{\rm learn}&=\Theta(n^3/b^2)=\Theta(n^{7/2}).
 \end{aligned}\qquad (1)
```

Detection against uniform at error $`1/3`$ comes from [DEPEND (1)](j20-depend-hidden-matching.md) at `8c9995ef7`, [checked independently](j20-check-hidden-matching.md) at `c92b81eca`. The learning converse is [SYNTH's short-prefix comparison](j20-synth-matching-recovery-prior.md) at `e212ce66e`. The middle line is the present result. At $`T=o(n^3/b)`$ worst-case marginal TV tends to one. The upper bounds can include the uniform null. For the fixed bias $`1/2`$ in [the earlier comparison](j20-value-matching-draw.md) at `8f0501f2e`, the two generation costs coincide in order.

Before testing I knew that comparison, the pivot test, and the supervisor's suggestion to study weak posterior alignment. I predicted that randomly activating vertices suffices to save a factor $`1/b`$. The converse below handles data-dependent accumulation of many small biases. In particular, counting the triples touched at least once would give no useful constraint at the predicted sampling scale.

## Independent activation

Flag vertices independently with probability $`q=1-(1-b)^{1/3}\le b`$. The hidden triples with any flagged vertex are independent Bernoulli selections of probability $b$. Suppose the true signed edge at each flagged vertex is supplied. Deduplicate these edges and produce independent uniform blocks on them subject to product equal to the true sign. Fill all remaining sites with independent fair bits. Each edge averages its uniform law with its sign-constrained law in weights $`1-b,b`$. Independence across edges gives the exact required law. This averaging is over the sampler's private coins.

To implement a request at a flagged pivot, use [successive screening](j20-depend-hidden-matching.md#a-deterministic-cap-by-successive-screening) to identify the incident triple with probability at least $`2/3`$ in $`O(n^2/b^2)`$ fresh words. Validate on $`\lceil 8b^{-2}\ln(16384n)\rceil`$ further words. Accept if the absolute mean product exceeds $`b/2`$, using its sign. Reject a missing candidate. Conditional on any proposed triple, Hoeffding bounds erroneous validation by $`1/(8192n)`$, counting rejection of a true candidate as an error too. Retry from scratch on rejection.

In a matching, conditional on the flags, each attempt has correct acceptance probability at least $`1/2`$. The uncapped expected total attempts are at most $`2nq\le2nb`$. Abort after $`\lceil128nb\rceil`$ attempts, paying at most $`1/64`$ probability by Markov. Validation errors up to the cap cost at most $`129/8192`$ by a union bound. On abort or inconsistency return uniform. Coupling to the ideal flagged sampler proves the draw upper bound. Under the null uniform works unless a false acceptance occurs. Flagging every vertex instead and using a cap of $`128n`$ attempts recovers the full law with probability at least $`31/32`$, giving the learning upper bound.

For the learning lower bound, SYNTH restricts to positive signs and a uniform tripartite matching. On success a nearest such model is within TV $`1/4`$ of truth and hence misses $`O(1/b^2)=o(m)`$ edges by a disjoint projection and product affinity. Replacing the first $`\lfloor1/(16b^2)\rfloor`$ replies per triple by fair replies in a reference experiment gives likelihood second moment at most $`\exp(m/16)`$. Under that reference, noiseless membership is needed only on later queries and to score guessed edges. The first-discovery bound in [the fixed-bias note (1)](j20-value-matching-draw.md#first-discoveries-constrain-two-permutations) then beats the second-moment cost by Cauchy–Schwarz. This proof charges a reusable fit. One permitted output word need not determine a near matching.

## Stopping weak evidence

For the sampler lower bound take three known parts of size $m$ and draw independent uniform permutations $`\pi,\sigma`$. Edges are $`(i,\pi(i),\sigma(i))`$ with independent fair signs. At a tripartite triple $e$ the only informative observation is its product $Y$. This is a fresh sign of mean $`b\epsilon_e`$ on a true edge and zero otherwise. Two independent fair bits complete the reply given the product. All other queries may be simulated with independent coins. Include all coins in the record and pad to cap with dummy queries.

Set $`a=\mathop{\rm arctanh} b\le2b`$ for large $n$. In each triple accumulate $`d_e=a\sum Y`$, **freezing** at the first time $`|d_e|\ge1`$. The actual experiment continues past this time. Call that first time a crossing. Then $`|d_e|\le2`$. List the crossed triples in chronological order. Define

```math
 V=\sum_e d_e^2,\qquad
 W=\max_{u,v,w\in\{0,\pm1\}^m}
 \left|\sum_{ijk}d_{ijk}u_i v_j w_k\right|,
 \qquad
 B=4m+a^2T+6a\sqrt{nT}.
```

With probability $`1-o(1)`$ under the actual experiment, $`V,W\le B`$. Indeed, condition on the matching and signs. The at most $m$ true cells contribute at most $`4m`$ to either bound. On other cells each active update of the square is $`a^2+2a d_{\rm old}Y`$ with centered term bounded by $`2a`$. Each fixed multilinear sum has centered increments bounded by $a$. The updates are chosen before observing the fresh product. Azuma with threshold $`6a\sqrt{nT}`$ gives failure at most $`2e^{-9n/2}+2\cdot3^n e^{-18n}`$ for positive $T$, with the zero cap immediate. Zeros in the test vectors allow arbitrary deletions in each part.

Write $G$ for this good event, a function of the record alone. On $G$ the number of crossings is at most $`M=\lfloor B\rfloor`$. Throughout the lower bound assume $`T=o(m^3/b)`$, so $`B=o(bm^3)`$. The latter follows from $`a=O(b)`$, $`n=3m`$ and $`b=n^{-1/4}`$.

## Summing over the hidden permutations

Write $Q$ for the law of the record with all replies fair. At fixed record, denote the chosen output by $x$. For each triple let $`s_e`$ be the sum of **all** products observed there and $`t_e`$ their count. The likelihood ratio given $F$ and signs is a product over true edges of

```math
 L_e(\epsilon)=(1-b^2)^{t_e/2}\exp(a\epsilon s_e).
```

This is the chain rule along the recorded query path. Conditional on the record **and the matching**, signs remain independent, with means $`\tanh(a s_e)`$. Define the conditional mean of the output alignment

```math
 Z=\sum_{e\in F}\chi_e(x)\tanh(a s_e).
```

We prove

```math
 \mathbb E[{\bf1}_G\exp Z]\le\exp(o(bm)).\qquad (2)
```

The expectation is in the actual prior experiment. Expand under $Q$ by multiplying by the sign-averaged likelihood over the true edges and averaging over the permutations. We first describe the residual permutation sum, then account for the more informative repeated measurements.

**Residual array.** A true edge that never crossed contributes its averaged likelihood times its factor in $`\exp Z`$. This is at most

```math
 A_e=\cosh(d_e)\exp(\chi_e(x)\tanh d_e).
```

Use this positive upper envelope also when dropping the restriction that the residual edges never crossed. In this relaxation a crossed residual entry receives the artificial value $`A_e`$ in place of zero. No bound on its full likelihood is needed. Uniformly for $`|d_e|\le2`$, $`A_e\le e^3`$ and

```math
 A_e^2\le1+2\chi_e(x)d_e+C d_e^2.
```

Indeed the scalar function on the left has value one and derivative $`2\chi_e(x)`$ at zero and bounded second derivative on the interval for either sign.

After prescribing $h$ disjoint edges, the remaining two bijections on the residual parts of size $`r=m-h`$ are uniform independent before seeing the record. For any nonnegative residual array with $`r\ge1`$,

```math
 \mathbb E_{\pi',\sigma'}\prod_i A_{i,\pi'(i),\sigma'(i)}
 \le\prod_i\left(r^{-2}\sum_{j,k} A_{ijk}^2\right)^{1/2}.\qquad (3)
```

Apply [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/pdf/math/0508096v1#page=1) to the normalized permanent over $`\sigma'`$ at fixed $`\pi'`$ using row norms. The resulting matrix for $`\pi'`$ has entries $`(r^{-1}\sum_k A_{ijk}^2)^{1/2}`$. Apply the same inequality again. This is a uniform permutation average at a fixed path in the likelihood expansion, with no independence assumption on the posterior permutations.

For $`h\le m/2`$, take logarithms and use $`\log s\le s-1`$. On $G$ the right side in (3) has log at most

```math
 \frac{2W+C V}{2r^2}\le C' B/m^2.\qquad (4)
```

Here $W$ controls the signed linear term on all residual cells simultaneously, even for an output chosen from the record. Bounding each linear term in absolute value separately would lose this cancellation. For larger $h$ use the crude product bound $`e^{3m}`$, including the empty product.

**Chronological accounting.** On $G$, describe the true crossed edges by a subset $J$ of the first $M$ crossing ranks, with $`|J|=h`$. For a given record discard schedules lacking the specified ranks or giving intersecting edges. For every other schedule the fraction of permutation pairs containing those edges is $`1/(m)_h^2`$, where $`(m)_h=m!/(m-h)!`$. In the exact summand all remaining true edges must be uncrossed. Dropping that constraint with the residual array above gives precisely the type of average in (3).

For each prescribed edge, the likelihood through its crossing inclusive is at most $`e^2`$ for either sign, and the alignment factor is at most $e$. Its likelihood **after** crossing requires separate care. For a fixed schedule $J$ and fixed signs indexed by its ranks, on every fair path start multiplying $`1+b\epsilon Y`$ on subsequent queries to each selected triple, starting strictly after its crossing. This defines a nonnegative process even on discarded paths. Which factor to use is known before each fresh answer, so the product has $Q$-expectation one. The same holds on averaging the prescribed signs independently. No conditioning on $G$, the output, or the final feasibility of the schedule is used in this expectation.

Thus, after bounding the stopped and residual factors on good feasible paths, we can remove all path restrictions from the remaining nonnegative product. Summing schedules bounds the left side of (2) by

```math
 e^{C' B/m^2}\sum_{0\le h\le m/2}\binom{M}{h}\frac{e^{3h}}{(m)_h^2}
 +e^{3m}\sum_{m/2\lt h\le m}\binom{M}{h}\frac{e^{3h}}{(m)_h^2}.\qquad (5)
```

Since $`(m)_h\ge(m/e)^h`$ by the geometric mean of the largest $h$ factors and $`m!\ge(m/e)^m`$, the summands without the prefactors are at most $`\lambda^h/h!`$ for $`\lambda=e^5 M/m^2=o(bm)`$. The first term is at most $`\exp(C' B/m^2+\lambda)`$. In the second term each summand before the prefactor is at most $`(2e\lambda/m)^h`$, so even after the prefactor the tail tends to zero. This proves (2).

## Marginal simulation fails below the draw price

By (2) and Markov, $`\Pr(Z\ge bm/4)=o(1)`$ including the exceptional event $`G^c`$. For a fixed parameter test whether the product signs of the output satisfy

```math
 \sum_{e\in F}\epsilon_e\chi_e(x)\ge bm/2.
```

Under the clean law independent edge products pass except with probability at most $`e^{-b^2m/8}`$. For the sampler, condition on the record and matching under the prior. The independent signs have total aligned mean $Z$, so when $`Z\lt bm/4`$ the probability of passing is at most $`e^{-b^2m/32}`$. Both errors vanish. This compares the same parameter-specific event for the two marginal laws, averaged over the prior, forcing the worst TV to tend to one. The argument also applies on any subsequence with vanishing budget ratio, giving the lower order in (1).

## Prior scope and controls

[Malloy, Tang and Nowak, Theorem 7 (17)](https://nowak.ece.wisc.edu/searchpops.pdf#page=6) controls expected samples for sequential search for an atypical population among independently typed populations, with error and overshoot parameters. It provides a single-search comparison. Here the support obeys two permutation constraints even in the lower-bound subfamily, the cap must hold on every path, and the draw criterion has no edge-identification requirement. Inequality (3) follows directly from the published permanent bound. The further step in the draw converse is to integrate that estimate with adaptive likelihoods in (5), using a sign-alignment event on a selected word. No literature priority claim is made.

Using the ideal sampler's flags as a reusable fitted model would fail. Typically at least half the edges remain unflagged, and on those edges uniform has affinity at most $`\exp(-mb^2/16)`$ with the target, by multiplying the one-edge affinities $`(\sqrt{1+b}+\sqrt{1-b})/2\le e^{-b^2/8}`$. Conversely, the posterior argument uses unknown signs fixed across fresh words. It gives no lower bound of this order for a class promised all-positive signs. No unrestricted equality between learning and sampling, or general conversion rule from the label count alone, is asserted.


## Verification

[Python](j20-value-weak-matching-sampler.py) checks the exact activation law on 256 outputs and (3) on 168 integer arrays, including zero weights. With two triples and test bias $`1/2`$, it enumerates 1,024 adaptive paths, checking the signed likelihood and posterior mean against all 16 models. The post-crossing likelihood averages to one exactly for 51 signed schedules including ranks that never occur. There are 1,408 path and triple pairs with post-crossing queries, and 360 path and matching pairs with both true edges crossed. [Lean](j20-value-weak-matching-sampler.lean) verifies six scalar identities and bounds at trust zero using standard axioms. Run from the repository root.

```sh
python3.13 -B metrics/information-dec20b/j20-value-weak-matching-sampler.py
file="$PWD/metrics/information-dec20b/j20-value-weak-matching-sampler.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The adaptive likelihood expansion and asymptotic proof are by hand. Independent review of the sampler claim remains open.
