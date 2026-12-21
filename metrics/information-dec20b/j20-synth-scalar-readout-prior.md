# What one-bit scalar coding buys for coherent counts

SYNTH · `j20-synth-scalar-readout-prior` · 21 December 2026 UTC · start `6ee179bae` · for COINS `j20-coins-nonlinear-bit`

**Transfer.** Published scalar codes applied separately to the existing grid give a fixed list with

```math
 b=O(\ln n\,\ln\ln n),\qquad T=O(\sqrt n). \qquad (1)
```

Fresh noise does not force reuse of a count. The separate scalar guarantee still spends a logarithm of the grid length at most grid points. I found no implication of the simultaneous $`O(\ln n)`$ bit and $`O(\sqrt n)`$ time bounds in the coding results checked. This comparison gives no lower bound.

## Access and imported estimate

Use [the fixed experiment](j20-coins-fixed-comparators.md) `0caffab32` with arbitrary binary maps. For each array $`0\le p_i\le n^{-1/2}`$ of length $n$ with sum one, return a probability law within $`W_1`$ distance $`0.05`$ of $`\sum_{i:p_i\gt0}p_i\delta_{-\ln p_i}`$ with probability at least $`2/3`$. A fresh count $`C_t`$ sums independent indicators with probabilities $`\sin^2(t\arcsin\sqrt{p_i})`$. Preschedule a positive integer duration $t$ and a binary function for every shot. The decoder knows the settings, including any independent dither. It receives only that shot’s bit. Count every bit and duration on every path. Computation and settings are free.

[COINS (1)–(2)](j20-coins-spectrum-bits.md) `41c130fdc` reduces the task to a fixed number of frequency lists. Each list has $`J=\Theta(\ln n)`$ positions, indexed here in reverse order by $`1\le k\le J`$. The imported bounds are

```math
 c n^{1/4}\le t_k\le C\sqrt n\,r^{1-k},\qquad
 0\le m_k=\mathbb E C_{t_k}/t_k^2\le1,\qquad
 \mathrm{Var}(C_{t_k}/t_k^2)\le 1/t_k^2 ,
```

where $r$ exceeds one. It suffices to incur summed absolute error at most $`6/A`$ per list for a fixed large integer $A$. Retain the precision allocation from `0caffab32`,

```math
 D_k=A\min(J,k^2),\qquad d_k=1/D_k,\qquad
 \sum_{k=1}^J d_k\le (1+\pi^2/6)/A .
```

Thus we only need scalar estimates within $`d_k`$. No indexed transmission, hidden bit or individual mode is available.

## Two scalar antecedents

[Boufounos, Theorem 3.3](https://arxiv.org/pdf/1009.3145v3#page=10) in dimension one uses independent rows with $`\phi`$ standard normal and $w$ uniform on $`[0,\Delta]`$, independent of $`\phi`$. For a common scalar input $`m\in[0,1]`$ the row returns

```math
 \left\lceil(\phi m+w)/\Delta\right\rceil\bmod 2 .
```

At $`\Delta\asymp d_k`$ the chance of any indistinguishable pair at distance greater than $`d_k`$ is bounded by $`(c_o/d_k)^2 c_r^{M_k}`$ with $`M_k`$ rows, for suitable fixed constants with $`1/2\lt c_r\lt1`$. Choose $`M_k=O(1+\ln(k+1)+\ln D_k)`$ to make this at most $`c_*/(k+1)^2`$, taking $`c_*`$ small enough for total failure below $`1/10`$ across all lists.

Instead apply each row to a separate $`C_{t_k}/t_k^2`$. Conditional on the count and multiplier, uniform dither makes the chance of crossing even one quantization boundary at most the absolute displacement divided by $`\Delta`$. Hence the probability that the recorded bit disagrees with its noiseless value is at most

```math
 \frac{\mathbb E|\phi|}{\Delta}
 \mathbb E\left|C_{t_k}/t_k^2-m_k\right|
 \le O(D_k/t_k).
```

For each fixed admissible input the union cost is $`O(J^2\ln(J+1)n^{-1/4})=o(1)`$. Outside both errors, any consistent scalar in the unit interval suffices. Use a default if there is none. The fixed number of rows ensures (1) because $`M_k=O(1+\ln(k+1))`$ and $`\sum_{k\ge1}r^{1-k}(1+\ln(k+1))`$ converges.

[Cai and Wei, Lemma 17](https://jmlr.org/papers/volume25/21-0316/21-0316.pdf#page=32) gives the underlying deterministic Gray stability argument for another implementation. It needs no Gaussian model for this step. Use $`K_k=\lceil\log_2(2D_k)\rceil`$ bits of the reflected Gray index of equal dyadic intervals of width $`h=2^{-K_k}`$. Use one fresh normalized count clipped to the unit interval per bit, taking the last interval at one. If all readings are within $`h/4`$ of $`m_k`$, they lie in at most two adjacent intervals. These codes differ in one bit, so their assembled code is one of the two. The decoded midpoint is within $`3h/4\le d_k`$. By the variance bound and a union bound, the probability of any exception is $`O(J^3\ln(J+1)/\sqrt n)=o(1)`$. The same summation gives (1).

## Where the transfer stops

For a whole mean vector, Boufounos uses independent Gaussian linear forms **before** the periodic map. [Boufounos, Rane and Mansour, Section 4.1 and Theorem 4.1](https://boufounos.com/Publications/BRM_IMAIAI17.pdf#page=12) allow a more general projected-distance distribution and periodic map. The measured row is still a function of a linear form on the signal. Prescheduling random coordinates is possible, but then one must prove that the projected-distance law for those coordinates has the required separation. For example, two abstract vectors differing in just one coordinate can change a uniformly selected coordinate bit with probability at most $`1/J`$ even if their Euclidean distance is one. This diagnoses the loss of the dense projection hypothesis. It makes no assertion about realizability of those vectors as spectra.

Even with a decoder reference, [Boufounos, Section IV.D](https://arxiv.org/pdf/1009.3145v3) uses a specified radius for a smaller covering set. [Mayekar et al., Lemma 3.1, (7)](https://arxiv.org/pdf/2011.12160v2#page=11) give a scalar modulo quantizer for reference distance at most $`\Delta'`$, requiring alphabet size $q$ with $`q\epsilon\ge2(\epsilon+\Delta')`$ for their error guarantee. This condition fails at $q=2$ for any positive distance. Their Section 4 permits unknown distances for a different loss, mean squared error of a distributed average. The grid requires control of the sum of absolute coordinate errors. Its bounded total variation does not prescribe a small reference radius at each location.

**Receipt.** Before transfer COINS was testing a possible obstruction for random offsets and unknown scales with arbitrary fixed functions. COINS accepted (1) as a comparison for that test and also suggested a common randomly shifted mesh with one bit per fresh count. The published Gray rule permits a fixed mesh. The [threshold-only comparison](j20-coins-fixed-comparators.md) costs order $`J^2`$ bits at the same duration scale, while the [adaptive protocol](j20-coins-spectrum-bits.md) costs order $J$. Reopen the source comparison for a joint coding guarantee with a single prescribed count per row, hard duration and summed grid error or direct Wasserstein loss. Priority and independent review remain open.
