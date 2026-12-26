# When a common relabelling visits both promises

Put $`r=2h-1`$. The two classes are all plants (ones on an $h$-by-$h$ rectangle, zeros elsewhere) and the complements of permutation matrices on the $r$-square. Identify a negative input with its missing permutation. Both full laws are uniform. Fix **arbitrary** events $A$ of plants and $B$ of negatives, of densities $p,q$ respectively. The following estimates are uniform over those events. No computation of membership is needed.

Use two experiments. In each, choose an independent uniform core plant and core negative of the indicated smaller parameter $l$. Apply one fixed substitution to each and then the **same** independent uniform row and column relabellings to both. Keep track of full plants contained in the positive image and full negative boards containing the negative image. Denote these by $X$ and $Y$ respectively with indices when there are two. The substitutions themselves are [the two wire maps at a075c507b](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/tails.md). The new requirement is a simultaneous estimate for the **three** visits.

## Laws and claims

**One plant and two negatives.** Take $`l=\lfloor(h+1)/3\rfloor`$ and $`s=h+1-3l`$. Replace each core cell by a three-by-three constant block of copies. Add $2s$ rows and columns with all external entries one except a zero matching of the added rows to added columns. For $X$ take the selected triples and a fixed half of the added rows with the complementary matched columns, then delete one chosen clone on each shore, separately as a function of that shore's choices. Each side now has size $h$. For $Y_1,Y_2$ extend the core permutation to the triples with no shift and with a cyclic shift of one, respectively, using the same outside matching.

**Two plants and one negative.** Take $`l=\lfloor h/3\rfloor`$. Keep the core cells and use the same outside rule on $2(h-l)$ rows and columns. The negative extends exactly to $Y$. Let $t$ have the intersection law of two independent uniform $h$-sets on $r$ points conditioned on $`t\ge l`$. Before relabelling, extend each positive core to $X_1,X_2$ using two fixed choices of $h-l$ outside rows with overlap $t-l$, and the matched columns of their respective complements. Both full overlaps are $t$. The substitution does not use $t$.

The common relabelling has the following lower bounds.

```math
\begin{aligned}
\Pr[X\in A,\ Y_1,Y_2\in B]&\ge p q^2-O((\log h)^{-1/2}),\\[0pt]
\Pr[X_1,X_2\in A,\ Y\in B]&\ge p^2 q-O(h^{-1/2}).
\end{aligned}\qquad (1)
```

For either paired marginal and any event of density $z$ in its full class the probability of **both** visits to that event is at most

```math
D\left(z^2+\min\{z/r,rz^2\}+r^{-6/5}z\right) \qquad (2)
```

for an absolute constant $D$ and large $h$. This is a bound on the sampling law. In particular the event may be a subfamily on which just one edge is present or absent, arbitrarily intersected with the promise.

### Marginal estimates

For the two negatives write the missing permutations as $`(\pi,\pi\tau)`$. The first is uniform independent of the relative permutation, which is uniform on the class of $2l-1$ disjoint three-cycles and $2s$ fixed points. Use the [character calculation at (13)](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/tails.md#character-estimate-for-13) **before** applying a circuit comparison. It proves (2) for any indicator. Its external ingredient is [Larsen–Shalev, Theorem 1.1(a), 2008](https://doi.org/10.1007/s00222-008-0145-7), with the orbit growth exponent $`1/3+O(1/\log r)`$ for this class. On constants the averaging operator is one. On sign it is also one because the cycles are even permutations. On every other irreducible space its norm is $`O(1/r)`$ by the same calculation. Thus the probability for $B$ is at least $`q^2-O(1/r)`$. Ignoring sign for an upper bound would wrongly suggest asymptotic independence on the even permutations.

For paired plants, before conditioning the overlap, the operator [from the slice calculation](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/slices.md#matching-two-overlaps) has nonnegative spectrum and fixes constants. The joint probability for $A$ is at least $`p^2`$. The omitted overlaps have probability $`O(1/h)`$ by the hypergeometric mean $`h^2/r`$ and variance at most $h$. Thus the conditional probability is at least $`p^2-O(1/h)`$. Its upper bound (2) follows from (6) there and the conditioning probability at least $1/2$. These pair estimates need no circuit hardness.

## One plant and two negatives

Write $W$ for the probability of $`X\in A`$ over the core plant conditional on the relabelling. We have $`\mathbb E W=p`$. To bound its variance, draw two independent core plants with this same relabelling. On one shore, the resulting full overlap $j$ differs by at most two from three times the core overlap, since $`0\le s\le2`$ and each deletion costs at most one. In particular $`\mathbb E(j-h/2)^2=O(h)`$ by the core hypergeometric moments. Conditional on the overlap the two full sets are uniform subject to it, by relabelling. The two shores have independent such experiments.

Use the notation of [the slice identity (5)](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/slices.md#matching-two-overlaps) with ground size $r$ and subset size $h$. The transition $K_j$ to a uniform partner of overlap $j$ has all eigenvalues off the constants at most $`((r-1)\mu_j)^{-1/2}`$ in magnitude for large $h$, where $`\mu_j`$ is the overlap probability for **independent full sets**. This follows by keeping just one summand in the sum of squares in (5).

For a small fixed $`c\gt0`$, on $`|j-h/2|\le c\sqrt{h\log h}`$ we have $`\mu_j\ge h^{-3/4}`$ eventually. The central mass is $`\Theta(h^{-1/2})`$ by the central binomial estimate. The ratio to the next mass is $`(h-j)^2/(j(j+1))`$, so within that interval the sum of absolute logarithms of successive ratios from the center is $`O(c^2\log h)+o(1)`$. Choose $c$ sufficiently small. The two-sample law of $j$ puts only $`O(1/\log h)`$ mass outside the interval by the second moment. Since each transition has norm at most one, their average has norm $`O(1/\log h)`$ off constants. The same is true of the tensor product for the two shores.

Consequently $`\mathrm{Var}(W)=O(1/\log h)`$, by applying that product to the centered indicator of $A$ in the second moment. Given the relabelling the two negative visits depend only on the independent core negative. Replacing $W$ by $p$ in the joint probability costs at most $`\sqrt{\mathrm{Var}(W)}`$. The marginal lower bound for $B$ now proves the first line of (1).

## Two plants and one negative

Here the outside part of the permutation is fixed by the relabelling. Its conditional membership in $B$ need not concentrate. Instead fix the two core draws, the overlap and the chosen orientations before relabelling. Write the resulting two plant column sets as $C_1,C_2$ and the negative permutation as $`\pi_0`$. Let $`\rho,\sigma`$ be independent uniform row and column relabellings. Expose $`\rho`$ and $`J_i=\sigma C_i`$ for $i=1,2$. Both plant visits are determined. Given these data, the missing permutation $`\sigma\pi_0\rho^{-1}`$ is uniform subject to sending

```math
I_i=\rho\pi_0^{-1} C_i\ \ \text{onto}\ \ J_i,\qquad i=1,2.
```

The source and target pairs of sets are independent uniform ordered pairs of $h$-sets with the given overlap. Thus the conditional probability of $B$ is the mean of its indicator on a random permutation fiber specified by the two set images.

**Variance on the fiber.** First prescribe $`I_1\mapsto J_1`$. By [the adjoint estimate (7)](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/slices.md#conditioning-a-bijection) the conditional mean has variance at most $`1/(r-1)`$. Given this first constraint, the two component bijections on the chosen parts and their complements are independent uniform. Prescribe the image of $`I_1\cap I_2`$ within the first part, then of $`I_2\setminus I_1`$ within the complement. The new source and target subsets in each component are independent uniform of the required sizes, independently across components conditional on the first constraint. At each step average the indicator over all remaining randomness except the current component permutation. This is a function into $[0,1]$ of a uniform permutation. Applying (7) to it bounds the expected conditional variance of the new mean by $`1/(h-1)`$ and $`1/(h-2)`$ respectively, with zero for a forced subset. By total variance, the final mean has variance $`O(1/h)`$ uniformly in the overlap.

The mean itself averages to $q$. Cauchy–Schwarz bounds the error in replacing it by $q$ against the two plant indicators by $`O(h^{-1/2})`$. Average over the fixed data and apply the marginal lower bound for $A$. This completes (1).

## Checks

Run `python3 -B mix.py` in this directory. [Exact controls](mix.py) count 1,774 fibers specified by two set images through seven points and check 51,633 ordered pairs of tripled lifts on a shore through $`h=16`$. They also verify the factor two on the even subfamily for relative three-cycles on three points. The uniform variance bounds and asymptotics are hand arguments.
