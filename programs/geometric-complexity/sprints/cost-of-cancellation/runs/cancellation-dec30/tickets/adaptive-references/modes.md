# All lengths at once in competing modes

A mode here means one selector with **all** its pairs still to be optimized, or one of the two endpoints. Its value $`f_i`$ includes all length and item choices in [the equal long chart (4)](adaptive.md#1-chart-and-accounting). Write $`F=\max_i f_i`$. Use [the signed charge (9)](adaptive.md#5-maximum-rank-with-the-adversary-moving-last), counting each physical maximum once. All ranks concern differences among a common family of probes. The reference can be **any** generic price, chosen after the graph. Probes too may be chosen after the graph within the stated domain.

The next two controls remove the limitation on how many positions of **either** list may be tied. Both allow every product, one common mode across all pairs, simultaneous dense table changes and degeneracies in all the private prices. The second improves the [tuple secants](secants.md) for two competing modes. It only needs codes for the modes. This gives fewer copies and polynomially bounded shift ratios for fixed separation.

## 1. Counting work when the unused offsets are low

Fix $`1\le b=O_A(\ell^7)`$. For large $n$ each payload has more than $b$ nonendpoint modes. In each payload $s$ independently write $`a_1\ge\cdots\ge a_{k_s}`$ for the mode **offsets** sorted by value. Define

```math
 W=a_b-a_{b+1},\qquad R=a_1-a_b,\qquad
 Q=\max(|X|,|Y|),\qquad J=E(2Q+\|C_s\|_\infty),\qquad
 \delta_s=W-R-2J.                                                   \qquad (19)
```

The maximum in $Q$ is over all private positive positions in the payload. The letters here are local to this section. Use the common open domain $`\mathcal V_b`$ where every $`\delta_s\gt0`$.

**Claim.** One signed graph with $`O_A(D\log D)`$ maxima gives the answer exactly on $`\mathcal V_b`$ and a lower estimate everywhere. A supplied all-price graph with $G$ maxima can be preserved on all prices at cost $`G+O_A(D\log D)`$. Both designs have

```math
 b(B-1)E(p^2-1)\ \le\ \max_{\text{common lists}}\mathrm{rank}\,Z
 \ \le\ bL+O_A(bL/p)                                                 \qquad (20)
```

on that domain, for every reference. The lower inequality concerns the particular design below with separate trees in its $b$ positions.

**Construction.** Sort the offsets as ordinary real numbers to find the order statistics. Compute a mark on each original mode of offset $a$ by clipping $`a-a_{b+1}`$ to $`[0,W]`$. When $`W\gt0`$ exactly the top $b$ modes are marked with $W$, even with arbitrary ties inside each part. Gather the records in this group first and in order of their original names within it. Use [scaled record comparisons](reads.md#2-operations-on-lists) on the marks and names, with scale $W$. Carry the offset relative to $`a_1`$ and all the private scores, clipped to $`[-W,W]`$. This computation, including the ordering, is entirely private.

Compute (4) separately on each of the first $b$ records with its carried relative offset and the original common tables. In each pair take a separate tree maximum of the positive cells before comparing with the border. Denote the maximum of these $b$ results by $T$. Use the payload value

```math
                         g_s=a_1+\min([T]_+,[W-R-J]_+).              \qquad (21)
```

Each true mode value is between its offset and that offset plus $J$ by the option of zero lengths. If $`W-R-J\gt0`$, then $`W\gt R`$ and $`W\gt J\ge Q`$. All carried fields in the first $b$ records are correct and no omitted mode can beat $`a_1`$. Thus $T$ is the exact payload excess above $`a_1`$, between zero and $J$. If $`W-R-J\le0`$, (21) just returns $`a_1`$. On $`\mathcal V_b`$ the last cap is strictly above $J$. Take $g$ to be the maximum of all $`g_s`$ and the endpoints. This proves the scalar assertions, including every tie. For preservation with arbitrary supplied $`f=F`$ use $`g+[f-g-[\min_s\delta_s]_+]_+`$. On the tested domain the outer hinge strictly rejects the entire supplied graph.

**Work and rank.** Sorting marks with $`O(Ep)`$ fields costs $`O_A(MEp\ell^2)`$. Computing the original private prices costs $`O_A(D\log D)`$ as in (4). The remaining comparisons cost $`O_A(L+bL)`$, including the bounds and all $b$ complete evaluations per payload. In (9) the private work has zero mixed slopes at every reference. The mixed bound circuitry sends no load through a strict cap on any tested probe. The inactive correction also sends none. What remains is at most $`b(B-1)E((p+1)^2-1)`$ within the pairs, plus $`O(bB)`$ final comparisons. This gives the upper inequality.

For the lower inequality keep the same selected modes and the same record order. Every positive tree has distinct disjoint leaves with the original table coordinates, so every inner gap has nonzero mixed slope even at references with failed gathering. Choose any one record as winner and vary only one pair's winning cell as in [the direct-tree calculation (12)](adaptive.md#6-what-the-adaptive-reference-does-defeat). Within the gathered group all offsets can vary independently once the unused offsets are low enough. Use positive scores strictly above the border, so the loaded tree has unit load. This gives (20). Both sides can stay crowded by using small cell differences and small, strict preferences among nearly tied positive lengths.

**Coverage.** Take any bounded family on which, per payload, the union of winning modes has size at most $b$. Fill these sets out to $b$ modes. Lower only the other offsets by one sufficiently large common constant. This puts the entire family in $`\mathcal V_b`$, preserving the value and every winner. It leaves **all** the private lists and tables and all the chosen mode scores unchanged, including at losing prices. In particular the graph works on full neighborhoods of representatives of **all** faces supported by up to $b$ modes per payload, of arbitrary dimension. Their endpoint, item, length and mixed ties can be simultaneous. This includes every face on two selectors at $`b=2`$, even when all $p$ positive lengths are tied on both sides in every pair. The same graph works for all choices of these selectors. The translation exhibits the covered prices. No information about it is supplied at evaluation time.

With $`b=\lfloor\ell^7\rfloor`$, (20) reaches $`\Theta_A(D\log D)`$ at counting cost. With $`b=2`$ it is $`(2+o(1))L`$. When all offsets in one payload coincide, $`W=0`$ and (21) can lose even for a unique winning mode separated from every other one by its private scores. The offset condition is substantial.

## 2. No change of prices in the tested regions

Use $`H_0`$ and $H$ from [the length chart norms](secants.md#1-statements-and-quantifiers). Fix any $`0\lt\eta\lt1`$. Assume an arbitrary supplied all-price graph with $G$ maxima for (4). There is a new exact graph costing

```math
                 4G+O_A(D\log D),\qquad
                 \mathrm{rank}\,Z\le 2L+O_A(L/p)                      \qquad (22)
```

where the work includes all prices and the rank bound holds on all probes with $`H_0\gt0`$ and **at most two modes** satisfying $`f_i\gt F-\eta H`$. There is no lower bound on the gap between the two modes. There is **no condition at all on the gap between length tuples in a mode**. Any compact normalized family with a uniform positive gap to the third mode and positive private norm can be handled by choosing $`\eta`$ small enough. This includes entire neighborhoods of fixed wall points with arbitrarily many competing lengths. The cost is independent of $`\eta`$. Once the graph has been fixed, the bound holds for the entire stated domain, including simultaneous approaches to its two-mode walls.

### Two scalar readings

Number the $`m'=M+2`$ modes including endpoints from 1, with $`a_i`$ now denoting the corresponding price offset. Set $`\epsilon=\eta/(2m')`$. Write $`F^\pm`$ for calls after shifting these offsets by $`\pm i\epsilon H`$ respectively. Only the actual offset and endpoint inputs are changed. Use the two numbers

```math
             y_+=(F^+-F)/\epsilon,\qquad y_-=(F-F^-)/\epsilon.        \qquad (23)
```

This uses three evaluations. For the close set $`S=\{i:f_i\gt F-\eta H\}`$, every outside mode is still below a true winner at either shift since the maximum relative gain is less than $`\eta H/2`$. If a winner has the largest name in $S$, then $`y_+=iH`$ for that winner. If a winner has the smallest name, $`y_-=iH`$ for it. This follows by comparing the shifted values. Thus when $`|S|\le2`$, **every winner** is read exactly on at least one side. In fact the result holds whenever all winners are such extremes, even among many close modes. One of the two numbers can be between names or indicate a wrong mode. The construction must tolerate that.

### Decoding, charges and exact verification

For each number $y$ independently form

```math
 t_i=[H/2-|y-iH|]_+,\qquad b_i=\min(H,4t_i),\qquad
 P=\max_i t_i-H/4,\qquad d_i=[t_i-3H/8]_+.                          \qquad (24)
```

For $`H\gt0`$ at most one tent is positive. If $`P\gt0`$, it gives exactly one flag $`b_i=H`$, the others zero. If $`d_i\gt0`$, also $`P\gt H/8`$. When $`y=iH`$ we have $`d_i=H/8`$. When $`H=0`$ all flags, charges and prices in the length chart are zero.

For each payload $s$ gather a **single** array of private scores. For each mode feeding $s$ and every one of its private coordinates $x$ (offset included), use

```math
               R(x,\min(b_i,H_0),H_0)
```

with the [two-hinge read (15)](secants.md#3-a-decoder-with-at-most-one-private-switch-exposed-at-any-reference). Sum across these modes in each array position. Read endpoint scores by the same rule. On discrete flags these give the correct record of the chosen mode and zeros elsewhere, including when $`H_0=0`$ by direct substitution.

On the gathered array for each payload compute the full maximum (4) for that one record with **all original mixed cells**. Denote it by $`v_s`$. Set $`K=3E+2`$. Each true mode value has magnitude at most $`(K-1)H`$. On discrete flags this bound applies also to the zero records evaluated with their respective tables. Form

```math
 g=\text{sum of the two endpoint reads}
        +\sum_s R\left(v_s,K\sum_{i\to s}b_i,KH\right),\qquad
 \widehat g=\min(g,-KH+24K[P]_+).                                   \qquad (25)
```

When $`P\le0`$, the cap is strictly below $F$ for $`H\gt0`$. When $`P\gt0`$, $g$ is an actual mode value. When a mode is charged by $`d_i\gt0`$, the cap is strictly above its value and $`\widehat g=f_i`$. Hence the two $`\widehat g`$ values are always lower bounds and every charged mode is present at its exact value.

Use a fourth call $`F^\circ`$ lowering offset $i$ by $`d_i^++d_i^-`$ from the two readings. Return

```math
                 \max(F^\circ,\widehat g_+,\widehat g_-).            \qquad (26)
```

This equals $F$ **everywhere**. An uncharged winner is still available in the fourth call. A charged winner is in (25). No call can raise the true optimum in (26). On the tested probes every winner is charged, so $`F^\circ\lt F`$ strictly. This also works when both extremal readings name the same winner.

### The signed payment

All additional operations apart from the four supplied copies and the original private chart use $`O_A(MEp+L)`$ comparisons. At a tested probe the fourth call receives zero net load. Every loaded output in (25) has a valid discrete flag. Its cap is either slack or coincident with the correct score. At persistent equality choose the score slot. At other ties use the coherent branch of the entire graph in a neighboring generic cell. Each true winner is charged with strict slack in at least one reading, so the fourth call stays strictly rejected and a strict valid winning read remains available nearby. At an isolated cap contact with another read, a strictly binding cap is below $F$ and cannot be loaded. At persistent contact implement the minimum as $`g-[g-\mathrm{cap}]_+`$ with slot zero at equality.

The strict and matching bits of each loaded pair (15) give **zero net adjoint** to the control of that read. This holds first for the payload read in (25) and then, with arbitrary outgoing loads, for each private read. Hence no load goes to the first three supplied calls through the decoder or to the mixed norm via those controls. The calculation of $`H_0`$ is private. This proves silence by reverse propagation even if the four copies are expensive.

At any reference with $`H\gt0`$ at most one tent per reading can be positive. All other private masks then use the identically zero flag on a generic branch. Their gaps have zero mixed slopes. At most $`O(Ep)`$ private read hinges per reading remain, including the entire array of a possibly fractional selector. For each reading there are $`(B-1)E((p+1)^2-1)`$ pair comparisons, $`O(B)`$ payload and endpoint operations, and a constant number of final cap and choice hinges. The upstream tent, norm, verification and charge computations have zero adjoints on every tested probe wherever they use mixed inputs. This gives (22) by counting all remaining columns. At a degenerate reference take one neighboring coherent branch to define the baseline. Differencing directly from the reference adds at most one row dimension. Equation (9) still measures the net mixed-gradient changes.

**Boundary.** At fixed $`\eta`$ put three modes close, with the middle name winning strictly but by less than $`\epsilon H/2`$, and keep the other modes well below. The positive and negative readings can then both miss the winner. For example use consecutive names, equal values on the two flanks and a middle advantage $`\epsilon H/8`$, fixing $H$ with an unused negative endpoint. Both readings lie within $`H/8`$ of the respective flank names. The middle mode receives no charge and (26) must use the fourth call. Perturbations preserve this failure. The computation remains correct. This is the first unresolved obstruction for these tests, even with an arbitrarily small fixed $`\eta`$. No size bound on the supplied graph has been assumed or obtained.
