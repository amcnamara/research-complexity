# All ordinary one-label restrictions in one graph

**Author theorem for [signed](../../../../../../OBLIGATIONS.md).** For $`m\ge4`$ there is one exact homogeneous graph of size

```math
 M=G(m)+O(m^2)=(1+o(1))G(m)
```

in the [unrestricted model](../../../../SPRINT.md#one-decision) with the following property. **After seeing this graph**, choose any label and fix it to either value, or choose any two labels and identify them or make them complementary. Choose **any** price on the corresponding closed normal cone. At most $`O(m)`$ physical maxima have nonzero gaps, including every auxiliary test. In one fixed cone the union over prices contains $`\Omega(m^2)`$ physical gates. This last assertion counts auxiliary tests, with no necessity claim.

The [one-cone separation](cone.md) protects the counted gates against simultaneous slot fixes. The [bit-fixing result](stars.md) protects the original gates. This extension covers all ordinary signed pair relations. It makes neither slot claim. The asymptotic equivalence uses only the [reviewed counting baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). The proof concerns supplied graphs. It does not apply (4) to a nonminimum as though it were a record.

## A common price space

Use $m+1$ spin vertices with one reference vertex $o$. In the [spin change of coordinates](stars.md#coordinates-and-cones) replace each field $`h_i`$ by an edge of weight $`h_i`$ to $o$. Fixing $`s_o=1`$ is free by simultaneous sign reversal. The score up to a linear correction is

```math
 \sum_{i\lt j} J_{ij}s_i s_j .
```

All edge prices are independent. This is the classical cut and Boolean quadric correspondence, see [De Simone, 1990](https://www.sciencedirect.com/science/article/pii/0012365X9090056N). The elementary expansion here suffices. A fixing or signed identification is just $`s_b=\tau s_a`$, $`\tau\in\{-1,1\}`$, with $a$ possibly $o$. Use the same minimum graph for the full edge score after linear changes and corrections.

The cone where every such word wins has all edges outside the two stars at $`a,b`$ zero, and

```math
 J_{ab}=\tau A,\qquad J_{ak}=-\tau J_{bk}\quad(k\ne a,b),
 \qquad A\ge\sum_{k\ne a,b}|J_{bk}|.                              \qquad (12)
```

Set $`s_a=1`$ and use (9) of [the bit-fixing proof](stars.md). The strict last inequality exposes exactly the desired face. At equality we require only the strict gate count, even when other words win too.

For a table write $`S=\sum_{i\lt j}|J_{ij}|`$ and $`\rho_i=\sum_{k\ne i}|J_{ik}|`$, the incident mass at vertex $i$. In (12) put $`B=\max_{k\ne a,b}|J_{bk}|`$ and let $U$ be the sum of the other leaf magnitudes, excluding one largest leaf. In decreasing order the first two incident masses are both $A+B+U$, and the third is $2B$. Write $g$ for second minus third. Then

```math
 g=A-B+U\ge2U,\qquad S=A+2(B+U)=3B+g+U .
```

A large $g$ lets us choose one center with a continuous piecewise linear calculation. At $g=0$ a nonzero input of (12) is a triangle with equal magnitudes. We first remove the common part of such a triangle, allowing unequal magnitudes and other interactions at general prices.

## Selecting a bounded number of rows

For $`k=2,3`$ compute the first $k+1$ order statistics with multiplicity, using $`O(m)`$ maxima by inserting each new value through a list of length $k+1$ initialized by zeros. A comparator returns the larger value and recovers the smaller by subtraction. Write $`q=\rho_{(k)}-\rho_{(k+1)}`$, using parentheses for decreasing rank. Put

```math
 Z_i=\min(q,[\rho_i-\rho_{(k+1)}]_+),\qquad P_i=\sum_{j\le i} Z_j,
 \qquad Z_i^r=\left[\min\big(Z_i,P_i-(r-1)q,rq-P_{i-1}\big)\right]_+ .
```

Use the fixed label order, $`P_0=0`$ and $`1\le r\le k`$. A zero gap gives all zeros. Otherwise precisely $k$ entries equal $q$ and the rest vanish. Vector $`Z^r`$ singles out the $r$-th of these entries **in label order** with value $q$, by the two prefix bounds. Ties within the selected group cause no difficulty. All these operations use $`O(m)`$ additional maxima.

Write $`[x]_a=\max(-a,\min(x,a))`$ for clipping at $`a\ge0`$ in the next formulas, with $`[x]_+`$ retaining its usual positive-part meaning. Both clipping comparisons tie when $x=a=0$.

## Remove a common triangle penalty

Use $k=3$, with gap $q$ and rows $`Z^r`$. For $`1\le r\lt s\le3`$ read

```math
 L_{rs}=\sum_{i\lt j} [J_{ij}]_{8\min(Z_i^r,Z_j^s)},\qquad
 W=S-\sum_{r\lt s}|L_{rs}|.
```

There is at most one possible entry per sum, so $`W\ge0`$. For each of the four sign triples $`\alpha`$ with $`\prod_{r\lt s}\alpha_{rs}=-1`$ use

```math
 z_\alpha=\left[\min\left(8q-S,\ \min_{r\lt s}\alpha_{rs} L_{rs}-W\right)\right]_+ .
```

Positive $`z_\alpha`$ implies $`8q\gt S`$. Then the three entries are exact, $W$ is the entire outside mass, and $`\alpha`$ is their sign pattern. At most one triple contributes. Add $`\sum_\alpha z_\alpha`$ to the scalar correction. Decrease each of the three magnitudes by the contributing amount. Explicitly first compute $`Y_i^{r,\alpha}=\min(z_\alpha,8Z_i^r)`$, then subtract from edge $ij$ with $`i\lt j`$ the quantity

```math
 \sum_{\alpha,\ r\lt s}\alpha_{rs}\min(Y_i^{r,\alpha},Y_j^{s,\alpha}).
```

The order of these operations matters for the strict count.

An edge is wrong when its sign times its spin product is negative. The product of the three spin products is one. A contributing triangle has either one or three wrong edges. In the first case the adjusted score including the correction is unchanged. In the second it increases by $`4z_\alpha`$. Flipping one triangle vertex makes two edges right. Both magnitudes left on those edges are at least $W$, and the outside loss is at most $2W$. Thus the adjusted score cannot decrease in this flip, and at the new word it equals the old score. Taking maxima proves exactness at **every** price.

### What remains on (12)

Write $`z=\sum_\alpha z_\alpha`$. When positive, the selected vertices are the two centers and a largest leaf. Indeed a positive third gap separates them from the rest. The three magnitudes are $`A,B,B`$ with sign product negative, and $W=2U$. Hence $`0\le z\le[B-2U]_+`$. After subtraction the same leaf remains largest, possibly tied, because $B-z$ is at least every other individual leaf magnitude. We retain (12) with $`A-z,B-z,U`$. The second gap $g$ is unchanged, and the new total $`S'=S-3z`$ satisfies

```math
 S'\le10g .                                                       \qquad (13)
```

If $`S\le10g`$ this is immediate. Otherwise $`g\lt S/10`$, $`U\le g/2`$ and $S=3B+g+U$ imply $`B\gt 2U`$ and $`8q-S\ge B`$, since $`q\ge 2B-2U`$. Thus the correct triple contributes $B-2U$, leaving $`S'=g+7U\le10g`$. A zero gap now means the table is zero.

## Change the reference vertex within the graph

Use $J$ now for the adjusted table. Recompute the selectors with $k=2$, writing $g$ for the new second gap even on general inputs. Set $`M_0=20g`$, $`a_i=20Z_i^1`$. At most one $`a_i`$ is nonzero, in which case it equals $`M_0`$. Form directed readings and an undirected remainder

```math
 X_{ik}=[J_{ik}]_{a_i}\quad(i\ne k),\qquad h_k=\sum_{i\ne k} X_{ik},
 \qquad K_{ik}=J_{ik}-X_{ik}-X_{ki}.
```

Apply the [field and interaction changes (10)–(11)](stars.md#a-common-threshold-for-competing-stars), including the final field clipping and both scalar corrections, to $`(h,K)`$ on all $m+1$ vertices. Use all vertices as $T$, scale one, **omit the probe** and use

```math
 D=2\delta+[2S'-M_0]_+
```

for **every** threshold. The proof there requires only $`D\ge2\delta`$. Denote the new fields and edges by $`f,K'`$. Every $`|f_k|\le |h_k|`$ by the two reductions. Send to the original edge graph the prices

```math
 K'_{ik}+[f_k]_{a_i}+[f_i]_{a_k}.                                 \qquad (14)
```

There is still exactly one copy of that graph. The intervening changes use only the explicit price operations, with no graph for an additional spin variable.

* If $`M_0\le S'`$, then $`D\ge S'`$, so no interaction or field can be reduced. Indeed each entry of $K$ has magnitude at most its original magnitude and $`|h_k|\le M_0`$. Both corrections vanish and (14) restores $J$, including when the selected row was only partially read.
* If $`M_0\gt S'`$, a unique row $i$ has $`a_i=M_0`$. The reading is exact on that row. The remainder has an isolated vertex $i$ with zero field. Fixing its spin to one in the original score, by global reversal, gives precisely $`(h,K)`$ on the other spins. The isolated vertex stays isolated with zero field. Since $`|f_k|\le M_0`$, (14) puts the new fields back as the incident row at $i$. Global reversal again proves equality of maxima with the stated corrections.

On (12), if $`S'\gt 0`$, (13) gives $`M_0\ge2S'`$. The selected row is a center. The remaining price in this reference frame is exactly a bit-fixing price (9) with an unused isolated vertex. Thus $`\delta=D=0`$ and $`f,K'`$ vanish. For $`S'=0`$ the same conclusion is immediate. Every old maximum ties.

## Physical and strict costs

All operations on bounded lists per vertex or on a bounded number of order statistics cost $`O(m)`$ maxima. Operations per edge cost $`O(m^2)`$ maxima in total. For the strict count on (12), the initial and adjusted tables have $`O(m)`$ nonzero entries. All edge magnitudes thus have only $`O(m)`$ strict comparisons. In each triangle reading, the mask comparison ties unless its row or column is selected, which leaves $`O(m)`$ possible exceptions. The clipping itself ties at a zero edge with zero mask. Each return using $Y$ has the same sparse rows and columns. Each directed reading $X$ ties except on the selected row or a nonzero edge. The field transformation has $`O(m)`$ strict gates by the [star count](stars.md#a-common-threshold-for-competing-stars) directly, since $D=0$ and only $`O(m)`$ edges can be nonzero. In (14) **all fields being sent back vanish**, leaving only the selected row or column as possible strict comparisons. This proves the asserted costs, including selector ties.

For the union fix centers 1 and 2 in label order. For each $`k=3,\ldots,m+1`$ put one nonzero leaf of magnitude one at $k$, set $A=2$ and choose the incident signs by (12) with the same $`\tau`$. These all expose exactly the same face. The first and third selector vectors for the triangle have their nonzero entries at 1 and $k$ respectively. For every $`3\le i\lt k-1`$, the actual comparison $`\min(Z_i^1,Z_k^3)`$ in $`L_{13}`$ is strict. These give $`\Omega(m^2)`$ different physical indices in the supplied graph. Each persists on relative open prices by continuity. They need not all be essential. At putative cubic records $`G(m)=o(m^3)`$, even this union would exceed the one-label threshold in order while no single price in the tested cones would do so.

The actual derivative on a relative interior price keeps at most $`M-|I_q|`$ maxima and gives the complete $`h_{m-1}`$ by retaining the other labels and all their products. This simultaneous saving alone is $`O(m)=o(M/m)`$. Restoring the original graph removes the overhead before any net comparison with its cost. Neither exact global minimality nor optimal pruning after taking the derivative is addressed. A one-bit product completion, larger registers and arbitrary affine images of faces are outside (12).

## Verification boundary

[Pairs.lean](Pairs.lean) checks the small-gap trigger, remaining total estimate, largest-leaf test, local flip inequality and restoration of a partially read scalar. All five axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The full selector, score, gate and asymptotic arguments are by hand. [pairs.py](pairs.py) tested 8,090 six-spin tables with exact integers, including 7,290 cone cases, 1,125 positive triangle changes and 401 partial masks. It compares all 64 word scores at both steps and tests vanishing on the cones. It computes the required order statistics directly and does not test physical gate counts.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-eliminate
python3 -B "$d/pairs.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Pairs.lean"
)
```

The spin change and negative triangle parity are elementary prior observations. The use of a common triangle reduction to separate the top two rows, the partial reference change and the strict comparison budget here are deductions for this proof barrier. Priority and independent verification are open.
