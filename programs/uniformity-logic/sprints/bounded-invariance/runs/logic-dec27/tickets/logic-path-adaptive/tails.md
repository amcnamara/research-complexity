# Which long computations are necessary?

Use the notation of [the expected-cost bound](coupling.md). Let $`T(f)`$ be the number of calls on one uniform rank. Averages over ranks always refer to one fixed input. Two different tail statements are useful.

## Cumulative tails on one table

Let $`w=\epsilon+b`$ and $`f_0`$ be the explicit comparison with disjoint swaps. Then

```math
\mathbb E\min\{T(f_0),t\}\ge\frac{\sqrt t}{4}
\qquad\left(2\le t\le\frac1{16w}\right). \qquad (5)
```

In particular a constant-cost program supplemented only by extremely rare, extremely long runs cannot concentrate the entire required expectation at the far end of the clock.

To prove (5), price queries on the ranks of cost at most $t$ on $`f_0`$, giving those of larger cost price zero. These are fixed classes of ranks in the coupling, even when their costs change under the other input. Write $`Q_{\le t}=\mathbb E[T(f_0)\mathbf 1\{T(f_0)\le t\}]`$ and $`\delta=\Pr(T(f_0)\gt t)`$. Use the cheaper sides and sorted prefix at $`x=1/t\le L`$. The long ranks can contribute at most $`2\delta`$ to the bias difference. Thus

```math
\frac{\sqrt{15}-1}{4\sqrt t}
 \le \sqrt{x-\epsilon}-\sqrt w
 \le Q_{\le t}(1/t+\tau)/L+2\delta
 \le \frac{2}{t}\mathbb E\min\{T(f_0),t\}.
```

Indeed $`\tau\le w\le1/(16t)`$ and $`L\ge3/4`$. This proves (5) even with repetitions.

There is also a moment consequence. For any $`n\ge0`$,

```math
\sum_{j=1}^\infty 2^{-j}\min(n,4^j)\le4\sqrt n,
```

by splitting at $`2^j\le\sqrt n`$ and summing two geometric series. Therefore

```math
\mathbb E\sqrt{T(f_0)}\ge
 \frac1{16}\max\left(0,\left\lfloor\log_4\frac1{16w}\right\rfloor\right). \qquad (6)
```

Neither this sum nor (5) alone bounds the individual probabilities of long runs from below. A tree can pay a large deterministic cost on $`f_0`$.

## Individual tails over all tables

For integers $`t\ge1`$ put $`\delta_t=\sup_f\Pr[T(f)\gt t]`$. For any fixed polynomial range of $t$ in $u$ we have, uniformly for large $u$,

```math
\sqrt\epsilon+2\delta_t\ge
 \frac{c}{\sqrt{t\log(2t)}} \qquad (7)
```

for an absolute $`c\gt0`$. In particular, even fully adaptive programs of polynomial **maximum** depth $t$ incur relative error $`\Omega(1/(t\log(2t)))`$. The logarithm here is natural. The supremum allows the costly input in (7) to vary with $t$.

**Why the old proof needs a change.** In [the earlier fixed-list bound](../logic-path-random/lower.md) at `57ec46dd757477e73fbe2b4f2c3fa9a4d5b78a0d` each rank sees a fixed list. In an adaptive tree two realized lists depend on the same table and cannot simply be conditioned on as independent lists. The union of *possible* addresses can grow like $`2^t`$. Truncation using only the expected cost gives a worst-case tail charge of order $`Q/t`$ by Markov's inequality, too large to retain the hard-depth bound in terms of $Q$. We localize the switch probability and count only the branches with few successful switches.

### Restricting the decision trees

Start with $`f_0`$ and independently change each orbit to the constant zero table with probability $x$. The possible and actual switch values are external proof variables. A decision tree reads an orbit switch at the first query in that orbit, even if the reply is identical in both templates. All later queries in that orbit use this same value.

Put $`h=\lceil\log(2t)\rceil`$, $`d=\min(t,32h)`$ and $`r=h/t\le1`$. In the analysis only, return a fixed sign in place of making query $`t+1`$, or immediately after revealing a $`(d+1)`$st switched orbit. Repeated visits never use up a new switch. For each rank this pruned sign depends on a fixed set of at most

```math
B=(t+1)^{d+2}
```

orbit variables. Indeed a new switch can be requested after at most $`t-1`$ earlier revelations with at most $d$ ones. For each length, record the positions of the ones in increasing order, padded by zeros to length $d$. The rank, length and positions determine the entire computation to the next revelation, including all repeated queries and stopping. This bound is deliberately loose.

Let $`w_O`$ be the probability over ranks of membership in these **possible** sets. Then $`\sum_O w_O\le B`$. Put $`\alpha=\sqrt{u!/N}`$. Freeze the switches with $`w_O\gt\alpha`$ to zero (leave the base table unchanged). Their total matrix mass is at most $`B\alpha`$. Keep the remaining switches independent with parameter $`0\le x\le r`$. This restriction cannot create a branch outside the previously counted sets.

For one rank the probability of stopping for excess switched orbits before the call cap is bounded by the upper tail for $t$ i.i.d. Bernoulli variables of mean $x$. Reveal a fresh such variable only for a new unfrozen orbit and pad unused variables at the end. For $`d=t`$ the excess is impossible. Otherwise the union bound over $`(d+1)`$-subsets gives

```math
\binom{t}{d+1}x^{d+1}
 \le\left(\frac{e h}{d+1}\right)^{d+1}\le 4^{-(d+1)} .
```

Set $`\eta=0`$ when $`d=t`$ and $`\eta=4^{-d}`$ otherwise. We used $`\binom tk\le(et/k)^k`$, for example from $`(1+k/t)^t\le e^k`$.

### Keeping the sign under control

Write $\Psi$ for the pruned sign averaged over all ranks on a given switched table. Its average over the unfrozen switches is $`P(x)`$. For each fixed table, pruning by the call cap changes the mean sign by at most $`2\delta_t`$. The extra pruning costs at most $`2\eta`$ after averaging over switches and ranks. The variance of $\Psi$ over switches is at most $`B\alpha`$. Indeed average pairwise covariances over **independent** ranks. Each is at most one, and it vanishes if the two fixed sets of unfrozen variables are disjoint. Their overlap probability is at most $`\sum_{w_O\le\alpha}w_O^2\le B\alpha`$.

The random quantity $S$ is $`S_0`$ plus the sum of the unfrozen orbit gains $`s_O`$ times their switch indicators. Thus $`|\mathbb E S-x|\le b+B\alpha`$ and $`\mathop{\mathrm{Var}}\nolimits S\le\sum s_O^2\le\alpha^2`$. Using (1), the reverse triangle inequality and $`|\sqrt a-\sqrt b|\le\sqrt{|a-b|}`$ for nonnegative arguments gives

```math
\left||P(x)|-\sqrt x\right|
 \le \sqrt\epsilon+2\delta_t+2\eta
       +\sqrt{B\alpha}+\sqrt{b+B\alpha+\alpha}.
```

In detail, compare $`|P|`$ to $`|\Psi|`$, then to $`|\Phi|`$, then to $`\sqrt S`$ and finally to $`\sqrt x`$, taking the expected absolute error at each step. This avoids discarding random sign reversals by assuming the answer is always on one branch.

### A local approximation obstruction

The padded $t$ independent switches from the simulation of one rank make its pruned sign a function on the Boolean cube, even though the addresses depend on previous replies. Each multilinear coefficient on a set of size $j$ is an alternating sum of $`2^j`$ function values of absolute value one. Taking expectations of the monomials, also over ranks, shows that the coefficient of $`x^j`$ in $P$ has modulus at most $`2^j\binom tj`$. The truncation $A$ through degree $d$ on $`[0,r]`$ therefore has error at most $\eta$. For $`d\lt t`$, sum the bounds $`(2e h/j)^j\le4^{-j}`$ over $`j\gt d`$.

We record the elementary approximation estimate for a real polynomial of degree at most $d$.

```math
\sup_{[0,r]}\left||A(x)|-\sqrt x\right|\ge\frac{\sqrt r}{54\pi d}. \qquad (8)
```

If the left side is $`z\lt\sqrt r`$, then $A$ has constant sign on $`(z^2,r]`$. Choose that sign to be positive by possibly negating $A$. Up to $`z^2`$ we have $`|A|\le2z`$. Thus $A$ approximates $`\sqrt x`$ to within $3z$ on the whole interval. If $`z\ge\sqrt r`$ the conclusion already holds.

Write $`x=r(1-\cos\theta)/2`$. The polynomial becomes a trigonometric polynomial of degree at most $d$. Test against

```math
K(\theta)=\cos(2d\theta)\frac1d
 \left|\sum_{j=0}^{d-1}e^{ij\theta}\right|^2.
```

With normalized circle measure the absolute integral is at most one, and the frequencies of $K$ have absolute value between $`d+1`$ and $`3d-1`$. Its Fourier coefficients are nonnegative and sum to $d$ by evaluation at zero. The Fourier coefficient of $`|\sin(\theta/2)|`$ at $`j\ne0`$ is $`-2/(\pi(4j^2-1))`$, by integrating the sine times the cosine on $`[0,2\pi]`$. Thus the absolute pairing with $`\sqrt x`$ is at least $`\sqrt r/(18\pi d)`$ while the polynomial pairs to zero. This proves (8).

Combining the bounds gives the explicit inequality

```math
\sqrt\epsilon+2\delta_t+
3\eta+\sqrt{B\alpha}+\sqrt{b+B\alpha+\alpha}
 \ \ge\ \frac{\sqrt{h/t}}{54\pi d}. \qquad (9)
```

Here $`\log B=O(\log^2(2t))`$, so the two orbit terms are uniformly negligible against the right side on every polynomial range. If $`d\lt t`$, then $`t\le e^h/2`$ and $`3\cdot 4^{-32h}`$ is less than a quarter of that right side for $`h\ge1`$. Finally $`d\le32h`$ and $`h=O(\log(2t))`$, proving (7).

## Comparison

[Holtz, Nazarov and Peres, v3, Result 3 and Theorem 8](https://arxiv.org/pdf/0808.1936v3#page=6), [published version](https://doi.org/10.1007/s00365-010-9108-5), relate simulation tails to compatible Bernstein approximations for functions of an i.i.d. coin. Their scale depends on proximity to the endpoints. The approximation of a square root, equivalently of an absolute value on a symmetric interval, is classical. Here the compiler can revisit any previously queried orbit and only a squared output mean is constrained. The proof produces a small fixed set for each pruned adaptive tree before taking any covariances, then forces approximation on just the short parameter interval.

**Checks.** Run `python3 -B tails.py`. The [finite tests](tails.py) use 11 adaptive trees on nine switches. They freeze the common first address and compare direct table enumeration with the padded independent stream, including repeats, early exits and truncation after a second successful switch. At depth five, 61 of the 121 ordered pairs have overlapping possible support after freezing. The script also checks the polynomial coefficient bounds, the Fourier pairing times $\pi$ through degree 256 and the finite version of the dyadic estimate on call counts from zero to 4,096. These checks supplement the hand proof.
