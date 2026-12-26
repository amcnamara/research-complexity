# A product control that separates after clipping

RANK · `cr-clipped-readout` · 26 December 2026 UTC · candidate hand proof

## Which laws change

Keep the [slot count, finite gate labels, precision and erasure scale](cuts.md#the-prescribed-table). We change the event on which the original independent Haar slots are conditioned. This is a control, **not** a separator for the two prescribed endpoints.

There are two laws on these labels with the following simultaneous properties.

* Every proper subset has precisely its original independent marginal. The laws come from conditioning a noncommutative walk on a set of endpoint subspaces. They have a common implementation by two disjoint conditioning events.
* At **every** nontrivial split and even after pinning all but one rotation on each side, the difference of expectations of a real matrix $F$ is at most
  $`2^{-\Omega(b)}\|F\|_{*,0}`$,
  with the [independent-marginal weighted trace norm](cuts.md#conditioning-and-harmonic-estimate) on the unpinned slots. In particular every fixed moment of every train with the allowed widths and sup norm transfers with vanishing error.
* One actual signed scalar train on the finite labels has all chronological widths at most $`2^{O(\sqrt b)}`$, sup norm $`2^{O(\sqrt b)}`$, both conditional second moments at most $`1+o(1)`$, and clipped-square gap **above 0.8** for large $N$. Here $`\sqrt b=o(\log\log N)`$.

The [parent nullity example](../cr-one-scalar/nullity.md) gives large tails and a high-rank decision under a single law. We need a signed train, two conditioned laws with much smaller operator bias than the reciprocal of any fixed power of its width, and a constant clip gap **between** them. The steps below obtain all three together. The rank-character and moment cancellation techniques have precedents in [Sherstov and Storozhenko, Lemma 3.6 and Section 3](https://arxiv.org/pdf/2410.20094#page=34) and [the Euler-product control](../cr-one-scalar/shells.md). We spell out the estimates to track the new walk and scalar.

## Distribution of the final graph

Work over $`\mathbb F_2`$. Set $`n=\lfloor\sqrt{b/16}\rfloor`$ and $`d=\lfloor n/32\rfloor`$. Each exact rotation first gives a uniform element of the finite group $`G=GL(2n,2)`$. Use the cumulative distribution of its first entry to obtain a uniform number in $`[0,1]`$, and use equal-length intervals in any fixed enumeration of $G$. Details for the rounded labels are given below. The product in chronological order, with the last factor on the left, is uniform in $G$ before conditioning.

Write this product as a block matrix with top-left and bottom-left blocks $U,C$ of size $`n\times n`$. When $U$ is invertible the image of the first coordinate $n$-plane is the graph of $`M=C U^{-1}`$. Such elements have the unique decomposition

```math
 g=K_M p,\qquad
 K_M=\begin{pmatrix} I&0\\ M&I\end{pmatrix},
 \quad p\in P=\left\{\begin{pmatrix} U&B\\ 0&D\end{pmatrix}:U,D\ {\rm invertible}\right\}.
```

Thus conditionally on this chart $M$ is uniform and independent of uniform $p$. We take laws in the chart with $p$ still independent uniform. On layer $j$ sample $M$ uniformly with deficiency $`n-\mathrm{rank}(M)=3j`$, for $`0\le j\le d`$. Define

```math
 \sum_{j=0}^d a_j z^j=\prod_{k=0}^{d-1}(1-z/8^k),\qquad
 Z=\sum_{j\ {\rm even}}a_j=-\sum_{j\ {\rm odd}}a_j
   =\prod_{k=1}^{d-1}(1+8^{-k}).
 \qquad (1)
```

Use the even and odd layers separately, each with probabilities $`|a_j|/Z`$. Within a layer all products are equally likely. Denote their product laws by $`\mu_+,\mu_-`$. Given a product, condition the original walk to that product by filling all but one slot independently and solving for the missing one. Fill each rotation independently in its corresponding group interval. Every proper subset of the original rotations still has the unconditioned Haar law since the slot solved for can be any one of the missing rotations.

One may implement the layer weights by a single extra independent uniform variable used only to condition, never revealed to the train. For each layer divide its desired probability by its original chart-and-layer probability, then multiply these ratios by the same sufficiently small positive constant so that all are at most one. Accept by comparing the uniform variable to the resulting number, and distinguish the two accepted layer parities. Equivalently just use the displayed two mixtures of exact endpoint laws. No uniform lower bound on the probability of these auxiliary events is assumed.

## Small bias across every split

Let $`\chi_B(M)=(-1)^{\sum B_{ij}M_{ij}}`$. The difference $`\omega`$ of the even and odd **probability measures** on $M$ has

```math
          \max_B\left|\sum_M \omega(M)\chi_B(M)\right|
                \le 2^{-\Omega(n^2)} .
                \qquad (2)
```

For a rank-$k$ frequency let $`u_k(t)`$ be the mean character at deficiency $t$. Row and column changes show that this depends only on $k,t$. It is a polynomial of degree at most $k$ in $`2^t`$. Indeed fix the input, choose a uniform $k$-dimensional column space candidate, and take all frequency columns uniformly and independently in it. The character average is the probability that this space lies in the left kernel, namely

```math
 \prod_{i=0}^{k-1}\frac{2^t-2^i}{2^n-2^i}.
```

The frequency distribution is a mixture of uniform rank classes through $k$ with positive mass at $k$. Double averaging and induction give the polynomial assertion. For $`k\lt d`$ equation (1) annihilates $`u_k(3j)`$ exactly.

For larger $k$, let $`p_t`$ be the uniform probability of deficiency $t$ and $`B_k`$ the number of rank-$k$ matrices. Parseval on the layer indicator divided by $`p_t`$ gives $`B_k |u_k(t)|^2\le1/p_t`$. The [elementary rank counts](../cr-one-scalar/nullity.md#one-train-and-all-trials) give $`p_t\asymp 2^{-t^2}`$ and $`B_k\asymp2^{k(2n-k)}`$. Thus $`p_t B_k\ge 2^{n^2/64}`$ eventually for $`t\le3d`$, $`k\ge d`$, since $`nd-9d^2\gt n^2/64`$ for large $n$. The total variation norm of the signed measure in (2) is at most two in the sum-of-absolute-masses convention. This proves (2).

For any nontrivial split choose one free rotation on each side, pinning the others independently. Their marginal is the same under the two laws. Multiplying the two free group labels by fixed group elements absorbs all pins and reduces the constraint to $`VU=g`$, where the product $g$ has the prescribed law. Here $U,V$ denote the two free labels, unrelated to the upper block above. Average any two one-sided test functions over the independent within-label randomness, a contraction in $`L^2`$. For functions $`f(U),q(V)`$, the expectation difference then equals

```math
 \mathbb E_{U,p}\ f(U)\sum_M\omega(M)q(K_M p U^{-1}).
```

On $`L^2(G)`$ the map $`q(w)\mapsto\sum_M\omega(M)q(K_M w)`$ has norm at most (2). On each orbit of the shear subgroup it is ordinary convolution on the additive matrix group, diagonalized by the characters above. Cauchy–Schwarz and uniformity of $`p U^{-1}`$ give the claimed factor times $`\|f\|_2\|q\|_2`$. For functions on the two full sides integrate the pins and use Cauchy–Schwarz again. Sum a weighted singular value decomposition for the general matrix. This proof works on real rotations, hence on any finite labels derived from them.

For the $r$-th power of a train of width $W$ and sup norm $S$, the trace norm on the independent table is at most $`W^{rT/2} S^r`$ by expanding the crossed bonds, then using Frobenius norm. At fixed $r,T$ and $`W,S\le\exp(O(\ell))`$ this costs $`2^{o(b)}`$. Thus even the moment implication holds uniformly over the ticket class with fixed exponents.

## The scalar

Fix nonzero $`\lambda,\tau\in\mathbb F_2^n`$. Use the scalar

```math
 A=2^{-n}\sum_{u,v\in\mathbb F_2^n}
       (-1)^{\lambda^\top u+u^\top C v+\tau^\top v}
  =\sum_{v:Cv=\lambda}(-1)^{\tau^\top v}.
 \qquad (3)
```

For the exact walk take a real column indexed by $`\mathbb F_2^{2n}`$. Initially place $`(-1)^{\tau^\top v}`$ at $`(v,0)`$ and zero elsewhere. Each slot permutes the column by its own group element. Sum the final entries with last $n$ coordinates equal to $`\lambda`$. This realizes (3) at every cut with width $`2^{2n}`$, sup norm at most $`2^n`$ for **every** table entry, with no random internal labels.

On a deficiency-$`t`$ layer, $`C=MU`$ is uniform of rank $`n-t`$. Its image and row space are independent uniform subspaces of dimension $`n-t`$ by invariance under separate left and right actions. The sum is nonzero precisely if $`\lambda`$ is in the image and $`\tau`$ is in the row space. If the first condition holds and the second fails, translation by a kernel vector pairs opposite signs. Otherwise on simultaneous success the absolute value is $`2^t`$. Thus

```math
 \mathbb E[H(A)\mid t]=\left(\frac{2^{n-t}-1}{2^n-1}\right)^2\le 4^{-t},
 \qquad \mathbb E[A^2\mid t]\le1 .
```

On layer zero the clip is identically one. Its even mean is at least $`1/Z\ge e^{-1/7}`$ and its odd mean at most $`1/64`$. Their gap exceeds 0.85.

Finally **decode each group element from the rounded label alone**, using the same cumulative distribution and enumeration with the rounded first entry. The exact entry has bounded density on $`[-1,1]`$ since it is one coordinate of a uniform point on $`S^4`$. The rounded entry differs by at most $`2^{-b}`$. The interval index can change only within $`O(2^{-b})`$ of an endpoint in the uniform coordinate. Each individual rotation has its original marginal, so the probability of any error under either law is

```math
                 O((T+1)|G|2^{-b})\le O_T(2^{-3b/4}).
```

This costs $`o(1)`$ even for the second moment by the full-table sup bound. The same train of permutations now reads only the prescribed labels. This proves the control.

## A sufficient test on the actual two endpoints

The same construction gives a way to attack the positive direction on the original problem. Suppose one can label each rotation word locally by a binary linear map on $`O(\ell)`$ bits. Allow slot-dependent choices. Select a fixed input subspace of dimension $`k=O(\ell)`$ with a fixed basis and a fixed linear output projection to $k$ bits. Write $C$ for the resulting $`k\times k`$ map through the whole product and $`t=k-\mathrm{rank}(C)`$. It suffices that

```math
                    (\mathbb E_y-\mathbb E_x)4^{-t}\gt 1/2.
                    \qquad (4)
```

Indeed choose independent uniform $`\lambda,\tau`$, now including zero, in the $k$-dimensional version of (3). At every input their mean clip is exactly $`4^{-t}`$ and mean second moment one. The column update for a noninvertible map adds amplitudes of colliding indices. It still has width $`2^{O(\ell)}`$ and never increases the sum of absolute values. If every choice with the sum of the two conditional second moments at most ten had gap at most $`0.30`$, then the unit bound on the gap would give every choice an upper bound of $`0.30+0.10(\mathbb E_x A^2+\mathbb E_y A^2)`$. Averaging contradicts (4). Fix a successful choice before observation. There is no need for independent uniform image spaces in this transfer.

The control is proof that small operator bias for every split, transfer of fixed powers and even a common narrow permutation product do not settle the clipped question by themselves. Its endpoint condition is on a distribution of graphs in a changing finite group. The original condition is a single prescribed point for a product acting on a fixed real sphere. Equation (4) is sufficient, with no implication in the other direction proved here.

## Checks

[walk.py](walk.py) with `python3.13 -B` checks all 66,066 binary square matrices through order four, the 20,160 group elements in dimension four including 9,216 elements in the chart, and exact weights, moments and gaps for $`d=1,2,4,8,16,32`$. The last gap is about 0.858. [Walk.lean](Walk.lean) checks sign pairing, the layer bound after rescaling, cancellation for a span of annihilated functions and the simultaneous selection in (4). Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true`, give only `propext`, `Classical.choice` and `Quot.sound`. The probability laws, rank counting, group action, norm estimates and rounded implementation remain hand arguments.
