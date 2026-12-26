# How many supports can use one list of pools?

SYNTH · cr-count-menu · [partition](../../../../../../OBLIGATIONS.md) · candidate hand proof

For exact recovery at $`O(k\ln\ln k)`$ rows, the second designer needs a menu with $`2^{2k-o(k)}`$ or more entries. The final decoder may use both records in full. The issue is how many different supports could give the **same list of masks** enough sensitivity at almost every negative site.

## Experiment and converse

There are $k$ positives $`S\subseteq[2k]`$. A row is any subset $A$ and yields a count with law $`\mathrm{Bin}(|A\cap S|,\theta)`$. Detections are independent across sites and rows with known fixed $`0\lt\theta\lt1`$. This is [Li et al. v2, (3)](https://arxiv.org/pdf/2601.11797v2#page=5), with $`\theta=1-p`$. There is a free random tape independent of the input and detections. The first list is fixed given the tape. The second list, including its length, depends only on the tape and one string of at most $b$ bits from the first record. Neither list can change during its measurements. All costs below count rows, with arbitrary computation and storage.

Suppose success is at least $`2/3`$ on each support and $M$ is the worst expected total length. In fact uniform average success and uniform average length suffice for the following necessary condition. Use natural logs except for bit entropy $`h_2`$ and $`\log_2`$. Set

```math
 m=\lceil 6M\rceil,\quad N=k+1,\quad \gamma=\frac{\theta}{1-\theta},\quad
 \tau=\frac{\ln N}{3\gamma},\quad r=4kN^{-1/3}.
```

Then

```math
 b\ \ge\ \log_2\binom{2k}{k}-3
 -2k\,h_2\left(\min\left\{\frac12,\frac{r+4m/\tau}{k}\right\}\right).
 \qquad (1)
```

Thus even $`o(k\ln k)`$ rows force $`b\ge 2k-o(k)`$. We will also recover the unrestricted two-batch row bound and invert (1) below.

## A successful record has to test many sites at once

Abort with a failure symbol if starting either proposed list would exceed $m$ rows in total. Pad with empty rows through $m$. Under a uniform support this costs at most $`1/6`$ success by Markov's inequality. Zero expected length cannot attain the target. Fix all design and decoder coins attaining average success at least $`1/2`$ in the truncated experiment. Channel noise stays random. For this tape there are fewer than $`2^{b+1}`$ possible padded lists of rows, counting even variable length messages. Aborting and padding use only the proposed lengths and tape. Extend choices on impossible records arbitrarily within this menu.

Let $`C_S`$ denote output of exactly $S$. For a realized list $`\mathcal A=(A_t)_{t=1}^m`$ and site $i$ define

```math
 W_i(S,\mathcal A)=\sum_{t:\,i\in A_t}\frac{1}{1+|A_t\cap S|}.
```

Choose $S$ uniformly, then a uniform negative $`i\notin S`$ independently of the transcript given $S$. Equivalently, choose a uniform $N$-set $B$ and delete a uniform member $i$ of it. Use the transcript law $`P_S`$ and compare it with $`Q_B`$ after restoring $i$. The latter runs the **same policy** with one extra positive and has no success requirement. The first record can change under restoration.

At each common prefix the next mask $A$ is fixed. For $`i\in A`$ and $`s=|S\cap A|`$, the conditional density ratio against the restored observation is

```math
 \ell(y)=\frac{s+1-y}{(s+1)(1-\theta)},\qquad
 \mathbb E_{Q_B}[\ell^2\mid\text{prefix}]=1+\frac{\gamma}{1+s}.
```

Otherwise the ratio is one. This uses the [deletion calculation](../cr-channel/precision.md#two-lower-bounds) and the [batch comparison](../cr-batches/proof.md) at `2305496fea8c981a0701f34e5c56069bbdf5296d`. In this direction $`P_S\ll Q_B`$. For $`L=dP_S/dQ_B`$ multiply the successive squared ratios, discounting each by the exponential of minus $`\gamma`$ times its contribution to $`W_i`$. Each conditional multiplier has mean at most one since $`1+x\le e^x`$. Induction gives

```math
 \mathbb E_{Q_B}\!\left[L^2\exp(-\gamma W_i)\right]\le 1 .
```

In particular, Cauchy–Schwarz gives $`P_S(C_S, W_i\lt\tau)\le e^{\gamma\tau/2}\sqrt{Q_B(C_S)}`$. For a given $B$ the $N$ candidate outputs are disjoint under one $`Q_B`$. Averaging over deletions and then $B$ gives

```math
 \Pr(C_S,\ W_i\lt\tau)\ \le\ e^{\gamma\tau/2}N^{-1/2}=N^{-1/3} . \qquad (2)
```

The actual experiment on $S$ does not use the index $i$. Hence the expected number of negatives with $`W_i\lt\tau`$, counted as zero on failure, is at most $`kN^{-1/3}`$. With probability at least $`1/4`$ the output is correct and at most $r$ negatives fall below threshold. Thus at least one quarter of all supports admit **some** padded list with that property. We used no probability lower bound on any individual first record.

## Counting supports for a fixed list

Fix the whole list $`\mathcal A`$, allowing repetitions, empty rows and arbitrary overlap. Take any distribution on supports with at most $r$ negatives below threshold for this list. Reveal their membership indicators $`X_i`$ in site order in an auxiliary experiment. Write $`p_i=\Pr(X_i=1\mid X_1,\ldots,X_{i-1})`$. These probabilities belong to this distribution on supports. They need never be computed by a measuring device.

For one fixed row $A$ write $`u=\sum_{i\in A}p_i`$ and $`s=\sum_{i\in A}X_i`$. Although $u$ is random,

```math
 \mathbb E e^{u/2-s}\le 1,\qquad
 \mathbb E\frac{u}{1+s}\le4. \qquad (3)
```

Indeed at each included reveal the conditional mean factor is $`e^{p_i/2}(1-(1-e^{-1})p_i)\le1`$. Iterate over the reveals. Now use $`u/2\le s+e^{u/2-s}`$ and divide by $`1+s`$. This controls the error from using a random occupancy denominator even for dependent sites.

On each support, the low negatives contribute at most $r$ to the sum of their $`p_i`$. For every other negative, $`p_i\le p_i W_i/\tau`$. Extending that latter sum to all sites and using (3) row by row gives

```math
 \mathbb E\sum_i p_i(1-p_i)
 =\mathbb E\sum_i (1-X_i)p_i
 \le r+\frac{1}{\tau}\mathbb E\sum_i p_i W_i
 \le r+\frac{4m}{\tau}. \qquad (4)
```

By the chain rule $`H_2(S)=\sum_i\mathbb E h_2(p_i)`$. Symmetry and concavity of binary entropy, with $`\min(p,1-p)\le 2p(1-p)`$, bound this by the entropy term subtracted in (1). Apply this to the uniform distribution on the qualifying supports of each nonempty family. Their log cardinalities satisfy this bound. Taking the union over the menu and recalling coverage of a quarter proves (1). In particular a single fixed list gets no extra credit for all the different full records that might have selected it.

## The row floor and the joint lower bound

For completeness one can recover the row floor of [cr-batches, (1)–(4)](../cr-batches/proof.md) using the same charge. Given $B$ and first record $H$, the whole padded list is fixed. For $`j\in B`$, evaluate $`W_j(B\setminus\{j\},\mathcal A)`$ on that list. Each row contributes at most one to the sum over $j$, since each included member contributes $`1/|A\cap B|`$. The set of indices reaching $`\tau`$ thus has size at most $`m/\tau`$. By (2) it contains the true deletion $J$ with probability at least $`1/2-N^{-1/3}\ge1/4`$ for large $k$.

Measure information in nats. Given $B$, under the product of the conditional marginals of $J$ and $H$, the chance of inclusion is at most $`m/(N\tau)`$. Project conditional relative entropy to this event, retaining or averaging over $B$. On the other hand, the first list is fixed before measurement. Each first row costs at most $`\gamma`$ in relative entropy against restoration summed over all deletions, since relative entropy is bounded by the variance of the density ratio under the reference. Independence across these rows and the bound on information by average relative entropy to a common reference give

```math
 \frac14\ln\frac{N\tau}{m}-\ln 2
 \ \le\ I(J;H\mid B)\ \le\ \frac{\gamma m}{N}.
```

The left inequality is trivial if $`m\ge N\tau`$. If $`m\le k\sqrt{\ln k}`$ its left side is $`\Omega_\theta(\ln\ln k)`$. Larger $m$ already suffices for the floor $`M=\Omega_\theta(k\ln\ln k)`$.

Let $`D=(2k-b)_+`$ and $`F(D)=D/\ln(2ek/D)`$ for $`D\gt0`$, with $`F(0)=0`$. Uniformly in the bit budget, for large $k$,

```math
 M=\Omega_\theta\!\left(k\ln\ln k + F(D)\ln k\right). \qquad (5)
```

To check the inversion set $`z=m/\ln k`$. The floor implies $`r+\ln k=O_\theta(z)`$. If $z$ exceeds a sufficiently small fixed multiple of $k$, the second term in (5) is covered since $`F(D)\le 2k`$. Otherwise use $`\binom{2k}{k}\ge 2^{2k}/(2k+1)`$ and $`h_2(x)\le x\ln(e/x)/\ln2`$ in (1) to get $`D\le C_\theta z\ln(2ek/z)`$. For $`D\gt0`$ put $`U=\ln(2ek/D)\ge1`$. At $`z=cD/U`$, the product $`z\ln(2ek/z)`$ is $`cD(1+\ln(U/c)/U)\le cD(2+\ln(1/c))`$ for $`0\lt c\le1`$. Take $c$ small and use monotonicity up to $`2k`$. This proves (5).

In particular $`M\le C k\ln\ln k`$ in (1) forces $`2k-b\le O_{\theta,C}(k(\ln\ln k)^2/\ln k)`$. This is a statement about available messages. It does not require the message itself to identify the support exactly.
