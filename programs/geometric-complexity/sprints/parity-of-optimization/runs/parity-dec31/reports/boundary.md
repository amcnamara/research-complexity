# One fixed list passes the prescribed block tests on a whole price slice

**Supervisor adverse result, 31 December 2026.** The [first-hour slice test](slice.md) forces a large rank in the strict winner and many prescribed subspaces at ties. Its control imitated only a count of subspaces at other prices. Here a fixed list of $`tb`$ physical comparisons has the correct **full slope differences** for many different block faces, at **every** price of each face on the specified slice. They can even be the first independent differences in every topological order. Their total contribution to output parity is identically zero.

The list costs $`O(tbm^2)`$ gates on its own. It is a test of a necessary condition with the tied words given. It supplies no graph for the target function. The cost of any supplied valid graph remains in full. The result defeats charging the list from those price and slope observations alone. It leaves open choosing another basis or justifying a redesign.

## The same list at many faces

Use the [sprint model](../../../SPRINT.md) and the [slice notation](slice.md#a-family-of-centers-on-the-same-slice). There are $t$ selectors and $m$ payload bits, both at least two. Write $`x=(e_1,0)`$ and use $`p(y,z)`$ for the singles and pair products. In each selector row $i$ partition the $m$ positions into $b$ ordered blocks with a designated anchor in each. Write $`P_{i,l}`$ for the first $l$ whole blocks and fix their cardinalities $`d_l`$ in advance, the same for every row. The tests concern prescribed ties between $x$ and all $`tb`$ words $`(e_i,P_{i,l})`$, with a set denoting its indicator. Whenever these are all the winners we have the exposed face from the earlier count.

For a large family of such faces, let $`a=\lfloor m/b\rfloor-1`$. After the anchors, take $a$ disjoint batches of $b$ payload positions. In each batch independently permute the positions among the blocks, separately in every row. Put any leftover positions in the last block. This fixes the sizes and gives

```math
                     (b!)^{at}
```

different prescribed spaces. The block indicators in the mixed coordinates separate any two assignments by comparing the column of a moved position to the column of its anchor. With $`b=\lfloor\sqrt m\rfloor`$ and balanced $t,m$, the logarithm is $`\Omega(n^2\log n)`$ by counting just the largest half of the factors in each factorial. The [common nonmixed perturbation argument](slice.md#a-family-of-centers-on-the-same-slice) provides all these faces on one slice.

Write $`Y_i`$ for a selector price, $`u_j`$ for a payload single, $`w_{ij}`$ for a mixed price, and $`f_{jk}`$ for a payload pair price. Fix $`h=u_1`$. The only extra conditions for the following implication are

```math
         h\gt0,\qquad |f_{jk}-2h|\le h/(2m).
```

These hold on the original slices with sufficiently small nonmixed perturbations, since before perturbing the nonmixed fields all $`u_j`$ are equal and $`f_{jk}=2h`$. The condition is homogeneous and places **no further restrictions on the mixed prices**. We do not need a common ordering of prices within a block.

## A consequence of one deletion or insertion

Fix any of the declared words, writing $P$ for its payload and $`d=|P|`$ for the fixed prefix size. Put

```math
        q_j=u_j+w_{ij},\qquad A_j=q_j+(2d-1)h.
```

If that word ties for first, deleting a member $j$ cannot improve the score. Hence $`q_j+\sum_{k\in P\setminus\{j\}}f_{jk}\ge0`$. Inserting a nonmember cannot improve it either, so $`q_j+\sum_{k\in P} f_{jk}\le0`$ for such a position. The pair bounds give

```math
 \begin{array}{lll}
 j\in P& A_j\ge h/2,&q_j\ge -2mh,\\[0pt]
 j\notin P& A_j\le-h/2,&q_j\lt0.
 \end{array}
```

The half-unit gap survives even if the candidate ties further words. The estimate uses the fixed positive interaction range and the declared size.

## Two supports with a prescribed difference at a tie

Take $`K=4m+4`$. For each nonempty set $S$ of one or two payload positions use $`f_S=q_j`$ for a singleton and the corresponding pair price for a pair. Consider the two wire supports

```math
 \begin{aligned}
 B_S &= K\sum_{j\in S} A_j, &
 C_S &= \max_{j\in S} K\sum_{k\in S\setminus\{j\}} A_k,\\[0pt]
 L_S &= \max(B_S+f_S,C_S), &
 R_S &= \max(B_S,C_S).
 \end{aligned}
```

An empty sum is zero. All forms have nonnegative integer coefficients on the original price inputs. The graph uses just binary maxima and additions. No difference in this proof is a physical subtraction.

The base gap is $`B_S-C_S=K\min_{j\in S} A_j`$. For $`S\subseteq P`$ it is at least $`(2m+2)h`$ and $`f_S\ge-2mh`$. Thus both displayed base terms win strictly. Otherwise the gap is at most $`-(2m+2)h`$ and $`f_S\le3h`$. Both copies of $`C_S`$ win strictly, including for arbitrarily negative excluded singles. Any ties within $`C_S`$ have only even slopes. By strictness, on a full neighborhood of the given price,

```math
             L_S-R_S=\begin{cases}f_S&S\subseteq P,\\0&\text{otherwise}.\end{cases}
```

Use a fixed maximum $`G_{i,l}`$ between $`Y_i+\sum_S L_S`$ and $`Y_1+\sum_S R_S`$. Its input difference on that neighborhood is exactly

```math
           \big(p(e_i,P)-p(x)\big)\cdot w,
```

where $w$ denotes the full price vector. The identity holds between linear forms throughout that neighborhood. In particular the two exposed child faces are translates by that vector, since their support functions in all infinitesimal directions differ by precisely this linear form. Both children are monochromatic modulo two. The comparison is tied at the prescribed price and switches strictly across its plane. Every reference cell approaching from the $x$ side reads the same difference.

Consequently the **same** $`tb`$ comparisons give all the required prefix differences together at a registered face. Their mixed projections form a basis by successive differences within each row. All their strict ancestor maxima have just one exposed residue at that price. Any omitted-position tie in $`C_S`$ is harmless even before reduction to generic prices. At the initial selector-only price all listed comparisons also tie, because every mixed and payload field vanishes and the selector singles are equal.

Compute each $`K A_j`$ once per row and size by doubling and addition. This costs $`O(m\log(m+1))`$ gates there. The $`O(m^2)`$ entries per row and size then cost bounded work apiece, including summation. Take twice the sum of all $`G_{i,l}`$ as the added support. All comparisons remain reached through the sums. The added value is even at every signed integer price, including ties outside the test. Its entire list is fixed before seeing the assignments or their prices.

**Order test.** The addition can precede a supplied valid graph as a common even translation of its leaves, including zero. Apply [the degree balancing argument](../tickets/po-lattice-flags/reuse.md#stacking-the-blocks-in-an-order-forced-by-ancestry) at `8b70bbb2980ca954f2520d6d4011de8acc33c1df`. Degrees add at sums. At maxima add enough copies of the translation to equalize the children's degrees. Old comparisons are unchanged, all degree corrections are even and their bit lengths are at most $`s+1`$ for $s$ supplied gates. This costs $`O((s+1)^2)`$ more gates, counting the supplied graph. All its nonlinear gates then depend on the added support. At the registered prices a greedy scan taking the first independent mixed differences in any topological order therefore takes the displayed list, up to order. The old computation still exists, and deleting the entire translation is available in this particular example.

## Where the record fails

Take $`b\ge2`$ and the unperturbed block prices of the [first-hour family](slice.md#a-family-of-centers-on-the-same-slice) with payload singles one. Keep those singles fixed. Multiply all $`q_j`$ in each row, all payload pair prices and the unit penalties for the other selectors by $`\alpha=1/(10m)`$, adjusting the mixed prices accordingly. Leave the large one-selector reward in place. Every one-selector score relative to $x$ scales by $`\alpha`$. With no selector, the payload contributes at most $`m^2`$. With two or more selectors the original selector reward is nonpositive, the new mixed terms are nonpositive and the payload bound still applies. Hence the exposed target face is unchanged.

Now $`q_j\ge-2m\alpha`$ everywhere, so every marker for every displayed size is positive with margin at least $`4/5`$. Both base terms win in every entry. Each comparison reads the **full** payload difference in its row. The full prefix is itself tied, so even all $`tb`$ equalities survive. The measured mixed rank drops to $t$. Strict margins persist on a relative neighborhood on that same face cone. This is a counterexample to extrapolating these specific readings to the complete cone. It is no obstruction to a different graph supplying other readings.

## Consequence and verification

Retire the inference that a fixed list must be expensive just because it supplies many prescribed spans on these near-uniform positive slices. The direct counterexample concerns what the list can supply at **additional** polynomial cost. A bound involving the full size of a valid graph could still hold if the remaining computation is expensive. In particular this gives neither a small valid graph nor a logical counterexample to an unrestricted size exclusion. A useful reopening condition would force many expensive spans after any simultaneous choice of bases and any justified polynomial-cost redesign. An argument using all patches must also survive changes of the nonmixed fields on the same face.

The [earlier two-bank comparison](../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-bridge/proof.md) uses differences of hinges under margins. Here the needed signs follow from the adjacent one-bit inequalities at already specified ties. The common translation is credited above. This is a supervisor deduction with independent review and priority open.

[Exact replay](boundary.py) checks 16 and 216 assignments on canonical, perturbed and rescaled prices, altogether 344,064 word scores. Each check uses given tied words and verifies the strict comparisons and slope records, including tied omissions. [Lean](Boundary.lean) proves the two margin deductions given the one-bit inequalities, the strict support comparisons, the two-position identity and the sum of the differences over the rationals. The comparisons are polynomial inequalities and the rational identities extend to real prices by the written arguments. The polytope interpretation, counts and general application are by hand.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/boundary.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/Boundary.lean")
```
