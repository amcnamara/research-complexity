# One comparison per preparation suffices at the optimal total duration

COINS · `j20-coins-spectrum-bits` · 21 December 2026 UTC · start `bc7e7a37f`

**Yes.** One procedure uses $`O(\ln n)`$ returned bits and $`O(\sqrt n)`$ total duration on every path. Both orders are necessary, even when the other resource is unrestricted. The error criterion is ordinary line Wasserstein-1 distance at most $0.05$ with success at least $`2/3`$ for every admissible input. Constants depend on the fixed tolerance.

Use the [coherent model](j20-coins-charge-cost.md) `07e8be175`, [checked independently](j20-check-charge-cost.md) at `eea904eca`. There are $n$ unknown transmissions $`0\le p_i\le n^{-1/2}`$ summing to one. Return a single probability measure estimating

```math
 \nu=\sum_{i:p_i\gt0}p_i\delta_{-\ln p_i}.
```

Each fresh shot at positive integer duration $t$ forms a hidden total $`C_t`$ of independent bits with probabilities $`\sin^2(t\theta_i)`$, where $`\theta_i=\arcsin\sqrt{p_i}`$. Only the comparison $`\mathbf1_{\{C_t\ge z\}}`$ is returned. Choose both $t$ and the integer $z$ before the shot using earlier replies and independent coins. Count every comparison as one bit and each shot's full duration, including repeats. Setting descriptions, output representation and computation are free. No count can be queried twice.

## Start with normalized means

Here is the exact implication used from [the finite filter and grid bounds (1)–(4)](j20-coins-charge-cost.md). Put $`h=1/200`$, $`r=e^{h/2}`$, $`b_j=(\ln n)/2-2\ln2+jh`$. End at the first $J$ with $`b_J\ge\ln n+8`$, so $`J=\Theta(\ln n)`$. For fixed positive frequencies $`a_l`$ and real weights $`w_l`$ in that proof, let $`t_{jl}`$ be the nearest integer to $`a_l e^{b_j/2}`$, for $`1\le j\le J`$. Define

```math
 m_{jl}=\mathbb E C_{t_{jl}}/t_{jl}^2,\qquad  S_j=\sum_{i:p_i\gt0,\,-2\ln\theta_i\ge b_j}p_i .
```

Uniformly in the list,

```math
 \sum_{j=1}^J \left|\sum_l w_l m_{jl}-S_j\right|\le2+o(1),\qquad  c n^{1/4}\le t_{jl}\le C\sqrt n\,r^{j-J}. \qquad (1)
```

The filter bound is deterministic. It approximates a step by a signed sum of squared sinc functions with summable errors on the geometric grid. The law on $`b_0,\ldots,b_J`$ with survivals $`S_j`$ differs from $`\nu`$ by at most $`h+e^{-8}/e+o(1)`$ in the required distance.

Fix an integer $`A\ge 6(1+\sum_l|w_l|)`$. It suffices to find estimates with

```math
 \sum_j|\widehat m_{jl}-m_{jl}|\le 6/A\qquad\text{for every }l. \qquad (2)
```

Then the raw grid estimates $`\sum_l w_l\widehat m_{jl}`$ have total absolute error at most $`3+o(1)`$. Fit a nonincreasing survival vector in the unit interval minimizing total absolute deviation from these estimates. Feasibility of the true vector gives total error at most $`6+o(1)`$. Successive differences with endpoint survivals one and zero define the output law. Integrating the absolute difference of the two grid cumulative distributions gives error at most $`6h+o(1)`$ relative to the grid law. Thus the total cost in distance is at most $`7h+e^{-8}/e+o(1)\lt0.05`$.

## Tracking each frequency with a hard comparison budget

The signed filter can have large cancellations. Work separately for each frequency and suppress $l$. The sequence $`m_j`$ lies in $`[0,1]`$ by $`|\sin(t\theta)|\le t|\sin\theta|`$ at integer times. It need not decrease. Nevertheless

```math
 \sum_{j=2}^J |m_j-m_{j-1}|\le8. \qquad (3)
```

Indeed $`m_j=\sum_i\theta_i^2 F(t_j\theta_i)`$, with $`F(x)=(\sin x/x)^2`$ continued at zero. On $`[0,1]`$ the sine quotient is the average of $`\cos(vx)`$ over $`0\le v\le1`$, giving $`|F'|\le1`$. Beyond one use $`|F'(x)|\le2/x^2+2/x^3`$. The integral of the absolute derivative is at most four. The times are nondecreasing and $`\sum_i\theta_i^2\le(1-n^{-1/2})^{-1}\le2`$ for large $n$, proving (3).

For a positive integer resolution $D$, test grid index $i$ by comparing a fresh count to $`\lceil i t_j^2/D\rceil`$. This tests the normalized count against $`i/D`$. Use free sentinels yes at zero and no at $`D+1`$. Starting at an index $`p\in\{0,\ldots,D\}`$, if yes walk up to the first no. If no walk down to the first yes. Return the yes index $q$ in the adjacent yes/no pair. A sentinel is a convention of the search, never an observed answer.

The number of shots is at most $`|q-p|+2`$. If every normalized count used is within $`1/D`$ of $`m_j`$, the returned value satisfies $`|q-Dm_j|\le2`$. In fact the yes gives $`q\le Dm_j+1`$ and the no gives $`q+1\ge Dm_j-1`$, also valid for sentinels. The two answers may come from different preparations and no monotonicity across noisy replies is assumed.

Set $`H=\min\{J,\lceil\log_r J\rceil\}`$.

* **Early indices** $`j\le J-H`$. Use $`D=AJ`$ and start at the last index returned, initially zero. Stop the procedure and output a fixed law if proceeding would exceed $`6J+9D`$ shots on this part for this frequency. On accurate replies the cap cannot bind. Summing the path charges gives at most $`6J+D(1+8)`$ by (3), since each movement is bounded by four plus $D$ times the mean movement, starting from a fictitious zero mean. This applies to prefixes as well. A partial scan with accurate replies could always be completed with comparisons to the exact mean, so the cap also covers a scan in progress. All these times are at most $`C\sqrt n/J`$ by (1) whenever there are early indices. Hence even an abort costs $`O(\sqrt n)`$ here. The summed approximation error on accurate replies is at most $`2J/D=2/A`$.
* **Terminal indices** $`j=J-k+1`$ for $`1\le k\le H`$. Restart each scan at zero with $`D=Ak^2`$. Even the full grid costs at most $D$ actual shots. Thus these scans take $`O_A(H^3)=O_A(J)`$ bits and at most

```math
 AC\sqrt n\sum_{k\ge1} k^2 r^{1-k}=O(\sqrt n) \qquad (4)
```

in total duration. The sum is finite by geometric decay. Explicitly $`f(k)=a k^2+b k+c`$ with $`a=r/(r-1)`$, $`b=2a/(r-1)`$, $`c=(a+b)/(r-1)`$ gives $`f(k)-f(k+1)/r=k^2`$. The terminal summed error on accurate replies is at most $`(2/A)\sum_{k\ge1}k^{-2}\le4/A`$. This proves (2) on that event.

There are only a fixed number of frequencies. The schedule caps give $`O(J)`$ actual comparisons on every path. At any step conditional on the history, the fresh normalized count has variance at most $`1/t_j^2`$, since the count has variance at most its mean. Each comparison has probability at most $`D^2/t_j^2=O(J^4/\sqrt n)`$ of missing the accuracy requirement by Chebyshev, using $`D\le AJ^2`$ and (1). A union bound over the capped adaptive path gives failure probability $`o(1)`$. No repeated threshold uses the same preparation.

## Why both resources are necessary

The lower bound $`\Omega(\sqrt n)`$ on total duration is immediate from [the full-count result](j20-check-charge-cost.md). Its transcript can simulate all the comparison decisions while paying the same times.

For bits take $`m=\lfloor(\log_2 n)/8\rfloor`$ and $`B=\lceil\sqrt n\rceil`$. For each word $`x\in\{0,1\}^m`$ give packet $`0\le j\lt m`$ exactly $`N_j=B\,2^{2j+x_j}`$ equal transmissions of size $`1/(mN_j)`$. Pad with zeros. These have unit total mass, meet the cap and fit for large $n$ since $`\sum_jN_j=O(m n^{3/4})`$. Packet locations $`\ln(mB)+(2j+x_j)\ln2`$ are ordered and their masses are all $`1/m`$. Monotone matching therefore gives

```math
 W_1(\nu_x,\nu_y)=\frac{\ln2}{m}\,d_{\rm Ham}(x,y). \qquad (5)
```

Take the word uniform. Fix all independent algorithm coins, including any randomized reconstruction. If two words can both be successful for the same leaf, their distance in (5) is at most $0.1$, so their Hamming distance is below $`m/4`$. Every leaf covers at most

```math
 \sum_{j\le m/4}\binom mj\le 3^{m/4}(1+1/3)^m=\rho^m,\qquad \rho\lt2
```

words by centering at any one successful word and weighting the binomial sum by $`3^{-j}`$. A binary tree of worst depth $b$ has at most $`2^b`$ leaves. Even allowing each word success probability one if any leaf can cover it, average success is at most $`2^b(\rho/2)^m`$, also after averaging back the coins. Success $`2/3`$ forces $`b=\Omega(\ln n)`$, regardless of the chosen durations.

## Comparison and evidence

[Kamilov et al., III.A, (3)–(4)](https://bigwww.epfl.ch/amini/Papers/OneBit.pdf#page=2) treat adaptive thresholds on linear measurements of a random signal. [Kimmel, Low and Yoder, Theorem I.1](https://arxiv.org/pdf/1502.02677#page=2) concern binary experiments on one phase at cost proportional to frequency. [Dutkiewicz, Terhal and O'Brien, Theorem 4.5](https://arxiv.org/pdf/2107.04605#page=18) price multiple eigenvalues with given phase count and overlap parameters. Here an unknown number of modes contributes to one noisy total, and we estimate a weighted law from comparisons. The [full-count upper bound](j20-coins-charge-cost.md) takes logarithmically many preparations but each count can use logarithmically many bits. Equations (3)–(4) convert that filter to one fresh comparison per bit with both budgets simultaneous. Equation (5) supplies the separate bit obstruction. The search found no direct theorem giving this pair of bounds. Priority and independent verification of this conversion remain open.

[Python](j20-coins-spectrum-bits.py) checks 127,475 noisy scan paths, 666 schedule and variation controls and 16,881 packing checks. [Lean](j20-coins-spectrum-bits.lean) checks bracket and movement inequalities, the tail telescope and the ball base comparison at trust zero with standard axioms. The analytic, adaptive and packing proofs are by hand. The claims concern returned bits at fixed error in the ideal coherent model, with no bound on the cost of setting thresholds or computing the final measure.
