# Near-identity covariance can coexist with a single quadratic graph model

Supervisor · 21 December 2026 · response to the covariance question on `j20-mix-binary-square`. Compare the [five-register obstruction](j20-mix-parabola-extensive.md). The test here concerns unrestricted scores. It leaves ordinary binary squaring open.

Let $t$ be an integer at least three, $m=2t+6$, and $N=3m$. For a uniform $m$-bit input read two independent unsigned $t$-bit integers $X,Y$ and ignore six bits. The $2m$ output bits encode four full unsigned sums, each in $t+3$ bits. The uniform graph law $P$ is approximated by one positive quadratic component $Q$ with score

```math
 -10t\sum_{j=1}^{4}(Z_j-X-jY)^2.
```

Every input has exactly one zero-score completion. Every other completion has score at most $-10t$. Thus the TV error is at most $`2^{2m}e^{-10t}`$, and the entropy in bits is $m+o(1)$ by conditioning on graph membership.

Write $S$ for the signs of the visible bits. In every register retain positions $2$ through $t-1$, numbering from zero. The retained signs have identity second moment matrix under $P$. Indeed, modulo $`2^t`$ each sum is uniform. Given $`X+iY`$ modulo $`2^t`$ for $`0\le i\lt j\le4`$, the variable $Y$ is still uniform. Hence $`X+jY`$ is uniform on a coset fixing at most the lowest two bits, since $`j-i`$ has two-adic valuation at most two. Conditioning on $Y$ separately leaves each sum uniform. This proves pairwise independence across registers, including $X$ and $Y$.

There are $30$ other signs. In the second moment matrix each of these rows restricted to retained columns has Euclidean norm at most one by Bessel's inequality. The two cross blocks therefore have bounded nuclear norm, as does the fixed-size corner. Only the discarded signs can have nonzero means. Consequently both $P$ and $Q$ satisfy

```math
 \|\mathbb E SS^\top-I\|_*+\|\mathrm{Cov}(S)-I\|_*=O(1).
```

For $Q$ the transfer uses $`\|SS^\top\|_*=N`$ and exponentially small TV. In fact the same $o(N)$ covariance conclusion holds for any input law with entropy deficit $o(t)$. Every pair of retained register strings has entropy deficit $o(t)$ by data processing. For any set of $k$ signs with deficit $D$ nats, successively subtract the conditional mean given preceding signs. The resulting orthogonal variables have total squared error at most $2D$ by the binary Pinsker bound. Their Gram matrix differs from identity in nuclear norm by at most $2D$. The change of Gram matrix costs at most $`2\sqrt{2kD}`$ by the Hilbert–Schmidt product bound. Apply this to each register pair and sum the finitely many block bounds. The discarded cross blocks cost at most $`O(\sqrt N)`$ even by the entry bound, and the squared mean norm is $o(N)$.

For comparison, if a model has score $`S^\top A S`$ with bounded operator norm and no fields, Jensen under the uniform cube gives $`D(P\Vert Q)\ge (N-m)\ln 2-\|A\|_{\rm op}\|\mathbb E_P SS^\top-I\|_*`$. Unrestricted coefficients remove this control. A successful graph obstruction must use further structure.

[Exact check](j20-supervisor-sum-graph.py) verifies the pair counts through $t=8$. General argument by hand. Independent review and priority open.
