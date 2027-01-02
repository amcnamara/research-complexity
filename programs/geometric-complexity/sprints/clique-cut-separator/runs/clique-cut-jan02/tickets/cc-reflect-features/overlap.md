# A common sign for overlapping copies and a background that defeats it

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** A single polynomial network suffices for all relabelings and arbitrary intersections of the original [cycle lists](../cc-reflect/cycles.md), including many superpositions. It uses no layout, starting point, edge order, activation rule, block size or cancellation convention. This resolves that family even with many independent low fields. Two common genuine summands make it fail on a different literal section of the same promise. On this new section **every** nonpositive cut has to recover all terminal relations.

## Which inputs the sign resolves

Use $`k=3r`$, $`r\ge4`$, $`L=r(r-1)`$ and the [sprint model](../../../../MODEL.md). For the decoded array $Y$ write $`f_Y(S)`$ for its homogeneous cut loss. The coefficient of an edge in $`Lf_Y(S)`$ is $`2-rj+L[j=2]`$ for $j$ endpoints in $S$. Thus $`|f_T(S)|\le\|T\|_1`$ for any perturbation $T$. On a clique indicator with $j$ selected labels the loss is $`g(j)=(j-1)(j-2)/2`$.

Use any $r$ fillers, a pin $p$ and $`4\le q\le 2r-1`$ variable labels. Leave other labels unused. Write $`P_A`$ for $L$ times the clique average filling $A$ uniformly to size $r$ with those fillers, and $`C=P_\varnothing`$. Use the original positive bundle for each variable pair,
```math
 B_{ij}=P_{ij}+P_{pij}+P_{pi}+P_{pj}+P_p+2\sum_{a\ne i,j}P_{ija},
```
with $a$ running over variables. Consider all registered integral arrays of the form

```math
 Y=aP_p-bC+\sum_{ij}s_{ij} B_{ij}+T,\quad
 a\ge3b,\quad b\gt0,\quad s_{ij}\in\{0\}\cup[b,\infty),\quad
 T\in K,\quad \|T\|_1\lt bL .                                   \qquad (5)
```

The decomposition and its real coefficients are hidden. All edge entries are nonnegative by $`3P_p\ge C`$. Positive-weight pairs form a graph on the variables.

* If this graph contains an odd cycle, use the [alternating identity](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/cycles.md#an-odd-cycle-gives-a-clique-decomposition) scaled by $b$. Each required multiplicity fits under one bundle. The remaining coefficients and $T$ are genuine.
* Otherwise put the pin and one class of a two-coloring in $S$, independently choosing orientations on components. Include any unused labels. All positive masks before $T$ have one or two hits. The loss is $`-bL+f_T(S)\lt0`$. This includes the empty graph. Restoring $`bC`$ at $`T=0`$ gives a genuine tie.

This includes arbitrary overlaps of graphs on one variable pool with one pin and filler set, whenever the **combined** weights satisfy (5). Graphs may share vertices, edges, cycles or controls. It includes the union over all such choices of labels in a single test. Arbitrary addition across incompatible pools or unlimited dilution of a small edge is outside (5).

## The observed test

Check for negative entries. For each possible pin take as fillers the $r$ other labels of largest incident entries to that pin, resolving ties by label. On the remaining labels try the empty graph and all upper level sets of
```math
                         H_{ij}=Y_{ij}-Y_{pi}-Y_{pj}.           \qquad (6)
```
Each level includes its ties. On a bipartite level take the pin and the class containing the first vertex in each component. In particular include isolated vertices. Test the resulting **actual** $`f_Y(S)`$ for negativity. Skip nonbipartite levels. Reject only on a negative entry or negative loss. Thus every rejection is valid on every signed name, however the graph was obtained. Zero, cancellations and genuine ties pass. The test does not prescribe any new constraint on the free region.

Here is why one of these levels works on (5). Temporarily drop $T$ and write $`d_i=\sum_j s_{ij}`$, $`D_0=\sum_{i\lt j}s_{ij}`$. The entries at a pin and filler $u$ and at a pin and variable are
```math
 Y_{pu}=a(r-1)^2+4(r-1)(r-2)D_0,\qquad Y_{pi}=2L d_i .
```
Indeed the pin masks in one bundle use one singleton, two pairs and one triple. The gap exceeds $`bL`$ because $`4(r-1)(r-2)\ge2L`$ and $`3(r-1)^2\gt L`$. Unused labels have zero entries. The ordering across these groups survives $T$.

On a variable pair the bundle itself contributes $`(2q-2)L`$ per unit, an edge meeting it once contributes $`2L`$, and disjoint edges contribute zero. Hence
```math
 Y_{ij}=2L((q-3)s_{ij}+d_i+d_j),\qquad H_{ij}=2L(q-3)s_{ij}.
```
A pair using an unused label has $`H_{ij}\le0`$. Each contrast changes by less than $`bL`$ under $T$. Therefore a level separates **all** edges from all nonedges without knowing $b$. For bipartite graphs this supplies the required test. One may keep just positive levels in this argument. For $`q\le3`$ the cut using the pin and one class has size at most four after dropping unused labels, so enumeration of these small cuts covers that case as well.

**Two variations.** Include all levels of $`Y_{ij}`$ itself and of the following alternative. On the remaining $`v=2r-1`$ labels put $`R_i=\sum_{j\ne i}Y_{ij}`$, $`R=\sum_i R_i/2`$. Test
```math
 Y_{ij}-D_i-D_j,\qquad
 D_i=\frac{R_i-2R/(3v-5)}{2v-5}.                                 \qquad (7)
```
For $`q=v`$ and $`T=0`$ one has $`R_i=2L((2q-5)d_i+2D_0)`$ and $`R=2L(3q-5)D_0`$, so $`D_i=2Ld_i`$. This recovers the edges even with changes to the pin entries alone if the top fillers persist. The extra tests remain safe on the entire grid.

**Price.** Let $`w=dJ`$ and $`B=O(w+\log(2k))`$ be sufficient signed working width including all sums and cleared denominators. Sorting the incident entries can use pair comparisons and counts. Use one level for each possible pair value. On the two copies of each vertex indicating parity, form Boolean reachability by successively allowing one more intermediate vertex, with edges reversing parity. This costs $`O(k^3)`$ binary gates per level. A vertex reaching its opposite copy certifies a failed level. Otherwise the first vertex in each component determines the class by even reachability. Form the exact integer loss from the selected memberships and the entries. School arithmetic takes $`O(k^2 B^2)`$ gates per level, including (7). Across all pins and the three families there are $`O(k^3)`$ levels. Including all cuts through size four, $`g=O(k^6 B^2)`$ gates suffice. For $`r=3`$ use the constant number of subsets. The gate descriptions use $`O((g+N)\log(2+g+N))`$ bits, printable in polynomial time by the indicated loops. No division of a near-zero loss occurs.

Take the constant tap and the sign of this computed rejection bit. On the union in (5), the [shared payment](payment.md) has zero Gram error across the promises. It pays the actual folded distance minus the **same** positive shift with at most $`6N+4g`$ products, including the fold correction. The smaller lift there uses at most $`2N+4g+5`$ inequalities, or fix the rejection bit to zero by an equation. The same sign works across different admitted frames. In particular the [earlier interior copies](../cc-reflect-suffix/energy.md#many-literal-copies-in-the-interior) have $`b=2^\ell`$ and $T$ given by their low fields of total less than $`3d^2 2^\ell/(32r^2d^2)`$. All their tags and arbitrary signed names of their arrays work together.

## Hide the whole ring from these tests

Now take the original ring of $`m\ge3`$ segments with $`h\ge2`$ bits per segment, $t$ the smallest odd integer at least $h$. Require $`m(t+h)+3\le 2r-1`$. Use **all** $`q=2r-1`$ variables for forming bundles, including three isolated labels $I$ off the ring. On a segment the complete path has odd length if all $h$ bits are one, and even length otherwise. This follows from the [literal path construction](../cc-reflect/cycles.md#the-restriction). The extra isolated labels enter the same bundle formula and preserve both proofs.

Put $`A=2^{\lceil\log_2(8r^3+1)\rceil}`$ and number the $`M=m(t+2h)`$ possible edges from zero. Give present edges scales $`s_e=A^{2e+1}(1+A)`$, use $`a=3`$, $`b=1`$, $`T=0`$ and write $`Y^0`$ for this array. Put $`D=A^{2M+1}`$, $`U=AD`$. Use the new array

```math
 Y^*=Y^0+D\sum_{\{i,j\}\subset I}P_{ij}
                   +U\left(P_p+\sum_i P_{pi}\right).           \qquad (8)
```

The last sum runs over **all** variables. Both new blocks are genuine. The term multiplied by $D$ fits below $U$, even after including $`Y^0`$ which is entrywise less than $D$. The top block has at most $`2r`$ masks. All blocks are below $`A/2`$. The original [packing bounds](../cc-reflect/cycles.md#one-literal-per-bit) with two extra blocks still fit since $`(6r+3)6r\le d^2\le dJ`$. Use $C$ as the negative field and all other terms as positive. All varying raw digits are still literals or constants. The same holds on [packed binary and complemented Gray digits](../cc-reflect-suffix/walsh.md#the-two-lists) because there is no borrow out of the lowest block and successive blocks have a high zero.

Odd parity of the segment products remains genuine. At even parity choose the same coloring as before with the pin and all three isolated labels $I$ selected. The top block hits once or twice, each added pair twice. The loss remains $`-L`$.

**Necessity for every cut.** If the top block has positive loss before scaling, it has at least one unit. Each $`P_A`$ has integral mass, singleton weights and pair entries. Since $`U\gt L\max_{0\le j\le r}g(j)`$, even subtracting $C$ cannot pay for that. For zero loss on this block the cut must contain $p$ and no fillers, with one exception. Indeed let $j$ be the number of selected fillers.

1. Without $p$, the possible hits of $`P_p`$ force $`j=2`$ since one filler is dropped. But $`P_{pi}`$ can drop both selected fillers if $i$ is absent, or keep both if $i$ is present, giving zero or three hits.
2. With $p$, keeping two selected fillers is impossible, so $`j\le1`$. When $`j=1`$, selecting a variable would give three hits in some $`P_{pi}`$. With no variable selected, $C$ has one hit and every present edge has some $`P_{ij}`$ missing the chosen filler, giving strictly positive loss. There are always present edges.

Thus $`f_{Y^*}(S)\le0`$ requires $p$ selected and no fillers. Each present edge must be two-colored. Otherwise $`P_{ij}`$ has zero hits or $`P_{pij}`$ has three, costing at least $`s_{ij}L\gt L`$. Moreover all nonzero losses of the remaining positive masks with no fillers selected are at least $L$ before scaling. Hence there are **no zero cut losses**. For segment bits $`x_{ja}`$ and membership $`b_j`$ at successive terminals this gives the necessary identities

```math
 b_j\oplus b_{j+1}=\prod_{a=1}^h x_{ja}\qquad(1\le j\le m)        \qquad (9)
```

with cyclic subscripts. At least $m$ graph vertices on the complete cycle of length at least $`2m`$ must be selected. This also defeats all cuts of size through four when $`m\ge4`$.

**What the computed tests see.** The top block alone orders the pin strictly first at every other label. Its entries divided by $U$ are $L$ on $`pi`$, zero on variable pairs, $`(r-1)(r-2)`$ on variable-filler pairs, $`(r-1)^2+q(r-1)(r-2)`$ on pin-filler pairs and $`(r-1)(r-2)+q(r-2)(r-3)`$ on filler pairs. All lower blocks together are below $U$. Thus each other proposed pin removes the true pin. The true pin removes precisely the fillers.

For that true pin the three highest pairs in each of (6), (7) and the raw pair entries are exactly the three equal edges of $I$. For (6) the top block shifts all values by $`-2UL`$. The triangle adds $`DL`$ just on those edges, whereas every original contrast is at most its corresponding entry below $D$. The raw comparison is immediate. For (7), the top block disappears. The triangle changes $`R_i`$ by $`2DL`$ on its vertices and zero elsewhere. After a common additive constant, its contribution on the three edges is $`(1-4/(2q-5))DL`$ and elsewhere is nonpositive. The old contrasts lie in $`[0,D)`$. The gap is strict since $`q\ge18`$. Hence every nonempty level contains the triangle. At the empty level every variable is selected, violating the necessary coloring. These tests all miss every forbidden word of (8). The proof uses the rule of taking whole levels at ties.

**Interior copies.** One can also use $`2^\ell Y^*+T`$ with the [independent low fields](../cc-reflect-suffix/interior.md#keep-many-digits-independent) using the smaller reserve from [energy](../cc-reflect-suffix/energy.md#many-literal-copies-in-the-interior). Take $`\ell=w-(2M+3)\log_2 A`$ and free width $`\ell-\lceil\log_2(32r^2d^2)\rceil`$. Then $`T\in K`$ and $`\|T\|_1\lt 2^\ell/4`$. All nonzero integer cut signs persist and every entry is positive. The orderings across groups above persist as well. In (7), after dropping a common constant the perturbation of a score is bounded by $`(1+2/(2q-5))\|T\|_1`$. Ties among the three highest pairs can break. A bipartite level still uses only pairs in $I$, leaving all ring variables isolated and selected. At each fixed tag the literal property survives on both representations. These conclusions do not assume a full-grid answer for other perturbations.

## Verification and scope

[Overlap.lean](Overlap.lean) checks the variable contrast, the pin gap, perturbation margin, cut coefficients and degree sum. All five printed declarations use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The color and mask arguments, literal and interior constructions, charge and arithmetic sizes are by hand. [overlap.py](overlap.py) imports the [pinned cycle driver](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/cycles.py) from this checkout. It checks all 1,024 graphs on five variables at $`r=4`$ with permutations, cancellations and genuine perturbations, yielding 648 genuine cases, 376 strict and 376 restored ties across 26,409 tested cuts. For (8) at $`m=3`$ and $`h=2,3`$ it checks 576 names including 400 strict examples across 59,360 cuts from all three level rules. These runs do not enumerate every cut of (8). The sprint controls pass separately.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-features
python3 -B "$d/overlap.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Overlap.lean")
```

These are author calculations extending the earlier signed identity. No priority or independent verdict is claimed. The positive result is on (5), the counterexample concerns the named feature families. In particular a differently chosen level, graph transformation or product list can exploit the physical bits of (8).
