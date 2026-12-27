# A logarithmic upper bound with one binary matrix

**MINIMALITY · [decoder](../../../../../../OBLIGATIONS.md) · candidate.** For positive $k$ divisible by three, put $r=k/3$, $h=4r$, $t=k$, $p=\lceil k\log_2(4/3)\rceil$ and $M=2^p$. In the [parent binary model](../sb-extra-bits/result.md#statement-and-witness) at `3a4ae9fde8aa3e089bf265ecde6f2ecad06cecbf`,

```math
Q\le k+\lceil\ln k\rceil+10.
```

The supplier chooses one of $M$ labels from the word alone. The observer knows that label, the axis and a free arbitrary binary table on $h$ indices. The reader knows just the fixed-length report, axis and actual index there. All answers are exact, local work and public maps free. All sampling in this proof fixes one deterministic construction in advance.

Use a cover by boxes and send the first containing label, exactly as in the [box reduction](../sb-array/square.md#costs-and-the-box-formulation). A binary matrix of responses, with the possible report numbers as rows, has to realize every pattern on every used side. Here one linear space of rows works simultaneously even across axes. We sample **only** $M$ boxes. In particular, choices of side in different axes incur no additional control in the report.

The harmonic bound for a product of cyclic intervals with side $w$ gives a sufficient count of $(h/w)^k(1+k\ln w)$, as in [Bollobás, Janson and Riordan, Corollary 3.2](https://arxiv.org/pdf/0910.3815#page=5). Absorbing this multiplier by increasing $w$ from $k$ costs $\ln k+\ln\ln k+O(1)$ entries. We remove the $\ln\ln k$ term. The key is to cover indices in small groups more often so that the union bound can count groups by their level.

## 1. Omitted sets

Set $L=\lceil\ln k\rceil+10$. If $r\le L$ send the entire table. Otherwise $k\ge45$. Begin with $r_0=r$. While $r_i\ge3L$ set

```math
r_{i+1}=\left\lceil(r_i-L)/2\right\rceil,\qquad m_i=r_i-r_{i+1}.
```

Stop at $r_d=R$ and put $m_d=R$. Then $L\le R\lt3L$, $r_{i+1}\le r_i/2$, $\sum m_i=r$, and

```math
L-1\le m_i-r_{i+1}\le L\qquad (i\lt d).
```

At level $i$, take four disjoint groups of $m_i$ indices, two of type A and two of type B. All levels are disjoint. The side of one box is the complement of the following omission. Choose a switch level $j$.

* Before $j$, omit one uniformly chosen whole group per level.
* If $j\lt d$, omit nothing at $j$. At every later level omit a uniformly chosen A group and a uniformly chosen B group.
* If $j=d$, omit a cyclic interval of length $R-L$ in one uniformly chosen final group, with a uniform starting point. Length zero is allowed.

All indicated choices can be taken independently conditional on $j$. At an early switch we omit $r-m_j+r_{j+1}$ entries. At the final switch we omit $r-L$. These counts lie between $r-L$ and $r-L+1$, so the width is at most $k+L$.

## 2. One decoder for all switches

Build a binary linear check matrix $H$ with $r-L$ rows on all indices. Require that each allowed omission spans the entire output space by its columns. Then for any table, alter entries only on that omission so that the resulting word lies in the kernel. Indeed, the contribution needed to cancel its check value is attainable there. The observer sends that kernel word's number. The kernel has dimension $h-(r-L)=k+L$ by full rank, so this uses exactly $k+L$ bits. The reader looks up the specified entry, unchanged on the side. The check matrix and the numbering are fixed and public.

Build from the last level backwards. Keep the two copies of each type identical within a level. Besides all allowed switches in the current suffix, require that the **double omission**, one A and one B group at every level of the suffix, spans. All its choices give identical columns up to order.

At the final level use in each group the same matrix of height $R-L$ with every cyclic window of $R-L$ columns a basis. Use the [cyclic construction in the parent](../sb-array/square.md#square-proof) from [Hollmann and Tolhuizen, Corollary 2.2 and Theorem 2.3](https://arxiv.org/pdf/0712.2182v1#page=3), or an empty matrix at height zero. This gives both requirements.

Suppose the suffix after $i$ has been built with height $r_{i+1}-L$. Its double omission gives $2r_{i+1}$ columns. The rows on those columns are independent. Add $m_i$ rows so that they remain independent on exactly those columns. This is possible since

```math
(r_{i+1}-L)+m_i\le 2r_{i+1}.
```

Copy these added entries to the duplicate groups. At level $i$ itself put the identity in the new rows and zeros in the old rows in each group. For a switch at $i$ the enlarged suffix double omission now spans. For a later switch, the suffix supplies all old coordinates and the omitted group at $i$ supplies any correction in the new ones. The all-double case also spans. This proves both requirements inductively, including when $d=0$.

[Extend.lean](Extend.lean) proves row extension `complete` via a surjection on the old kernel, the correction `addPrefix` and the reader step `common`. The identification of the suffixes with these maps and the cyclic base are hand arguments.

## 3. Sampling and counting the joint choices

Assign costs $b_i=i$ for $i\lt d$ and $b_d=d+\ln R$. Put $a_i=(L-7+b_i)/r$. The aim is that an index at level $i$ be omitted with probability at most $(1-a_i)/4$. The total budget suffices since

```math
\sum_i m_i a_i=L-7+\frac1r\sum_{i=1}^d r_i+\frac Rr\ln R\le L-1 .
```

The middle addition is at most one by halving. The last is at most five. For $k\lt300$ use $R\le r\lt100$. Otherwise $L\le3\ln k$, so the last term is at most $27(\ln k)^2/k$, decreasing from below five.

For $i\lt d$ let $P_i$ be the total probability of switching strictly before level $i$, starting with $P_0=0$. Give switch $i$ probability $p_i=P_i+a_i$, so $P_{i+1}=2P_i+a_i$. Put $p_d=1-P_d$. This is legal because

```math
m_i\ge r_{i+1}+L-1\ge 2^{d-1-i}(R+L-1),\qquad
P_d=\sum_{i\lt d}2^{d-1-i}a_i\le \frac{L-1}{R+L-1}.
```

The second inequality for $m_i$ follows by iterating $r_i\ge2r_{i+1}+L-1$. For $i\lt d$ the omission probability is $(1-P_i-p_i)/4+P_i/2=(1-a_i)/4$. At the final level the probability is the same for all its indices by uniform rotation. If it exceeded $(1-a_d)/4$, the expected omission size would exceed $r-\sum_i m_i a_i\ge r-L+1$, impossible. This proves the aim.

For each of the $M$ labels independently sample a side in every axis independently. Count input words by the following types. At an early level all members of a group are indistinguishable for containment, giving four types there. At the final level use all $4R$ individual indices. The types only count boxes needed. The decoder still distinguishes every table position. Thus

```math
\sum_{\text{types }x}e^{-b(x)}=4\sum_{i=0}^d e^{-i}\le\frac4{1-e^{-1}},
```

where $b(x)$ is its level cost.

Consider a type word with costs $b_1',\ldots,b_k'$. Each inclusion probability in its own axis is at least

```math
\frac34\left(1+\frac{\ln k+3+b_i'}{k}\right).
```

Write $\pi$ for the probability that a single sampled box contains the whole word. Since $M\ge(4/3)^k$, using $\ln(1+x)\ge x-x^2/2$ for $x\ge0$ gives

```math
\ln(M\pi)\ge\ln k+3+\frac1k\sum_i b_i'-\frac{(\ln k+3+d+\ln R)^2}{2k}
\ge\ln k+1+\frac1k\sum_i b_i' .
```

Indeed $d+\ln R\le\log_2 r$ by halving, and $(2.5\ln k+3)^2/(2k)$ decreases from below two for $k\ge45$. Consequently $M\pi\ge e(k+\sum_i b_i')$. The miss probability is at most $\exp(-M\pi)$. Summing these bounds over **all** type words gives at most

```math
\left(e^{-e}\frac4{1-e^{-1}}\right)^k\lt1 .
```

Fix a successful sample. This proves the asserted common report length and the same upper bound on the independently optimized width. The argument remains valid if several samples produce the same label box, since duplicates may be discarded.

## Checks and limit

[sampler.py](sampler.py) tests omission counts and exact rational marginal inequalities on the first 10000 multiples of three, skipping the sampling step when the full table fits. It checks every distinct choice up to duplicate groups on ten specified sizes through $k=2400$, including every final interval, by binary rank. The replay uses a stronger rounded final cost in the finite tests. The counting argument proves existence without enumerating the $M$ labels.

This reduces the multiplier needed in the probabilistic bound to order $k$. It leaves a logarithmic term in width. The proof leaves open whether a more coordinated choice of the boxes can attain constant overhead.
