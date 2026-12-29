# Degree left after one list is fixed

On the [mixed rows](axes.md) put $`N=n-1`$. Fix either of the two lists. Consider just settings with $`\lceil N/3\rceil\le |Y|\le\lfloor 2N/3\rfloor`$, where $Y$ is the set of blue nonzero sources. Let $e$ be the largest, over those settings, of the **minimum real degree** of the resulting Boolean function of the other list on its one legal layer. A different polynomial is permitted in every setting.

For $`N\ge24`$, global real degree $d$ must satisfy

```math
n\lt 6(4e\,8^e+1)d+4. \qquad (1)
```

Consequently a sublinear completion would leave degree $`\Omega(\log(n/d))`$ on some conditional layer in **each** direction. This applies even if the chosen global representative has very high formal degree in the variable list before restriction. The result concerns intrinsic degree on legal inputs.

## Bounding a determining set on one layer

Assume $`1\le e\le N/24`$. The variable pool has size $`M\in\{N,N+1\}`$, and the two margins are each at least $`N/3`$. Call a swap active if it changes the function on some row. An active swap changes the function under uniform sampling on this layer with probability at least $`8^{-e}`$. Indeed, the difference from the transposed copy is a nonzero polynomial of degree at most $e$. For any nonconstant polynomial on the layer take a swap changing the polynomial somewhere, and compare the two restrictions to the patterns $10$ and $01$. Their difference is nonzero on the smaller layer and has degree at most one less, by inspection of monomials. Wherever that difference is nonzero, at least one pattern gives a nonzero original value. Each pattern of a uniform point has probability at least $`1/8`$, since during at most $e$ steps the two remaining margins are at least $`N/3-e\ge M/4`$, so the current fraction of ones lies in $`[1/4,3/4]`$. Induct down to a nonzero constant. Applying this argument to the original swap difference proves the probability assertion.

Take a maximal disjoint collection of active swaps. From a uniform starting point apply each independently with probability one half. Conditional on the starting point, the function on the independent signs has degree at most $e$. For this zero-one function $g$ the sum of probabilities of change under individual sign flips is at most $`4e\,\mathop{\rm Var}(g)\le e`$. To see this, expand in products of independent signs. The squared norm of a flip difference is four times the sum of squared coefficients on monomials containing that sign. Each nonconstant term is counted at most $e$ times. The squared difference equals the indicator of change.

Averaging over the starting point restores the uniform layer, so there are at most $`e\,8^e`$ disjoint active swaps. Their endpoints determine the output. All swaps off those endpoints are inactive and generate every permutation of the remaining positions. Thus $`r=2e\,8^e`$ positions suffice. For $`e=0`$ take $`r=0`$. This is the Boolean second-moment variant of the matching argument in [the integer grid analysis, revision 03d25d083](https://github.com/amcnamara/research-complexity/blob/03d25d0838cdcc9e7f28333d13a195fb0ea7c096/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-grid/degree.md).

## Using the narrower band

For $`e\gt N/24`$, (1) already follows from $`d\ge e`$. Otherwise suppose $`n\ge6(2r+1)d+4`$ and put $`D=(2r+1)d`$. Apply the [reservoir construction](reservoirs.md) on the central third only. Its fixed-list contexts have both margins at least $`N/3\ge D`$. The band contains at least $`N/3-1\ge2D`$ layers and in fact at least $`2D+1`$, since $`N\ge6D+3`$ and the exact number is $`\lfloor2N/3\rfloor-\lceil N/3\rceil+1`$, strictly greater than $`N/3-1`$. This permits continuation of both the Boolean defect and the agreement difference, producing the forbidden Boolean extension of degree at most $D$. Substituting the value of $r$ proves (1).
