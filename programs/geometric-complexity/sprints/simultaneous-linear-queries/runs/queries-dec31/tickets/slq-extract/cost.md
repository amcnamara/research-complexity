# What must a change of dictionary preserve?

**Author calculation for the two lower thresholds.** Put $`n=u^2`$, $`K=u^4`$, $`\mathcal A=\{0,\ldots,K-1\}^u`$ and $`V=\mathbb R^{u\times u}`$. In the [original problem](../../../../SPRINT.md) a dictionary of at most $`u^3`$ real scalar linear forms on $W$ is fixed before seeing $`a\in\mathcal A`$. Its list at $a$ must span $`E_a=\{az^\top:z\in\mathbb R^u\}`$. This is exactly the common-list requirement for linear recovery of every component of $`W^\top a`$ on every real $W$. Selection and coefficients can be arbitrary functions of the query and fixed design. The maximum list size is $s$, and its optimum is $`T(u)`$. No entry is free. One may replace each list by a basis of that list.

## Mean rank and the loss budget

Use the [section bound (17)](../slq-information/sections.md) of INFORMATION at `6d6c5111c788ef75d30b127954a869a76b61ddce`. For uniform Boolean input $x$ of length $m$, write $`Y_x`$ for the joint span of the values at $x$ of a family of degree at most $d$ polynomial functions into $V$. Write $H$ for the dimension of the span over **all** inputs. Suppose each function has width at most $w$, meaning its own range spans at most $w$ dimensions. The argument there gives

```math
          H\le 2^d w\,\mathbb E_x\dim Y_x .                          \qquad (22)
```

Indeed, greedily add the whole range of a function escaping the accumulated space. Modulo the previous space it is nonzero on at least a $`2^{-d}`$ fraction of inputs, by detecting one nonzero scalar top coefficient and fixing the other bits. Simultaneous escapes are linearly independent at that input. Thus the expected number of escapes bounds the number of steps times $`2^{-d}`$ from above, and is at most the mean rank.

If every value can be expressed using a bounded number of entries of a fixed polynomial-size dictionary, then $`w=O_d(\log^d u)`$ by (17). Both the entries and coefficients used can depend arbitrarily on the input and function. The dictionary can be different from the one used for the decoder. For the application each function must lie pointwise in the **selected span** of the decoder being tested. Their sparse representations need not use selected positions.

Take fixed $`d\ge1`$ and put $`B_d=n/\log^d u`$. A redesign retaining $`H=\Omega(n)`$ forces mean rank $`\Omega(B_d)`$. Suppose it costs at most $`O(A s)+o(B_d)`$ in mean rank. With $`A\ge1`$, this would force $`s=\Omega(B_d/A)`$. The two relevant budgets are

| Desired lower bound | Degree | Allowed multiplier $A$ |
|---|---|---|
| $`\Omega(u^{3/2})`$ | any fixed $`d\ge1`$ | $`\sqrt u/\log^d u`$ |
| $`\Omega(u^2/\log u)`$ | one | one |

Keeping a fraction $`\eta`$ of the dimensions instead costs the same fraction of both budgets, including the additive allowance. Allowing $k$ dictionary cells per value multiplies the width estimate by $`k^d`$, with a corresponding division of both budgets. The argument permits any embedded cube on which the hypotheses actually hold.

## Exact calibration under free redesign

For the **dimensional premise** of (17), the following two assertions are equivalent, with constants uniform in all large sizes.

1. Every full scheme at cubic storage admits a polynomial-storage full scheme with the same answers and mean selected rank $`O(A s)+o(B_d)`$ on some affinely embedded Boolean cube of dimension $`\Omega(u)`$. Its selected spans there contain sections of degree at most $d$ and bounded cell cost with $`H=\Omega(n)`$.
2. $`T(u)=\Omega(B_d/A)`$.

The first implies the second by (22). To see the reverse implication, use the identity binary cube and keep the old full scheme. Set $`b=\lfloor(\log_2 u)/2\rfloor`$ and $`D=\sum_{i=0}^d\binom bi=\Theta_d(\log^d u)`$. Split the **rows** into groups of at most $D$. On each group $I$ let $`p_I(x)`$ assign distinct squarefree monomials of degree at most $d$ in the first $b$ bits to the rows, extending by zero elsewhere. Read one form $`p_I(x)e_j^\top`$ per group and column $j$, selecting from the table of all $`2^b`$ patterns. These are degree at most $d$ sections of cell cost one. Independence of the monomials on the binary cube implies that the ranges together span $V$, for example by the triangular evaluation matrix on indicator words of subsets. The extra list length and storage are at most

```math
          u\lceil u/D\rceil=O(B_d),\qquad
          2^b u\lceil u/D\rceil=o(u^3).
```

Outside the cube keep the original lists. The total storage is at most $`u^3+o(u^3)`$, an intermediate polynomial bound, and the total worst cost is at most $`s+O(B_d)`$. Under assertion 2 this is $`O(A s)`$. This direction does not prove assertion 2. It identifies the exact numerical content of the free redesign when sections need only witness the dimension hypothesis. The appended probes need not be used by the decoder. In the affine case one can instead partition the input into groups of $b$ bits and use the bits on each group as entries, so summing the readings already decodes the binary query. This uses the block principle in [RECURSE after (19)](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`.

## What can be extracted from the answers alone?

Even if $r$ grid queries can be chosen as arbitrary functions of $x$, the exact answer spaces together have dimension at most $ru$ per input. If $`Y_x`$ lies in their sum plus $`h_x`$ additional dimensions, then

```math
              ru+\mathbb E h_x\ge H/(2^d w).                         \qquad (23)
```

Thus without help from inside the lists one needs order at least $`u/\log^d u`$ calls for constant-fraction coverage. This counts simultaneous outputs and allows arbitrary linear postprocessing of their answers. The bound is attained in order for this purpose by querying the vectors $`p_I(x)`$ above. To make the maps injective, include $x$ and use $`2x+p_I(x)`$ for the others, subtracting twice the answer at $x$. All components lie between zero and three and the quotient by two recovers $x$. For affine sections use the disjoint bit groups, giving injective affine query maps. For higher degree these particular maps may be nonlinear. All forms witnessing width can be added in polynomial space as above. No separate probes for their values are required if the answer spaces are available.

The guaranteed access upper bound from summing the old list lengths at this many calls is $`O(su/\log^d u)`$. It loses a factor $`\sqrt u`$ against the first multiplier. Smaller actual unions may save that factor. Equation (23) alone gives no lower bound on the size of such a union. To benefit from **fewer** calls one must use additional directions inside the lists, or obtain genuinely new directions cheaply.

## The parity example under new choices

In the [old escape example](../slq-information/escape.md) fix the selector word $`\sigma`$ and vary all $`m=u-o(u)`$ input bits $z$. Take the displayed minimizing lists (20). They include the transformed zero forms spanning the private offset space of the selected group. Subtracting these offsets puts every unshifted block lookup $`z_I e_j^\top`$ in the selected span, including the zero word. The functions are linear on this cube and their joint span has dimension $mu$. For a one-cell width witness append the unshifted block tables as well. There are at most $`u\lceil u/(2b)\rceil 2^{2b}`$ such entries using the **old** $`b=\lfloor(\log_2 u)/4\rfloor`$. The old storage and this addition are each $`o(u^3)`$, and the cost of the original lists is unchanged. Any common invertible linear change of coordinates preserves these range and width statements if applied also to the witnesses. Arbitrary changes of cube include this favorable face.

There is a second way to escape with extra list slack. Use the general group and all the auxiliary bases of the old construction. On binary queries outside the reserve rows its unshifted lookups are linear because only the lowest digit varies, and the reserve bases remove every offset. The unshifted witness tables may again be appended within cubic space. Their ranges contain the query space on every such input and hence span $`(1-o(1))n`$ dimensions together. The full-grid rate is $`O(n\log\log u/\log u)`$. Thus the parity example cannot obstruct either a well-chosen cube or this larger list budget. The rate here uses [CONSTRUCT's rectangular table](../slq-construct/rectangular.md) at `3c37c6027079c26f98b873eb820c34210e9ec46d` with half-width bundles and [Lee's fixed counts and binary extraction](https://arxiv.org/pdf/2612.07975v2#page=7), Lemmas 5.1–5.2 and Section 5.3. It is author evidence. No formal claim about the full rectangular schedule is used.
