# A large transient inside one trace, removed at the same cost

Use [the paired projection, (1)–(5)](control.md). All claims concern the actual split of the displayed physical graph, with its negative support (4). Use the whole visible list and allow any single compatible slot policy per column. We give an order with one cut of rank at least

```math
                  K=M\sum_{\{c,d\}\in\mathcal P}p_c\lfloor p_d/2\rfloor .          \qquad (6)
```

For the counting-size examples in Section 4 of the control this is $`\Theta(D\log n)`$. The witness can use columns **within one preselected tag trace**, and the boundary rows can all have **exactly the same target winners**. The same graph in serial order has peak at most $D$ on all prices. Changing the grouping at no extra cost gives small rank on that refinement chart in **every** order. This conflict comes entirely from the mixed length tables, even with all item sorting decisions frozen.

## 1. Which labels and which cut?

In each mode and each matched pair, group the interior length cells

```math
              (i,j),\ (i,j+1)\qquad
               (1\le i\le p_c,\quad j=1,3,\ldots,\quad j+1\le p_d).
```

Use the maximum of their two scores, implemented as the second score plus the hinge of first minus second. Call this hinge a leaf. All other cells are singletons. In the list of blocks put the singleton $`(0,0)`$ first and another border singleton last. Given block values $`L_1,\ldots,L_l`$, use

```math
 r_1=0,\qquad r_j=[r_{j-1}+L_{j-1}-L_j]_+,\qquad m_j=L_j+r_j.        \qquad (7)
```

Thus $`m_j`$ is the running maximum. A grouped block includes just its own leaf with coefficient one. No two grouped blocks use the same hinge. For the high cut, complete all item calculations and all leaves in every mode before any reductions (7). The other order finishes each pair before the next and reduces modes serially as in [the control](control.md#3-a-single-order-for-all-simultaneous-prices). These are two orders of the same graph including all bypasses. The gap at the cut uses no independent gate for an affine score.

## 2. A separate bend for every leaf

Start at any array with all lengths tied. Choose distinct item prices in each list within the tag gaps and retune the anchors. Thus the sorted formulas have strict branches. Keep items and aggregate prices fixed throughout this row test. Increment each length score by a private shift zero at length zero, using successive anchor differences. Keep all mode offsets and endpoint prices at zero.

Choose an individual leaf at mode $`\alpha`$, pair $e$ and cells $`(i,j),(i,j+1)`$. Give the modes with its payload block distinct positive numbers $`v_\gamma`$. In each such mode shift the first chain's positive lengths by $`-H`$ and the second chain's positive lengths $u$ by $`-H+v_\gamma u`$, with $H$ large. In every other pair or singleton penalize positive lengths sufficiently to force zero. In (2) set the **one common** entry $`C_{se}(i,j)=v_\alpha+x`$ and all others zero. Use $`x=-\epsilon,0,\epsilon`$, with $`\epsilon`$ smaller than all distinct spacings and positive values. Scale all shifts and table changes together toward zero as much as required, scaling $`\epsilon`$ accordingly. Every mode wins at zero lengths and nowhere else, tied with the endpoints. This works because every item price is negative at length zero. All these are actual arbitrarily small refinements.

The selected gap is $x$. Every other leaf stays affine in value on the triple. Indeed even the leaves seeing the same two cells in other modes have gap $`v_\alpha-v_\gamma+x`$ of constant strict sign. All earlier sorting hinges are constant. With $a$ the incoming nonnegative load on a hinge of value $h$ at gap $s$, and $b$ its first-slot load, the sum of its two physical slot payments is $`ha-sb`$. Hence the row second difference with coefficients $`(1,-2,1)`$ at the chosen cut is exactly $`\epsilon a`$ for the chosen leaf, as a vector on columns. At the final cut it is constant across columns since the raw price triple is affine. This is cancellation in the numerical table. The argument would fail if the column policy changed between rows or cuts.

## 3. A forced change of incoming load

Use the negative split recurrence [payment-cuts (1)](../payment-cuts/cuts.md#1-the-graph-and-the-loads) at `d6ccfbb2e904e947e8e6b5252310d4389e23e07e`. For an internal leaf in block $j$ the only direct consumers after affine expansion are the gaps of $`r_j,r_{j+1}`$, with coefficients $`-1,+1`$. Therefore

```math
              a_{\mathrm{leaf}(j)}=\beta_j+b_{j+1}-b_j,              \qquad (8)
```

where $`\beta_j`$ is column-independent and $`b_j`$ here is the first load at $`r_j`$. For $`2\le j\lt l`$, $`r_j`$ occurs only in the next comparison with positive coefficient one, so $`a_j=b_{j+1}`$. With strict comparisons, $`b_j`$ is the terminal load $`a_l`$ when the final winning block is strictly before $j$, and zero otherwise. This follows backwards by multiplying by the old-record bits of (7). In particular $`b_{j+1}-b_j`$ is $`a_l`$ exactly for winning block $j$ and zero otherwise.

Now take one leaf and expose two columns near the original tag array, each with both endpoints tied strictly above $F$. Use $`C=0`$ for **every** selector. Make the designated mode strictly win the base and keep all other mode comparisons strict and unchanged. In its designated pair choose the first cell of the leaf as unique winner in one column and the initial singleton as unique winner in the other. This is possible just by private length shifts. Separable row and column shifts can favor any specified cell, with other sums made distinct by generic small changes. In particular the zero-at-zero normalization loses no choice since common constants can go into the mode offsets. Other pairs can have fixed strict winners. Choose the mode offsets to give identical strict ordering of mode totals. All changes can be made arbitrarily small. The last endpoint gate is separate.

At these columns $`a_l\ge1`$ in the selected pair. In the signed graph the derivative of $F$ with respect to the terminal hinge, holding that hinge as a variable and fixing subsequent branches, is one. It is the difference of the loads on its positive maximum in $`P_F,N_F`$, since the subtracted part of that hinge depends only on earlier labels. In (4) those nonnegative loads add. Their sum is the same for the two columns since all later choices in their dependency paths agree. The other pairs have unchanged block and outer choices as well. Thus by (8) the difference of the entire vector of leaf loads is supported on the single selected leaf and is positive there.

Every negative column used this way is uniquely exposed in the open wall. All comparisons except the unloaded endpoint equality can be made strict, including the inverse sorting comparisons. At distinct keys the tag difference is between one and the list size minus one times their gap. If a different compatible realization was selected anywhere for the same projected column, its slack is still zero at this exposing price. Every slot with positive load must therefore win there. Reverse induction forces the same loads. Both columns are in the same original tag trace by the finite strict gaps to all vertices outside that trace. The same reasoning works starting at the canonical tagged row with item coincidences by making the initial strict perturbation sufficiently small.

Contract the row differences of Section 2 with the column differences just constructed. The resulting $K$ by $K$ matrix is diagonal with strictly positive diagonal at the high cut. It is zero at the last cut. This proves (6) using a submatrix test on the common table. Even though many modes use the identical raw table, they give distinct bends in these rows.

## 4. Regrouping the comparisons

Use (7) on **individual** cells instead. A table with $s$ cells costs $`s-1`$ physical maxima in either design. The direct dependence of future score reductions on processed reduction hinges now passes through at most one scalar per pair and mode in every order. The mode maximum is itself one running reduction, and a completed mode needs at most its partial sum across the cut. The same reasoning covers unmatched chains. Thus the part of the signed crossing matrix on processed reduction and output hinges has rank $`O(Mh+1)`$ for every order.

Restrict rows to the above refinement chart, or any neighborhood of a strictly sorted tagged row where each sorting and return branch stays fixed. On these rows all processed item-computation values are linear in the raw prices. In the exact [cut identity (2)](../payment-cuts/cuts.md#1-the-graph-and-the-loads) their contribution is already in the raw column span. Therefore every cut has rank at most $`d+1+O(Mh)\le D`$ for large $n$. This local assertion allows all visible columns. The serial assertion holds globally. A collection of different tag arrays need not share the same sorting branches, so the every-order estimate has a smaller row scope.

## 5. Replay

Run `python3 -B pairs.py` here. [The replay](pairs.py) uses [the split](../payment-cuts/split.py) and [threshold calculation](../payment-cuts/panels.py) of the pinned parent. The small tests replace the asymptotic sorter by insertion comparisons. Each compares 62 additional signed price vectors with explicit item enumeration and uses both compatible deterministic and fractional endpoint choices. All column probes are checked to have zero payment at the original tagged tie. For each leaf the code takes the row and column differences of actual slot payments, checks the diagonal and checks its disappearance at the last cut. It also computes all prefix ranks on these finite rows and the listed column samples by exact elimination.

| Anchors and items by chain | Modes | Labels | Column probes | Diagonal rank | Grouped peak, final | Serial peak, final | Ungrouped peak, final |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| (2, 1), (2, 1) | 2 | 71 | 18 | 4 | 7, 4 | 6, 4 | 3, 3 |
| (2, 2), (3, 1) | 3 | 163 | 36 | 6 | 9, 4 | 6, 4 | 3, 3 |
| (3, 1), (4, 1) | 2 | 145 | 40 | 12 | 19, 8 | 14, 8 | 7, 7 |

The grouped and serial samples have identical projected negative slopes. The ungrouped graph computes the same scalar and may have a different negative support. The samples certify lower bounds on the measured peak. General upper bounds and the all-policy claim come from the proofs.
