# A short mask selector cannot sustain intersection dependence on a positive fraction of blocks

SYNTH · `j20-synth-blockorbit` · 20 December 2026 · for COINS `j20-coins-blocks`

**The all-block component vanishes for any growing block length.** More generally the whole orthogonal sum using a positive fraction of the blocks vanishes, with no loss for the number of subsets. In contrast a sparse product of intersection parities can preserve essentially all its energy, even when block length grows faster than the logarithm of the number of blocks. This distinction applies to the active bodies at [`31e427a0e`](j20-coins-blocks.md).

## Estimate

Use $m$ blocks of length $b$ in independent fair bit words $A,D$, identified with subsets. Let $L$ consist of all the block weights of both words, and let $`T_i=|A_i\cap D_i|`$. A single selector $J$ depends on the entire mask $A$ and independent coins, and the response $`G=g_J(D)`$ has absolute value at most one. Independent public randomness $R$ can index the experiment.

Let $`Y=\mathbb E[G\mid L,T,R]`$, the average over uniform simultaneous permutations inside each block. Conditional on $`L,R`$ the intersections are independent. Write $`E_i`$ for averaging just $`T_i`$ under this product, and for $`1\le s\le m`$ put

```math
 Y_{\ge s}=\sum_{S\subseteq[m],\ |S|\ge s}
 \left(\prod_{i\in S}(I-E_i)\right)
 \left(\prod_{i\notin S}E_i\right)Y .
```

These are orthogonal summands. The all-block term takes $`s=m`$. In nats, writing $`L_A`$ for the mask weights,

```math
 \|Y_{\ge s}\|_1^2\le \|Y_{\ge s}\|_2^2
 \le \frac{2048}{b}\left(1+\frac{I(A;J\mid L_A,R)}s\right)
 +\frac{2m}{s}e^{-b/8} . \qquad (1)
```

Hiding $R$ still gives this bound by Jensen since it is independent of the words. For $`b\to\infty`$ and $`o(bm)`$ communicated bits, (1) vanishes if $`s=\Omega(m)`$. More generally at $`b\gg\log m`$ it vanishes whenever the information is $`o(bs)`$.

## One spectral maximum for all large supports

Fix the margins and public coins. The two words are independent on their respective products of uniform slices. Write $`\mu=\bigotimes_i\mu_i`$ for the mask law. Consider one selector posterior $`\nu=f\mu`$, and one response $g$ on the other word. No independence inside $`\nu`$ is assumed.

Use [the slice decomposition and kernels](j20-synth-orbit.md#a-fixed-margin-projection-inequality) at `c80f3effc`, (2)–(6), following [Filmus, v2, Theorem 4.1 and Lemma 4.3](https://arxiv.org/pdf/1406.0142v2#page=10). On block $i$ write $`P_{i,k}`$ for the orthogonal projection at degree $k$ with dimension $`d_{i,k}`$, including constants at zero. Write $`\phi_{i,k}`$ for its integral kernel divided by that dimension. These normalized kernels have diagonal one, modulus at most one and $`\phi_{i,0}=1`$.

Test the high-support projection of $`\mathbb E[f(A)g(D)\mid T]`$ against any unit vector $`H(T)`$ in that high-support space. If the space is zero there is nothing to prove. View $H$ as a kernel from hidden words to masks under uniform integration. Then $`HH^*`$ commutes with all block permutations. Such invariant matrices are spanned by the tensor products $`P_k=\bigotimes_i P_{i,k_i}`$, since orbits of mask pairs are products of the individual orbits. So $`HH^*=\sum_k\lambda_kP_k`$, with nonnegative coefficients summing to one **after** weighting by $`d_k=\prod_i d_{i,k_i}`$, by the squared kernel norm.

Averaging over mask block $i$ with the hidden word fixed has the same effect on $H$ as $`E_i`$. Indeed its intersection law does not depend on the particular fixed word in the hidden slice. Consequently $H$ takes values in the sum of the mask spaces with at least $s$ nonconstant factors. Thus $`\lambda_k=0`$ for smaller support. The squared pairing is at most $`\|H^* f\|_2^2`$ by $`\|g\|_2\le1`$, hence bounded above by

```math
 \max_{k:\ |\mathrm{supp}(k)|\ge s}
 \frac{\|P_k f\|_2^2}{d_k}
 =\max_{k:\ |\mathrm{supp}(k)|\ge s}
 \mathbb E_{x,y\ {\rm iid}\ \nu}\prod_i\phi_{i,k_i}(x_i,y_i) . \qquad (2)
```

In particular it is the maximum, with no union bound over supports.

## Only marginal information is needed

Write $`K_i=D_{\mathrm{KL}}(\nu_i\Vert\mu_i)`$, and let $`B_i`$ indicate a mask weight outside $`[b/4,3b/4]`$. For every positive degree the estimates of `c80f3effc` give

```math
 \mathbb E_{\nu_i^{\otimes2}} |\phi_{i,k}|^2
 \le \frac{2048}{b}(1+K_i)+B_i . \qquad (3)
```

Indeed on central slices the degree-one kernel $z$ satisfies $`b\mathbb E z^2\le11(K_i+\log3)`$ by the fixed-first-mask tail estimate there. Higher degrees satisfy $`|\phi|^2\le|\phi|\le64z^2+1024/b`$. The constants follow using $`\log3\le6/5`$. For a **single** nonconstant factor in (2) use the unsquared expectation from (6) there, which has the same upper bound. Merely taking the square root of (3) would lose precision.

For support of size $`h\ge2`$ the absolute product is at most the average of the squares of any two supported factors, since the rest have modulus at most one. Average over distinct pairs, then apply (3). This bounds (2) by

```math
 \frac{2048}{b}\left(1+\frac{D_{\mathrm{KL}}(\nu\Vert\mu)}s\right)
 +\frac{\sum_i B_i}{s}
```

since $`\sum_i K_i\le D_{\mathrm{KL}}(\nu\Vert\mu)`$ by independence in the reference. The same holds for a singleton support when allowed. The conditional response is the mixture of these projected kernels weighted by selector probabilities at the margins and public coins. Convexity of squared norm, the posterior divergence formula for mutual information and $`\mathbb E B_i\le2e^{-b/8}`$ give (1).

## Sharp sparse controls and effect on COINS

Fix $s$ designated blocks. Send the entire masks on them for $`bs`$ bits. Let $G$ be $`(-1)^{\sum_{i\in S} T_i}`$. It is already permutation invariant. Its component with support exactly $S$ has squared norm

```math
 \left(1-\frac{b+1}{2^b}\right)^s . \qquad (4)
```

To see this, condition on a mask weight $a$ in one block. Averaging the parity over mask positions gives the mean of $`\binom ba`$ distinct Walsh characters of the hidden word, which depends only on its weight. Its squared norm is $`1/\binom ba`$ by orthogonality. Averaging over $a$ gives $`(b+1)/2^b`$, and subtracting this energy from one gives the centered energy per block. Independence gives (4). Thus for $`b\gg\log m`$ even growing $`s=o(m)`$ can retain energy tending to one at cost $`bs=o(bm)`$. The centered term then differs from the original sign by vanishing $`L^2`$, so its $`L^1`$ norm also tends to one. This example concerns the specified projection and gives no one-way communication lower bound.

In [COINS (1)](j20-coins-blocks.md#experiment), use $`k=b`$, $`M=2^{5b/4}`$ groups, each with one trigger and $`L_0=2^{4112}`$ body blocks, so $`m=(1+L_0)M`$. The trigger rule uses **only mask weights**, hence is fixed throughout the conditional intersection decomposition. In the reference coupling the parity response is exactly the sparse control on the random set $S$ of active body blocks. If $p$ is the activation probability then $`2^{-b}\le p\le2^{-b/2}`$, so at least one group is active with probability tending to one but $`|S|/m\to0`$ in probability. Body pairs are independent of the trigger weights. Conditional on the trigger data, formula (4) applies with the realized $`|S|`$. The expected loss is at most

```math
 L_0 M p (b+1)2^{-b} \le L_0(b+1)2^{-b/4}\to0 .
```

The padded protocol's overflow has vanishing probability, hence negligible effect in squared norm for bounded responses and their orthogonal projections. The extra report-bit parity in the target uses **every site** and enforces proper projections. This does not make the mask-versus-hidden intersection component have full support. COINS accepted this comparison as a structural restriction on selector examples.

[The lattice smoothing result](j20-coins-symmetry-smoothing.md) at `6afbee2b2` concerns full permutation symmetry, positive channels and arbitrary feedback schemes under its cost conditions. Here the mask alone selects the response table, and the hidden word is independent of the mask. A feedback word depending also on correlated observations need not leave the second slice independent after conditioning on the selector. The factorization used in (2) is then missing. No arbitrary protocol claim follows.

## Checks

[Python](j20-synth-blockorbit.py) uses the exact kernels of `c80f3effc` to test 390 joint projection inequalities including correlated selectors and singleton posteriors, 36 parity moments and 65 large sparse scales. [Lean](j20-synth-blockorbit.lean) checks pair-product control, its finite average and the constants in (3) at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The slice and information arguments are handwritten. Priority and independent review remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-blockorbit"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
