# Separate costs and controls

Use exactly the [quadratic cube and reader](mixed.md) with $n$ pairs. The ranks and upper bounds below concern this family. The lower bounds also apply to a reader required to work on every promised print.

## Affine replies alone

There is an exact depth $n+1$ adaptive affine reader on the cube. Read all $n$ bits of $y$, then ask for the parity of the selected $x$ positions. Its last question is chosen by the replies. For a fixed nonadaptive affine list all $2n$ independent bits are necessary for exactness. Indeed, any nonzero common kernel vector $`(u,v)`$ changes the colour by

```math
u\cdot y+v\cdot x+u\cdot v ,
```

which takes both values as the input varies. Sending the $2n$ literals suffices.

For a direct lower bound let $`\sigma=(-1)^{Q(x,y)}`$. For any fixed masks $`(u,v)`$,

```math
\mathbb E_{x,y}\,\sigma(-1)^{u\cdot x+v\cdot y}\space
=2^{-n}(-1)^{u\cdot v}.
```

Sum first over $x$, leaving only $y=u$. A nonempty affine space $A$ of codimension $j$ has indicator equal to the average of $`2^j`$ signed characters. Multiply out the $j$ independent equation indicators $`(1+(-1)^{\ell(z)+b})/2`$. The zero mask appears once with positive sign. Hence

```math
-2^{-n}\lt \mathbb E\,\sigma\,1_A\le 2^{-n}.
```

In particular an all-red leaf has relative size **strictly smaller** than $`2^{-n}`$, and so has codimension at least $n+1$. Every exact affine tree needs such a leaf. Thus $n+1$ is the exact maximum-path minimum, including with redundant replies. The sign calculation is also in the [MASS affine test](https://github.com/amcnamara/research-complexity/blob/ae966ef7e9271dda927056d610b1e4696ee31d4c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/face.md#a-test-covering-every-affine-system). For uniform error $e$ an affine tree of rank at most $k$ has $`1-2e\le 2^{k-n}`$ by summing over its leaves. This weaker inequality by itself only rules out exactness for $`k\lt n`$.

The parity of the entire printed word differs by a fixed constant from the parity of all $2n$ free bits. That test rules out any single-bit pair. The all-zero word of free bits and the word with just the first pair set to $11$ have the same all-bit parity and opposite colours. More generally the support bound $k+1$ in the matching permits even distances. It cannot be replaced throughout by one.

## An explicit split at depth one

Allow the stronger ordinary query “does an arbitrary system of affine equations hold?” and its complement. This includes one AND or OR of arbitrarily many signed literals. An exact or distributional tree with $r$ such queries and affine rank $k$ satisfies

```math
1-2e\le 2^{k-n}3^r.
```

Indeed the signed output of a leaf is a constant of absolute value one. Represent signed subtree outputs by real sums of affine indicators and charge the sum of the absolute coefficients. A single affine bit routes to two subtrees with two affine indicators. At a system question the positive multiplier is $`1_A`$ and the negative multiplier is $`1-1_A`$, costing at most one and two. Products of affine indicators remain affine indicators or zero. Induction after contracting dependent bit questions bounds total cost by $`2^k3^r`$. Apply the character estimate and average over any fixed independent randomness. Constant outputs are included at cost one. Thus, for example, an affine rank nearly $n$ still requires $`(n-k)/\log_2 3`$ system replies for exactness.

For **zero error** there is a stronger adversary giving $`k+r\ge n`$. Start with the full cube. Follow one branch of each affine bit by imposing at most one equation and keeping the space nonempty. At a system question, if its value is forced, take it. Otherwise force one equation false by a single nonconstant affine restriction on the current space. This determines the reply. The resulting space at a terminal path has codimension at most $k+r$. Every monochromatic nonempty affine space has codimension at least $n$ by the sign estimate. This path argument alone gives no measure guarantee. With ordinary depth-one gates on the original print, $n$ ANDs and free XOR decoding attain the pure circuit bound here.

## Total budget at any fixed depth

For $`d\ge2`$ group the pairs into blocks of $`b^{d-1}`$ pairs where now $`b=\lfloor\delta\log_2 N\rfloor`$, independent of the address length. Pad a last block with constants. A depth-two DNF or CNF can give the quadratic bit or its complement on $b$ pairs by enumerating at most $`2^{2b}`$ patterns of $2b$ literals. Recursively XOR $b$ block results using the DNF or CNF for parity on $b$ bits. Use AND-rooted forms for signed literals substituted into terms and OR-rooted forms for clauses. Flatten equal operations. This adds just one level. A bound even counting duplicated wires is $`(16b2^{2b})^{d-1}`$ by induction. Choose $`0\lt\delta\lt a/(4d)`$ so this is eventually at most $`N^a`$. XOR the replies for free.

Hence the minimum **total** reply count on this cube for exactness, or for any fixed advantage over a coin flip on its uniform distribution, is

```math
\Theta_{d,a}\!\left(\frac{N}{(\log_2 N)^{d-1}}\right).
```

One can split the blocks between types. For the first $j$ pairs the pure affine protocol uses $j+1$ replies for $`j\gt 0`$. For the other $n-j$ use the ordinary block questions. For $`d\gt1`$, the total-count lower bound does not decide the optimal tradeoff for every budget vector, in particular linear affine rank combined with few circuit replies.

An unbounded XOR applied to **computed** pair products would return the answer immediately. The affine questions in the result apply to the original print only. Arbitrary polynomial-time machines can also compute this quadratic on the family. No lower bound here forces general programs into the query model. Gate sharing within or between questions does not invalidate the bound when each answer, with previous replies fixed, still belongs to one of the specified classes.
