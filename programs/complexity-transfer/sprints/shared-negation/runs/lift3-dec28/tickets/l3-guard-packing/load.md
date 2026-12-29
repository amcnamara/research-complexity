# One heavily used split versus many disjoint intervals

**GUARD · reuse · projected control.** Two circuits can compute the **same scalar function on every port word**, use the **same** number of NOT gates saving a growing amount, and fit the literal $`P^8`$, while their early expensive pair counts differ by a growing factor on the same product. The first has every label on each sign, maximum opening load and just **one** expensive pair. The second has a positive fraction of disjoint costly pairs on every sufficiently large eligible product.

The scope is important. Use the ordered split host and singleton charge of [the brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Keep exact deterministic answers, free constants and wires, and physical binary AND, OR and unary NOT prices. Use **either** of the two scalar functions of [PROJECTED-BUDGET](../l3-projected-budget/budget.md) at `496ffd047fbec9d7ef5a71c5f7fc8cc7779cf20f`. The different required answers are

| Function | Positives | Negatives |
|---|---|---|
| $`F_+`$ | Full upper closure | Lower closure of negative direct images |
| $`F_-`$ | Upper closure of positive direct images | Full lower closure |

The direct images range over all the logarithmic owner packings and permissions specified there. Both rows cover the two projected closures together. Neither row gives a separator with the two **full** guarantees. All comparisons below are for the chosen function, with no promise on the omitted side beyond that row.

## One product and two special labels

Use [the direct installation](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. It supplies independent permission blocks with each permission bit readable at a distinct physical port. A coherent choice of one common address per edge gives a row, and imposing a parity inconsistent at one anchor gives a column. A simultaneous positive choice maps to a coherent host positive. One failed block gives an affine inconsistency and hence a negative via common tables, including the fixed charge offsets. No changes to graph, charge or map occur between our circuits.

Assume the three [reviewed lower premises](../l3-guard/bands.md#the-exact-host-input-and-scale) in the direct installation. In its notation use the scale

```math
 t=\max\left\{4,\lceil\log_2 n_{\rm skel}\rceil,
 1+\left\lfloor (768/\lambda)\lceil\log_2(16P^{10}+2)\rceil\right\rfloor\right\},
```

where $`n_{\rm skel}`$ is the skeleton order. This is eventually between its $T_0$ and $`2T_0`$, within the chosen projected family. The direct rectangle bound with $`g\le4P^{10}`$ would require middle boundary at most $`768\lceil\log_2(2(2g+1))\rceil`$, strictly below $`\lambda t`$. Thus even separating just rows from columns costs above $`4P^{10}`$ in every data block. The packing gives $`\Omega(P/\ell)`$ blocks with $`\ell=\log_2 P`$.

Take $`j=\lfloor(\log_2\ell)/2\rfloor`$ and $`n=2^j`$. Group $`2m+j`$ pieces into $`m=\Theta(P/\ell)`$ logical blocks as follows. Unused pieces are fixed high.

* In each logical block take a data piece and a switch piece. The data positives are rows and top. Its negatives are columns. The switch is either top or a fixed successful row missing one distinguished permission, so that permission is a free choice of zero or one.
* Put $`j-1`$ more independent switches in the first block. Give that block an extra piece normally at top, with one designated permission $E$. Also allow that piece to be entirely zero as an easy negative, keeping all data in this block positive.
* A block positive has successful data and all its auxiliary pieces successful. A hard block negative has column data and all its auxiliary pieces successful. The only other negative is the stated easy one with $`E=0`$. Use all-positive combinations and one negative at a time.

The classes contain top on the positive side of each block. Pinning the auxiliaries high retains the data lower bound. Every required completion is a direct image of the appropriate sign.

Let $g$ be the AND of the $m$ ordinary switches. Let $Z$ be the AND of **all** data permissions. Define a $j$-bit integer $a$ with leading digit $g$ and other digits the extra switches each ANDed with $Z$. These are monotone raw wires or binary gates. Use them in that order as the first $j$ NOT inputs of the first implementation. We will use both rails for every bit in the decision.

Every label occurs with both signs. Keep data at top, vary the switches arbitrarily, and take the extra piece either high or empty. On the other hand, for hard negatives $`Z=0`$, since the column cannot be top. Thus their only labels are zero and $`n/2`$.

* For a pair $`i\lt l`$ with $`l\ne n/2`$, the single wire $E$ accepts all positives and rejects every negative at $l$.
* For $`0\lt i\lt l=n/2`$ use $`E\land Z`$. A positive there needs $`Z=1`$. Every negative falsifies the test.
* For $`(i,l)=(0,n/2)`$ fix **all other blocks at top**. In any chosen block put its data at a coherent row and its switch at zero, or at a column and its switch at one. Both data choices have $`Z=0`$, since each row omits permissions. Keep all other auxiliaries high. The two labels are exactly zero and $`n/2`$. A pair test on this slice would separate rows and columns with the switch piece fixed high for **both** signs. Raising the row's auxiliary inputs preserves acceptance. This costs no additional gates.

The last argument even gives a hard pair of **complete words** on each such slice at a slightly smaller threshold. For the implementation below, all row data have identical physical weight at fixed auxiliaries, by the one-per-socket rule. Column weights need not be fixed. AND tests against each distinct column word of the suffix. There are at most $`2^{k_0}`$ of these. At individual cost at most $`P^8`$ the total would be at most $`2^{k_0}(P^8+1)\lt4P^{10}`$ eventually. This contradicts the slice argument. Every such complete pair first differs at the root. In [the load convention](../l3-guard/bands.md#an-unconditional-consequence-of-single-block-hardness) at `d9f61cf0b99e5c0224f5c0ffd7f8e26e02f79fd3` we have $`J=m`$ already at the opening. At depth $j$, however, $`\tau(P^8)=1`$ exactly. The inexpensive tests cost at most $`P+1`$ each even before sharing.

## Installing the labels in the physical decision

[The projected construction](../l3-projected-budget/budget.md#physical-circuit-cost) computes each of at most $`P^{3/2}`$ local monotone predicates $f$ by providing the unary cuts of $`|x|+wf(x)`$, using a common raw weight selector of width $w$. Its outer formula for each sign is an AND or an AND of ORs with no empty groups. Use its constants $H,c$ with $`0\lt c\lt H/2`$ and $`c\log_2(eH/c)\lt1/2`$. Take

```math
 w_1=\lfloor c\ell/n\rfloor,\qquad w_0=nw_1,\qquad
 k_i=\lceil\log_2(1+\lfloor P/w_i\rfloor)\rceil .
```

Both widths are positive eventually and at most $`c\ell`$. The shared restriction bound of the projected proof still holds, since the number of subsets cleared in that proof only decreases. At large orders $`w_0=\Theta(\ell)`$. Integer division by $n$ gives $`\lfloor P/w_0\rfloor=\lfloor\lfloor P/w_1\rfloor/n\rfloor`$. Removing $j$ low bits of a positive integer longer than $j$ shortens its binary length by $j$. Hence

```math
 k_1=k_0+j=\ell-\tfrac12\log_2\ell+O(1),\qquad 2^{k_1}=o(P).
```

**One costly pair.** Generate the $j$ header bits with their complements once. Use the ordinary $`k_0`$-NOT selector after them in the specified topological order, with actual rank $`r=\lfloor |x|/w_0\rfloor`$. For a local predicate, append $`w_0`$ copies of each positive header bit to the local unary list and outside ports *before* computing the final threshold table. This gives the unary cuts of

```math
 |x|+w_0(f(x)+|a|_1).
```

For every possible pair of flags naming header $i$ and rank $r'$ take the cut at $`w_0(r'+1+|i|_1)`$. Gate by both flags and OR all the answers for this predicate. The unique live pair $`(a,r)`$ gives exactly $f$. This works on every port word. Both outer formulas retain their original values.

The raw header uses at most $`2P+j`$ binary gates and $j$ NOTs, with at most $`2(n-1)`$ child ANDs for the header flags. The independent rank selector uses at most $`4(2^{k_0}-1)`$ gates including its NOTs after the raw weight table. The extra unary slots are $`jw_0=o(P)`$ per predicate. Every final threshold table still uses $`O(P^2)`$ gates and combining flags and answers costs at most $`3n2^{k_0}`$ per predicate. The combined cost remains $`O(P^{7/2})`$ including all sharing and the original local tests. The physical count of NOT gates is $`k_0+j`$.

Holding the rank selection intact, forcing **any nonempty subset of the header NOT outputs** to constants at all uses breaks correctness. If any forced value is zero, on a label-zero positive no header path survives. Every local answer becomes zero. Otherwise on an all-ones-label negative a lower header with at least one fewer one also survives. Its cut is at most $`w_0(r+|a|_1)`$, met even by a false predicate. All local answers become one. Both witnesses exist on the chosen product. A redesign can remove the entire header adjustment. The specified order matters, since the rank selector can run independently.

**Many disjoint costly pairs.** Use the same scalar function with the original selector at width $`w_1`$ and no header at all. This takes the same number of NOTs and $`O(P^{7/2})`$ physical gates. Its actual word is $`\lfloor |x|/w_1\rfloor`$. For any $j$-bit bin its physical weight span is less than $`2^{k_1}w_1/n\le4P/n`$ eventually. Every comparison in [equation (3)](packing.md#the-monotone-test-used-at-a-step) is now a raw positive threshold. Pay at most $`P(P+1)+2W`$ for the threshold table and comparison with $W$ flags, plus flag price, hit and OR. The hit works on both reduced promises since each sign is a subset of the corresponding full closure. Thus the [packing bound (2)](packing.md#the-packing-inequality) applies without any old traversal. For $`m\ge\eta P/\ell`$ on any product hard above $`4P^{10}`$, equation (5) forces $`\tau(P^8;W)\ge\eta n/6`$ for any fixed integer $`W\ge12/\eta`$ eventually. Even at block hardness just above $`P^8`$ take $`U=P^8/W^2`$. The first implementation still has packing one there on the displayed product.

## What the control decides

These are two gate-level implementations of each single decision with identical outputs, exact NOT count and allowed cap. They separate a charge based on how many blocks use a split from a charge based on disjoint expensive intervals, even with all early labels populated. The first failed premise for applying them to the original question is coverage of **both** full closures. [PROJECTED-BUDGET's scope](../l3-projected-budget/scope.md) at `812d6c58bf954295bbc902deddfc45780f44b82a` explains the larger parity collision. Applying the packing proof only on these projections, even retaining either entire side, cannot justify a stronger lower bound for the full problem without another use of correctness or another restriction.

[load.py](load.py) checks the logical switch mechanism on three toy OR blocks and the arithmetic of both selections. Through five header bits it covers 20,088 logical inputs, 5,331,256 count identities and 413,616 constant alterations with witness weights, including every simultaneous setting on the header. It also checks the interval greedy proof against exact disjoint packings for every ordered-pair family on five labels at all five widths. The arithmetic identity requires $`P\ge w_0`$. An initial toy case with zero coarse bits failed it, which is why this hypothesis is explicit. The control does not certify logical hardness or host installation. Those arguments are by hand from the cited premises.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-guard-packing
python3 -B "$d/load.py"
node graph/github_math.cjs "$d/load.md"
```
