# Disclosing the price first

The same [support](construction.md) admits a stronger test of timing. For each fixed $`0\lt\lambda\le1`$ use the [same list budget](escape.md). We can announce one price even **before** the graph and list. The following two versions may use different prices.

* Every finite exact graph has at least $`(\lambda/2-o(1))D\log_2 D`$ distinct tied labels escaping the list on both strict sides there, with one common execution as in the [branch count](escape.md#arbitrary-exact-graphs-including-redundant-comparisons).
* Every minimum exact graph has $`(\lambda-o(1))D\log_2 D`$ such labels, fixed before the list. They also give isolated scalar jumps on incident walls.

Both use prices intrinsic to the original construction. The first version matches the leading scale $`\lambda D\log_2 n`$ when $`D=n(n+1)/2`$. Here is the argument, including the rank loss for arbitrary graphs.

## A price incident to many different tuples

Take an even $`0\lt d\le 2L`$ to be specified. In the cube of final front values choose a vertex $`F^*`$ of

```math
[-1,1]^m\cap\ker B_d^{\mathsf T}.
```

Here $`B_d`$ denotes the first $d$ columns. This compact polytope contains zero. At most $d$ entries are interior at a vertex, since otherwise a kernel direction on those entries would allow motion both ways. Call the endpoint coordinates $J$. At $z=1$ choose an internal turn mapping to each specified endpoint. Both signs occur at internal turns because $`h\ge2`$ and successive branches alternate. For interior values choose any regular preimage in the interval. This defines the announced price $`u_*`$, for instance with lexicographic choices. It depends on no graph or list.

Independently at each turn choose one of the two adjacent intervals with equal probability. These give two distinct nonzero slopes at each coordinate in $J$. Every resulting tuple permits strict front prices arbitrarily close to $`u_*`$ tying precisely the first $`d/2`$ blocks. First scale $`F^*`$ toward zero to make all values interior. Then perturb within the kernel to make the remaining pairs strict, possible by surjectivity onto all pairs. Invert on the chosen intervals. Thus every selected tuple supplies a product subface of the announced price's face. More explicitly one can take the nearby prices close enough that every vertex winning there wins at $`u_*`$, by finiteness and continuity.

We can impose the generic choice for a fixed graph from [the escape proof](escape.md) arbitrarily close to these nearby prices. Every full-dimensional execution cell incident to a sufficiently close price is incident to $`u_*`$. There are only finitely many cell closures and each missing $`u_*`$ has positive distance from it. Ties pass to the limit as well, or follow directly from opposite strict signs on incident cells. In particular a branch or wall witness on the nearby subface gives incident witnesses at the **announced** price. The whole directional derivative at $`u_*`$ has at least as many vertices as the subface.

## Arbitrary graphs

Choose $d$ largest even at most

```math
\frac{\lambda D-4D/\sqrt{\log_2 D}}{2}.
```

Fix a listed space and use the projected quotient of rank $`r\ge\lambda D-1`$ as in [the grid proof](escape.md#selecting-a-whole-space-of-slopes). Pivot first on the columns in $J$, of rank $`r-a`$, so the last $a$ rows of the quotient vanish on $J$ and the top pivot columns are the identity there. Condition on all nonpivot slopes. The bottom $a$ equations of the quotient applied to $`\mathop{\mathrm{diag}}(s)B_d`$ have rank $a$. Indeed they come from independent rows supported on at most $d$ fixed coordinates, and the corresponding scaled Vandermonde rows are independent. Let $W$ be their row span. Thus $`a\le d`$. The remaining $`r-a`$ rows are fixed offsets plus independent binary scalings of distinct Vandermonde rows $`v_i`$.

On rank failure, as in the grid proof, reduce multilinear monomials whose supporting rows together with $W$ span $`\mathbb R^d`$. Choose $`d-a`$ of these rows completing the bottom equations to a basis. Their minor with the bottom equations has nonzero top coefficient on the corresponding product. Thus the failure probability is bounded by the fraction of subsets of the $`r-a`$ rows that fail to span with $W$. For $a=d$ there is no failure.

To bound that fraction, scan the rows in order starting with $W$. Skip a row already in the current span. Otherwise use a fresh fair coin to include it and increase rank, or discard it. Skipping dependent rows has the same final span law as an independent fair subset. On a failed scan with $j$ inclusions, the final span has dimension $`a+j\lt d`$. It contains at most $`a+j`$ of the Vandermonde rows, since any at most $d$ are independent. It contains every included row and every skipped row. Hence at most $a$ rows were skipped. The first $`r-2a`$ fresh coins must therefore have fewer than $`d-a`$ heads. Their mean exceeds that threshold by $`(r-2d)/2`$. The probability is at most

```math
\exp\left(-\frac{(r-2d)^2}{2(r-2a)}\right)
\le \exp(-4D/\log_2 D)
```

for sufficiently large $D$. For the first inequality use independent signs, $`\cosh t\le e^{t^2/2}`$ by the power series, and the exponential Markov bound at $`t=(r-2d)/(r-2a)`$. The second uses $`r-2d\ge4D/\sqrt{\log_2 D}-1`$.

A union bound handles the entire list. The resulting tuple has its whole $d$-dimensional selected span disjoint from each listed space. Apply the arbitrary-graph branch argument on a nearby product subface. This gives $`bd/2`$ physical comparisons at the announced price and the same lower bound for the minimum size of its directional derivative.

## Minimum graphs

Now take $`d=k`$ from [the sharper price-last bound](escape.md). It suffices to avoid every listed space **separately with each selected block plane**, using one tuple for all blocks. For a given space the quotient restricted to $J$ has rank

```math
r'\ge r-k\ge8D/\log_2 D-1.
```

For each block take its two columns. Any two rows are independent by the distinct positive nodes, after removing nonzero row factors. Pivot on $`r'`$ turning columns and use only the corresponding top equations, conditioning on all other choices. The grid bound with two columns and two values gives failure probability at most $`(1+r')2^{-r'}`$. This still sums to less than one over all listed spaces and all selected blocks. Fix a tuple with all the desired plane avoidances.

Indeed, at a vertex of the nearby product subface, tie just one selected block and keep every other vertex choice. The full mask of that vertex remains compatible. Each of that block's $b$ labels in the [minimum graph](labels.md) ties throughout the exposing cone of this single-block face. Its frozen gap vanishes there, so its slope lies in that block plane. This applies to every vertex and every selected label. Thus all these nonzero slopes escape, including on a common all-positive and a common all-negative execution. The isolated edge witnesses of [the scalar jump argument](labels.md#from-free-labels-to-scalar-jumps) escape as well. All these cells are incident to $`u_*`$. The same $`bk/2`$ labels in each minimum graph work for every list, and the tuple after the list can even be chosen independently of the minimizer.

The smaller leading constant in the arbitrary-graph argument is a guarantee only. There is no matching impossibility claim. In particular the price-first assertion is existential in the announced price. On a prescribed strict front tuple the adversary could simply list all polygon planes when the dimension allowance is at least two.
