# A tractable control at the cubic threshold

This is an adverse test of the inference from [the supervisor’s trace count](../../reports/2026-12-30-100827-visible-chains.md) at `afe712a79fcef49b23a46c522943143dcc62852c` to simultaneous opposite signs. It replaces the target. It uses the [same physical charge and split](../merged-fan/reversals.md#larger-polynomial-budgets) on one exact graph. Let $`D=n(n+1)/2`$ and use binary logs. For large $n$ there is a tractable polytope in $`\mathbb R^D`$, a specified edge, and a graph with $`G\le n^3`$ such that on this edge wall, arbitrarily near one nonzero joining price,

* the positive term has a lift with $`O(n^3)`$ inequalities, hence one common nonnegative slack table for **all** rows and sums,
* the log number of negative projected vertices visible in the open wall is $`\Theta(D)`$,
* the log number of negative traces on the closure is at least $`D\log n-O(D)`$, even at the boundary of **one** full open record, and
* every pair has only $`O(D/\log n)`$ strict oppositions, even among **all** physical comparisons. The bound is attained in order by negative ancestors.

In particular adding the quadratic log count of individual winners to the trace count still permits a logarithmic loss. This is an existence statement about the record statistics of a particular split. It does not force that split under redesign, or address the specific hard subfaces of the correlation target.

## A family of pair averages

Give the endpoints two separate unit coordinates with prices $a,b$. Use disjoint groups of remaining coordinates. In a group of dimension $d$ take $m$ moment vectors $`v_i=(1,i,\dots,i^{d-1})`$ for $`1\le i\le m`$, each supported on this group. The target $J$ is the convex hull of the endpoints and all $`(v_i+v_j)/2`$ with **distinct** indices in one group. This is a linear image of a join using copies of the second hypersimplex. Within a group the two best scores suffice. At the price with $`a=b=1`$ and just the constant coordinate of each group set to one, every generator ties. All the comparisons below tie there too.

Write $`x_i=\langle v_i,w\rangle-a`$ on the full price vector $w$, with group understood. On the hyperplane $`W=\{a=b\}`$ the open wall $U$ requires $`x_i+x_j\lt0`$ within each group for all distinct pairs. It is nonempty. It permits at most one nonnegative entry per group, called a spike when strictly positive. Any prescribed singleton spike can be obtained in a group by setting its polynomial to $`1-3(t-i)^2`$, and no spike by the constant $-1$. All groups can be prescribed independently, since the constant coefficient absorbs $a$. Such prices, and all subsequent boundary prices, can be scaled toward the joining price without changing signs, traces or exposed faces.

## A linear-size signed realization

In each group put $`z_i=[x_i]_+`$. Find the largest and second largest of these with multiplicity, $T,P$. Start at $`T=z_1,P=0`$. At each next item use

```math
 u=[z_i-T]_+,\qquad T\gets T+u,\qquad P\gets P+[z_i-u-P]_+ .
```

The loser of the comparison for first place is $`z_i-u`$. Compare the following corrected scores with an accumulator initially zero, across **all** groups, by adding the positive part of each score minus the current accumulator.

```math
 c_i=x_i+T-2[x_i-P]_+ .
```

In each group $`\max(0,\max_i c_i)=\max(0,\max_{i\ne j}(x_i+x_j))`$. Indeed let the top two raw values be $`r\ge s`$. Then $`T=[r]_+`$ and $`P=[s]_+`$. At every position other than a chosen largest the correction vanishes. If $`s\ge0`$ the largest position gives $`2s`$ and the second gives $`r+s`$. If $`s\lt0\le r`$ the largest position gives zero and the second gives $`r+s`$. If $`r\lt0`$ all scores are negative. Thus for final accumulator $L$ the support is $`\max(a,b,a+L/2)`$.

To expose the same simple summand regardless of the internal split, add $`\sum_i([z_i]_+-z_i)`$ over all groups to that answer, using fresh second hinges. This is identically zero. Implement the last maximum as $`E+[a+L/2-E]_+`$ with $`E=a+[b-a]_+`$. On collecting linear coefficients of the output, each $`z_i`$ has coefficient minus one, with no other direct occurrence. Consequently the split negative support contains

```math
 h_{Q_0}=\sum_i [x_i]_+
```

as a Minkowski summand. All first hinges are charged. The negative side may contain further summands. The split has one comparison per physical hinge and the positive side has a lift with at most $`2G`$ inequalities by epigraph minimization and duality as in the linked argument. This supplies the common numerical table even for columns outside the display used below.

For any two prices in $U$, each group has at most **five** strict oppositions. There are at most two at $`[x_i]_+`$, and at most two at $`[x_i-P]_+`$ since $`P=0`$. There is at most one at the first-place comparisons. At a strict opposition, both prefixes including the new item already contain a spike, so both prices strictly prefer the old maximum at every later step. Second-place comparisons always tie. Every corrected score is nonpositive, so the accumulator comparisons never prefer the new score strictly. Repeated positive parts have nonnegative arguments, and both final comparisons tie. These signs also show that on the dense set with no zero $`x_i`$ the whole record depends only on the spike or its absence in each group.

## Observing the actual negative term

A full open record gives one slope on $W$ for the negative term. Conversely every visible projected vertex wins on an open patch which meets the dense set just used. For each such vertex fix **any** lift and decompose it into its $`Q_0`$ component and the other summand. Both components win at every price where the vertex wins, by additivity of supports. On the dense set the first component is forced to be the sum of the generators $`v_i-e_a`$ for the spikes, where $`e_a`$ is the first endpoint. Different choices give different projections on $W$ by their group coordinates. Thus there are exactly $`\prod_{\rm groups}(m+1)`$ visible vertices, one per spike pattern, with this fixed component. Uniqueness of the full projected winner on each such patch follows also by linearity on an open set.

In one distinguished group take any $`k=\lfloor(d-1)/2\rfloor`$ indices $S$, and use the polynomial

```math
 x(t)=-\prod_{j\in S}(t-j)^2 .
```

Give all other groups constant $-1$. The prescribed price lies on the closure of the all-negative record by a small constant decrease. For each $`i\in S`$ add a sufficiently small positive multiple of $`1-3(t-i)^2`$ in that group. All pair sums become strictly negative and the sole spike is $i$. Its visible vertex therefore wins at the original price by continuity. For $`i\notin S`$ this vertex cannot win, since its fixed first component loses strictly. Consequently the trace on the common list recovers $S$ even with the extra negative summands. This is the elementary moment-curve certificate for neighborliness, applied to the wall of the pair-average target.

## Parameters and checks

Take $`r=\lfloor D/(100\log n)\rfloor`$ small groups each of dimension three and size $n$. Use the remaining $`d=D-2-3r`$ coordinates for one group of size $`m=\lfloor n^3/100\rfloor`$. The cost is $`2+\sum_{\rm groups}(6m_{\rm group}-2)\le n^3`$ for large $n$. The log winner count is $`r\log(n+1)+\log(m+1)=\Theta(D)`$. The log trace count is at least $`\log\binom mk\ge k\log(m/k)=D\log n-O(D)`$. A pair with different spikes in each group already opposes at two charged first hinges per group. The estimates use exact real coefficients and make no small bit-length assumption.

[Exact replay](control.py) checked 137,249 signed samples with ties, the bound five on all open-wall sign types through group size 25, and 3,578 approaches to traces. [Lean](Pairs.lean) verifies the corrected scores for the two leaders, domination of every remaining entry and exclusion of a later tournament clash. All three axiom lists use only `propext`, `Classical.choice` and `Quot.sound`. The graph construction, split and visibility argument, asymptotics and comparison to the supervisor’s theorem are hand deductions.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/wall-oppositions
python3 -B "$d/control.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Pairs.lean")
```
