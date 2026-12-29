# A cost of requiring one admitted coarse system

A possible repair of [the join](joins.md) would be to choose one genuine representative from a menu for each center, translate everything into its system and translate that system once at coarse cost. Here is a limitation even allowing arbitrary positive or signed choices among the prepared systems. It applies separately from the channel error. It concerns a **fixed scan order** with many compulsory interior renewals and an all-name admission requirement.

The [earlier test](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/pressure.md#predetermined-representatives-of-every-outer-trial) covers arbitrary orders at the terminal rank. Applying that dimension count directly early would lose the number of remaining independent directions. Restricting to the **span of all possible prefixes at the cut** removes this loss. One can then charge a wide translation at each of many cuts.

## A long interval of cuts on one legal array

Use the same [promise and random tops](chart.md#a-legal-array-and-two-ways-to-close-the-same-prefix), here with a different bottom assignment. Put $`K=15P`$, $`a=\lfloor P/256\rfloor`$, $`b=P-g-a`$. Take the $K$ units, a bottom space $U$ of dimension $a$, independent spare directions $`p_1,\ldots,p_b`$ and two more directions $`f,f'`$. They fit since $`a+b+2\le P+2g`$. Set the mark bottom to $f$.

In $U$ take $`16a`$ bottom vectors containing a basis of every hyperplane as in [the common contraction](https://github.com/amcnamara/research-complexity/blob/a165a50863f60819da71c8a6f452720e378cfd31/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-covered-bases/matrix.md#three-parts-of-a-single-example). For each distinct pair of nonzero linear forms some vector should take values zero and one respectively. Independent fair vectors fail with probability at most $`2^{2a}(3/4)^{16a}=o(1)`$ over all pairs. This suffices, since otherwise the vectors in some hyperplane admit another independent annihilator. Fix the vectors before the mask and all circuit choices.

Order the ordinary columns in the following groups. Give all nonunits and the mark independent uniform tops.

* Enable the top units, then a basis among the $`16a`$ columns for a hyperplane $`\ker x`$ with $`x\ne0`$ in the dual of $U$.
* Enable $g$ zero bottoms and the first $\Delta$ of $`g-1`$ further zero bottoms.
* Enable the $b$ spares in order.
* Enable just one of two columns with bottoms $`f,f'`$. Fill the remaining positions up to $`2M`$ with disabled independent full columns.

There are at least $`14P`$ fillers. The same three error estimates for the lift in [the array proof](chart.md#a-legal-array-and-two-ways-to-close-the-same-prefix) apply without its extra run test. Fix any successful choice. Varying $x$ and $`0\le\Delta\lt g`$ is now entirely by ordinary mask inputs. The final count is $`K+a-1+g+\Delta+b+1=M+\Delta`$, the rank $`M-g`$ and nullity $`g+\Delta`$. The last choice determines either sign, independently of $x$.

Consider any cut after $i$ spares, say $`b/4\le i\le b/2`$. There are $`\Theta(n)`$ consecutive such cuts with $`\Theta(n)`$ independent directions still to come. All masks there have actual rank $`r_i=K+a-1+i`$ and count $`r_i+g+\Delta`$. Their possible spans are precisely

```math
 W_i(x)=\ker(x\circ\pi_U)\ \text{inside}\space
 V_i=\mathbb F_2^K\oplus U\oplus\langle p_1,\ldots,p_i\rangle,
 \qquad \dim V_i=r_i+1 .
```

The equality is exact owing to the top units, even though the global matrix has the two minimum support guarantees. Both suffixes are open at each such cut.

## A capacity inequality with all false slots allowed

At cut $i$ index every available prepared system by $j$, across **all** centers, copies and trials that could discharge the requirement. It uses $`q_{ij}`$ equations, a fixed linear map $`Q_{ij}`$ on original vectors and auxiliary lists whose entire projected span is $`E_{ij}`$ of dimension $`e_{ij}`$. Grant use of that whole span together. Presence for every name from a spanning family requires

```math
 Q_{ij} W_i(x)+E_{ij}=\mathbb F_2^{q_{ij}} .                         \qquad (3)
```

This is necessary even if different lists are allowed for different names, provided each presence is honest. No label or circuit size bound is needed for this implication. Discard systems failing (3) even on $`V_i`$. For the others define

```math
 L_{ij}=\pi_U\big(V_i\cap Q_{ij}^{-1}E_{ij}\big),\qquad
 \dim L_{ij}\le r_i+1-q_{ij}+e_{ij}.
```

Indeed $`V_i\to \mathbb F_2^{q_{ij}}/E_{ij}`$ is onto. A system passes (3) **exactly when** $x$ does not annihilate $`L_{ij}`$. To see this, surjection from $`W_i(x)`$ onto that quotient is equivalent to the sum of $`W_i(x)`$ and the kernel on $`V_i`$ being $`V_i`$. The sum escapes the hyperplane exactly in the stated case. Consequently, if a menu always allows at least one such admission then

```math
 a=\dim\Big(\sum_j L_{ij}\Big)
       \ \le\ \sum_j(r_i+1-q_{ij}+e_{ij}).                           \qquad (4)
```

Equality at the left is also sufficient to overcome this particular quotient test, without promising any label coverage. If the sum of dimensions across *any selected set of cuts* is below $a$, one nonzero $x$ annihilates every listed space there simultaneously. The same two continuations witness failure. The geometry is unchanged across $\Delta$. Include the union of menus if these depend on the layer.

For the exact weight $M$ every live count is the actual count by the suffix guard. The rank inequality gives $`q_{ij}\ge r_i`$, allowing overestimates. Even across all layers the guess can be low by at most $`g-1`$. Thus each listed system contributes at most $`g+e_{ij}`$. Different matrices for each guessed rank or count must be included. If the equations are nested with consistently truncated lists, one may simply use the shortest admissible truncation since passing more equations implies passing those. This argument handles a rank-dependent address, a choice of system *after* seeing the mask and any degree of sharing in computing which one to try. The set being chosen from is fixed in advance.

For $`S=n^{2/3+o(1)}`$, $`s=n^{1/3+o(1)}`$, allow $`n^{1+o(1)}/S`$ outer sequences and $`(S/s)n^{o(1)}`$ centers per sequence. If $`e_{ij}=n^{o(1)}`$ and the menu per center at one such cut has size at most $`s^{1-\epsilon}`$ for fixed $`\epsilon\gt0`$, the right side of (4) is $`o(n)`$. Even *one* honest admission across all these centers can fail. If there are $`n^{o(1)}`$ options per center, one can spoil $`\min(\lfloor n/S\rfloor,n^{1/3-o(1)})`$ specified interior renewals together, taking the loss in the exponent large enough to dominate all the menu factors. More precisely any number whose total dimension bound is below $a$ works. This is an obstruction to a coverage premise. It forces an incorrect decision on the positive suffix in architectures in which no answer can pass without an admission at that cut.

## Consequence for a specified implementation

Suppose there are $`\Omega(n/S)`$ compulsory renewals inside the interval, each with the above all-name condition. Charge **separate** wide translations per prepared option, even if tried adaptively. Specifically each such physical copy spends at least a constant times $`n S^2`$ binary gates across the names. This models $`\Omega(S)`$ explicit row replacements carrying $`\Omega(S)`$ fields at $`\Omega(n)`$ names with at least one private gate per field per step. If up to $`n^{o(1)}`$ options share this same charge the powers below are unchanged. These are assumptions about the implementation. They are stronger than counting wires or deducing a lower bound from an upper price.

By (4) a correct coverage argument with $`e_{ij}\le n^{o(1)}`$ needs at least $`n^{1-o(1)}`$ options at **each** such cut. The total physical gates in this class are at least

```math
 \frac nS\, n^{1-o(1)}\, nS^2=n^{3-o(1)}S .
```

This is $`n^{11/3-o(1)}`$ at the proposed coarse scale. More generally if the ordinary steps also pay for $`\Omega(n/S)`$ private group fields per name, position and version over $`n^{1-o(1)}`$ versions, then their price is at least $`n^{4-o(1)}/S`$. The maximum is at least $`n^{7/2-o(1)}`$ for **any** $`1\ll S\ll n`$. Both statements hold at growing widths including arbitrarily slow divergence. Neither uses a charge for the number of possible labels.

The obstruction leaves open sharing the expensive work among many options, factorizing a translation so it needs no individually admitted pivot system, constructing a new projection from the input, moving to a different order, or bypassing these renewals. In particular the dimension argument for the interior interval does not apply to arbitrary permutations of the columns. A temporary system required only to carry a subrecord with no onto guarantee is also outside (3). This distinction matters when applying the estimate to a network with many intermediate vertices.
