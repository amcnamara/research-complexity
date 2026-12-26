# Reusing one native array by changing which entries a clique requires

This construction tests the boundary of the [original model](product.md). All forward comparisons have the original componentwise price and gap on their full matching cubes. Intervening links will agree in the [specified graph game](controls.md) on the **same** middle laws. We exhibit a polynomial positive test that defeats the intervening comparison in the unrestricted model.

Let the starting matching bit $g$ have $m$ distinct essential flags on a simple subcubic bipartite host of side $h$, with both signs present. Take any yes and no laws $Y,Z$ supported at weights $a$ and $`a+d`$ respectively with $`d\ge0`$. Denote their absolute-price directed gap by $`\Delta_s`$. For sufficiently large $m$ set
```math
M=m^4,\qquad B=m^2,\qquad V=2048M,\qquad N=\binom V2,\qquad k=V/2 .
```
There is a fixed $`M\times M`$ array of **distinct native edge positions**. Each slot in the experiment below uses only $m$ of these as its independent matching flags, with arbitrary injection into a chosen row. It will be important that the clique reads just the assigned data, even if every other position on the array is high.

## Routing an arbitrary injection

Provide each of the $M$ column addresses with eight possible buckets among $B$, fixed once. They can be chosen so every set of at most $m$ columns has distinct representatives among its possible buckets. Indeed draw eight independently with replacement per address. For $`1\le t\le m`$ the probability that some $t$ addresses have fewer than $t$ neighbors is at most
```math
\binom Mt\binom Bt(t/B)^{8t}
\le \left[\frac{\mathrm e^2 M t^6}{B^7}\right]^t
\le (\mathrm e^2/m^4)^t .
```
This allows even containment in $t$ buckets, a weaker event. Sum the bound and use Hall's theorem. Merge duplicate incidences. This is a small-set matching application of the concentrator idea. The incidences are fixed in the host, and no matching of representatives is found by a tested circuit.

Prescribe a selector row $i$ and an injection $`u:[m]\to[M]`$. For each flag $j$ choose a distinct bucket $`b_j`$ incident to $`u(j)`$. At each chosen bucket prescribe $`p_{b_j}=u(j)`$. Values at unused buckets can be arbitrary addresses. Supply the following as binary strings through [the simultaneous controls](controls.md) with $`n=M`$.

* the selector number $i$,
* the bucket $`b_j`$ for each $j$,
* the address $`p_b`$ for each bucket $b$.

Use fixed binary encodings of the indicated finite ranges. This takes at most $`(B+1)\lceil\log_2 M\rceil + m\lceil\log_2 B\rceil\le M`$ bits eventually. Unused controls are fixed. A vertex that asks for equality to a given string requires the corresponding displayed bits. Such requirements affect **edges** to the control parts only.

## The full-cube graph

Besides the $`2M`$ control parts, use the following independent parts. Between different parts put every edge except for the explicitly specified restrictions, including the control requirements. Write $`x_{ip}`$ for the array.

1. A selector part has one vertex per row. Each asks that the selector number equal its row.
2. One part per address $p$ has an idle and a demanding vertex. The edge from selector $i$ to the demanding vertex is $`x_{ip}`$. These are the **only** data edges.
3. One part per bucket $b$ has an unused vertex and one option per incident address $p$. The latter asks that the address prescribed for $b$ equal $p$, and is nonadjacent to the idle vertex of address $p$.
4. One part per matching row has options $`(j,b)`$ for each flag $j$ in that row and each possible bucket number $b$ from the whole range. This asks that the bucket prescribed for $j$ be $b$. It forbids the unused vertex of bucket $b$. Options of different matching rows are nonadjacent if their flags have the same matching column.

There are $`P=2M+1+M+B+h`$ parts. Add $`k-P`$ fillers forming a clique joined to every part. Isolate the rest. There are at most $`512M+M+2M+B+8M+mB`$ vertices in the parts, less than $`k`$ eventually. The fillers fit, and all incident edges of the isolated vertices are zero.

A threshold clique needs every filler and a full transversal. The control proof forces the selector, the chosen bucket for every used flag and the address for every used bucket. The matching row options pick distinct matching columns. Each picked edge $j$ forces its bucket to demand $`u(j)`$, hence requires $`x_{i,u(j)}=1`$. Conversely a matching uses distinct specified buckets and addresses. Demand just those and take the unused or idle options elsewhere. The control parts extend this choice. Thus on the entire array cube the answer is
```math
g\big((x_{i,u(j)})_{j=1}^m\big). \qquad (28)
```
In particular after fixing the other positions, this is a valid full-cube native projection with no flag repetitions.

Every one of the $N$ positions is included. Outside the $`M^2`$ data coordinates all positions are pins for a fixed prescription. Their **number of ones** $C$ is independent of the prescription. Indeed each change in a bit requirement switches between the two parity classes of a 256-option part. Both have 128 members. All other pinned edges are unchanged. There are $`N-M^2-C`$ low pins. This counts controls even though these pins can change identities. For a fixed **entire array**, all prescriptions yield equivalent graphs for $`\lfloor M/8000\rfloor=\lfloor V/16384000\rfloor`$ pebbles by the device. The game can fix all the array vertices individually.

## One path of laws

Take any number $H$ of stages with
```math
a+\lceil H/M\rceil d\le M,\qquad (\lceil H/M\rceil-1)d\le M-m . \qquad (29)
```
Assign the stages to rows in any fixed order visiting each at most $`\lceil H/M\rceil`$ times. Let $`w_r`$ at a stage be $a$ plus $d$ times the number of **earlier** visits to row $r$. For the active row $i$ choose $u$ uniformly from injections independently of the matching words, fix a choice of its distinct representatives, and program the graph accordingly. Set a uniformly chosen $`w_i-a`$ of the other $`M-m`$ positions high. The second inequality in (29) ensures this choice fits. Sample every other row independently at its own uniform weight $`w_r`$. Use all of this as the common index of the forward pair. Read $Y$ and $Z$ respectively into the active flags. By (28), substitution and the representative wires the gap of each forward component equals $`\Delta_s`$ at **every** absolute price $s$.

Each active row, after mixing, is exactly uniform at weight $`w_i`$ on the yes side and $`w_i+d`$ on the no side. This follows by symmetry of columns in the injection and the choice of the additional ones, even if the source laws have no symmetry. It is a statement about the **array marginal**, not about the pinned graph. Consequently the entire array has identical law on $`Q_j`$ and $`P_{j+1}`$. Couple them by the very same array, sampling prescriptions conditionally under their respective original laws. These are couplings of the same two marginals employed on the forward links. If one joint experiment is desired, compose all adjacent couplings by conditioning on the common word. In particular
```math
|P_j|=C+Ma+(j-1)d,\qquad |Q_j|=C+Ma+jd,\qquad D_H=Hd . \qquad (30)
```
The weight statements hold surely. On the intervening coupling all label-free tests constant on equivalent graphs have drop zero. One may also apply a uniform common relabelling of vertices, including it in the forward indices. Then all wire expectations agree at the middle, and all tests whose **means over relabelling** agree on equivalent graphs have zero middle drop.

For any fixed $`c\gt0`$, take $`H=\lceil cN/\log_2 N\rceil`$. Both capacity inequalities hold for all large $m$ at $`d=o(\log m)`$, and even at $`d\le c'\log_2 m`$ for sufficiently small fixed $`c'\gt0`$ depending on $c$. Indeed $`N\le 2^{21}M^2`$ and $`\log_2 N\ge 8\log_2 m`$. Each address in a regularly cycled row is now used as an actual flag an expected $`\Theta_c(m/\log m)`$ times. A disjoint implementation would require $`H(m+1)`$ positions, exceeding $N$ by an unbounded factor. The larger native price and inverse error remain polynomial in $m$.

## A positive test catching the change

On the original **labelled** experiment, a polynomial positive test separates the two laws of each middle step with drop one. The representatives and any default prescriptions on unused buckets may be fixed functions of the injection. The extra ones still occupy a uniformly random subset of the unassigned positions. The prescribed bits used by the selector, matching options and bucket options can be read by an ordinary circuit from their incident pins. For instance inspect the edge from a vertex requiring a bit to the all-zero option in its control part. Its presence tests whether the prescription equals that vertex's required bit. Use a requirement from a vertex with the known encoded value. If a part has no vertex asking about that bit, it has no effect. Retrieve the selected row, and for each flag decode the bucket and its demanded address. One can equivalently read which choices meet all requirements directly from the all-zero options. Those tests, multiplexing the data and an ordinary matching circuit compute the answer on the support at polynomial size.

Complement that answer to accept the first no and reject the next yes. Both native words have one and the same total weight $w$ by (30). Replace negative inputs in a two-polarity circuit by the positive thresholds for $w$ other ones. This agrees on that layer at polynomial cost. Thus the graph game alone cannot establish the actual intervening condition. This test uses the given labelling. It does not presume a cheap canonical labelling after the optional uniform permutation.
