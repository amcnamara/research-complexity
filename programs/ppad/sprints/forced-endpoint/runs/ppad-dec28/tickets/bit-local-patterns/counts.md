# Densities and common extension sizes

Use the [good cube, base and grouped family](groups.md#bases-samples-and-quantifiers). The following tests complement the interpolation property there. The first gives a larger **fraction** of each pattern under the unweighted law. The second retains a **common size** under a fixed reweighting. Neither transfers a parity conclusion from the odd inputs alone.

## Many compatible ordinary cubes

In every group choose one candidate address independently and uniformly. Retain the Boolean cube obtained by marking or omitting each candidate. Its uniform law, averaged over the candidates, is exactly $\mu$. Put

```math
 D=\lceil \log_b(16H)\rceil,\qquad 2D\lt m.
```

For each of the two scores the expected sum of absolute coefficients of surviving terms of degree above $D$ is at most $`H b^{-D-1}`$. A term touching different addresses in a single group is killed, and otherwise a term of degree $d$ survives with probability $`b^{-d}`$. Use the expansion after fixing the base and removing bits outside the groups. Thus with probability at least $`3/4`$ over the candidates the combined discarded norm is less than $`1/2`$ by Markov. On each such cube the two degree-$D$ truncations have the right signs with strict margins simultaneously on all $`2^m`$ inputs. Integer coefficients would permit a direct count of surviving terms.

Compare each truncated score and their product with the parity sign required for acceptance. The three disagreement sets are exactly the three separate rejecting patterns because every accepting input makes both scores positive. For a polynomial of degree at most $`2D`$ the parity disagreement set has size at least

```math
 B=\sum_{j=0}^{\lfloor(m-2D-1)/2\rfloor}\binom mj .           \qquad (1)
```

This is the [Aspnes–Beigel–Furst–Rudich argument, Lemma 2.1, Theorem 2.2 and Lemma 2.3](https://cs.yale.edu/homes/aspnes/papers/stoc91voting.pdf#page=10). Otherwise some nonzero multilinear polynomial of degree at most the summation limit vanishes on that set by dimension. Multiply the proposed sign polynomial by its square. This agrees weakly with parity and strictly somewhere, impossible since the product has degree below $m$ and hence zero parity correlation. Each of the three tests uses the same retained cube. One can replace $`2D`$ by $D$ for the first two.

For $`D=o(m)`$ the fraction $`B/2^m`$ is at least $`\exp(-O(1+D^2/m))`$. For example, sum $`\lfloor\sqrt m\rfloor`$ successive terms ending at the displayed index. A central binomial probability is $`\Omega(1/\sqrt m)`$ by the variance bound and unimodality. Moving out at most $`D+\sqrt m+2`$ steps costs a product of successive ratios with log loss $`O((D+\sqrt m+2)^2/m)`$ by the binomial recurrence. Hence under $\mu$ each rejecting pattern has probability at least

```math
 \exp(-O(1+D^2/m))
 \ \ge\ \exp(-O(n^{19/40}/\ln^2 n))                        \qquad (2)
```

in the repair regime $`m=\Theta(n^{29/40})`$, $`b=\Theta(n^{11/40})`$, $`\ln H=O(n^{3/5})`$. The same estimate holds inside one common band of sizes around $`m/2`$ of half-width $`C(D+\sqrt m)`$ for a sufficiently large absolute $C$. The binomial tail outside is at most $`2e^{-2C^2(D+\sqrt m)^2/m}`$ by the fair-bit exponential moment. This density bound is stronger than just charging the maximum score against a positive mean.

These statements and [the square test](groups.md#squared-tests-of-arbitrary-coefficients) also transfer to the law drawing $`j\sim\mathrm{Bin}(m,1/2)`$ and then a uniform $j$-subset of **all** $q$ addresses by choosing the ordered groups uniformly first. For the square test average (1) there before dividing by a weight. An ordinary membership polynomial of degree $t$ restricts to group degree at most $t$ in every partition.

## A single weight for many sizes

For $`0\le j\le m`$ let $`\pi_j`$ be the grouped law conditional on $j$ marks, or the uniform $j$-subset law of the pool. Put $`B_0=b`$ in the first case and $`B_0=q/m`$ in the second. For one nonnegative function $W$ on the pool, assume $`\mathbb E_{\pi_j}W\ge1`$ throughout a consecutive interval of sizes $`I\subseteq[0,m]`$. The interval may skip either end. The coefficient norm $K$ of $W$ is charged in membership monomials. Define

```math
 d=\left\lfloor\frac{\ln(8KH^2)}{\ln B_0}\right\rfloor .
```

On all but at most $`3\lfloor d/2\rfloor`$ **internal rejecting sizes** of this interval, all three inequalities hold together,

```math
 \mathbb E_{\pi_j} WF\gt\frac12\mathbb E_{\pi_j} W,\qquad
 F\in\{f,g,fg\}.                                            \qquad (3)
```

In particular all three patterns occur on the weighted support of each such size. One may fix $W$ after seeing the entire pair and the family. The exceptional sizes can depend on $W$. We do not interchange those quantifiers.

Indeed, use the [layer truncation argument](https://github.com/amcnamara/research-complexity/blob/9a44d91305e806ec5456a282fb242d6babaf2faf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-counts/layers.md#what-any-subexponential-exception-must-do) on $`W(F-3/4)`$. A monomial of degree $t$ has average $`\binom jt/\binom qt`$ in the uniform case. In the grouped case it has average zero for a conflict or $`b^{-t}\binom jt/\binom mt`$ otherwise. Each is at most $`B_0^{-t}`$. Dropping degrees above $d$ costs less than $`1/4`$ since the coefficient norm is at most $`(7/4)KH^2`$. On the retained sizes the truncation is a polynomial of degree at most $d$ in $j$, using just the nonzero monomial types. It is strictly positive on all accepting sizes since exactness gives $`F\ge1`$ there. On a rejecting size violating (3) it is strictly negative. Each internal violation forces two distinct roots, one on either side. Sum over the three tests.

With $`I=[\lceil m/2\rceil,m]`$ and $`\ln K=O(n^{3/5})`$, only $`O(n^{3/5}/\ln n)=o(m)`$ sizes can be exceptional in the repair regime. The same proof with $`W=1`$ and the true-degree truncations on a retained ordinary cube gives all three strictly positive means on all but $`2D`$ internal rejecting sizes **of that cube**, using their degrees $`D,D,2D`$ directly and subtracting a sufficiently small positive constant from each mean polynomial before the root count.
