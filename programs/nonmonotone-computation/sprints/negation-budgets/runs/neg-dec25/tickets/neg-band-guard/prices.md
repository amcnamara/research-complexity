# A dense family and sharp costs for branch access

Use $`n=2a`$, $`b=a+d`$, $`1\le d\le n/4`$. Count sites as in [the two-branch model](core.md), including raw inputs, adaptivity and arbitrary positive postprocessing. The upper bounds for the family below also include gate costs. Each lower bound allows a common distribution of constructions with pointwise success $`1-\epsilon\gt 1/2`$ and a cap on every draw. Put $`\alpha=1-2\epsilon`$.

## One guard requiring both directions

Fix a coordinate $z$ and $`1\le t\le\lceil d/2\rceil`$. Take

```math
G_t(x)=[|x|\ge b-t+1]\ \lor (x_z\land [|x|\ge a+t]). \qquad (11)
```

When $`2t\le d`$, every weight $`a+t`$ set containing $z$ is a minimal one, and every weight $`b-t`$ set avoiding $z$ is a maximal zero. Thus both boundaries have exponential size on the tested band. When the two cutoffs coincide the same counts are lower bounds. All cases have a quadratic positive guard. On the band (11) disagrees with the projection $`H(x)=x_z`$ on exactly the first $t$ layers with $z$ present and the last $t$ layers with $z$ absent. Each disagreement height is $t$.

By [the height transformation](height.md), **every** compatible source has a positive simulator of size

```math
O\left((s+n^2+1)\sum_{j=0}^t{n\choose j}\right).
```

Indeed after clipping, the resulting increasing target $J$ can use the two positive projections $`J(x\setminus\{z\})\lor(x_z\land J(x\cup\{z\}))`$, where the first projection uses the repaired upper branch and the second the repaired lower branch. On each projection the only complemented input is constant. Even if all processing is charged, this gives a polynomial for fixed $t$ with no loss in the exponent for growing $d$. One can change $G_t$ by **any** positive computation on the outer strips that preserves agreement with $H$ on the nonempty interior. The upper bound survives. The lower bounds below use the exact guard (11).

For the exact family one can even use insertion and deletion radii $t$ measured from $x$, without an extra change at $z$. In the notation of (10), use $D,E$ of depth $t$ with the endpoint conventions. Also use $`E'`$ of depth $`t-1`$ starting at $`x\cup\{z\}`$, treating $z$ as already inserted. Use the upper endpoint override at its root as well, including when $`t=1`$. The answer on the band is

```math
A(x)\ \lor\ \big(B(x)\land(E(x)\lor(E'\land D(x)))\big).
```

A false low input fails $B$. At a false high input $E$ fails, and either $z$ is present so $`E'`$ fails, or $z$ is absent so $D$ fails. At a true low input $D$ passes. If $z$ is present then $E$ passes. Otherwise inserting $z$ leaves at most $`t-1`$ further genuine insertions until the guard is high, and $`E'`$ passes. True high inputs pass $A$. This uses $`O(\sum_{j=0}^t\binom n j)`$ sites all of which are one-sided masks.

## The lower bounds

Write $Q$ for a cap on sites. For **deletion only**, allow arbitrary subsets of the original word chosen using earlier answers. Fix a word $Y$ of weight $b$ containing $z$. Vary $X$ over all its $a$-subsets containing $z$. Use the two targets of [equation (3)](core.md#why-missing-the-condition-defeats-all-postprocessing). An $A$ drop is impossible. At a $B$ drop the upper query must be low and contain $X$, so has at most $`a+t-1`$ elements. Its value at the upper run for a fixed site and seed is independent of $X$. It covers at most $`\binom{a+t-2}{a-1}`$ choices. Thus

```math
Q\ge \alpha\frac{\binom{b-1}{a-1}}{\binom{a+t-2}{a-1}}. \qquad (12)
```

For **insertion only**, fix $X$ of weight $a$ omitting $z$. Vary the weight $b$ supersets $Y$ omitting $z$. Only an $A$ drop is possible. The lower query inside $Y$ must add at least $`d-t+1`$ elements of $`Y\setminus X`$, giving

```math
Q\ge \alpha\frac{\binom{n-a-1}{d}}{\binom{n-a-1-(d-t+1)}{t-1}}. \qquad (13)
```

The displayed ratios are each at least $`((a-1)/d)^{d-t+1}`$ by sampling without replacement. They concern one-sided **query directions**, even with no bound on the number of bits changed per call. Conversely $`d-t+1`$ rounds of deletion alone, or insertion alone, suffice with $`O(\sum_{j\le d-t+1}\binom n j)`$ sites. For deletion every path of genuine deletions from a high negative reaches a low input by then, since the minimum high weight is $`a+t`$. For insertion the latest possible high cutoff is $`b-t+1`$. Use the corresponding half of (10), with the identity branches.

For **arbitrary positive calls**, including ones making both changes, fix $z$ present. Use a uniform incident pair at weights $a$ and $`a+2t-1`$, inside the band. A first $A$ drop requires the lower query to fit inside the upper word and name at least $t$ of the $`2t-1`$ extras. For a first $B$ drop, the upper query must be low and contain the lower word. It must omit at least $t$ of the extras, since it must retain $z$. Conditioning on the lower endpoint for the first case, and on the upper endpoint for the second, the respective universes for the extras have sizes $`n-a`$ and $`a+2t-2`$. Each event has probability at most $`((2t-1)/a)^t`$ for a fixed seed and site. This is the ordered-branch count of [SIGN, equation (2)](https://github.com/amcnamara/research-complexity/blob/77c773cf3b3473c8a9b6161e58d933cd1cc54521/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-pairs/calls.md#a-universal-lift-of-a-weight-switch-would-be-expensive) on a subinterval. Consequently

```math
Q\ \ge\ \frac{\alpha}{2}\left(\frac{a}{2t-1}\right)^t . \qquad (14)
```

In all three counts a first drop is required with probability at least $`\alpha`$ for each pair, by the common seed and the two pointwise guarantees. The union bounds require no disjointness.

At the requested $`d+1=\lfloor\log_2\log_2\log_2 n\rfloor`$ and fixed $`\alpha\gt0`$, the minimum costs are therefore

| Query directions | Sites for (11) |
|---|---|
| Either direction alone | $`n^{d-t+1+o(1)}`$ |
| Both available, even allowing arbitrary maps | $`n^{t+o(1)}`$ |

Here the errors in the exponents are additive since $`d\log(2d)=o(\log n)`$. The choice $`t=1`$ separates linear from superpolynomially many sites. In the entire stated range $`d\le n/4`$, polynomially many mixed sites suffice for (11) exactly when $t$ stays bounded. For unbounded $t$ take a subsequence tending to infinity, splitting at $`t=\sqrt n`$ in (14). This is a sharp worst-case obstruction for extending bounded-height transfer to arbitrary growing heights by universal substitution, even relative to a single projection. For arbitrary target-specific redesign the lower bounds give no such conclusion.

## Worst guard with unrestricted postprocessing

For any positive $G$, take $`p=q=\lceil d/2\rceil`$ in [the crossing criterion (6)](interval.md#bounded-changes-including-adaptive-calls). Along any increasing path from the lower to the upper endpoint, the first high word either occurs within $p$ steps or its low predecessor is within $q$ deletions of the end. So these radii always suffice. With $`h=\lceil d/2\rceil`$, the worst minimum site count over all positive guards, even restricting them to quadratic size, lies between

```math
\frac{\alpha}{2}\left(\frac{a}{2h-1}\right)^h
\quad\text{and}\quad 2\sum_{j=0}^h\binom n j.
```

The lower example is (11) at $`t=h`$. This gives log cost $`h\log_2(n/h)+O(h)`$ at fixed advantage. For general guards the upper count charges only the queries. Its postprocessing in (5) can be exponential. For the matching lower example the upper count is attained up to the stated factors with polynomial **additional cost per site** by the actual gate construction.
