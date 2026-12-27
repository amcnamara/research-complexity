# Which erasures have to work?

Write $`K=\lfloor\delta N\rfloor`$ and $`h=\lfloor\eta N\rfloor`$ with fixed $`0\lt\delta,\eta\lt1`$. The circuit accepts the singleton support $E$ of a $K$-wise uniform law. Here $`p_J`$ denotes acceptance on a uniform word starred on $J$, and $`a_h`$ allows choosing up to $h$ stars **after** seeing the word. The [physical size bound](size.md) also applies to the average of $`p_J`$ over uniformly placed $h$ stars. It does not force the same bound on the minimum.

* For one prescribed mask of size $h$, a polynomial circuit with exponentially small $`p_J`$ exists for some law **exactly when** $`2\delta\lt1-\eta`$. An affine law suffices.
* Even a polynomial list of prescribed masks of size at most $h$ can all be handled by one polynomial circuit if $`\delta\lt1/2`$ and $`\eta\lt1-H_2(\delta)`$. This includes choosing the best mask in the list after seeing the word.
* For arbitrary laws and arbitrary circuit size, exponentially small $`a_h`$ is impossible if $`\delta\ge1/2`$ or if $`\delta\lt1/2`$ and

```math
\eta\ge \eta_*=\frac12-\sqrt{\delta(1-\delta)} .
\qquad (11)
```

* When $`\delta,\eta\lt 1/2`$ and $`H_2(\delta)+H_2(\eta)\lt1`$, an exponential-size formula for an affine example has exponentially small $`a_h`$. In this regime the remaining question is genuinely about representation cost. These examples do not settle the existence of a polynomial circuit for $`a_h`$.

## One spectral test for a family of masks

Take a nonempty family $`\mathcal J`$ and let $B$ be the set of binary changes supported within some $`J\in\mathcal J`$. Use addition modulo two. Let $`\lambda`$ be the largest eigenvalue of the adjacency matrix of the subgraph of the binary cube induced by $B$. Then

```math
\Pr_X[\exists J\in\mathcal J,\ R(X^J)=1]
\ \ge\ \frac{|E+B|}{2^N}
\ \ge\ 1-\frac{N-\lambda}{2(K+1)} .
\qquad (12)
```

The first inequality holds because the offerings include a whole accepted singleton. The second is the [Navon–Samorodnitsky covering argument, Proposition 1.3, Lemma 1.4 and Corollary 1.5](https://arxiv.org/pdf/math/0702425#page=3), written for a possibly nonuniform law and retaining the margin. The single subcube case is also the [Bierbrauer–Friedman bound for arrays](https://cs.uwaterloo.ca/~dstinson/papers/caw.pdf#page=22) on the projected coordinates. Here is the proof to track weights and the endpoints.

Take a nonzero nonnegative top eigenvector on $B$, extended by zero. One exists by taking absolute values of a Rayleigh maximizer. Denote the extension by $v$ and full cube adjacency by $A$. Then $`Av\ge\lambda v`$ pointwise, including outside $B$. With $`x\sim\nu`$ the row law put $`g(z)=\mathbb E_x v(z+x)`$. We have $`Ag\ge\lambda g`$. Also $g$ vanishes outside $E+B$, has positive mean, and all its nonconstant Walsh coefficients of degree at most $K$ vanish. Indeed each translation multiplies a coefficient at $S$ by the sign character of $x$ at $S$, of mean zero there. With uniform inner product and $`m=\mathbb E g`$, the eigenvalue at level $j$ is $N-2j$, by summing over one-bit flips. Thus

```math
\lambda\|g\|_2^2\le\langle g,Ag\rangle
\le (N-2(K+1))\|g\|_2^2+2(K+1)m^2 .
```

Now use $`m^2\le (|E+B|/2^N)\|g\|_2^2`$. This proves (12) directly without assuming that the support is a subspace or has equal atom weights.

For a single mask, $`\lambda=|J|`$. If $`2\delta\gt1-\eta`$, (12) gives a constant lower bound. At equality $`N-h\le 2K+2`$. Increase the mask by one position to get a bound of at least $1/(2(K+1))$ on the enlarged shadow. The enlargement is contained in two translates of the old shadow, so $`p_J\ge1/(4(K+1))`$. The same argument with the empty mask handles $`\delta\ge1/2`$.

For all masks of size at most $h$, $B$ is the ball of radius $h$. For $`0\lt h\le N/2`$ and $`2\le b\le h+1`$, take the sum of the last $b$ layer indicators in the ball, each normalized to norm one. Consecutive normalized layers $j,j+1$ have adjacency inner product $`\sqrt{(j+1)(N-j)}`$ by counting edges. This gives

```math
\lambda\ge 2(1-1/b)\sqrt{(h-b+2)(N-h)} .
```

For fixed $`\eta\lt1/2`$ take $`b=\lceil\sqrt N\rceil`$ for large $N$. The limiting bound on $`\lambda/N`$ is at least $`2\sqrt{\eta(1-\eta)}`$. Above (11) this gives positive constant mass, also for larger masks by monotonicity. At equality enlarge the budget by $`\lceil N^{3/4}\rceil`$ positions. The derivative of $`2\sqrt{u(1-u)}`$ at $`\eta_*`$ is positive, so the increase in the eigenvalue lower bound above $N-2(K+1)$ is $`\Omega(N^{3/4})`$ after the $`O(\sqrt N)`$ loss. The larger shadow has mass at least $`\Omega(N^{-1/4})`$. It lies in a union of at most $`2^{o(N)}`$ translates of the old shadow by the binomial bound, so $`a_h\ge2^{-o(N)}`$.

More generally this last translation argument gives $`a_h\ge2^{-N H_2(\eta_*-\eta)-o(N)}`$ below the threshold. For a fixed positive excess over (11), one even gets acceptance $`1-2^{-\Omega(N)}`$ by bounded differences applied to distance from $E$. Indeed a slightly smaller radius already covers constant mass. The mean distance can exceed that radius by at most $`O(\sqrt N)`$ by the lower-tail inequality, leaving a linear upper-tail deviation.

## Affine examples and their gate costs

For length $n$ and $K/n$ bounded strictly below $1/2$, take an $r$ by $n$ matrix of independent uniform binary entries. For any nonempty combination of rows the probability of weight at most $K$ is at most $`2^{-n(1-H_2(K/n))}`$. A union bound gives a matrix with every nonempty combination of weight above $K$ as soon as $`r\lt n(1-H_2(K/n))`$. This includes full row rank. Its kernel with uniform law projects uniformly through order $K$. Otherwise a proper projected subspace has a nonzero annihilating form, extending by zeros to an impossible row combination. Translation also works with shifted right sides.

Test each prescribed parity equation for **some** allowed assignment on its own positions. A binary gate circuit carries the two indicators of possible partial parities along the support. From current bits $e,o$ and allowed bits $u,v$ for zero and one, the next bits are

```math
(e\land u)\lor(o\land v),\qquad
(o\land u)\lor(e\land v).
```

Start at $(1,0)$ and require the specified final parity. This costs $O(n)$ per equation. Conjoin the tests. Every singleton in the kernel passes. On singleton positions $r$ independent equations pass with probability $`2^{-r}`$ on the uniform word.

For **one mask prescribed before the family is chosen**, put $n=N-h$ and take this kernel on the complement with the masked bits independently free. When $`2\delta\lt1-\eta`$ choose $`r=\Theta(N)`$ as above. Its tests use only unmasked positions. Thus even with that whole mask $`p_J=2^{-r}`$.

For a **list** of $M$ masks instead use $n=N$ and choose $r$ with $`h+\Omega(N)\le r\lt N(1-H_2(K/N))`$ under the stated entropy condition. For each mask the space of row combinations zero on that mask has dimension at least $r-h$, by restriction. Take $r-h$ independent such equations per mask and conjoin all their tests. When that mask is offered its designated equations still see only singletons. Acceptance for any mask on the list has probability at most $`M2^{-(r-h)}`$ by a union bound, at cost $O(MrN)$. The same tradeoff holds for subexponential lists. Yet for polynomial lists a different fixed mask of size $`O(\log N)`$ hits every support by a union bound since each support has size above $K$. With that mask every parity test passes on every word. This is the [independent parity obstruction](https://github.com/amcnamara/research-complexity/blob/e641e4d04916179b8d32497e0cf31eded25a1612/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-linear/masks.md#two-tests-for-proposed-shortcuts).

Finally choose $`NH_2(\eta)+\Omega(N)\le r\lt N(1-H_2(K/N))`$ when the two entropies sum to less than one. Use the OR over the $`2^{N-r}`$ kernel words of an AND of their $N$ rails. This exponential formula accepts exactly when some single word is offered. Thus $`a_h\le 2^{-r}\sum_{j=0}^h\binom Nj`$ is exponentially small. For a uniform mask of size $h$ alone the easier bound $`p_J\le2^{h-r}`$ holds for **every** $J$ in this last construction, even with only $`r\gt h`$. None of these affine examples requires finding an extension during the construction of the lower bounds.
