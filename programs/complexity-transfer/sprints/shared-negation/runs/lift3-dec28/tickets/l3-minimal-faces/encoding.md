# The shared gates and the actual early NOT inputs

Use [the gate layout (9)](exterior.md#a-charged-wrapper-on-arbitrary-inputs), [product, faces and charge](residual.md) and a single starting circuit $C$ for either the full decision or the original raw residual $Z$. This is a conditional experiment. The unrestricted starting circuit with an unbounded saving is unknown. The restricted problem has a separate [unconditional upper test](interfaces.md) on the supplied host.

## Both calibrating inputs survive in the raw residual

Write $s$ for the physical size of $C$, $k$ for its actual NOT count, $`1\le k\le\lceil\ell\rceil`$, $`N=2^k`$. Work in any one topological order of $C$. The ordered word $`p(x)`$ of its NOT inputs is nondecreasing on the whole port cube by the first unequal digit. Put

```math
 u=\min_{\text{required positive}} p,\quad B=\max_{\text{required negative}}p,\quad
 A_0=\min(u,B),\quad z=\min(B,\max(A_0,p)).
```

For a raw residual circuit take extrema only on the corresponding intersections with $Z$. These sets are nonempty by the product. For a full circuit use the original closures.

Apply [the interval construction](../l3-cube-agreement/interval.md) and [its same-count alternative](../l3-cube-agreement/same.md) at `b57c6cb161fdc32106d56ea9fa0f0b3d7d9a8308` to $C$ on the inputs $Y$ of (9). The last AND with $J$ stays outside. Replace the weight by

```math
 w=|Y|+\sum_{j=1}^S A_j,\qquad
 q(w)=\left\lfloor Q_0\frac{\max(0,\min(3v,w-v-S))}{3v}\right\rfloor . \qquad (12)
```

Use the distinguished part in place of $`A_j`$ after any [allowed splitting](exterior.md#cheapest-change-of-these-wires). These wires are computed before and shared by the guard, the inputs and the count. No extra direct access to the $X$ bits is used. Here $`Q_0`$ is the interval construction's integer offset range. For fixed old word and fixed trial history each threshold of the next history is still one threshold of $w$ or a constant. The simulation is exact on all required inputs passing the veto because $`Y=x`$ there. On the other inputs the veto itself rejects a negative. This last statement concerns required inputs only.

A positive minimizing $p$ can be reduced to a coherent row. In the residual case $`F_-`$ remains zero by deletion and $`F_+`$ remains one on all positives. On that row $`J=1`$, $`w\le v+S`$ and $`z=A_0`$. A negative maximizing $p$ can be enlarged to a covering column. In the residual case $`F_+`$ remains one by enlargement and $`F_-`$ stays zero on all negatives. The singleton tests already exclude empty lists so the full column has at least eight ports per vertex. In the full case use the [even offset correction](../l3-cube-agreement/interval.md#calibrate-both-extremes) to obtain at least $`8(v-1)`$ ports. Both sizes exceed $`4v+S`$ eventually since $`aS\le v`$. A word below any query template in the non-$X$ coordinates has at most $`2v`$ ports even with all $X$ enabled. Thus $`J=1`$ at the large negative too, with $`w\ge4v+S`$ and $`z=B`$. These facts prevent the outer veto from hiding either extreme fault.

Every positive switch point of the product has $`J=1`$ and

```math
 v+S\le |Y|\le4v,\qquad v+S\le w\le4v+S .
```

Every socket has at least one enabled permission at a site with the zero star also present. Each vertex has at least one star and at most four by the tree lists, path lists and marker. Along a fine chain of one switch per move, $`|Y|`$ strictly changes and the extra terms move in the same direction, even after splitting. All these statements hold simultaneously on **every** sampled row and face.

## Two price tests

Here are the parameters for direct use of the [physical count (10)](../l3-cube-agreement/interval.md#gate-price) of the interval construction, distinct from the slot identity in this ticket. Put $`t=k`$. Use $h$ new NOTs and $`R=2^h`$. In both cases the new history is obtained by $h$ ordered comparisons settling the integer $`A(z)-A(A_0)+q(w)`$. Each comparison negates its answer once and supplies both children. The integer $A$ is nondecreasing and the last width is zero. $`Q_0`$ is the initial interval width minus $`A(B)-A(A_0)`$.

1. Take $`h=k+1`$, $`d=\lceil\log_2(16k)\rceil`$ and the strictly increasing $A$ of [equation (7)](../l3-cube-agreement/interval.md#a-one-sided-approximation-with-exact-final-value). Then $`Q_0\gt7N/16`$. No assumption on the ordering of signs is needed.
2. Sort required signs by old word, placing negative before positive at each tie. Let $F$ be one plus the number of falls from positive to negative. If $`F\le(1-\eta)N`$ for a fixed $`\eta\gt0`$, take $`h=k`$, $`g=N-F`$, $`d=\lceil\log_2(16kN/g)\rceil`$. Use [equations (17) to (20)](../l3-cube-agreement/same.md#flat-portions-of-the-score). Then $`Q_0\ge7g/16`$. The last comparison uses a pivot inside each ordered segment and the old decision at its pivot. Only the promised order of signs is needed, so signs outside $Z$ need never be assigned for a residual circuit. This slack is a hypothesis even when $k$ already gives a growing saving.

For clarity a sufficient literal physical price is given here. Let $`U_b`$ count old binary gates with both a NOT ancestor and a NOT descendant, each counted once. Let $`c_0`$ be the [charged wrapper cost](exterior.md#a-charged-wrapper-on-arbitrary-inputs). Put $`a_j=\min(k,j+d)`$, $`j_i=\min(h,i+d+1)`$, $`V(l)=6\cdot2^l+2l(l+1)`$ and $`P'=P+S`$. In the second case add $`E=V(k)+4k+6RN`$, in the first use $`E=0`$. Require

```math
 \begin{aligned}
 s-k+h+c_0+2dU_b+P'(P'+1)+2(R-1)+V(k)+E\\[0pt]
 {}+3\sum_{i=1}^k2^{j_i+i-1}+4k+6RN
 +\sum_{j=0}^{h-1}(V(a_j)+6\cdot 2^{j+a_j}+4a_j)
 \ \le P^8 . \qquad (13)
 \end{aligned}
```

The old binary layer of each gate is paid once in its permanent traversal or final pass. During comparison $j$ temporary gates need copying only between unsatisfied dependencies after $`\max(0,j-d-1)`$ and the lookahead $`a_j`$. For the last NOT ancestor $i$ and earliest NOT descendant $f$ of a binary gate, this requires $`f-d\le j\lt i+d+1`$ with $`i\lt f`$, at most $`2d`$ copies. Every shared branch reads the same copy in that round. The other terms pay the new history flags, prefix trees, positive comparison lookups, folds and final decoder, including [the extra comparison](../l3-cube-agreement/same.md#physical-budget-and-replay) for case 2. The weight recurrence uses $`P'`$ inputs once. Its input gates, masks and output splice were charged in $`c_0`$. The tail veto and all table values are thus part of the same implementation.

The total beyond $`s-k+h+2dU_b`$ is $`O(P^2)`$ for either fixed-slack case, by geometric summation. In particular $`s=o(P^8/L)`$ suffices for the literal cap. From $`s\le P^8`$ alone one gets a circuit at every **fixed larger degree**. A growing saving at degree eight on all orders or on a subsequence would persist on those same orders with the loss of at most one NOT under these separate size tests. These statements create no saving in the absence of the starting circuit.

## What survives optimization

At the two extremes in (12) the final integer is zero and the entire initial width respectively. The comparison widths telescope with positive decrements, so those histories are all zeros on a positive and all ones on a negative. As in [the first fault argument](../l3-cube-agreement/interval.md#what-a-first-fault-does), a first incorrect left supply at the zero extreme kills every flag and forces a zero. At the one extreme a wrong live left child keeps a smaller history in addition to the true path. All subsequent positive computations dominate the true ones, and the smaller history forces the comparison to accept. The [pivot rule](../l3-cube-agreement/same.md#the-last-comparison) retains this strict comparison. Both witnesses have $`J=1`$. Hence replacing any nonempty set of the new NOT outputs at all uses by constants loses a required answer. This includes the actual residual case.

On a fine chain equal complete histories force equal $`q(w)`$ since both summands are monotone. A single history therefore occurs at most $`\lceil3v/Q_0\rceil+1=O(P/R)`$ times. A face with at most $`\delta P`$ pins has a fine chain of $`\Omega(P)`$ points. It follows that every such face has $`\Omega(R)`$ complete histories and any $j$ selected digits have $`\Omega(2^j)`$ patterns. For the midpoint take $`j=\lceil L/2\rceil`$ and for the rival take $`j=\lceil L\rceil`$. The same holds for any topological permutation of the issued NOTs. This is a claim about the **face**. It does not require a large number of patterns on a smaller selected sequence of strict block drops. In particular changing the certified words or using another class of maps is a genuine escape.

In case 2 the literal layout keeps all old binary gates once, pays the same number of NOTs, and adds gates even before temporary copies. It is **strictly larger** than $C$ at the same allowance. The wire split in [the exterior test](exterior.md#cheapest-change-of-these-wires) also gives explicit reductions even if retaining the history property. Case 1 starts with $C$ already feasible at the larger allowance and has the same size obstruction. Thus neither construction takes an absolute physical minimum to one by this layout. Under the hypotheses it does give all three weaker properties simultaneously, namely essential NOTs under constant substitutions, a physically minimum sender under the charged contact rule, and rich patterns. If $k$ is already the optimal NOT count at the cap, case 2 preserves that particular optimality when (13) fits. Neither nonuniform re-encoding nor deleting only gates with no consumers establishes minimum physical size among all legal decisions.
