# A low-rank certificate can fail to enforce parity support

MIX · i20-mix-zeros · Companion to [the exact-decomposition reduction](i20-mix-zeros.md#disjoint-repetition-forces-an-exact-decomposition-test). This separates two choices of certificate on the **same** graph. It is not a counterexample to graph-level sufficiency.

## Claim

Let the target at each vertex be uniform on triples $`(x,y,z)`$ of signs with $`xyz=1`$. Take a clique on $m$ blocks. There is a unit Gram $`G_m`$ of rank two such that the standard Gaussian construction with this fixed matrix, applied to smoothings proportional to $`\exp(t xyz)`$, is exponentially expensive on sufficiently many disjoint copies of the clique at any fixed global TV tolerance below one. We even allow arbitrary reweighting of atoms and enlarge the field family below. Yet the normalized Gram log determinant vanishes as $`m\to\infty`$. The all-ones certificate on the same clique gives subexponential exact representations by [discrete reports](i20-mix-zeros.md#three-sufficient-conditions).

Specifically put $`r_i=(x_i+y_i z_i)/2`$. In the Gaussian shift for the smoothed interaction the vector passed to the Gram frame is $`2\sqrt t\,r`$. The own term in the log score is $`t\sum_i (2r_i^2-1)`$. Completing the Gaussian square gives conditional scores of the form

```math
 -2t\, r^\mathsf T(G_m-I)r+h^\mathsf T r+\mathrm{constant} . \qquad (1)
```

Allow every $`t\ge0`$, every $`h\in\mathbb R^m`$ even outside the field's attainable range, and the full closure. These are permitted proper-subset interactions. No additional internal fields are assumed in this obstruction. Use the direct sum certificate on disjoint copies and even let the parameters in (1) differ by copy. Thus every component factors over copies.

## A planar choice with no affine ties

Choose unit vectors of angles $`\theta_i`$ so that the heights $`a(x)=x^\mathsf T G_m x`$ on $`\{-1,1\}^m`$ are not affine on any affinely dependent subset of vertices. We verify this is possible.

For a minimal affine dependency among distinct vertices write $`\sum_s c_s=0`$, $`\sum_s c_s x_s=0`$ with all coefficients nonzero. The matrix $`D=\sum_s c_s x_s x_s^\mathsf T`$ has zero diagonal and is nonzero. Indeed if it vanished then the row space of the matrix with columns $`(1,x_s)`$ would be totally isotropic for the nondegenerate bilinear form with diagonal $`c_s`$. For $k$ columns the row space has dimension $`k-1`$ by minimality, while a subspace contained in its orthogonal complement has dimension at most $`k/2`$. Here $`k\ge3`$.

Consequently $`\sum_s c_s a(x_s)=\mathrm{tr}(G_m D)`$ is a nonzero trigonometric polynomial in the angles. The functions $`\cos(\theta_i-\theta_j)`$ for distinct unordered pairs have disjoint nonzero Fourier frequencies. There are finitely many dependencies up to scaling on minimal subsets. One can avoid the union of their zero sets, for instance by taking the product of their nonzero Laurent polynomials and using uniqueness of Fourier coefficients. Rational unit vectors can also be chosen by density on the circle. In particular any set on which the heights agree with an affine function has size at most $`m+1`$.

## Support forces few words

Consider a law in the closure of (1) with **zero** mass on tuples containing any invalid triple. Pass to a subsequence along which either $t$ is bounded or $`t\to\infty`$.

If $t$ is bounded, each $`|h_i|`$ must tend to infinity. Otherwise, fixing all other triples, the conditional probability of $`r_i=0`$ has a uniform positive lower bound along a further subsequence, by the bounded score differences at that vertex. Taking field signs fixed along a subsequence, every $`x_i`$ on valid words is then deterministic.

If $`t\to\infty`$, take the set of first-sign configurations $x$ appearing in positive-probability valid words of the limit. On these words $`r=x`$, and $`x^\mathsf T I x=m`$ is constant. The values of the score differ by bounded amounts along the approximating sequence, since the probability ratios converge to finite positive numbers. A minimal affine dependence among these $x$ would give a bounded sum of scores with coefficients $`c_s`$, whereas that sum is $`-2t\sum_s c_s a(x_s)`$ with nonzero coefficient of $t$. Thus the set is affinely independent and has size at most $`m+1`$.

In both regimes at most $`(m+1)2^m`$ valid words can occur, since given $x$ the second signs determine all third signs. In particular the entropy is at most $`\log(m+1)+m\log2`$. No small per-site leakage was substituted for exact absence of invalid words.

## Why fixed global TV detects this obstruction

In an exact mixture for the uniform parity target every positive-weight law is supported on valid words, so the information in its label is at least

```math
 m\log 2-\log(m+1).
```

The [disjoint repetition converse](i20-mix-zeros.md#disjoint-repetition-forces-an-exact-decomposition-test) applies to this compact family as it only needs product structure over copies and continuity for a fixed finite alphabet. For each $m$ take sufficiently many copies that even at TV tolerance $`1-1/m`$ the log count per vertex is at least $`\log 2-\log(m+1)/m-1/m`$. Every fixed tolerance below one is eventually stronger. On this sequence the normalized determinant logarithm for the chosen certificate is at most $`2\log(1+m/2)/m`$ by rank, trace and concavity.

The obstruction applies even if the individual matrices are rational. Their denominators need not obey the height-sensitive condition of the parent. A successful universal transfer would need to find suitable certificates, vary the form of the representation, or prove a graph-level property such as the parent's exact entropy test. The example by itself does not show that any graph fails that test.

## Finite check

Run `python3.13 -B metrics/information-dec20/i20-mix-zeros-field.py`. The [exact check](i20-mix-zeros-field.py) parametrizes four rational unit vectors by $`(1-t^2,2t)/(1+t^2)`$ for $`t=0,2,7,29`$. Appending the height column increases affine design rank on every one of the 8,008 six-vertex subsets. This verifies the needed cardinality bound for this instance. It does not check every smaller circuit or the limiting argument. The asymptotic proof is handwritten. Lean coverage of the parent is unchanged. No priority or class change.
