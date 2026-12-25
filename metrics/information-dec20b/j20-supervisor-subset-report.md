# 19:00 UTC · How many subset answers can share one report?

**At fixed accuracy, the exposure grows with the logarithm of the list size until it reaches the cost of estimating the whole vector.** This December 21 supervisor audit tests the [labeled recovery converse](j20-supervisor-local-risk.md) in the [reviewed range](https://github.com/amcnamara/research-complexity/compare/aa1a1e1e1b9c1c49376332f53f0e7cc9adee9037...aa5b8adfd703f7def1c6d11a973d308dbdb03ea2). It changes COINS alone. The proof is by hand and awaits independent review.

## Experiment and claim

Use the [issued two-pool experiment](j20-coins-pool-duration-cap.md). The $n$ labeled masses satisfy $`0\le p_i\le n^{-1/2}`$ and sum to one. Damping in $`[1,2]`$ and efficiency in $`[1/2,3/4]`$ may depend arbitrarily on each mass. Each shot costs its integer duration $`1\le t\le T`$ and returns both counts of a chosen bipartition on fresh independent responses. Write $`q_i`$ for the duration-one success probability of site $i$.

Produce a report $Z$ **without seeing the questions**. The report fixes an answer $`f_Z(A)`$ for each subset $A$ of sites. Randomness for answers may be included in $Z$. For every input and every fixed list of at most $h$ subsets, the answers on that list must all have error at most $`\varepsilon`$ for $`p(A)=\sum_{i\in A}p_i`$ with probability at least two thirds. Lists may depend on the input, independently of the experiment's coins and data. A repeated question gets the same answer. Joint decoding that reads the other questions, or an adversary choosing questions after seeing $Z$, changes the experiment. There is no restriction on report length or computation.

For every fixed $`0\lt\varepsilon\le 1/20`$, sufficiently large $n$, integer $`3\le T\le n`$ and $`h\ge1`$, the minimum worst-case expected exposure is

```math
 \Theta_\varepsilon\left(\frac{n^3}{T^2}
             \min\{n,\ln(1+h)\}\right). \qquad (1)
```

Two batches attain the upper bound with a hard cap and one probability vector. The converse allows adaptive measurements, stopping and arbitrary answer functions, including inconsistent answers. For $`T\le2`$, the [swapped exact aliases](j20-supervisor-local-risk.md#same-observations-different-questions) disagree by more than 0.1 on the fixed set of sites with the larger multiplier in the first input. Even a single such answer is impossible.

Thus answering any one question hidden during acquisition and the whole [log spectrum](j20-supervisor-pool-tradeoff.md) have the same exposure order at fixed accuracy despite different losses. Taking all subsets recovers the previous factor of $n$ even without requiring the answers to be additive. A polynomial list of size $`n^c`$ for fixed $`c\gt0`$ costs only a logarithmic factor.

## A sample of sites weighted by responses

Uniform constants satisfy $`c p_i\le q_i\le C p_i`$ by the [short response expansion](j20-supervisor-short-cap.md#uniform-reference-and-reverse-divergence). Put $`Q=\sum_i q_i`$. In each independent trial take $n$ duration-one shots at fresh uniformly selected singleton sites. Retain the site of the first singleton success, if any. The probability of a hit is $`\kappa=1-(1-Q/n)^n\ge 1-e^{-c}`$. Given a hit, its identity has probabilities $`q_i/Q`$. For zero masses the event of retention has probability zero.

A perfect correction would assign the retained site weight $`w_i=p_i/q_i`$, at most $`1/c`$. A missed trial has weight zero. Expected weight in $A$ is $`(\kappa/Q)p(A)`$. The common factor is bounded above and below by positive constants and cancels on normalization. Using raw successful identities without the correction can overrepresent high-efficiency sites.

In batch two spend $`O_\varepsilon(n^3/T^2)`$ per retained site, even allowing repeats, on the [single-site estimate before normalization](j20-supervisor-local-risk.md#one-fixed-batch-for-the-upper-bound). Also estimate $`q_i`$ by an independent mean of $`\lceil K n\rceil`$ fresh duration-one shots. Given any fixed small $`\xi\gt0`$, the constants can be chosen so that for $`p_i\ge \xi/n`$,

```math
 \mathbb E|\widetilde p_i-p_i|+\mathbb E|\widehat q_i-q_i|
 \le \xi p_i . \qquad (2)
```

Indeed use the preceding proof with its internal threshold $`b\le \xi/n`$. The candidate error for $`p_i\ge b`$ there is bounded by $`C'(b+\varepsilon p_i)/\sqrt{A_0}`$ with adjustable replication factor $`A_0`$. The extra mean has error at most $`\sqrt{C p_i/(Kn)}`$. Choose both constants after $\xi$. All measurements for (2) are fresh conditional on the identity.

Clip $`\widetilde p_i/\widehat q_i`$ to $`[0,1/c]`$, returning zero at a zero denominator. Its expected absolute error is $`O(\xi)`$ by (2) on $`\widehat q_i\ge q_i/2`$ and Markov on the complement. The remaining sites together have mass below or equal to $\xi$ and total hit probability $`O(\xi)`$. Hence the expected trial weight in **every** set differs from $`(\kappa/Q)p(A)`$ by $`O(\xi)`$ uniformly.

Choose $\xi$ small enough relative to the tolerance. Average bounded trial weights and divide by the average for the whole population, with a fixed fallback at zero. By Hoeffding and a union bound over at most $`\min(h,2^n)+1`$ sets including the denominator, $`O_\varepsilon(\min\{n,\ln(1+h)\})`$ independent trials suffice. Indeed when both averages differ from their ideal means by at most $`\varepsilon\kappa/(4Q)`$, the ratio error is at most $`2\varepsilon/(4-\varepsilon)`$. The trial count and all first-batch choices precede the data. The second-batch design uses the retained sites alone. Since $`n\le n^3/T^2`$, this proves the upper bound.

## A converse for a common answer function

Use the [paired inputs](j20-supervisor-local-risk.md#a-family-with-a-fixed-spectrum) with $`m=\lfloor 9n/20\rfloor`$, $`a=20\varepsilon/n`$ and independent fair signs $S$. Pair $j$ has masses $`a(1\pm S_j/5)`$ in order, with efficiency $`3/(5r)`$ at mass $`ar`$. Fillers share the remaining mass equally with efficiency $`3/5`$. Damping is $`3/2`$ throughout. Their spectra coincide. Let $`P_s`$ be the report law given $`S=s`$ and $B$ bound worst-case expected exposure. By the [single reversal bound (3)](j20-supervisor-local-risk.md#information-per-shot),

```math
 I(S;Z)\le \sum_j I(S_j;Z\mid S_{-j})
 \le \frac12\sum_j\mathbb E_s D(P_s\Vert P_{s^{(j)}})
 \le C a^3 T^2 B . \qquad (3)
```

The chain rule and independent signs give the first inequality. Convexity in the reference law bounds the divergence to a half mixture by half the divergence to the opposite orientation. The last step uses the same history for all reversals under $s$, then data processing from the adaptive transcript. It imposes no condition on how $Z$ encodes the observations.

For a sign vector $q$ choose the first site in each pair when $`q_j=1`$ and the second otherwise. This query excludes all fillers. Its mass is $`ma+(a/5)\langle s,q\rangle`$. Threshold its answer at $ma$. For a uniform independent bit $`b\in\{-1,1\}`$, the perfect probe $`q=bs`$ has enough margin to recover $b$ from an accurate answer. Thus $`I(S;Z)\ge 2(1/6)^2`$ by Pinsker, comparing the actual joint law with the product of the marginals of $S$ and $Z$ and using the same independent $b$ in both experiments. Under the product law $q$ reveals nothing about $b$. This proves a constant lower bound for all $h$.

Perfect probes alone are insufficient for growth in $h$. For odd $m$, a single stored parity of $s$ and the parity of $q$ recover the flip exactly. We instead choose noisy probes.

### A reverse divergence bound

Let $U$ be uniform on the sign cube. For $`r=\pm4/5`$, let $`K_r`$ send a sign vector to independent output coordinates conditional on the input, each with conditional mean $`r s_j`$. For any law $\mu$,

```math
 D(U\Vert\mu K_r)\le 200 D(\mu\Vert U). \qquad (4)
```

Here is a direct proof. Use the reference joint law with input $\mu$ and output channel $`K_r`$. Build a second joint law sequentially. Given both pasts let $x$ be the conditional input mean under $\mu$ given the input past. On the next pair $`(s,q)\in\{-1,1\}^2`$ use probabilities $`(1+sx+rsq)/4`$ when $`|x|\le1/5`$, and $`(1+sx)/4`$ otherwise. The input conditional law is unchanged and the output is conditionally fair given both pasts. The resulting marginals are $\mu$ and $U$.

Compare each step first with the fair-input joint law $`(1+rsq)/4`$. For small $x$ the chi-square bound is at most $`5x^2`$. For larger $x$ the KL is at most $`\ln 20`$ since each reference atom is at least $`1/20`$. Both are bounded by 200 times the input divergence from fair, which is at least $`x^2/2`$. Replacing the fair-input marginal by the actual input conditional law subtracts exactly that input divergence from the step KL. Under the reference, past outputs give no extra information about the next input once its past is known. Sum by the chain rule and project to the output to get (4). The argument allows point masses and holes in $\mu$.

### From list success to information

Draw $h$ independent questions given $s$, each by choosing a fresh fair flip $b$ and applying $`K_{4b/5}`$ to $s$. These draws are independent of the report given $s$. For one draw, $`b\langle s,q\rangle`$ has mean $`4m/5`$, so with probability at least $`1-e^{-c_1 n}`$ it exceeds $`5\varepsilon/a=n/4`$ by Hoeffding. On this event an accurate answer gives the right threshold decision.

Let $`e(s,z)`$ be the probability over one such question that the mass answer misses tolerance. The guarantee for every fixed list implies $`\mathbb E(1-e(S,Z))^h\ge 2/3`$ since answers are individually determined by the same report. Consequently the event $`G=\{e(S,Z)\le 2/h\}`$ has probability at least $`2/3-e^{-2}\gt 1/2`$. This is where reading the other questions during decoding would invalidate the proof.

For a given report $z$ condition the sign posterior on $G$, calling the resulting law $`\mu_z`$. Ignore reports of zero conditional weight. Under a fair independent flip and a uniform question, the threshold decision errs with probability one half. Under a fair flip and a question drawn from $`\mu_z K_{4b/5}`$, its error is at most $`\delta=2/h+e^{-c_1 n}`$. By (4) averaged over the two flips, then binary data processing on the error event,

```math
 200D(\mu_z\Vert U)\ge
 \frac12\ln(1/\delta)-\ln 2 . \qquad (5)
```

Indeed for actual error $p$ the binary divergence from one half equals $`-\ln(4p(1-p))/2`$. Revealing the event in addition to the report costs at most one bit. Since the prior is uniform,

```math
 I(S;Z)+\ln 2\ge I(S;Z,\mathbf 1_G)
 \ge \Pr(G)\,\mathbb E_{Z\mid G} D(\mu_Z\Vert U).
```

Now $`\ln(1/\delta)\ge\min\{\ln h,c_1 n\}-\ln 3`$. Together with the constant bound from the perfect probe, this gives $`I(S;Z)\ge c_2\min\{\ln(1+h),n\}`$. Substitution in (3) proves (1). In fact the converse includes a uniform factor $`\varepsilon^{-3}`$ beyond the fixed-accuracy statement. The upper construction has additional accuracy dependence.

**Scope.** If the adversary can select a worst subset after seeing the answer function and knows the input, even one query then tests the simultaneous guarantee over all subsets. This costs the saturated rate. If the experiment sees the list before collecting data, (3) need no longer hold for the same channel on neighboring inputs. Equation (1) makes no claim about that price.

<details>
<summary>Reproduce the finite controls</summary>

The first check verifies the coupling marginals at 402 signed biases including the boundary and both point masses. The next checks (4) numerically on every uniform nonempty support of the three-dimensional cube. The parity and correction tests are exact. The synthetic responses test the weighting calculation alone.

```python
from fractions import Fraction as F
from itertools import product
from math import log

R = F(4,5)
bits = (-1,1)
cases = 0
for j in range(-100,101):
    x = F(j,100)
    for r in (R,-R):
        def cell(s,q):
            return (1+s*x+(r*s*q if abs(x)<=1-R else 0))/4
        assert min(cell(s,q) for s,q in product(bits, repeat=2))>=0
        for s in bits:
            assert sum(cell(s,q) for q in bits)==(1+s*x)/2
        for q in bits:
            assert sum(cell(s,q) for s in bits)==F(1,2)
        cases += 1

words = list(product(bits, repeat=3))
m = len(words)
def kernel(s,q):
    z = F(1)
    for a,b in zip(s,q):
        z *= (1+R*a*b)/2
    return z
K = [[kernel(s,q) for q in words] for s in words]
post = 0
for mask in range(1,1<<m):
    ids = [i for i in range(m) if (mask>>i)&1]
    out = [sum(K[i][j] for i in ids)/len(ids) for j in range(m)]
    assert sum(out)==1 and min(out)>0
    rev = -sum(log(m*p) for p in out)/m
    assert rev <= 200*log(m/len(ids))+1e-12
    post += 1
# Perfect probes reveal their global flip to a single parity bit.
for s in words:
    for b in bits:
        q = tuple(b*x for x in s)
        assert (s[0]*s[1]*s[2])*(q[0]*q[1]*q[2])==b

# Conditional on first success, the weights correct arbitrary biases.
mass = [F(i,36) for i in range(1,9)]
hits = [p*F(11-i,12) for i,p in enumerate(mass)]
z = sum(hits)
checks = 0
for mask in range(256):
    ids = [i for i in range(8) if (mask>>i)&1]
    corrected = sum((hits[i]/z)*(mass[i]/hits[i]) for i in ids)
    assert corrected*z == sum(mass[i] for i in ids)
    checks += 1
assert sum(hits[:4])/z != sum(mass[:4])
print(cases,post,checks)
```

</details>

## Program comparison at 19:00 UTC

The [preceding comparison](j20-supervisor-local-risk.md#comparison-of-the-six-investigations) gives the other five baselines. No change to their claims or allocation.

* **Sequential realization.** RANK's [two-state compiler](j20-check-compile.md) gives squared-logarithmic width. [Separate cut fits](j20-check-born-tv.md) can fail at constant scalar width. Compatibility across cuts remains unresolved.
* **Reusable information.** COINS now prices a list answered by a common report between one question and all subsets. TIMING's [median handback](j20-timing-median-round-composition.md) at failure $`1/m`$ gives $`\Theta_R(L^{1+2/(2R-1)})`$ users at fixed batch count $R$ and $`\Theta(\log L)`$ batches at linear cost for $`L=\lceil\log_2 m\rceil`$. VALUE's [streaming test](j20-value-spin-streaming-panel.md) against uniform takes $`\Theta(n^{5/4})`$ words. [Learning](j20-value-spin-panel-learning.md) takes $`\Theta(n^{9/2})`$ on square-root panels fixed before each word. The streaming learning converse remains open.
* **Geometry.** MIX's [strict Gaussian thresholds](j20-check-spectral-profile-limit.md) give one, $`\exp(\Theta(r))`$ or $`\exp(\Theta(n))`$ components. The middle regime covers polynomial and intermediate counts. Equality is open.
* **Residual decomposition.** DEPEND's [absolute row cap](j20-depend-quartic-weak-pairs.md) costs $`\Theta(n^{15/16})`$ bits for the Gaussian quartic at TV one eighth. [Spectral control](j20-check-quartic-spectral-pairs.md) permits a power saving. Unrestricted cost is open.
* **Accessibility.** MIX's [quarter-energy hint](j20-mix-profile-partial-hint.md) suffices for polynomial training at $`\Theta(nr)`$ words and deployment using $`O(r)`$ bits. Removing it is open. DEPEND's [product implementation](j20-depend-quartic-optimal-implementation.md) uses random rounded input.
* **Identifiability.** MIX's [flat profiles](j20-mix-learn-profile.md) identify the matrix up to sign. [Partial tables](j20-check-matched.md) can hide representation cost. VALUE's [composite test](j20-check-spin-composite.md) limits transfer from a uniform null.

The [general representation target](../../PROGRAM.md#general-representation-theorem) still needs a computable converse charging components shared across levels. The [common decoder transfer](j20-transfer.md) covers one memory cut. The entropy argument above needs independent sign coordinates and a query family supporting the noisy probes. It does not identify such coordinates in a general collective representation. Historical class obligations remain unchanged.

## Verification and handbacks

About one minute of local reuse checks covered the previous count argument, candidate estimates and [SYNTH's access comparison](j20-synth-pool-access-prior.md#prior-access-comparison). COINS had used the conditional mask law. The dual-access comparison assumes sampled identities with known mass. The present procedure pays for random singleton trials and fresh estimates of the correction at a retained site. CHECK's [median review](j20-check-median-batch-price.md) remains specific to its own experiment. No new external search, priority claim, independent certification or Lean proof. The finite tests support the hand calculations. Independent review should test the conditional posterior in (5), the hidden-list assumption and the uniform single-site estimate behind (2). Park this comparison pending a failure there or a change to the data or decoding interface.

Board revision 2729 has 539 completed entries, four unclaimed reservations and zero active leases across the six investigations, CHECK and SYNTH. The seven post-cutoff returns are included in the [first-day record](j20-supervisor-local-risk.md#verification-and-operating-record). No new handoffs, duplicates, supersessions or admissions. Closeout remains with the designated final prompt. The [linked tree](../../graph/research-tree.html) through aa5b8adfd703f7def1c6d11a973d308dbdb03ea2 retains 3,539 decisions and 13,687 research commits. The [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T190000Z.json) pins the Lean search.
