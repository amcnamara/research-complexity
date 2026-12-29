# Sharp cost of replacing a parity sum by a signed sum on promised endpoint bits

**Candidate for the mass obligation.** A sum modulo two of $s$ literal products always converts to an exact integer sum with at most $`2^s-1`$ terms and absolute mass at most $`(3^s-1)/2`$. Both bounds are simultaneously necessary even allowing arbitrary real coefficients on a family of promised descriptions with **two local inputs per output**. This applies to representations with every printed bit available and all mixed answers free. The same sharp bounds hold with three other endpoints and opposite crossing pairs at locality four. A second parameter gives a lower bound that survives characteristic two.

## Model

Work at each fixed length, with a fixed choice of the family parameters below. Require one exact identity over all its data assignments. Apart from this restriction we charge no promise test and allow any off-family behaviour. A term is a conjunction of any number of positive and negative literals of the original **printed bits**. The empty conjunction costs one if used. A term may meet both colours. Every consistent refinement is available. Discard zero terms and merge coincident terms. No computed coordinates, shared products, final threshold, randomization or error are allowed. Nonuniform coefficients can have arbitrary precision.

Write $`T_F`$ for the fewest nonzero coefficients in a flat sum over $F$. Write $`M_F`$ for minimum sum of absolute values over the reals or integers. For integers this equals minimum length with unit signs and repetitions. Over $`\mathbb F_2`$ each nonzero coefficient has one unit cost. We compare **support to support** and also **unit terms to unit terms**. A real coefficient of magnitude a million counts once for support. Absolute mass is a separate price.

In the [row construction](family.md) a printed conjunction restricts to zero or one cube in the data. Every data cube can be printed using one chosen table address per data variable. Thus passing between printed and data cubes preserves both optima, by a nonincreasing substitution each way. The lower bounds also hold for every completion of the **full** promise at these lengths by restriction. All matching upper bounds for the graphs are on the named families.

## A universal conversion

Let $`C_1,\ldots,C_s`$ be any literal products. For Boolean values the following is an integer identity, including when terms overlap.

```math
\bigoplus_{j=1}^s C_j
=\frac{1-\prod_{j=1}^s(1-2C_j)}2
=\sum_{\varnothing\ne I\subseteq[s]}(-2)^{|I|-1}\prod_{j\in I}C_j .
```

A product is another cube or zero. Summing the counts and magnitudes gives the two bounds in the opening claim. The largest coefficient before merging has magnitude at most $`2^{s-1}`$ for $`s\ge1`$. Even after merging, the bit length per coefficient is $`O(s)`$. In the other direction reduce **integer** coefficients modulo two and delete zeros. A real representation has no such general reduction rule.

## An extremal family on the promise

In [the two local maps](family.md#the-rows-and-the-two-proposals), change only the difference output for $`1\le i\le k`$ to

```math
v'_{i+1}=t_i\land u_i\land y_i.
```

Only $`t_i,u_i`$ are vertex inputs. The parameter $`y_i`$ still appears as a positive table cell when both inputs are one. This step preserves blank rows and the clock. The all-edge proof and both tag tests apply verbatim, including the unused final accumulator in the mixed control. Every data word still gives a valid instance in each promised version. Both colours occur, by setting the suffix pairs unequal and toggling a single prefix product.

Put $`r=n-k`$. View the two sides of the data as words $x$ and $y$. The bit is now

```math
f(x,y)=\left(\bigoplus_{i=1}^k x_i y_i\right)
        \prod_{k\lt i\le n}(x_i\oplus y_i).
```

**Exact costs.** For the two-field comparison and either promised version,

```math
\begin{aligned}
 T_{\mathbb F_2} &= k\,2^r,\\[0pt]
 T_{\mathbb R}=T_{\mathbb Z} &= (2^k-1)2^r,\\[0pt]
 M_{\mathbb R}=M_{\mathbb Z} &= \frac{3^k-1}{2}\,2^r .
\end{aligned}
```

In fact the support formulas hold for all fields, with the first line in characteristic two and the second elsewhere. For the upper bounds resolve the suffix into its $`2^r`$ disjoint assignment pairs $`(a,\bar a)`$. Multiply each indicator by the $k$ prefix products modulo two or their integer XOR expansion above.

**Support lower bound.** Index the prefix words by subsets of $`[k]`$. Set $`Z_{A,I}=[I\subseteq A]`$. In increasing cardinality order this is triangular with diagonal one over every field. The prefix answer matrix is

```math
Z\,\mathop{\mathrm{diag}}\nolimits(d_I)\,Z^{\mathsf T},
\qquad d_\varnothing=0,\quad d_I=(-2)^{|I|-1}\quad(I\ne\varnothing).
```

The rank counts the nonzero diagonal entries, including every singleton with value one. All larger sets have coefficient zero in characteristic two and nonzero coefficient elsewhere. The suffix is the permutation matrix for complementation. Reorder columns to obtain $`2^r`$ diagonal copies of the prefix matrix. A literal term has rank at most one across the entire $`x\mid y`$ partition even with arbitrary negations and refinements. Subadditivity proves the stated bounds. This is a constraint on each cube for a single cut. A circuit need not expose these matrices.

**Mass lower bound.** On each prefix pair use $Y$ and on each suffix pair use $D$, with rows and columns ordered zero then one.

```math
Y=\begin{pmatrix}0&1\\1&-1\end{pmatrix},
\qquad D=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}.
```

Use the tensor product of these arrays as weights on the promised descriptions. On any local rectangle each array sums to a number in $`\{-1,0,1\}`$, by checking entries, row sums, column sums and the total. A cube factors over the pairs. Its pairing therefore has absolute value at most one. On a prefix pair, $Y$ sums to one and pairs to three with $`1-2x_i y_i`$. On a suffix pair $D$ pairs to two with $`x_i\oplus y_i`$. Thus the pairing with $f$ is $`2^r(1-3^k)/2`$. Taking absolute values proves the mass bound. The weights are supported on both promise colours, and the argument uses neither the divergence formula on mixed inputs nor a requirement to name an endpoint.

## What changes with the field

* At $`k=n=s`$ the universal upper bounds are attained even by the best real redesign. Unit-cost parity terms buy an exponential saving. At minimum real support some coefficient has magnitude at least $`(3^s-1)/(2(2^s-1))`$, so the integer construction has the right order of growth for the largest coefficient's bit length.
* At $`k=1`$ the same wiring gives **exactly** $`2^{n-1}`$ for all three prices. This obstruction survives characteristic two. In particular, even a flat parity representation valid on the full promise needs $`2^{\Omega(N/\log N)}`$ terms at infinitely many printed lengths $N$, with $`K=2`$ fixed.
* Both subfamilies admit a linear number of Boolean gates on their variable cells. They read pairs, combine each by AND or XOR, accumulate the prefix parity, and take the AND with the suffix tests. The addresses are fixed for each size and can also be generated by scanning the row layout in polynomial time. No table wire carries the final answer for large $n$. Even the $`r=0`$ integer expansion can be left factored via $`a\oplus b=a+b-2ab`$. A polynomial-cost conversion from **every** such circuit on these families to a flat signed sum is false. Any argument restricted to machines correct on the full promise still needs a reason why those machines would yield such sums. No unrestricted time or circuit bound follows.

## Charging occurrences as well

Suppose a parity list with $`s\ge1`$ terms has $W$ literal occurrences. The same lift uses at most $`2^{s-1}W`$ occurrences counting each term once and $`3^{s-1}W`$ counting occurrences with absolute coefficient multiplicity. Indeed each old occurrence appears in subsets containing its term, and their absolute coefficients sum to $`3^{s-1}`$ before simplification.

For the product prefix with $`k=n=s`$, all $`2s`$ variables matter and the displayed parity list uses $`W=2s`$. Both lifted occurrence bounds are tight even over the reals. Subtract the restriction at $`x_i=0`$ from the restriction at $`x_i=1`$, then fix $`y_i=1`$. The result is $`\prod_{j\ne i}(1-2x_jy_j)`$. Only terms mentioning $`x_i`$ can survive and each gives at most one signed cube with unchanged coefficient magnitude. This product has rank $`2^{s-1}`$ over the reals by its invertible two-by-two factor and pairs to $`3^{s-1}`$ with the remaining copies of $Y$. Sum these lower bounds over each $`x_i`$ and symmetrically each $`y_i`$. Restriction from printed bits cannot increase occurrence counts.

The [other choice of prefix](parity.md) makes every input variable in the prefix enter separately and isolates the role of a monochromatic-term requirement. [Replay and comparisons](evidence.md) separate formal coverage and attribution.

## A field-independent check at locality one

This is a retrospective application of the [COMM construction and proof](https://github.com/amcnamara/research-complexity/blob/135468ef792083e013aca77b1e9478cd22faf3a1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/partition.md), published during this investigation. Use its $`3n+1`$ vertex bits. The printed successor depends on $x$ and the predecessor on $y$. Each variable record selects between two fixed records using a **single** bit, including when the change is in a binary wire name. Each record pair differs in at least one position. Thus every printed bit is a literal or constant and each data bit is available up to negation.

For clarity, the tail condition there reduces to $`t_i=(1-x_i y_i)t_{i-1}`$ around a cycle. The all-zero tail gives the source edge to the blue vertex with all clocks one. The all-one clock tail exists only if all pairs avoid overlap, and gives the next edge to a red sink. These are the only possible tails. The resulting bit is $`\prod_i(1-x_i y_i)`$. Its exact support over **every** field and its real and integer mass are all $`2^n`$. Expansion gives both upper bounds. Its matrix is the tensor power of a two-by-two matrix with rows $`(1,1)`$ and $`(1,0)`$, invertible over every field. Each local factor pairs to two with $Y$, proving the mass bound. This is the [known disjointness calculation](https://github.com/amcnamara/research-complexity/blob/43d336757055c7b1b705923735faf2d61f464eb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/choices.md#one-indicator) applied to the printed projection.

Consequently the exponential lower bound for flat parity sums on the full promise already holds at $`K=1`$. This application neither realizes the sharp field gap at locality one nor identifies the minimum locality for that gap.
