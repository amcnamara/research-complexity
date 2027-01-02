# Both changes on the same edge

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Use the [mixed difference matrix](mixed.md#quantifiers-and-tradeoff) with arbitrary valid separating readings. Now restrict **both** pairs of changes to one and the same physical edge $e$. Other bits on each input stay fixed under its own change. Write $`a_e`$ for this restricted rank. Changes still toggle only two or three bits. Products responding on opposite sides of different edges cannot by themselves supply these ranks.

Use $R$ for the mask size in the [registered problem](../../../../MODEL.md#the-registered-test) and $W$ for its unsigned field width. For any polynomial inequality budget, outside a set of $`O(\log^2 R)`$ labels, **every edge** satisfies

```math
               a_e=\Omega\left(\frac{W}{\log^4 R\,(\log\log R)^3}\right).      \qquad (1)
```

The exceptional labels may depend on the lift and readings. So many distinct physical inequalities must have both changes on each indicated edge. Their lists may overlap arbitrarily.

More precisely take $m$ a sufficiently large power of two, $`d=\binom{3m}2`$, $h=20d$ and $`R\ge4h`$. Fix **any** matching of $h$ edges. Even with all bits off that matching frozen to one common pattern, for some absolute $`c,\eta\gt0`$,

```math
         \max_{e\ \mathrm{in\ matching}} a_e
           \le \frac{c W}{m^4\log^3 m}
                \quad\Longrightarrow\quad s+1\ge 2^{\eta m}.          \qquad (2)
```

Here use the restricted ranks for the pattern constructed below. One can impose a common pattern on both inputs off the matching. Within the matching, on other edges the row and column need not agree with one another. Taking $m$ the next power of two above a sufficiently large multiple of $`\log R`$ proves (1). Indeed the graph of edges failing the bound cannot contain a matching of size $h$. Endpoints of a maximal matching cover that graph.

## Check of the forward section

I use the [matching report at the requested revision](https://github.com/amcnamara/research-complexity/blob/341d4801438637e3fe9bd29a34c7028cf0ab8ca6/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports/2027-01-02-matching.md). Here only the forward construction for genuine inputs and strict cut losses is needed. Specialize the two controls to zero. No inverse or assumption about lifting from a free input is used. A separator for the full promise must already work on this subtable.

Use $3m$ variables with literal labels for each sign, markers always selected, and fillers never selected. Give each occurrence below its own label. Keep both signs of every variable, at least two markers and at least $R+2$ fillers. There is space because the matching uses $`2h\le R/2`$ endpoints. For the designated cuts $x$ of these variables the homogeneous reading of one edge with endpoint choices $u,v$ is

```math
             B(u,v)=1/\binom R2-(u+v)/(R-1)+uv.
```

For each small edge $ij$ use the polynomial

```math
                 2-m x_i-m x_j +m^2 x_i x_j-m x_i x_j .
```

Each of the five signed powers times a product $uv$, with a marker for one, uses four matching edges. Assign endpoint choices $(u,v),(u,0),(0,v),(0,0)$ and signs $+,-,-,+$ times that coefficient. These are disjoint **physical** edges. The four readings sum with signs to $uv$. Multiplying by the small input value $`Y_{ij}`$ on each group defines a vector $`\Delta(Y)`$, with zero total mass. The total designated loss is $m(m-1)$ times the small homogeneous cut loss by expansion. In particular a genuine atom on an $m$-set hitting $j$ selected variables has image reading $m(m-1)(j-1)(j-2)/2$.

Here is the kernel check used to get genuine outputs. For the large mask size take the list of all completions by fillers of the following patterns.

* One or two markers, or a marker and one literal.
* A complementary pair, alone or with a marker or any third literal.

Each is tight for every designated cut. Their sum $C$ covers every edge. They span the kernel of the designated readings. Indeed if an edge functional vanishes on these masks, swap two fillers. The differences on their incident edges to other fillers have a common value $z$, by exchange under one marker. Each marker difference is $-(R-2)z$. Using two markers gives $-(R-1)z=0$, and one marker with one literal then kills the literal differences as well. The functional is invariant under filler permutations.

Consequently, modulo the list, a completion $[U]$ depends only on its nonfillers. Evaluating by the annihilating functionals gives quadratics in their indicators, since the number of fillers is $`R-|U|`$. It suffices to span by the empty pattern, singles and pairs. All clique vectors span the original space by exchanging vertices over every common core and then equating edge coefficients. For complementary literals $i,k$ expand the zero third differences with a marker and with another literal $j$. They give $`[i]+[k]=[\varnothing]`$ and $[i,j]+[k,j]=[j]$. All copies agree modulo these relations, since one can use a common opposite. Pairs on one axis reduce to zero or a singleton. Thus the quotient dimension is at most $1+3m+d$. The empty pattern, negative singles and pairs of negative literals on distinct axes give respectively the constant, first and square-free second monomials under the designated readings. This proves the kernel claim. The [later wording clarification](https://github.com/amcnamara/research-complexity/commit/04b9610cfb05ceb03bec7b2130abf69ba5695325) does not change this use of the argument.

Set $`b_0=\lfloor W/4\rfloor`$ and use the large output

```math
                  2^{2b_0+R^3} C+\Delta(Y),\qquad 0\le Y_e\lt2^{b_0}.
```

For a genuine input, replace each small atom by its positive literals, completed by fillers, with $m(m-1)$ times the old weight. This genuine vector has exactly the readings of $`\Delta(Y)`$, and entries at most $`2\sum Y_e`$. The difference is in the kernel. Inverting a nonsingular minor of the binary list bounds every basis coefficient by $`(\binom{3R}2)!\,2^{b_0+O(\log R)}`$, strictly below the displayed center weight for large $R$. Thus all negative coefficients can be absorbed. Every designated strict loss stays strict, and entries are positive. The center entries use $O(R)$ bits before shifting. The variable part uses at most $`b_0+2\log_2 m+1`$ lower bits in each field. This fits and does not overlap the center. The sign of a coefficient only exchanges the two lower fields.

The fixed pattern off the matching can be generated in polynomial bit work by counting completions of each pattern through each edge by binomial coefficients. All coefficients copying low digits are zero or one. The proof uses no enumeration of a hidden law by the proposed lift.

## Independent names of the copies

The important freedom is to give **each of the 20 copies its own encoding**. Copying identical bits on all of them would only control interactions between different edges.

Use the [mixed proof](mixed.md#preparation-from-the-earlier-argument) with the following simplifications on the small side. Keep $g,L,b,t,T$ and use block width $`W_0=t+1+\lceil\log_2(2m+3)\rceil`$ and $`B_0=\lfloor b_0/W_0\rfloor`$. Use all $3m$ labels, with $m$ pairs and $m$ neutral variables. A row selects one per pair. Reference masks are the $m$-sets themselves, so $`U_A=v_A`$. Use all $d$ edges. In each block take the common tight background covering every edge once or more by $d$ masks as in [the background construction](../cc-adversary/reservoir.md#a-background-tight-for-the-whole-table). Each edge value lies in $[1,d]$. Use the same basis, four extra masks, anchor, trade and negative increment from [the three neighboring arrays](mixed.md#reference-columns-and-the-three-neighboring-arrays), with no marker, helpers or padding needed here. Every active increment fits $[0,T]$, and both genuine neighbors and the forbidden row map as proved above.

On physical edge $e$ work in its own shifted positions, exchanging field roles for a negative coefficient. Use the [switch projection](mixed.md#preparation-from-the-earlier-argument) with **only forbidden differences on this same physical edge** and with the common fixed pattern off the matching. These switch vectors projected on differences have rank at most $`a_e`$. Indeed an equivalent change on a single copy in a genuine reference array is still required and realizes that switch. For instance, use just the repeated common small background before choosing the active block.

Set $`J_1=2(t-b)`$ and

```math
 l=8\lceil\log_2(8hJ_1\,2^m T^h)\rceil.
```

On **each** matching edge use $`8lJ_1`$ rounds of the distinct-position extraction on that edge alone. One position now means a block of this copy. This removes at most $`8lJ_1 a_e`$ positions on that edge. Under (2), fewer than $`B_0`$ small block indices are removed in total. Indeed $`h=O(m^2)`$, $`l=O(m^2\log m)`$ and $`B_0=\Omega(W/\log m)`$. Choose a single untouched index for all copies. This sum counts positions used in a construction, never physical inequalities of the lift.

On this common index independently use the [uniform low digits](mixed.md#average-active-digits-before-testing-a-row) on each physical copy. Their mean bit vector is still affine in the small increment, since a shift and exchange only relabel bit coordinates. The centered expansion (4) of that proof holds on every copy separately. For a switch on $e$, its coefficient has mean zero **conditional on the choices on all other copies**.

## Choosing orientations under conditioning

Use four groups of $l$ pairs of rounds per active switch as in [the paired argument](mixed.md#pairing-two-expansions-absorbs-arbitrary-offsets). Draw signs independently. To bound failure for a given edge $e$, first fix the orientations on all other edges. Also fix the row and the low digit choices on the other edges. For this context each offset in (5) of the mixed proof is independent of the entire name on $e$, since elementary changes there connect all the relevant names. The two signs of each pair on $e$ are still fair and independent. Thus missing a favorable pair in a particular group in this context has probability at most $`(3/4)^l`$. This holds after averaging the exterior orientations as well. There are at most $`4hJ_1\,2^m T^h`$ events to cover. Their union has probability below one. No independence between the failure events on different edges was assumed.

Fix the successful starting orientations. For each row and each switch choose a favorable pair per group **after** seeing the other copies' low digits. Its midpoint can depend on that context. Conditional mean zero of the switch coefficient allows subtracting that midpoint exactly. The four disjoint pairs therefore pay twice the absolute conditional contribution. Average over the other copies and sum. All switches used for the discounts can be made together at the genuine anchor since the expansions use disjoint positions. This gives [inequality (6) of the mixed proof](mixed.md#pairing-two-expansions-absorbs-arbitrary-offsets) on the large lift. The reference columns are fixed averages before choosing a row. The [same final table proof](mixed.md#price-the-same-physical-inequalities-once) applies with every row good. In particular it uses the physical products **once**. This proves (2).

## Scope and verification

The [shared lift](common.md) uses only $8W$ local transition slots per edge that can respond on both sides, on all matchings simultaneously. This is consistent with (1). An arbitrary product may also respond on many edges at once. Even on disjoint matchings these ranks cannot simply be added as an inequality count.

[Edge.lean](Edge.lean) proves the atomic coefficient identity and the finite conditional centering bound. Use [the pinned command](contrast.md#checks-and-scope) with `Edge.lean`. Only `propext`, `Classical.choice` and `Quot.sound` occur. [edge.py](edge.py) checks 4,096 small rows, 5,020 independent names, 1,792 exterior contexts and six budgets by exact arithmetic. Run `python3 -B edge.py`. I also replayed [the source control](../../reports/matching_slice.py) with the code at `341d4801438637e3fe9bd29a34c7028cf0ab8ca6`, giving 232 tight patterns of rank 62 with four remaining directions and 55,296 scalar readings. These are component checks. Neither the matching construction nor this deduction has an independent verdict here. Priority is open.
