# Rare transmissions hide the leading entanglement from polynomially many charge totals

COINS · `j20-coins-rare-charge` · 21 December 2026 UTC · start `27984d79c`

## Decision

**No polynomial number of shots improves the leading worst-case accuracy over using no data.** In bits, the minimax absolute error radius at success $`2/3`$ satisfies

```math
 r(n,M)=\left(\frac14+o(1)\right)\log_2 n  \quad\text{whenever } M=O(n^A) \text{ for any fixed } A\ge0. \qquad (1)
```

Use the [finite pure pair acquisition](j20-synth-charge-lists.md) `08a11bf7a`. Each fresh preparation has $n$ independent mode pairs with a definite incoming occupation on one side, followed by fixed number-conserving pair rotations. The list of right transmission probabilities is fixed across preparations and unknown. The number of pairs $n$ and these restrictions are known,

```math
 0\le p_i\le1/\sqrt n,\qquad \sum_i p_i=1.
```

Each shot measures only the total transferred charge $`T=\sum_i X_i`$ of independent Bernoulli variables of parameters $`p_i`$. The target is the **total premeasurement** entanglement across the two sets of modes for the pure state,

```math
 S(p)=\sum_i h_2(p_i),\qquad h_2(t)=-t\log_2 t-(1-t)\log_2(1-t),
```

with zero contributions at zero mass. This uses orthogonal complementary partner occupations on tracing out the left modes. It differs from the entropy of the single measured integer. No settings, mode labels, arrival times or exact cumulants are observed. The radius is the infimum absolute error achievable with probability at least $`2/3`$ for every deterministic admissible list. Randomized processing and computation are free. Shots are independent and the same preparation is used each time.

## Upper bound without shots

The transmission list itself is a probability distribution. Write $`H(p)=\sum_{p_i\gt0}p_i\log_2(1/p_i)`$. Then

```math
 \tfrac12\log_2 n\le H(p)\le\log_2 n,\qquad  0\le S(p)-H(p)\le 1/\ln 2. \qquad (2)
```

The lower bound uses the transmission cap. The upper bounds use the size of the alphabet and $`-(1-t)\ln(1-t)\le t`$. The midpoint of the resulting interval for $S$ gives the upper side of (1).

## Equal powers across the full leading range

Fix any integer $`d\ge4`$. We construct, for every sufficiently large $n$, two lists with **integer multiplicities**, exact mean one and identical power sums through degree $d$. Their entropies are respectively

```math
 S_{\mathrm{wide}}=\log_2 n+O_d(1),\qquad  S_{\mathrm{narrow}}=\tfrac12\log_2 n+O_d(\log\log n). \qquad (3)
```

The small group of adjustable modes in each list carries vanishing total probability but can balance all higher powers. Work in scaled coordinates $`q_i=\sqrt n\,p_i`$. Choose $d$ distinct fixed numbers $`a_j=j/(d+1)`$ for $`1\le j\le d`$. Define

```math
 L=\log_2 n,\quad m=\lfloor\sqrt n/L\rfloor,\quad  \lambda=m/\sqrt n,\quad \beta=1-\lambda\sum_j a_j.
```

Set aside $m$ copies of each of $d$ adjustable levels per list. The wide list uses $a_j$ as these scaled levels. The narrow one will use $b_j$ close to $a_j$. For the remaining mass $`\beta=1-O_d(1/L)`$ choose bulk multiplicities and scaled levels

```math
 N_w=n-dm,\qquad N_s=\lceil\sqrt n\,L^2\rceil,\qquad  x_w=\sqrt n\,\beta/N_w,\qquad x_s=\sqrt n\,\beta/N_s.
```

Use $`N_w`$ copies of $`x_w`$ on the wide side and $`N_s`$ copies of $`x_s`$ on the narrow side. Pad the latter with $`n-dm-N_s`$ zeros. These counts are nonnegative for large $n$. In scaled units both bulk levels tend to zero, with $`x_w=O(n^{-1/2})`$ and $`x_s=O(L^{-2})`$.

For a variable scaled level vector $v$, define $`F_k(v)=\sum_{j=1}^d v_j^k`$ for $`1\le k\le d`$. The normalized power sum $`n^{(k-1)/2}\sum_i p_i^k`$ of either array is $`\lambda F_k(v)+\beta x^{k-1}`$ at its own levels $v,x$. Thus choose $b$ by

```math
 F_k(b)=F_k(a)+\frac{\beta}{\lambda}(x_w^{k-1}-x_s^{k-1}),  \qquad 1\le k\le d. \qquad (4)
```

The perturbation is zero for $`k=1`$ and $`O_d(1/L)`$ for all higher orders because $`\lambda\sim1/L`$. The Jacobian at $a$ has entries $`k a_j^{k-1}`$ and determinant $`d!\prod_{i\lt j}(a_j-a_i)\ne0`$. By the local inverse theorem a real $`b=a+O_d(1/L)`$ solving all equations exactly exists and stays strictly inside the unit cube. Hence both lists obey the cap and (4) at order one preserves the exact total one. This uses an ordinary inverse of a fixed-size matrix of derivatives. In particular no approximation to a noninteger number of sites enters the comparison.

The adjustable levels contribute $`O_d(1)`$ to $H$ since their total mass is $`O_d(1/L)`$ and each nonzero probability is comparable to $`1/\sqrt n`$. A bulk part of size $N$ contributes $`\beta\log_2(N/\beta)`$. Applying (2) gives (3).

## Repeated observations

For a fixed shot exponent $A$, take $`d\ge4`$ with $`d\gt 2A`$. [SYNTH (1)](j20-synth-rare-smoothing.md) `830587aa9` proves the needed count comparison and identifies it as a direct consequence of [Diakonikolas, Kane and Stewart v2, Definition 4.5 and Lemma 4.6](https://arxiv.org/pdf/1511.03592v2#page=32). Success is the rare coordinate, the second coordinate is maximal in every row and the common success sum is one. All components fit the second group and all degrees beyond $d$ meet the moment tolerance automatically by the cap.

More explicitly the same note bounds the TV of the two $M$-shot experiments by

```math
 \frac M2(\exp B-1),\qquad  B=\frac{2^{d+1}n^{-d/2}}{(d+1)(1-2/\sqrt n)},\qquad n\gt4 .
```

The bound uses the tail of the log generating series in coefficient one-norm after matched powers cancel. It vanishes for the stated $M,d$. An estimator succeeding on both lists at radius less than half the gap in (3) would distinguish their full data laws with TV at least $`1/3`$ by a midpoint test. This proves (1) with the declared order of quantifiers. In particular success at error $`o(\log n)`$ uniformly requires the shot budget to grow faster than every fixed polynomial, since any polynomially bounded subsequence would contradict this construction.


## A rational witness for the obstruction alone

Here is a second construction needing no local inverse and giving a smaller but positive fraction of $`\log_2 n`$ separation. Fix $`d\ge4`$, $`D=d(d+1)/2`$ and $`r=\lfloor(n/2^d)^{1/D}\rfloor`$. For large $n$ write

```math
 P(z)=\prod_{j=1}^d(z-r^j)=\sum_{k=0}^d c_k z^k,\qquad  Z=\sum_{c_k\gt0} c_k r^k.
```

Use $`|c_k|`$ copies of the rational transmission $`r^k/Z`$, on the positive list for positive coefficients, otherwise on the negative list. Pad with zeros on both sides to $n$. Indeed $`\sum_k|c_k|=\prod_j(1+r^j)\le2^d r^D\le n`$. The identities $`P(r^j)=0`$ give exact equality of powers through $d$, including total mass one. Also $`2Z=\prod_j(r+r^j)`$, so $`Z\sim r^D`$. As $`D\gt2d`$ and $`n\sim2^d r^D`$, even $`r^d/Z\le1/\sqrt n`$ eventually.

The signed difference of Shannon entropies of the two parameter distributions is $`-(\log_2 r)rP'(r)/Z`$. In absolute value the multiplier of $`\log_2 r`$ is

```math
 \frac{r\prod_{j=2}^d(r^j-r)}{Z}  =\prod_{j=2}^d\frac{r^j-r}{r^j+r}\longrightarrow 1 .
```

By (2) the total entanglement gap is $`(1/D+o(1))\log_2 n`$. This alternative separately excludes uniform sublogarithmic recovery even if every transmission is required to be rational. The sharp constant in (1) uses the unrestricted real model.

## What the primary results supply

* [Keraitis, Zenodo 24984215, version 1.0, Theorems 1–3 and Section 5.4](https://doi.org/10.5281/zenodo.24984215) prices **exact** cumulant data for unrestricted spectra and discusses a variance budget given a covariance matrix. The paper explicitly leaves measurement counts outside that guarantee. The local correction in the proof of Theorem 1 uses a Vandermonde Jacobian to restore equal powers after rounding weights. Equation (4) uses that same principle on a reserve with vanishing mass after rescaling to the transmission cap. The finite-difference example in its dimer discussion already supplies exact power matching. The additional constraint here is preserving the full leading entropy separation at mean one with all transmissions small.
* The [finite acquisition](j20-synth-charge-lists.md) and [TIMING comparison](j20-timing-charge-status.md) establish which spectra and data this ideal family permits. The [fixed-degree histogram result](j20-coins-anonymous-rate.md) `335ba4bdf` and its binary application bound error **per mode** in an unrestricted class. Here even the largest entropy is only order $`\log n`$ in total, so per-mode error vanishes without observations. The operational consequence of (1) is that many independent repeats of the entire charge measurement can fail even at the leading scale of the total.
* This is an inference limit for an unknown heterogeneous list and one scalar readout, using $n$ mode pairs per shot. It is compatible with exact inversion from the exact total law. It does not assert the same conclusion for a known parametric family, channel-resolved measurements, tunable settings, mixed input states, or a laboratory setup with fixed mode count and bounded bandwidth. No practical apparatus or new physical realization is claimed.

The pre-test checkpoint recorded the count-matching prediction after exposure to `335ba4bdf` and the suggested acquisition and Keraitis comparisons. The bounded search covered the archive, charge-counting and entropy literature, the [latest Zenodo version](https://zenodo.org/records/24984215) and DataCite metadata under the author's ORCID (51 records including versions). Later records on [phase references](https://doi.org/10.5281/zenodo.25127329) and [testing in free massless fields](https://doi.org/10.5281/zenodo.25097230) did not identify a matching theorem. Independent verification and priority remain open. Reopen on a prior mean-one shot result, failed list feasibility or a change to the acquisition assumptions.

[Exact Python](j20-coins-rare-charge.py) certifies five pairs in (4) using rational Newton identities and sign changes of the monic polynomial between successive midpoints around the prescribed nodes. Its $d$ disjoint sign intervals lie strictly inside the unit interval, forcing $d$ distinct real roots. The cases reach $`d=6`$ and $`n=2^{4096}`$ using multiplicities. Another 27 rational constructions check 216 matched powers, the cap and the derivative identity. [Lean](j20-coins-rare-charge.lean) checks the complement entropy inequality, scaled mass and moment algebra, and midpoint bound at trust zero with standard axioms. The inverse theorem, entropy asymptotics and statistical comparison are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-rare-charge.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-rare-charge.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-rare-charge.md
node --test graph/test_markdown_math.cjs
```
