# A tradeoff for the actual hard intervals

Keep [the ordered Lift2 host and prices](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds). The split trees, labels, requests, matching and singleton charge on the first core vertex are fixed. On $P=16v$ raw ports require one zero-error nonuniform circuit accepting all of $U$ above coherent assignments of binary edge addresses and rejecting all of $V$ below common two-entry table columns satisfying the charged equations. Count every physical binary AND, binary OR and unary NOT once, including complements and all shared work. Constants, wires, inputs, depth and fan-out are free. Put $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Use $`X=U\cap Z,Y=V\cap Z`$ for the disagreement $Z$ of [the reviewed regional pair](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). The lower inputs for the examples are the original [induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing).

## Bins of one implementation

Let $`s\le B=P^8`$ be its physical size. The argument also works at $`B=P^a`$ for any fixed $`a\ge1`$ with the task price chosen accordingly. In **any one topological order** use the actual inputs of the $k$ NOTs, earliest most significant, to form $p$. This word increases weakly on comparable inputs by positivity at the first differing digit. As in [the certified interval test](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-certified-windows/plateaus.md#fixed-decision-and-quantifiers), let $D$ be the maximum number of disjoint integer intervals $(l,r]$ with $`0\le l\lt r\lt2^k`$ satisfying
```math
 \mu(X_{p\ge l},Y_{p\le r})\gt B .
```
Here $`\mu`$ denotes minimum positive binary size to accept the first set and reject the second. The [minimum rule](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-packed-drops/packing.md#minimum-rule) gives a partition of $`[0,2^k-1]`$ into $D+1$ consecutive **bins** $[l,r]$ with a positive circuit of size at most $B$ for each corresponding pair of tails. Indeed greedily hit at the least remaining right endpoint and cut just before each hit. At a single label use the comparison to that label, returning the answer on ties. Clamp NOT outputs to the complements of its digits and fold back from the decision by OR at proposed zeros and AND at ones. This uses at most the original $s$ gates. Thus $`2^k\ge D+1`$.

## Conditions on the tests

Use $`m\le P`$ tasks. For each there is a top setting, a family of successful donors below it, and failures also below it. Each substitution from the product uses constants or uncomplemented logical wires for every raw input. Repetition is allowed. All successful combinations, including any use of tops, give $X$. Replacing one setting by a failure gives $Y$ with any successful background. Assume no positive circuit of size $`P^{a+6}`$ separates the donors from the failures in any task. The argument permits arbitrary additional common coefficients and interleaved equations in the physical feasibility problem. The required independence is of the **permission substitutions and the signs just stated**. For actual examples see [the earlier placement](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-opposite-cuts/placement.md#hard-tasks) with all pairs closed and the two controls fixed. It gives $`m=\Theta_a(P/\ell)`$ by increasing one fixed task constant.

Group the tasks in any $d$ nonempty lists of lengths $`m_i`$, each in any reinstatement order. A grid point specifies the number of initial donors restored to top on each axis, the other tasks staying at their donors. Thus the grid is a product of increasing chains of lengths $`n_i=m_i+1`$. All its points are positive. We may change grouping, placement, order and cuts after fixing **the same circuit, NOT order and bin partition**.

### Almost every point has strict neighbors

There is a choice of the donors for which at least a $`1-2dP^{-4}`$ fraction of all $`\prod_i n_i`$ points have a different bin from **every** adjacent grid neighbor. Call such points good. This includes grids of exponential size. Since $p$ is increasing, a good point is even incomparable to every other point in its bin. A comparable pair in the same bin would keep that bin on the entire interval between the points.

For each task separately choose a probability measure on donors under which any positive test of size at most $B$ rejecting every failure accepts less than $`P^{-4}`$ mass. Repeatedly remove at least that fraction of the remaining donors if possible. Exhaustion would give an OR of $`O(P^5)`$ tests, by the $`2^P`$ bound on different raw settings for the permission tasks, contradicting the price. For the abstract statement one can assume at most $`2^P`$ different donors per task, as in the examples, or just the indicated law.

Draw the donors independently. For one adjacent pair, fix all donors other than the changing one. At the top end take the separator of the bin containing that label. Every failure has label at most that top label by monotonicity. Hence the substituted separator rejects every failure. A donor ending in that same bin must pass it. This has probability below $`P^{-4}`$. Sum over neighbors of a uniform point and take a realization with at most the expected number of bad points. No union bound over the entire grid was taken. This choice may depend on the lists. Taking $d=m$ gives a **single** cube of donors for subsequent analyses of all partitions of the inputs on that cube.

There is also the baseline $`D\ge m`$ by a single chain. For each step of the descending chain, choose a donor missed by the current bin separator. This works for any past and choice of the next fresh task.

## Count through the first varying digit

For each occupied bin $J=[l,r]$ use the common bit prefix of $l,r$. If they differ, keep also the **first** digit where they differ. Take only the computation of these NOT inputs. Replace every earlier NOT output feeding them by the complement of the corresponding prefix digit. Omit descendants irrelevant to those inputs. This is an ordinary positive DAG, defined on the entire grid. Its prefix agrees with the prescribed one exactly when the actual prefix does. In that case the split digit, if present, is also correct. This is just induction along the NOT order. A singleton bin retains all digits.

Classify gates by the axes of the raw paths reaching them on this clamped DAG. Delete constants if desired. A pure nonconstant wire belongs to a single axis. A mixed gate has at least two axes. Thus the first gate joining different axes is mixed. Every wire from a pure part into a mixed gate on axis $i$ has at most one threshold on that axis, even if its circuit before clamping used many signs. Let $`b_{iJ}`$ be the number of **distinct positions** of all these changes, counting none for a constant value. They may be replaced by any upper bounds. Define $`\delta=2dP^{-4}`$.

```math
 (1-\delta)\prod_i n_i\ \le\space
        2\sum_{J}\min_j\prod_{i\ne j}(1+b_{iJ}).
 \qquad (1)
```

For a fixed bin leave axis $j$ free. Subdivide every other chain at all its recorded changes. In each resulting box, every retained mixed value depends only on axis $j$, because all its pure input wires on other axes are constant there. Every digit up to and including the split therefore tests at most one axis by an increasing function. Specifying the common prefix makes an interval on each axis, possibly empty. When present, either value of the split digit also cuts out a box of intervals.

On the split-zero side membership in $J$ requires only $`p\ge l`$ inside that box. It is an upper set. Any member except the greatest point of that box has an immediate neighbor upwards inside the bin. Hence only the greatest point can be good. On the split-one side the dual argument leaves at most the least point. A singleton label fills its box and has at most one good point. This proves (1), including arbitrary dependence of **all later digits** on both sides. The bound concerns disjoint hard intervals. Charging a large numerical jump of a NOT word or a large collection of outputs of a decoder would not prove it.

## Any physical cut and the union of gates

Let $`\mathcal G`$ be any chosen set of ordinary gates to be paid as mixed gates, for example all those preceding a cut. For (1) the only needed charge is on pure wires entering the mixed DAG. For each $i,J$ let $`r_{iJ}`$ count distinct changing pure supplies on that axis into **unpaid** mixed gates. Include all bypasses, e.g. a direct raw wire or a tap behind the cut that remains pure after clamping. One can count only their distinct threshold positions. Every other such supply enters a paid mixed binary gate, which has at most one pure input on a given axis. With $`g_J`$ the number of distinct paid mixed gates used through this split,
```math
 b_{iJ}\le g_J+r_{iJ},\qquad
 \sum_i b_{iJ}\le 2g_J+\sum_i r_{iJ}.
 \qquad (2)
```
Take the cheaper of this bound and the true positions. Paid and unpaid gates may interleave. All interior wires used again keep their original sources. No constraint is imposed on the number of exports, shared producers, or subsequent gates. One may pay all mixed gates in the NOT-input computation and set the bypass terms to zero. Moving all work past a cut that exports the raw ports can make the paid part empty. The bypass term is essential for this version of the question.

For two lists of comparable size $`m=\Theta(P/\ell)`$, using $g$ for the union of all paid mixed gates and $r$ for a uniform upper bound on $`\min(r_{1J},r_{2J})`$, we obtain
```math
            (D+1)(g+r+1)=\Omega(P^2/\ell^2).
 \qquad (3)
```
Thus $`g+r=O(P/\ell^{3/2})`$ suffices for the lower midpoint and $`O(P/\ell^2)`$ for the lower endpoint. Every $`g+r=o(P/\ell)`$ gives an unbounded gain over the baseline. The quantitative gain is at least $`\log_2(m/(g+r+1))-O(1)`$ when $k$ is measured in NOTs.

For many placements $`\alpha`$, the same bins can be used in (1). Here is an explicit way to combine (3) without counting one gate as many. Use two axes of sizes $`n_{1\alpha},n_{2\alpha}`$ counting grid levels. Choose one axis for the charge separately per bin and placement. For $`e\in\mathcal G`$ let $`q_{e\alpha}`$ be the fraction of all $D+1$ bins in which $e$ consumes a changing pure input of the chosen axis while mixed through the split for that placement. Let $`\bar r_\alpha`$ be the corresponding mean bypass count. Empty bins contribute zero. For **any** nonnegative weights $`w_\alpha`$,
```math
 \sum_\alpha w_\alpha
   \left(\frac{(1-4P^{-4})n_{1\alpha}n_{2\alpha}}{2(D+1)}
                    -1-\bar r_\alpha\right)_+
       \le \sum_{e\in\mathcal G}\sum_\alpha w_\alpha q_{e\alpha}.
 \qquad (4)
```
Indeed for each placement the positive part is bounded by the sum of its gate fractions, directly from (1). In particular weights making each inner sum at most one give a lower bound on the physical **union** size. Fractions and weights are only accounting, with no implementation required. For uniform grids of order $m$ on each axis, no bypass, weight sum $W$ and this normalization, $`(D+1)(1+|\mathcal G|/W)=\Omega(m^2)`$. This gives the same savings at the corresponding effective cost, even if different partitions are chosen after inspecting the entire DAG. An unweighted sum of the gate lower bounds over all the partitions would need a separate limit on repeated incidences.

## Connected components of the computation

Use the same good points and the same clamped prefixes. Initially take one component per axis. In topological order a binary gate joins the components of its two inputs when they are different and nonconstant. Include a component even for an axis never used. A paid mixed gate makes at most one join. Pure bypass counts alone need not control joins. Both inputs to an unpaid gate could themselves be mixed through paid gates.

Charge every unpaid joining binary gate once, or start by merging **all source axes of its incoming wires** for all unpaid gates. With the latter convention use $`r'_J`$ for the size of this enlarged axis union. A component carrying an input wire then contains its charged axes, so no further unpaid join occurs. With all mixed gates paid take $`r'_J=0`$. Write $`c_J`$ for the remaining number of components. Thus
```math
      c_J\ge d-g_J-(r'_J-1)_+ .
```

Every retained digit is a function of one component. Setting the prefix and split bit cuts out a product of order-convex sets in their respective subgrids. Indeed a digit of the clamped circuit is increasing, and its two level sets are order-convex. In the lower half any good member must be maximal in each factor. Otherwise a larger element in one factor gives an adjacent step in it by convexity, still inside the bin by the tail inequality. Use minimal elements for the other half. For a singleton label either argument works. In component $C$ the maximal elements form an antichain, with at most $`\prod_{i\in C} n_i/\max_{i\in C}n_i`$ members by deleting a largest coordinate. Therefore
```math
     1-\delta\ \le\ 2\sum_J\prod_{C}\frac1{\max_{i\in C} n_i}.
 \qquad (5)
```
This method charges mergers of arbitrary wire supports. A later fan-out never needs another join between the same connected components.

Use all $m$ tasks as separate axes. With $g$ the total number of distinct mixed binary gates in all clamped prefixes and $r'=0$, (5) gives
```math
          D+1\ge (1-2mP^{-4})2^{m-g-1},
          \qquad k+g\ge m-1+\log_2(1-2mP^{-4}).
 \qquad (6)
```
The same assertion holds with $g$ replaced by any upper bound on the joins per bin. If $`k=O(\ell)`$, at least $`m-O(\ell)`$ paid merges are necessary when none are bypassed. Even allowing more gates overall, a uniform lower bound of $`\ell-L+\log_2 f`$ on the number of remaining components gives $`D+1=\Omega(Pf/\ell)`$, for $`1\le f\le\ell`$. These thresholds concern prefix components, independent of arbitrary raw use in later NOTs and at the output.

The bound can also use a single DAG joining all variable supports after cutting the NOTs to formal constants, before choosing any bins. It may include **all** NOT-input cones. On the singleton axes, at least $`m-O(\ell)`$ joins occur there when $`k=O(\ell)`$. For each joining gate fix one axis at either input from the respective incoming supports. These two axes are distinct. A uniform balanced bipartition of the tasks separates them with probability at least $1/2$. Thus a constant fraction of balanced bipartitions make at least a quarter of this same set of joining gates mixed before specializing the constants. This simultaneous consequence counts the gates in the common implementation, with no summation of the repeated physical charge.

All inequalities are finite-order statements, so apply along any qualifying subsequence. With $`m=\Theta_a(P/\ell)`$ the baseline and the conditional gains hold for each fixed polynomial degree. The product argument alone does not force either a shortage of mixing in (3) or sufficiently many surviving components in (5).
