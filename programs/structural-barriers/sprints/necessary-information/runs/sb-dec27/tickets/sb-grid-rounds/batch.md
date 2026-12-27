# What two lists cost for one hidden sign

Let the hidden sign be fair. A relevant read gives the sign with independent probability $3/4$ of correctness, after any known sign changes. Other observations and independent random tapes may be present. Condition first on all side information independent of the sign, including the tapes. The first batch contains $K$ relevant reads. After the first replies let $J$ denote the number in the second batch. Its entire design is fixed before the second replies. We require that at each stage the likelihood of the other observations does not depend on the sign given the history and design, and the relevant noises are fresh and independent. Thus each batch contributes the ordinary binary likelihood even when the second design is highly selective. We allow $J=0$. In the applications the sign is either a site given the other truths or the orientation of a grid given all relative truths.

Use $`L=\log_3(1/\eta)`$, $`c=\log_3(2/\sqrt3)`$ and $`D=\sqrt{(3/2)L\ln L}`$. Suppose the final Bayes risk with this information is at most $`C\eta`$ **on average**, with $C$ fixed. As $`\eta\downarrow0`$ the expected count satisfies

```math
\begin{aligned}
J=0\text{ always}\quad &\Longrightarrow\quad
\mathbb E K\ge (L-\tfrac12\log_3 L)/c-O(1),\\[0pt]
\text{at most two batches}\quad &\Longrightarrow\quad
\liminf\frac{\mathbb E(K+J)-2L}{2D}\ge 1.
\end{aligned}
\qquad (1)
```

These inequalities allow arbitrary mixtures of first counts and arbitrary dependence of the second count on other first replies. A separate upper bound on the number of reads of this particular sign is unnecessary.

## Fixed counts

Let $`S_k`$ be the sum of $k$ independent correctness signs, each positive with probability $3/4$. There are absolute constants $`a,A\gt0`$ such that

```math
a\,3^{-ck}/\sqrt{k+1}
\le\Pr(|S_k|\le1),\qquad
\Pr(S_k\le0)\le A\,3^{-ck}/\sqrt{k+1}. \qquad (2)
```

Indeed the binomial mass at $`\lfloor k/2\rfloor`$ successes has this order by the central coefficient estimate from Stirling. Successively smaller indices have mass ratios at most $1/3$. A fixed-count fair-prior test has error $`\Pr(S_k\lt0)+\Pr(S_k=0)/2`$, also of this order. In one batch the count is independent of the truth and the replies, conditional on the initial design. Apply Jensen to the convex decreasing function $`3^{-cx}/\sqrt{x+1}`$ on $`x\ge0`$ (its logarithm is convex). Thus $`c\,\mathbb E K+\frac12\log_3(1+\mathbb E K)\ge L-O(1)`$. If $`\mathbb E K\gt 2L/c`$ we are done, and otherwise this gives the first line of (1).

## Moderate deviations of the first count

For later use, when $`k=2L+O(D)`$ and $`|z-k/2|=O(D)`$, at integers $z$ of the right parity,

```math
\Pr(S_k=z)=\Theta(k^{-1/2})\exp\left\{-\frac{(z-k/2)^2}{(3/2)k}
+O\left(\frac{|z-k/2|^3}{k^2}\right)\right\}. \qquad (3)
```

This follows by Stirling at success fraction $`u=(1+z/k)/2`$. The exponent is minus $k$ times $`u\ln(4u/3)+(1-u)\ln(4(1-u))`$. Its second derivative at $3/4$ before multiplication by $-k$ is $16/3$, and the third derivative is bounded in a fixed neighborhood. The exponential upper bound without the prefactor holds for the lower tail at $`z\le k/2`$ by applying Markov to the exponential of the success count with parameter $`\ln(u/(3(1-u)))`$. In particular, for fixed $`\xi\gt0`$ and constant $C_0$,

```math
k=2L+2(1+\xi)D+O(1)
\quad\Longrightarrow\quad
\Pr(S_k\le L+C_0)\le L^{-(1+\xi)^2/2+o(1)} . \qquad (4)
```

Conversely fix $`0\lt\xi\lt1`$, set $`w=4\log_3 L`$ and $`k_*=2L+2(1-\xi)D`$. Uniformly for $`2L-10\sqrt L\lt k\lt k_*`$,

```math
\Pr(|S_k|\le L-w)\ge L^{-(1-\xi)^2/2-o(1)} . \qquad (5)
```

Sum (3) over scores in $`[L-w-\sqrt{L/\ln L},L-w]`$ of the correct parity. These are positive for large $L$ and at most $`(1-\xi)D+o(D)`$ from their mean. There are order $`\sqrt{L/\ln L}`$ of them. Using a single near-tie mass here would lose the required exponent.

## What a short second list cannot repair

After the first list the absolute likelihood score in base three is $`V=|S_K|`$. Its sign in favor of the more likely hypothesis is observable without knowing the truth. Write $`r(v)=1/(1+3^v)`$ for the error of the more likely decision. Given the full first history, let $G$ be the expected final Bayes error. Two facts hold pointwise.

1. If $`J\le V`$, then $`G=r(V)`$. Even a unanimous second batch can at most reach a tie or leave the same preferred decision. Keeping that decision wins optimally on every continuation, including ties.
2. For every $J$, $`G\ge a'3^{-V-cJ}/\sqrt{J+1}`$ for an absolute $`a'\gt0`$. The second signed sum has magnitude at most one with probability at least the first bound of (2) under either hypothesis. The final margin there is at most $`V+1`$, giving conditional error at least $`3^{-V}/6`$.

On $`V\le L-w`$ and $`J\lt L/3`$, either the first fact applies or $`V\lt J`$ and the final absolute score is less than $2L/3$. Thus $`G\ge 3^{-L+w}/2`$ for large $L$. Since $`\mathbb E G\le C\eta`$,

```math
\Pr(V\le L-w,\ J\lt L/3)=O(L^{-4}). \qquad (6)
```

There is also a stronger cost for very short first lists. On $`K=k\le1.9L`$ put $`d=L-k/2\ge L/20`$. Except on conditional probability exponentially small in $L$, $`V\le k/2+d/4`$ by Hoeffding. On this event if $`J\le 3d`$, the second fact gives

```math
G\ge a' 3^{-L+(3/4-3c)d}/\sqrt{3L+1}.
```

As $`3/4-3c\gt0`$, the risk assumption gives $`\Pr(K\le1.9L,\ J\le3(L-K/2))\le e^{-\Omega(L)}`$. The exceptional probability is unconditional, even if the design itself rarely uses this range.

## Averaging over all initial designs

For a first count $k$, charge the following amounts in the expectation of $`K+J`$.

* For $`k\le1.9L`$, charge $`k+3(L-k/2)\ge2.05L`$. The last exceptional event costs only $`o(1)`$ in the overall mean.
* For $`1.9L\lt k\lt k_*`$, charge $`k+(L/3)\Pr(|S_k|\le L-w)`$. By (6) this loses at most $`O(L^{-3})`$ in the overall mean. If $`k\le2L-10\sqrt L`$ the probability exceeds $1/2$ for large $L$, by the variance $`3k/4`$ and Chebyshev. The charge exceeds $`k_*`$. Otherwise (5) applies. Since $`(1-\xi)^2/2\lt1/2`$, the added cost divided by $D$ tends to infinity, whereas $`k_*-k=O(D)`$.
* For $`k\ge k_*`$, charge $k$.

The charges are at least $`k_*`$ throughout for sufficiently large $L$, up to the stated losses in their aggregate expectation. Let $`\xi`$ decrease to zero to obtain (1). The mechanism is the inability of a short final batch to change the first decision. A fully sequential test can continue until its likelihood target is reached.
