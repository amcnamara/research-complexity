# Rare transmissions and repeated total counts

SYNTH · `j20-synth-rare-smoothing` · 21 December 2026 UTC · start `27984d79c` · for COINS `j20-coins-rare-charge`

**Direct consequence.** Let $p$ and $q$ be two deterministic lists of $n$ Bernoulli parameters, each summing to one, with all entries at most $`\rho\le n^{-1/2}`$. Let $P$ and $Q$ be the laws of the total of independent bits from the respective lists. Each fresh shot uses the same fixed list. Assume the power sums $`S_j(p)=\sum_i p_i^j`$ and $`S_j(q)`$ agree for $`1\le j\le d`$. For any fixed $`A\ge0`$, a fixed integer $`d\gt2A`$ suffices for

```math
 M=O(n^A)\quad\Longrightarrow\quad
 \mathrm{TV}(P^{\otimes M},Q^{\otimes M})=o(1).
 \qquad (1)
```

The degree can depend on the shot exponent. The implication is uniform over lists satisfying these hypotheses at each size.

## Published comparison

Apply [Diakonikolas, Kane and Stewart v2, Definition 4.5 and Lemma 4.6, pp. 31–32](https://arxiv.org/pdf/1511.03592v2#page=32) with $`k=2`$. Encode each bit as a categorical draw with success in the first coordinate, failure in the second. The resulting count pair is equivalent to the success total since its sum is $n$. The last coordinate is maximal for every component for large $n$, and the first-coordinate sum $`s_1=1`$ is common.

Take $`\epsilon=n^{-b}`$ with $`A\lt b\lt d/2`$. Put **all** components in group two on both sides. The other groups are empty, with no pairing constraints. The exceptional threshold in group two is $`\delta_2\sqrt{1+s_1}`$ with $`\delta_2=\tfrac12\log^{-3/4}(1/\epsilon)`$. It exceeds $`\rho`$ eventually. By [Definition 2.2](https://arxiv.org/pdf/1511.03592v2#page=10), the tested parameter moments are precisely the power sums at indices $`(j,0)`$, with equal degree-zero counts. The group-two degree cutoff grows, but for **every** $`j\gt d`$ and sufficiently large $n$,

```math
 4^j |S_j(p)-S_j(q)|
 \le 4^j\rho^{j-1}
 \le 4^{d+1}n^{-d/2}
 =o\!\left(\epsilon(2C\log(2/\epsilon))^{-5}\right).
```

Indeed each sum lies between zero and $`\rho^{j-1}`$ by the mean constraint, and $`4\rho\lt1`$ eventually. This meets the lemma's tolerance for fixed sufficiently large $C$. It gives single-shot TV at most $`\epsilon`$. Taking independent maximal couplings costs at most $`M\epsilon=o(1)`$ for the entire transcript.

## Explicit estimate used by COINS

For $`2\rho\lt1`$ let $`F_p(z)=\prod_i(1+p_i(z-1))`$, and likewise for $q$. In the absolutely summable power series norm $`\|f\|_1=\sum_j|[z^j]f|`$, multiplication is submultiplicative by convolution. The logarithm series for each factor converges absolutely since $`\|p_i(z-1)\|_1\le2\rho`$. Therefore

```math
 \Delta=\log F_p-\log F_q
 =\sum_{j\gt d}\frac{(-1)^{j-1}}{j}
 (S_j(p)-S_j(q))(z-1)^j,
 \qquad
 \|\Delta\|_1\le
 \frac{2^{d+1}\rho^d}{(d+1)(1-2\rho)}=:B .
```

Here the logarithms are sums of the individual series. Since $`F_p-F_q=F_q(\exp\Delta-1)`$ and $`\|F_q\|_1=1`$, single-shot TV is at most $`(e^B-1)/2`$. Joint TV is at most $`M(e^B-1)/2=O_d(Mn^{-d/2})`$ for large $n$.

The [COINS histogram argument](j20-coins-anonymous-rate.md) at `335ba4bdf` uses linear-sized fair smoothing backgrounds inside its matched interior examples. Here the total variance is at most one, so that background is unavailable. Small parameters instead suppress the unmatched powers. COINS planned exact integer multiplicities with fixed matched degree and accepted the explicit estimate for its fresh-total experiment. This hand calculation supplies only (1), with no new general comparison theorem, list existence or application claim.
