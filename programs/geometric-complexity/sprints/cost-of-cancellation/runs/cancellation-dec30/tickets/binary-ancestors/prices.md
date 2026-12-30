# A fixed polynomial list of integer prices suffices

For the [binary split graph](control.md) set a cap $`G\ge d`$ on physical maxima. Before seeing any circuit, there is a list of $`O(G^2)`$ integer prices with $`O(G)`$ bits per coordinate such that **every** exact signed graph of size at most $G$ has the [simultaneous hard cell](redesign.md) at one price on this list. Use $`k=\lfloor m/(512\log_2(2G/m))\rfloor`$ from the cap. At the chosen price there are $r$ strict-on-cell independent tied gaps, every nonzero combination needs more than $k$ raw rows, and each selected gap has at least $k$ distinct unselected ancestors with nonzero stopped path sums. The cell and index on the list can depend on the graph. This is an existence result, with no uniform method of constructing the list and no restriction on the graph's real constants.

By [reorienting the inputs](limits.md), one prescribed mask of nonzero independent prices cannot achieve this at linear size. The proof below uses two different finite counts. The first count alone gives a list of $`O(dG)`$ **masks** before choosing the graph, if the generic price within a mask can wait. The second count fixes the actual prices too.

## Counting zero patterns

We use [Rónyai, Babai and Ganapathy, Theorem 1.1](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=2) in a loose form. For $H$ real polynomial tests of degree at most $b$ in $p$ parameters, there are at most $`(1+bH)^p`$ joint zero versus nonzero patterns. In their [Section 3 argument](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=5), take for each occurring pattern the product of the tests nonzero there. Order the patterns by the sizes of their nonzero sets and evaluate the products at one representative of each pattern. A product is nonzero only when its index set is contained in the representative's nonzero set. The evaluation matrix is triangular with nonzero diagonal, so the products are independent. Each exponent is at most $`bH`$, giving the bound.

Pad a smaller graph to size $G$ with unused zero comparisons. Use the topological affine normalization from [the control](control.md). All wiring is included by allowing zero coefficients. The zero tests below concern all possible conditional gaps, so no assumption is needed that a chosen branch word is feasible.

## First count, for raw support

For each mask $R$ and each set $I$ of at most $k$ raw rows, consider two matrices. One consists of the rows in $I$, and the other stacks those rows with the $r$ fixed simplex differences spanning $`W_R`$. Their ranks determine whether the raw span meets $`W_R`$ nontrivially by testing for a rank increase of less than $r$. Use all square minors as tests.

There are $`2^m`$ masks, at most $`2^{12m/512}`$ choices of $I$ by [the raw row count](redesign.md), and $`2^{O(d)}`$ minors per matrix since both the row and column counts are $`O(d)`$. With $`dG`$ real raw parameters and degree at most $d$, the pattern count is $`2^{O(d^2 G)}`$. This bounds the number of possible sets of bad masks. For any one raw dictionary, the fraction of bad masks is at most $`2^{-20m/512}`$ by (3) and its list estimate in [the redesign proof](redesign.md).

Draw $M$ independent uniform masks. For any one bad set, the probability it contains at least a third of the draws is at most $`2^M(2^{-20m/512})^{M/3}`$ by taking a union over position subsets. Since $`m=\Theta(d)`$, for $`M\ge C_1dG`$ with a sufficiently large absolute constant the probability that **some** raw dictionary fails on at least a third of the draws is less than one quarter for large $d$. This already gives the mask assertion.

## A finite source of generic prices

We need many integer points but only exponentially many in $G$, even as $m$ increases. Choose $`2^{4G}`$ points in $`\{1,\ldots,2^{12G}\}^m`$ so that no affine hyperplane contains $`2m`$ of their positions. To see existence, draw them independently and uniformly. For any $`2m`$ positions in a hyperplane, some at most $m$ of them affinely span all the others, by choosing a basis of the augmented vectors with leading coordinate one. For fixed positions and spanning subset, conditional on the subset, each remaining point lies in that proper affine span with probability at most $`2^{-12G}`$ by solving for one coordinate. The union bound is at most

```math
 (2^{4G})^{2m}2^{2m}2^{-12Gm}\lt 1 .
```

Use the same fixed point list for each mask $R$. Negate the coordinates outside $R$ to obtain $x$, and add the clique prices $`y=A D_R x`$. This injective linear parametrization onto $`W_R^\perp`$ takes the positive points into its exposing cone. Every affine gap nontrivial on that subspace vanishes at fewer than $`2m`$ positions for the mask. The prices are nonzero integers as vectors and cost $`O(G)`$ bits per coordinate, including the sums defining $y$.

## Second count, for the price within a mask

Fix a normalized graph. Each label has at most $`2^{i-1}`$ conditional gap formulas at position $i$, substituting either zero or the gap for every earlier positive part. Over all labels there are fewer than $`2^G`$ such formulas. A position is bad for genericity when some conditional gap vanishes there but does not vanish identically on $`W_R^\perp`$. For each mask the bad fraction on the finite source is at most

```math
 2m\,2^G/2^{4G}\le 2^{-2G}
```

for large $d$. Identically zero restrictions are recognized by vanishing at all source positions for that mask.

To count the possible bad sets, evaluate each conditional gap at each source position for all masks. The $`Gd+G(G+1)/2`$ real parameters are the raw coefficients, biases and strictly lower triangular multipliers. Output coefficients are irrelevant here. Each test is a polynomial of degree at most $G$ by induction on the gate index. The test count is at most $`2^{m+4G+G}`$, so there are at most $`2^{O(G^3)}`$ patterns. This count includes graphs with biases and arbitrary cancellations.

Now draw the $M$ independent uniform masks as above and an independent uniform position per mask. For each bad set of the second kind the probability of at least a third bad draws is at most $`2^M(2^{-2G})^{M/3}`$. For $`M=\lceil C_2G^2\rceil`$ with a sufficiently large absolute constant the union over those patterns has probability below one quarter, and the first count applies too. Fix a successful list. For every graph some draw is good for **both** properties. At that price the tight-row and path-sum argument in [the redesign proof](redesign.md) applies directly. Padding adds no nonzero gap or raw direction. Repeated prices, if any, may be removed for the existence assertion.

The list witnesses large simultaneous support in a family whose true optimum stays at $d$. Using a common polynomial list of prices by itself therefore does not repair a charge that pays independently for these ancestor pairs.
