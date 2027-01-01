# Arbitrarily weighted mixtures of several frequent sets

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author theorem on a proper family.** Use the [direct model and centered addition](radial.md#domain-and-premises), including only the supplied V4 zero-function comparison premise. A component here is **any** probability law on the $r$-sets with a set $C$ of labels satisfying

```math
     \Pr(i\in A)\ge\beta\quad(i\in C),\qquad |A\setminus C|\le1
               \quad\text{on every positive mask}.                     \qquad (37)
```

Take all mixtures of at most $h$ such components with $`0\lt\beta\le1`$. The sets may vary or overlap arbitrarily, and no bound on ratios of positive mixture weights is needed. There is a **single dictionary** paying all joint columns including every losing vertex of $L$ at one common positive scale with width

```math
                  (1+\mathrm{xc}(L))\,n^{O(h^2/\beta^2)} .             \qquad (38)
```

Here $h$ counts components, locally replacing the uniform coordinate notation. In particular for fixed $`h,\beta`$ this gives polynomial width for both prices by [projection](radial.md#equality-of-orders). Compare [SWITCH's moving core](../om-switch-outer/hidden.md) at `ddd6e22b0` for a different body. Each component here can have exponential support and high incidence rank. Even its frequent labels need not always be present.

## Which readings suffice

The family in (37) gives a finite union of closed polytopes of laws. Fix the $h$ sets and use nonnegative component masses on masks, imposing (37) after multiplying the marginal bounds by the total component mass. Zero components may be dropped. Intersect with each closed winning cell, keep the vertices and remember a component representation there. [Interpolation](incidence.md#finite-rows-and-shared-subtractions) reduces the assertion to this finite list. All later choices concern just this list, so no stability of intermediate thresholds at its limit points is assumed.

For one row set $`R_0=[k]`$. At stage $i$ define

```math
     E_i=\{|A\cap R_{i-1}|\ge2\},\qquad
     \delta_i=\Pr(E_i),\qquad c=\beta^2/(2h).
```

If $`\delta_i=0`$ stop. Inside $`R_{i-1}`$ take $`H_i`$ to be the endpoints of pairs $e$ having $`w_e\ge c\delta_i`$. Every such label occurs with probability at least $c$ **conditional on** $`E_i`$, since the entire pair event implies $`E_i`$. The actual frequencies can be arbitrarily small.

Some component contributing positive mass to $`E_i`$ has original weight at least $`\delta_i/h`$. Otherwise even their total weight would be too small. For this component put

```math
               D_i=C\cap(R_{i-1}\setminus H_i),\qquad
               R_i=R_{i-1}\setminus(H_i\cup D_i).
```

Then $`|D_i|\lt2/\beta`$. Otherwise let $m$ denote its size and $`\mu`$ the mean hit count on $`D_i`$ in this component. We have $`\mu\ge m\beta\ge2`$. Twice the expected pair count is at least

```math
             \mu^2-\mu\ \ge\ \mu^2/2\ \ge\ m^2\beta^2/2 .
```

Some pair has component frequency at least $`\beta^2/2`$, giving global frequency at least $`c\delta_i`$, contrary to both endpoints surviving. After the removal no mask of this component can meet $`R_i`$ twice. No previously excluded component can reenter, since the sets decrease. Thus $`\delta_{h+1}=0`$. The first event includes every mask.

## Transmitting the cutoffs within the given table

Group rows by the number of stages, the **names** of the small lists $`D_i`$ and the counts of all pairs on the $k$ labels with $`w_e\ge c\delta_i`$ for each stage. This gives $`n^{O(h/\beta)}`$ groups. Neither component weights nor the frequent sets are sent. For a group and a vertex $l$, use the corresponding top counts in the fixed order of all pair frequencies on $`N_l`$. Differences between two pair readings are among the given centered sign tests. The actual cutoff always has a strict gap between its two nonempty sides.

Write hats for column flags. By [the cutoff proof and count identity (7)](incidence.md#the-cost-of-changing-label-representatives), either disagreement of each pair flag can be subtracted from a multiple of $T$ at polynomial width. Form $`\widehat H_i`$ from the marked edges with both endpoints in $`\widehat R_{i-1}`$, then remove it and the listed $`D_i`$ from $`\widehat R_{i-1}`$. These operations use only conjunction, a positive-count test on incident edges and complementation. Each direction of disagreement of any one of the resulting flags can therefore be subtracted at cost $`n^{O(h)}(1+\mathrm{xc}(L))`$. The estimate allows arbitrary mistakes at earlier stages. It multiplies the previous cost by a polynomial for each of a constant number of count levels per stage. In particular any signed product supported on one such disagreement is affordable at the same order.

## Paying every word

Use $`g(j)=(j-1)(j-2)/2`$ for mode $01$ and let $`t=\lceil3/c\rceil`$. Start with the full selected label set $V$. At stage $i$ there is a remaining term

```math
                         \mathbb E[\mathbf1_{E_i}g(|A\cap V|)] .
```

The set $V$ at this step is column data, possibly reduced in earlier steps. Put $`U=V\cap\widehat H_i`$. When $`|U|=m\ge t`$ remove $U$ from $V$, charging the exact difference. At a mask with $a$ hits removed and $b$ left, this is $`ab+\binom a2-a`$. The cross term uses nonnegative pairs weighted by $`\mathbf1_{E_i}`$. For the rest use [average (26)](margins.md#an-average-with-nonnegative-terms) on the $t$-subsets $F$ of $U$, with the same event weight. Each bracket has nonnegative sign if all labels of $F$ are truly in $`H_i`$, since their conditional mean hit count is at least three. Thus the positive part uses one product per $`m,F`$. Split a negative part by the first label of $F$ missing from $`H_i`$. The column requires this label in $`\widehat H_i`$, giving exactly a paid disagreement. If $`m\lt t`$ keep the selected labels at this step.

Use the resulting $V$ on the exit $`E_i\setminus E_{i+1}`$ and pass its remaining expectation on $`E_{i+1}`$ to the next stage. On the exit put $`W=V\cap\widehat R_i`$ and $`B=V\setminus W`$. Since every previous removal left fewer than $t$ selections in its predicted frequent set, $`|B|\le i(t+2/\beta)`$. The proxy hit count

```math
                 j'=|A\cap B|+|A\cap R_i\cap W|
```

pays $`g(j')`$ using at most $`n^{O(h(t+1/\beta))}`$ products after expectation. Group the column by the names in $B$ and the row masks by $`A\cap R_i`$, empty or one label. For each $B$ and each such trace take the row masses on the exit at each possible value of $`|A\cap B|`$, and the corresponding nonnegative loss values as column coefficients. Finally the difference of the true count $j$ and $`j'`$ is

```math
          \sum_{a\in W}\mathbf1_{\{a\in A\}}\mathbf1_{\{a\notin R_i\}} .
```

Each summand is supported on a single disagreement because $`W\subseteq\widehat R_i`$. Expanding $`(j-j')(j+j'-3)/2`$ as in [the position correction](thresholds.md#one-dictionary-and-one-scale), then averaging on the exit, pays the exact signed difference. This treats all exits and none of the last residual event has positive mass.

Sum these identities, including the multiples of $T$ used in every subtraction. The other modes use ordinary pair and single losses. Pad all columns in all groups to a common positive coefficient of $T$ using the original deficit functions and combine row groups by zero extension. Since $`t=O(h/\beta^2)`$, the stated width follows after interpolation. The conditional probabilities were used only to justify signs. All output entries are on the original mixture rows.

## Two checks on the scope

* To check how much an isolated charge could cost, take a fixed $r$-mask with a marked member, a disjoint set of $`m=\lfloor r/4\rfloor`$ variable labels and a further $r$ fillers. Give the fixed mask weight $`1-\epsilon`$. With weight $`0\lt\epsilon\lt1`$ take any fixed subset $I$ of the variable labels and a uniform $`(r-|I|)`$-subset of the fillers. This is a two-component family with $`\beta=3/4`$. A word on the marked member and any variable subset $W$ costs $`\epsilon g(|I\cap W|)`$. Thus the **unshifted** width is at least $`(3/2)^m`$ by [the disjoint-pair count](radial.md#zero-and-bounded-shifts), while (38) holds however small $`\epsilon`$ is. This example alone does not separate pair from singleton winners.
* The step from a pair event to a conditional probability uses the cutoff at **two**. If (37) allows two exceptional labels, a previously treated component can still put all its mass on that pair outside its frequent set. At cutoff three the pair reading can come entirely from masks outside the event. The [SWITCH comparison obstruction](../om-switch-outer/walls.md) at `9c701d2b9` also prevents extrapolation to the whole simplex by an unshifted bound on each of a bounded number of stages of polynomially many sign choices. It places no such bound on the actual winning cells of $L$.

[Layers.lean](Layers.lean) checks the weight, second-moment and conditional inequalities on Lean 4.19.0 at trust zero with warnings as errors, using only `propext`, `Classical.choice` and `Quot.sound`. [layers.py](layers.py) checks 876 full per-word identities on six masks at three scales proportional to $`10^{131},10^{55},1`$. Four orders including deliberate reversals give 1,971 cutoff disagreements, 63 negative sampled brackets and 1,200 nonzero hit-count corrections. These are algebraic tests of the off-order identities without claims that the selected orders describe vertices. The rank proof and closure argument are by hand. Priority and review are open.

The global [centered bound (31)](thresholds.md) also inherits the [supervisor's new estimate (6)](../../reports/2027-01-01-colours.md) at `53178ddbd`. Substituting the bound for $`R_{2r}`$ gives $`J\le((1+\sqrt5)/2)^{2r}\exp(O(\log^2(r+2)))`$ under the same comparison premise. This separate consequence remains exponential.
