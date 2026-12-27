# Packing many parity checks into one monotone test

**SUPPORT · circuit · candidate hand result.** In the [paired experiment](exposure.md#experiment) write $`r=H+d`$, $`a(S)=\sum_{i\in S} A_i`$ over the binary field, $`\tau=a([q])`$ and $`\lg=\log_2`$. As every row has even weight, $`\tau=t+\sum_{f\in F} f`$. The paired totals on $`X,\bar X`$ always differ by $`\tau`$. For $`Z_X=X`$ they are $t$ and $`\sum_{f\in F}f`$ respectively. In general both are shifted by the **same** unknown $`a(X\setminus Z_X)`$.

There is a family of matrices with linearly long shortest relations and exponentially many positives with $`Z_X=X`$. The [proof by counting](rigidity.md) also gives the rank hypotheses below. On this family, for **every** law on those positives, a binary monotone test of size

```math
 O(P^{11/2}\sqrt{\lg P})
```

gets advantage at least one half. This includes the law with exponential lower bounds for two kinds of circuits assembling genuine expressions in [the same proof](rigidity.md). The gain comes from allowing a gate to stand for many different partial sums, and allowing the output to accept some substitutions that certify no expression at all. The parity checks here are constraints on the sum of a hypothesized $H$-set. No parity gate or complemented input is available.

## One list of checks

Set $`k=2^{g+1}-1\lt 4\lg P`$. Color every variable position $i$ by a nonzero binary vector $`y_i`$ of length $`g+1`$. Index $k$ sets by the nonzero vectors $`\lambda`$ of that length,

```math
 S_\lambda=\{i:\lambda\cdot y_i=0\}.
```

Every set of at most $g$ positions lies in some $`S_\lambda`$, because at most $g$ linear equations in $`g+1`$ unknowns have a nonzero common solution. This uses the elementary projective hyperplane covering, allowing repeated colors. Balanced color multiplicities give $`|S_\lambda|\le q(1/2-1/(2k))+k`$, since $`(k-1)/2`$ colors are perpendicular.

Suppose there is a subspace $V$ and a vector $b$ such that $`a(X)\in b+V`$ on the law. Suppose also

```math
 \tau\notin V+\mathrm{span}\{A_i:i\in S_\lambda\}
 \quad\text{for all }\lambda . \qquad (1)
```

Choose a linear functional $`f_\lambda`$ zero on the right-hand space with $`f_\lambda(\tau)=1`$. Such a functional exists by extending a basis. Write $`f`$ for the $k$-bit map with these components. Use the **hypothetical** acceptance condition

```math
 \exists R\subseteq x,\quad |R|=H,\quad f(a(R))=f(b). \qquad (2)
```

Here $x$ denotes the enabled positions. Every positive on the law passes. If $`R\subseteq\bar X`$ is a candidate, then $`D=\bar X\setminus R`$ has size $g$. Choose $`\lambda`$ with $`D\subseteq S_\lambda`$. The $`\lambda`$-component of $`f(a(R)+b)`$ equals that of $`f(\tau+a(X)+b+a(D))`$, which is one. This rules out every candidate on every paired negative on the support.

A useful sufficient case takes $`b=t`$ and $`V=\mathrm{span}(A_i:i\in W)`$ for a fixed $W$ containing every $`X\setminus Z_X`$. There is no need to specify which positions of $W$ are used on a given positive. It suffices that on each $`S_\lambda\cup W`$ the columns together with $`F,t`$ are independent. Even a prescribed set of $`\lfloor q/(8k)\rfloor`$ arbitrary exceptions is permitted in the [matrix existence proof](rigidity.md#one-matrix-for-both-results). More generally the same argument works if the projected totals $`f(a(X))`$ concentrate on a set of values separated from all projected negative totals after $g$ deletions.

## Price of the shared computation

Fix an order $`i_1,\ldots,i_q`$. At prefix length $j$ keep a bit $`B(j,u,c)`$ per allowed running count $u$ and each binary $k$-vector $c$. Only $`B(0,0,0)`$ starts true. Omitted states mean zero. Compute

```math
 B(j,u,c)=B(j-1,u,c)\ \vee
 \big(x_{i_j}\wedge B(j-1,u-1,c+f(A_{i_j}))\big).
```

All additions here are in the **wiring indices**. The induction invariant is existence of a subset of that prefix with size $u$, projected sum $c$ and all its previous counts allowed. This proves soundness even with discarded states. Read $`B(q,H,f(b))`$. With at most $w$ counts at each prefix the entire computation uses at most $`2qw2^k`$ binary gates. Fan-out into several transitions is free. With a list of accepted final values, add at most $`2^k-1`$ ORs.

Allow counts within $`B_0=\lceil\sqrt{q\ln(8q)}\rceil`$ of $`jH/q`$. Under a uniform permutation any fixed $H$-set stays in the band with probability at least $`1-2q\exp(-2B_0^2/q)\gt1/2`$, by the [sampling without replacement bound of Hoeffding, Sections 2 and 6](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf#page=16) at every nonempty prefix and a union bound. Averaging picks one permutation good for at least half the law. Thus $`w\le 2B_0+1`$ proves the announced price since $`2^k\le P^4`$. This is $`\sigma=11/2+\epsilon,\eta=0`$ for any fixed $`0\lt\epsilon\lt1/2`$. Using every count instead gives exact support separation for $`O(P^6)`$ gates. One must retain the band or give some other saving to get the strict exponent by this estimate.

**Sample access.** In the full-expression case one can insist on just the union of $`s=4q`$ independent sampled witnesses. A fresh $X$ is contained there with probability at least $`1-q/(s+1)\ge3/4`$ by the marginal estimate in [the layer test](readout.md#a-computable-sufficient-condition). Hardwire unexposed bits low. Averaging over samples and order still gives at least half advantage, using the explicit permutation bound. Even $`s=\lceil(q+1)/(\xi\lg P)\rceil`$ suffices for advantage $`P^{-\xi}/2`$ with a good choice of samples and order by [exposure (1)](exposure.md#exposure-upper-bound-for-all-laws), for any fixed $`0\lt\xi\lt1/4`$. Choose $`\epsilon\lt1/2-2\xi`$. This uses only the union of the sampled coordinates and fits the strict eighth-power test price. It does not require that any sampled expression have substantial probability.

## Several lists for variable negative totals

A second result gives a fixed polynomial for more general totals. For $`\delta`$ in the ambient space let $`\ell(\delta)`$ be the least size of a variable subset with sum $`\delta`$, infinite if none exists. Fix a proposed total $b$. Write $`m_0=\lfloor q(1/2-1/(4k))\rfloor`$. Assume

* every nonempty variable relation has size greater than $`q/100`$, and
* a uniform $`m_0`$-subset of variable positions is dependent with probability at most $`1/(100k)`$.

Then there is a monotone circuit accepting **every** $H$-set with total $b$ and rejecting every $`(H+g)`$-set $Y$ with $`\ell(a(Y)+b)\gt g`$. Its total binary cost is $`O(P^{11})`$. On the paired law this gives at least

```math
 \Pr[a(X)=b]-\Pr[\ell(\tau+a(X)+b)\le g] \qquad (3)
```

in advantage. One may instead band the counts as above, losing a factor of at most two in the first term only. This is useful for an atom of the total distribution when the paired distribution avoids its small neighborhood. Every short representation anywhere is counted in that neighborhood, even one unavailable inside $Y$.

### Probability a fixed discrepancy survives the sampling

Take independent uniform nonzero colors. For a fixed $`\lambda`$ the mean size of $`S_\lambda`$ is $`q(1/2-1/(2k))`$. Its probability of exceeding $`q(1/2-3/(8k))`$ is at most $`16k^2/q`$ by variance at most $`q/4`$. Condition on any allowed size. The set is uniform of that size. Generate it as a random subset of a uniform $`m_0`$-set $M$. If $M$ is independent the representation of $`\delta`$ there, when present, is unique. If of size greater than $`q/200`$, the chance it survives into $`S_\lambda`$ is at most

```math
 \left(\frac{|S_\lambda|}{m_0}\right)^{q/200}
 \le \exp(-q/(3200k))
```

for large $P$, by the gap between the two sizes. Hence with probability at least $`1-1/100-o(1)`$ simultaneously for every $`\lambda`$, any representation of this fixed $`\delta`$ inside $`S_\lambda`$ must be short, of size at most $`q/200`$. The coupling with $M$ is just for the separate marginal estimates. A union bound suffices.

There is at most one such short representation globally by the minimum relation length. If $`\ell(\delta)\gt g`$ and the short representation exists, the first $`g+1`$ colors on it are linearly independent with probability at least

```math
 \prod_{j=1}^{g+1}(1-2^{-j})\ge \tfrac12\cdot\tfrac34\cdot
 (1-\textstyle\sum_{j\ge3}2^{-j})\gt1/4 .
```

This lower bound already holds with zeros allowed in the draws, and excluding zeros only increases it. In that event no $`S_\lambda`$ contains this representation. If it does not exist the event required here is automatic. Subtracting the previous failure probability leaves probability at least $`1/5`$ that $`\delta`$ is outside **every** indicated span.

### Simultaneous exclusion

For each $`\lambda`$ choose independently a uniform functional annihilating the span on $`S_\lambda`$, allowing the zero functional. Conditional on the preceding success, every evaluation at $`\delta`$ is fair by pairing with a functional taking value one there. Thus the chance of all ones is at least $`2^{-k}/5`$. In that event the test (2) excludes every $Y$ with $`a(Y)+b=\delta`$ by the same deletion argument, irrespective of which $g$ of its positions one tries. Use

```math
 J=\lceil 5(r+1)2^k\rceil
```

independent full lists. The probability any of the at most $`2^r`$ qualifying discrepancies escapes all lists is at most $`2^r e^{-(r+1)}\lt1`$. Fix successful lists, take the AND of their tests, and charge $`2Jq(H+1)2^k+J-1`$ gates using all counts. This is the asserted fixed polynomial. All networks can use the same order if banding. The AND allows different subsets in the different runs. Its soundness follows from one list **excluding every deletion** for the given total.

The restriction in (3) is material. For a diffuse law no fixed $b$ needs to have noticeable mass. Also replacing the total condition by guessing arbitrary subsets of $X$ summing to $t$ loses the size restriction on $D$. The cover only protects against $g$ omissions. Neither result supplies a test for every matrix and law.
