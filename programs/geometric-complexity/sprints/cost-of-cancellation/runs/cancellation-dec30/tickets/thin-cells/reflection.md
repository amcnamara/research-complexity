# Counting separated integer probes with real comparison rows

BITS · [Signed work](../../../../../../OBLIGATIONS.md) · Author argument

A branch may be arbitrarily thin, and a nonzero slack can be smaller than every prescribed threshold. The useful measurement is the **largest normalized simplex volume of the integer probes still on that branch**. An unusually small slack either lowers their affine dimension or spends some of that volume. This gives an alternative to the [earlier lattice slicing proof](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/grid.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`.

## Statement

Take a nonempty finite set $X$ of integral points in $`[-R,R]^d`$, with integral $`R,d\ge1`$. A deterministic acyclic circuit uses signed real affine gates and $G$ physical binary maxima, counted once each. Biases, depth, fan-out, raw inputs at late gates and all reconvergence are free. Require absolute error at most $`\epsilon`$ at all centers and all **ordered** reflections $`2p-q`$ for distinct $`p,q\in X`$. For each ordered pair suppose some requested scalar coordinate of the target $f$ satisfies

```math
f(q)+f(2p-q)-2f(p)>4\epsilon . \qquad (1)
```

It suffices that the circuit sees a fixed affine chart of these inputs. Require integrality and the tested box in the actual input space if the promise there is only on a grid. The inequality survives any affine correction and any midpoint-convex addition on the displayed triples. Define

```math
U=(d+1)R,\qquad L=\lceil\log_2((d+1)U)\rceil,\qquad
A(N,d)=\sum_{j=0}^{\min(N,d)}\binom Nj .
```

Then

```math
|X|\le 2^G\binom{G+2d+1}{2d+1} A(GL,d). \qquad (2)
```

In particular for $`d=O(n^2)`$ and $`R=n^{O(1)}`$ the log base two of the right side is at most $`G+O(n^2\log\log(4n))`$ if $`G=O(n^2\log n)`$. Use the ordinary binomial upper bounds with the summation cap increased to a constant times $`n^2`$, or $`2^N`$ for small $N$. There is no precision bound on arithmetic inside the circuit.

## One branch

Fix a left or right choice at each maximum in topological order, retaining equality. Substitute the selected input. The $G$ inequalities for these choices are affine slacks $`b_i\ge0`$ in the original variables. On their intersection the outputs are affine, including ties. There are at most $`2^G`$ choices and they cover the probes. For any two distinct centers $`p,q`$ in one such branch, **some** row must have $`b_i(q)\gt 2b_i(p)`$. Otherwise the reflected point is also in the branch, on which the three circuit values have zero second difference. This contradicts (1) even after all three errors. No conclusion about correctness between probes is needed.

## Volume that survives a rank drop

For a nonempty subset $Y$ of the branch centers form the integer rows $`\widehat p=(1,p)`$, of joint rank $r$. For each basis of $r$ such rows take the positive gcd of its maximal minors, ignoring zero minors. Write $`V(Y)`$ for the largest such gcd. Then

```math
1\le V(Y)\le r!R^r\le U^{d+1}.
```

It is monotone under inclusion **even at different ranks**. Extend any basis of the smaller set with rows of the larger. Every maximal minor of this extension is divisible by the old gcd by expansion along the old rows. Using just the largest absolute minor would lose this property. For example $`(1,0,0),(1,M,1)`$ have a minor $M$, while adding $`(1,M-1,1)`$ gives determinant one.

For any affine slack $`b\ge0`$ on $Y$ with maximum $`M\gt 0`$, let $Z$ consist of the points with $`b\le 2^{-L}M`$. If $Z$ is nonempty and still has rank $r$, then

```math
V(Z)\le r\,2^{-L}V(Y)\le V(Y)/U. \qquad (3)
```

Indeed take a maximizing basis in $Z$ and expand a row attaining $M$ in it with coefficients $`\lambda_j`$. Replacing basis row $j$ by the maximizing row multiplies **every** maximal minor by $`\lambda_j`$. If this coefficient is nonzero the new gcd is $`|\lambda_j|V(Z)`$, since all minors are scaled together and the vector of minors divided by its gcd is primitive. Equivalently apply a Bézout combination for that primitive vector. Thus $`|\lambda_j|V(Z)\le V(Y)`$, also for a zero coefficient. The slack is linear on augmented rows, so $`M\le 2^{-L}M\sum_j|\lambda_j|`$. This proves (3).

## Paying for very small slacks only once

Process rows in a fixed order on the current nonempty subset $Y$. If the current row vanishes throughout, advance. Otherwise split into $Z$ as above and its complement, ignoring empty children. On $Z$ retry the **same** row, recomputing its maximum on the smaller set. On the complement advance. Each retry drops rank or divides $V$ by at least $U$. Rank can drop at most $d$ times. Monotonicity and the initial bound buy at most $`d+1`$ other retries along the entire path. The counts of retries before advancing each of the $G$ rows determine the path, so there are at most $`\binom{G+2d+1}{2d+1}`$ nonempty final sets, including the case $`G=0`$. This counting argument does not enumerate the circuit or construct the sets.

In each final set, each row is identically zero there or lies throughout in $`(2^{-L}M,M]`$ for **one** value $M$ fixed at its advance. Split the latter interval into $L$ dyadic bins open at the lower endpoint. The simultaneous bin vectors number at most $`A(GL,d)`$. Indeed the at most $`GL`$ threshold hyperplanes may each be moved slightly upward to replace a weak upper comparison by a strict one on this finite set, preserving its outcomes. Drop constant tests. The number of open regions of $N$ hyperplanes in dimension $d$ satisfies the usual deletion recurrence with increment at most the number of regions on the new hyperplane in dimension $`d-1`$, giving $`A(N,d)`$. This needs no general position. Two points with the same bins would have all slack ratios at most two in both directions, including simultaneous zeros. The one-branch test forbids this. Summing proves (2).

## Single split at quadratic radius

Take $`n=t+m`$, $`t\ge1`$, $`m\ge2`$. Use the [ordered prefixes](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. For selector bits $`y_i`$ and payload bits $`x_j`$ put $`u=\sum_i y_i`$, $`a=\sum_j x_j`$, $`P=m^2+1`$. Price the singles and unordered products by expanding

```math
3\left[a^2-\sum_{ij}(2r_{ij}-1)y_i x_j+P(2u-u^2)\right],
```

where each row of ranks permutes $`1,\ldots,m`$. A center has value $`3P`$. Other than one selector the value is at most $`3m^2`$. For one selector a subset of size $a$ has odd sum at least $`a^2`$, with equality precisely on prefixes, including the empty set. For any two distinct centers $`p,q`$ choose a prefix for $p$ that fails for $q$ on a changed row. Its odd sum at $q$ is at least $`a^2+2`$. The same word at $`2p-q`$ scores at least $`3P+6`$. Therefore (1) holds at unit error. All probes fit in radius $`6(m^2+1)`$ since $`2(2m-1)-1\le2(m^2+1)`$. One can take just the $`tm`$ rank coordinates for (2), with $`R=m`$ and a fixed affine chart into prices.

This gives the historical leading constant $`1/4`$ for the balanced split on a much smaller box. For $b$ independently priced copies multiply the center counts, use $`d=btm`$, and keep the same physical radius. On unchanged copies the reflection has the center value, and on any copy it has at least that value by convexity. Thus a tuple or one scalar sum works, even after convex additions. The same asymptotic constant per copy follows here for $`b\le n^{O(1)}`$. The earlier larger-box proof has a separate uniform guarantee for unrestricted $b$. Separate executions of one circuit on different inputs do not count as simultaneous output.

The reflection test is motivated by integer-hull vertex counting. Here a center need not be a vertex of a branch or its integer hull. The determinant estimate uses the bounded **input** coordinates even when the rows have no finite binary encoding. The argument gives a necessary physical work bound, with no implication from a small arbitrary lift to a comparably small signed circuit.

**Precedent.** [Cook, Hartmann, Kannan and McDiarmid, Theorem 2.1, pp. 29–31](https://www.math.uwaterloo.ca/~bico/papers/ippoints.pdf#page=3) (Combinatorica 12, 1992) already use dyadic reflecting sets for integer-hull vertices, with the maximum binary encoding length per inequality in the bound. Neither reflection nor the dyadic division is claimed here. Their estimate has dimension-dependent powers that would cost order $d\log d$ or more in the logarithm in our regime. The part to compare for priority is the volume charge for arbitrary real rows and its use to retain the leading term in growing dimension. Priority is open.
