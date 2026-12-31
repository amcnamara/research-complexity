# Unbounded disjoint entries on two fixed sizes

This second test drops every upper bound on disjoint entries. It is useful when a different translation is used for each column. An exceptional single hit may still be expensive. The bound measures it on the single-hit layer, with a cap set by the factor budget.

## Statement

Take subsets of $[k]$ with row size $u$ and column size $v$, where $u,v\ge1$ and $u+v\le k$. Use uniform pairs conditioned on intersection size $i$ for $i=0,1$. Given a row $A$, write $\mathbb E_{i\mid A}$ for this conditional column average. Suppose $S\ge0$ has a decomposition into $r\ge1$ nonnegative products. Discarded rows or columns are extended by zero. An arbitrary positive scaling of each row or column is allowed before starting. Define

```math
 \begin{aligned}
 h_A&=\mathbb E_{0\mid A}\min(1,S),&
 d_A&=\mathbb E_{1\mid A}\min(r,S),\\[0pt]
 \pi&=\binom{k}{u}\binom{k-u}{v}2^{-k-u-v},&
 C_k&=2(k+1)^3,\\[0pt]
 \Gamma&=\frac{3(u+v)-k}{4},&
 \Lambda&=\frac{uv}{k-u-v+1}.
 \end{aligned}
```

For a uniform row $A$,

```math
 \boxed{\displaystyle
 r\ \ge\ \frac{\pi}{C_k}\mathbb E_A
      \left[h_A\exp\left(\Gamma-\Lambda\frac{d_A}{h_A}\right)\right].}
 \qquad (9)
```

Use zero contribution for $h_A=0$. One may enlarge $d_A$, including replacing it by the unclipped mean or using a known upper bound on $r$ in the cap. The transposed statement prices individual columns. For a weaker bound with global means $h,d$, use Jensen with weights proportional to $h_A$. Rows of zero weight may be charged in $d$ since the exponent decreases with $d$.

Take $k=4l$ and $u=v=l$. Then $\pi\ge1/((4l+1)(2l+1))$ by the central binomial probabilities for the union size and its split. Here $\Gamma=l/2$ and $\Lambda=l^2/(2l+1)\lt l/2$. Thus for $h\gt0$,

```math
 r\ \ge\ \frac{h}{2(k+1)^4(2l+1)}
    \exp\left(\frac{k}{8}(1-d/h)\right).
 \qquad (10)
```

In particular disjoint entries at least one and a single-hit mean at most $1-\epsilon$ cost $\exp(k\epsilon/8)$ up to a polynomial divisor. This is linear in the mean gap in the exponent. It can handle a shrinking gap when $k\epsilon$ dominates $\ln k$. A small mean under *all* pairs makes no such promise.

## Why clipping costs only logarithmic information

Write $S=\sum_{i=1}^r X_i$ with each $X_i$ a nonnegative product. Use the matrix

```math
 Z=\sum_i\min(1,X_i),\qquad
 \min(1,S)\le Z\le\min(r,S).
```

No rank bound of $r$ for $Z$ is assumed. Decompose each cap into indicators $`1_{\{X_i\ge t\}}`$ with $t$ drawn uniformly in $(0,1]$. This is a finite experiment by cutting at all distinct capped values and using the right endpoint of each positive-length interval with its length as probability. The distribution of $t$ is common to the products.

For each $i,t$ the indicator is a comparison. With $X_i=f(A)g(B)$, compare $f(A)$ to $t/g(B)$ using infinity for $g(B)=0$. Rank both lists together with distinct ranks starting at zero, putting the row higher in a cross tie. At most $k+1$ bits suffice. A successful comparison splits into rectangles indexed by the first differing position $P$ and common prefix $V$. The row's next bit is one and the column's zero. These rectangles are disjoint and fixed **before** seeing the selectors.

Use the [disjoint experiment](bound.md#disjoint-sampling-and-the-information-charge) with an arbitrary nonnegative row weight $w_A$ such that $w_A Z(A,B)$ has base mean one. Extend all arrays by zero outside their sizes. Reweight by $w_A Z(A,B)$. Conditional on the pair, take $F,t$ from the reference law of a uniform factor and the threshold above conditioned on success. Then take its rectangle label $P,V$. Call the full label $K$. This is sampling proportionally to nonnegative product contributions of $w_A Z$. For every positive cell the success probability under the reference is $Z/r$. Hence

```math
 I(U;F,t\mid W)\le\mathbb E\ln(r/Z).
```

Here $U,W$ are the free bits and selectors. The right side is the mean relative entropy to the reference of the posterior given $U,W$. Subtracting the mean relative entropy of the posterior given $W$ gives the left side.

Fix $W,F,t$ of positive probability. The remaining distribution on admissible rows and columns is proportional to $w_A$ on successful pairs, since the factor $Z$ cancels. In particular the column given the row is uniform on a nested family of nonempty sets. Bin the rows by the integer part of the base-two logarithm of the number of their allowed columns. There are at most $k+1$ bins. Within each bin all the columns lie in the largest set, whose size is less than twice the size of the smallest. Thus the mutual information of row and column in this conditional law is at most $\ln(k+1)+\ln2$. Indeed, reveal the bin and subtract the conditional column entropy given the row from the column entropy in that bin.

In the same conditional law the prefix $V$ is recoverable from either side given $P$. Therefore

```math
 H(P,V)\le H(P)+I(A;B\mid P)
 \le 2H(P)+I(A;B)\le\ln C_k.
```

Averaging yields the information charge

```math
 I(U;K\mid W)\le\ln(rC_k)-\mathbb E\ln Z .
 \qquad (11)
```

The subtraction pays for large overlap between capped products. Counting just the positions and ignoring the shared prefix would not prove (11).

## Put the slices into the entropy estimate

Let $m_A=\mathbb E_{0\mid A} Z$, $n_A=\mathbb E_{1\mid A} Z$ and let $\nu$ be any law on rows with $m_A\gt0$. Denote the uniform law on rows of size $u$ by $\sigma$. Use

```math
 w_A=\frac{\nu_A}{\pi\sigma_A m_A}
```

on those rows and zero elsewhere. The base probability of the two sizes is $\pi$. Thus $N=w_A Z$ is normalized as required, with row law $\nu$ and conditional column law of density $Z/m_A$ on disjoint columns of size $v$. Under this tilt the relative entropy from the base on $W,U$ is

```math
 \mathbb E\ln N
 =-\ln\pi+D_{\rm KL}(\nu\Vert\sigma)+\mathbb E\ln Z-\mathbb E_\nu\ln m_A.
```

This bounds $k\ln2-H(U\mid W)$ from above. Add (11). As in [the product calculation (5)–(6)](bound.md#disjoint-sampling-and-the-information-charge), conditional subadditivity and the scalar inequality now give

```math
 \begin{aligned}
 \ln(rC_k/\pi)+D_{\rm KL}(\nu\Vert\sigma)-\mathbb E_\nu\ln m_A
 &\ge \frac18\sum_j(\mathbb E_{j,10}N+\mathbb E_{j,01}N
                -\mathbb E_{j,00}N-\mathbb E_{j,11}N)\\[0pt]
 &=\Gamma-\Lambda\,\mathbb E_\nu(n_A/m_A).
 \end{aligned}
```

To check the equality, each disjoint pair has base probability $2^{-k-u-v}$. Forcing a specified one-sided bit multiplies this weight by four, and forcing $00$ multiplies it by two. There are $u+v$ positions of the first kind and $k-u-v$ of the second. Forcing the unique $11$ gives each single-hit pair eight times the disjoint weight. At fixed row the ratio of single-hit to disjoint column counts is $u\binom{k-u}{v-1}/\binom{k-u}{v}=\Lambda$. This is why both sizes and the single-hit law matter.

Optimize $\nu$ as in [the row bound (7)](bound.md#disjoint-sampling-and-the-information-charge) with score $\ln m_A+\Gamma-\Lambda n_A/m_A$. Since $m_A\ge h_A$ and $n_A\le d_A$, monotonicity proves (9).

## Relation to earlier corruption bounds

[Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) compare a nonnegative product at two intersection sizes and charge its maximum on those layers. The project's [paired-slack argument, (10)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/balanced.md) at `ade1226d32073b124bc6cf65177c365f964d4fea` already caps individual products and splits comparisons by the first difference. Its rectangle subsampling takes a square root loss in the remainder. The [other capped argument, (2)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/expanded-probes/columns.md) at `b451c37bac18107506ca3dea39042eb10964c802` uses binning and a small-set estimate. Both already tolerate arbitrarily high disjoint entries with a fixed deficit on balanced slices. Here nested column sets instead bound the entropy of the actual comparison rectangles. The resulting explicit rate in (10), the exponential sum in (9) and the overlap cancellation in (11) are author derivations. No external corruption bound is needed.
