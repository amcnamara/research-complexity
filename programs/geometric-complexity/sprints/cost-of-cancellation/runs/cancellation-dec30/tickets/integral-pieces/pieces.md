# Two integral boundary pieces and a visible half-integral winner

**Decision on the filling test.** There are two explicit binary simplicial pieces with linear integral formulations and integral dual certificates. Equating their boundary means after imposing the sparse row rules costs no inequalities and gives a false scalar answer. On the same observations, restoring the hull for all objectives requires exponentially many positive inequalities in the number of groups for an ordinary lift. After arbitrary cancellation the [joint test](products.md) gives an inequality versus incidence tradeoff. Literal deletion before the equations yields a linear integral system, including the extra score. The difference concerns one shared all-price support function. It says nothing about evaluating one prescribed boundary query.

## What is observed

Use the [sparse layout](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/mask.md) and its [early projection](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/raw.md) at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`. Here is the full combinatorial specification needed below. For $`n\ge4`$ put

```math
 N=4\lceil n(n-3)/4\rceil,\qquad s=9N/2,\qquad L=\binom n2 .
```

Each of $n$ cyclic groups has $`n-3`$ bit labels, one for every noncycle neighbor, sorted by that neighbor. Append the zero or two extra labels to the first group. Order the labels by concatenation, with cyclic successor. Label $b$ has a bit $`x_b`$ and three flags $`y_{bt}`$. There are also $`3N/2`$ spare flags. All flags together give $s$ rows.

* Link port three to port two of the successor. At a change of group, port two is the reader.
* Link the first ports indexed by each noncycle pair. The larger group's port is the reader. Link the two extra first ports, if present, with no reader.

The $`3N/2`$ links partition all ports. Each has a bit $e$ and the row restrictions $`e+y\le1`$ at its two ends. Each pair of groups has exactly one reader. Every nonreader is called bound. These are precisely the displayed matching restrictions. Selected links form a matching, selected flags choose their exits and every other unmatched row can take an alternative exit. Repeated exits are allowed. Thus forgotten matching entries restrict this display no further.

Write $`z_{bt}=x_b y_{bt}`$ on binary inputs. The old list reads bits, flags, links and products at the first two ports, $`9N`$ numbers. Append just $`U=\sum_b z_{b3}`$ to form the new hull $P$. The underlying graph on the $`7N`$ bits, flags and links has $`3N`$ product edges $`(x,y)`$ and $`3N`$ exclusion edges $`(e,y)`$. A product edge transmits both endpoint bits and their XOR. An exclusion edge has the same readings with the state $`11`$ removed. All products can be read as $`(a+b-c)/2`$ from endpoint values $`a,b`$ and XOR $c$. We never multiply fractional means.

## One explicit pair of complexes

Use binary triangle coefficients over $`\mathbb F_2`$. Require zero boundary off specified rings, each a three-edge cycle. Read the boundary value on a marked ring, which will be constant around that ring. All marked rings are disjoint, so every such request is a cycle. Both pieces also have interface rings where boundary is free until gluing.

1. The left piece has one connected sheet for each graph vertex with incidences, with one hole per incidence. It is a sphere with three holes for a bit and an annulus for a port flag or link bit. All holes are interface rings. Give each spare flag a disk with one marked boundary.
2. On the right make a separate check for every graph edge. Give each endpoint a sphere with three holes, one interface, one marked and one central. Give the XOR a separate annulus with one marked and one central ring. Identify the three central rings in this check. Use no other contacts within the right piece.
3. Glue only matching interface rings between pieces. Equivalently the two chain restrictions must induce identical binary boundary there. There are $`12N`$ shared rings and $`39N/2`$ remaining marked rings. Endpoint observations are taken on the right. For a repeated variable fix any one occurrence for its singleton output, using port two for $x$, the product occurrence for a flag and one fixed exclusion occurrence for $e$.

For explicit triangulations use three triangles in a disk, a strip of three triangulated quadrilaterals in an annulus, and an octahedral sphere with three distinct triangles replaced by annuli to fresh inner rings for the three-hole sheet. This last sheet has $`8-3+18=23`$ triangles. The rings to be identified are disjoint within each sheet. The annuli joining two interface rings are on the left only. Distinct right annuli use private marked rings. Hence the identification keeps distinct triangles and introduces no extra shared edges. Every edge has at most three cofaces. The triangle counts are

```math
 23N+6(9N/2)+3(3N/2)=109N/2,\qquad
 6N(2\cdot23+6)=312N .
```

The private two-coface adjacencies connect each sheet, so all triangle values on it agree. The three-coface equation at a central ring forces $`a+b+c=0`$ modulo two. Each interface equates its two endpoint values. Conversely such values determine every triangle and satisfy all unmarked equations. On an individual piece prescribe both interface and marked values. On the joined complex prescribe all marks. In either case a feasible full record has a unique filling. Multiplicity after projecting to the $`9N+1`$ outputs is a different matter.

On exclusion checks, removing $`11`$ is a **face** when the full edge marks are retained. The sum of $`(a+b-c)/2`$ over these checks is nonnegative and we impose value zero. Face selection commutes with imposing the interface equations here because this sum is nonnegative on the larger set and the common zero set is nonempty. This restriction on the observed boundary is imposed in the real polytope. On binary fillings this gives exactly the specified sparse matching display. Before the face selection the full marked response remains available. Any face followed by an affine readout can be used in the price pullback of [the first proof](faces.md#pulling-the-scores-back-before-counting). No embedding in a prescribed three-manifold is assumed.

## Integral pieces, fractional section

Use an interval per left variable and one probability simplex per right check, with its observations the state marginals. After excluding $`11`$ on exclusion edges these cost respectively $`14N`$ and $`3(3N)+4(3N)=21N`$ inequalities. For either piece the system is fixed before any objective. A simplex dual uses the largest coefficient on its normalization equation and the differences to it on nonnegativities. Interval duals use the appropriate bound. These certificates are integral on integer state costs and equality characterizes every maximizing mixture. The row restriction is also compatible with first keeping all four states and setting the forbidden mass to zero.

Equating singleton means at every interface makes the section. Eliminating the repeated means and their redundant intervals leaves $`21N+3N=24N`$ nonnegative state masses or spare bounds counted as inequalities, plus free equalities. This section asks for equal singleton means. A joint distribution has to match the entire interface law. Its **integral** points project exactly to the binary records. Over the reals a product with marginal means $`a,b`$ and joint mass $z$ has table

```math
 (1-a-b+z,\ b-z,\ a-z,\ z),
```

and an exclusion has the same table with $`z=0`$. In the old projection port three products can always be forgotten, since any two marginals admit a coupling. The remaining nontrivial components are paths. For a first-port link between labels $`a,b`$, the path runs

```math
 y_{\mathrm{pred}(a),3},\ e_{\mathrm{pred}(a),a},\ y_{a2},\ x_a,\ y_{a1},\ e_{ab}^{(1)},\ y_{b1},\ x_b,\ y_{b2},\ e_{\mathrm{pred}(b),b},\ y_{\mathrm{pred}(b),3}.
```

Every nonspare vertex occurs once. On a path, adjacent-state probabilities are precisely flows of value one. Merge the two starting states into a common source and the last two into a sink, retaining the endpoint state on each arc label. There are six three-state adjacencies and four four-state adjacencies. Thus the old image has a fixed integral lift with $`34N/2+3N=20N`$ inequalities. Path decomposition proves exactness. For any integer arc prices, maximum remaining path values give integral vertex potentials with nonnegative reduced slacks. Every maximizing path uses only tight arcs, and every such path wins. Signed display costs can be assigned to their own transitions and one incident transition per singleton. All these claims include the zero objective.

### The primary face

Use the historical [primary score](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/count.md) at the same pin. Each term on a third port uses the aggregate via $`2U`$ once in the sum.

```math
 A=2\sum_{\rm links} e+\sum_{\rm rows}y-\sum_{\rm bound}(x+y-2z),\qquad
 g=s-A .
```

On the section, $g$ is the sum of the spare deficits, $`1-e-y`$ at each exclusion end, and the disagreement probabilities at bound products. It is nonnegative. At equality, both ends of each link equal $`1-e`$, and every bound flag equals its own bit with zero disagreement. Internal successor links propagate equality within a group. With $`X_i`$ one chosen copy per group, the reader for groups $`i,j`$ has endpoint means $`X_i,X_j`$. The entire table is determined by its one remaining joint mass. Every such collection of pair tables sharing singleton means extends to this section, by assigning the forced equalities above and setting spares to one. Thus on the primary face the section gives precisely independent pair tables subject to common singletons.

On **actual** fillings at equality all copies are binary and the reader mass is the product $`X_i X_j`$. Every group word occurs, the full marked assignment is forced by it, and the selected bits and reader entries give exactly $`C_n`$ after convexification. In particular this works even though the individual third products were erased. These assertions about a chosen marked record do not count raw alternative exits in an external matching host.

### An integer price with a unique fractional maximum

Put $`M=L+2`$ and price

```math
 W= M A+\sum_{\rm readers}(x+y-2z)+X_1 .
```

For a reader write $`D_{ij}=1-x-y+2z`$ for its agreement probability and $`E=\sum D_{ij}`$. Each endpoint of this reader can be compared to its group's chosen bit along a simple path of bound contacts and link equalities. A bound contact differs by at most its disagreement. A link differs by at most the sum of its two exclusion deficits. Within a group use the chain of internal successor links, and for the flag use the reading link from its bound end. This uses each charged term at most once per path. Each endpoint therefore differs by at most $g$. Since $`D_{ij}\ge|x+y-1|`$, we have

```math
 |X_i+X_j-1|\le D_{ij}+2g,\qquad
 2X_1-1\le D_{12}+D_{13}+D_{23}+6g\le E+6g .
```

For the second inequality add the deviations on $`12,13`$ and subtract the deviation on $`23`$. Hence

```math
 W-Ms-L=X_1-E-Mg\le \tfrac12-\tfrac12 E-(M-3)g .
```

Equality at $`1/2`$ requires all primary and reader deficits zero. It forces $`X_i+X_j=1`$ on every pair, so every group mean is $`1/2`$. Set every reader joint mass to zero and every bound joint mass to $`1/2`$, the links and ports to $`1/2`$, and all spares to one. All tables are feasible, including the third-port sum $`N/2`$. Every table is forced. This is a unique exposed section vertex and a visible nonintegral value. With integer right sides the fixed system admits no integral optimal dual at that price. The fractional winner disproves scalar exactness, independently of any requirement to decode a winner.

For actual records $g$ is integral and a unit loss outweighs all $`L+1`$ possible secondary rewards. At zero loss a group word of weight $k$ earns $`k(n-k)+X_1`$. Thus the true maximum is $`Ms+\lfloor n^2/4\rfloor+1`$. **All** balanced words containing the first group tie, with count $`\sum_{k\in\{\lfloor n/2\rfloor,\lceil n/2\rceil\}}\binom{n-1}{k-1}`$. The half point cannot come from a common distribution since no binary triple disagrees on all three pairs.

### Literal early deletion

Forget the interface before identifying endpoints and keep only the old outputs and $U$. On exclusion checks keep just one endpoint for each $e$ and take each flag from its product check. No relation between $e$ and that flag survives. Even if the forbidden fourth state was already deleted, the unused other endpoint can always be zero. Each product check now has its independent terminal $`X_{bt}`$, and $`x_b=X_{b2}`$. This is exactly the literal raw list as a set of displayed points, with no assertion about equal underlying fiber sizes.

The independent first-port triangle $`0\le z_{b1}\le y_{b1}\le1`$ costs three inequalities. Port two has a four-state simplex. At port three use $`0\le y_{b3}\le1`$ and two global bounds $`0\le U\le\sum_b y_{b3}`$. This is the projection of independent triangles for the third checks, since their conditional product intervals add. Link and spare intervals cost $`6N`$. The total $`15N+2`$ agrees with [MODEL's published sharpening](../sparse-order/order.md) at `0d2b1719a1063c379b87522dec9dd491b5dab817`. It improves on the older $`70N`$ enumeration. No independent credit for that count is intended.

Here is the dual check. For coefficient $`\gamma`$ on $U$ use its positive part on the upper bound and its negative part in magnitude on the lower bound. Add $`\max(0,\gamma)`$ to every third-flag price. The remaining factors have the interval and simplex certificates above, using the unimodular triangle coordinates $`1-y,y-z,z`$ at the first port. This is one integral system and an integral dual for all integral display scores. For $`\gamma=0`$ the entire conditional interval ties. At binary flags with $k$ third ones, the observed product sum $j$ has $`\binom kj`$ choices of contributing ones, with further free hidden terminals at the zero flags. In particular all ones on bits, flags, links and products is now feasible and gives $`M(s+3N)+1`$, strictly above the section optimum. The same local tables lost the row conditions that made the exposed face possible.

### The exact early optimum at the same price

Let $`r=n(n-3)/2`$ count first-port readers, and let $h$ count labels with a first-port reader and a bound second port. There are $n$ second-port readers, the first copies of their groups. Exactly the last $`n-2`$ groups have a smaller noncycle neighbor, so by the sorted order $`h=r-n+2`$. The chosen representative for group one is its first label, where port one is bound.

For fixed $`x_b`$, write the contribution of a bound port as $`M(2z-x_b)`$ and a reader as $`My+x_b+y-2z`$. In the raw display, all links and spares win at one. At ports one and three the hidden bit can be chosen independently. At a bound one of these ports choose $`y=z=1`$, and at a reader choose $`y=1,z=0`$. At port two the bit is $`x_b`$. A bound second port contributes zero for $`x_b=0`$ with either flag, and $M$ for $`x_b=1`$ with flag one. A reading second port always takes flag one.

Changing the bit from zero to one therefore changes the optimized three-port contribution by $`-M,-2M-1,1,-M`$ for the patterns bound/bound, bound/reader, reader/bound, reader/reader at the first two ports. The bonus on the chosen representative cannot change its choice. Only the $h$ labels of the third pattern take bit one. Starting at all bits zero the third ports earn $`2MN`$, first ports $`M(2N-r)+r`$ and second ports $`Mn+n`$. Thus

```math
 \max W_{\rm early}=M(s+4N-r+n)+L+h,\qquad
 \#\text{ winning displays}=2^{N-n-h}.
```

The free second flags on bound/bound labels are the only multiplicities in these displays. Every third product equals one, so taking only their sum loses no distinction between these winners.

## What the correction costs

* Cutting off this single half point is cheap. Even the valid inequality $`W\le Ms+\lfloor n^2/4\rfloor+1`$ suffices to exclude it. The count below requires correctness on **all** scores.
* For any ordinary real LP with the correct support on all real scores, the projected polyhedron equals the target by separation. The pinned price proof in [faces.md](faces.md#pulling-the-scores-back-before-counting) charges at least $`(3/2)^{n-1}`$ inequalities tight at one lifted point. Thus retaining the $`24N`$ inequalities of the reduced section requires at least $`(3/2)^{n-1}-24N`$ extra inequalities even with arbitrary auxiliary variables, equations and altered projections. Integrality declarations alone are outside the LP model. A baseline upper bound is one nonnegative weight per binary record with a normalization equation, at most $`2^N5^{3N/2}2^{3N/2}`$ weights. This counts inequalities without implying efficient computation.
* For arbitrary $`P+Q=R`$ the same new display obeys (3) and (4) of [the tied product test](products.md). For the pinned rows, after $A$ one may use $`M'=2n^2+1`$ as primary multiplier since the secondary linear form (2) has coefficient absolute sum at most $`1+(n-1)+2\binom{n-1}{2}\le n^2`$ and the primary gap on binary records is one or more. This transfer measures forced faces in the original image and keeps the target ties. The [linear control](products.md#an-exponential-obstruction-on-a-linear-integral-control) blocks conversion of a large count alone into extra inequalities.
* The incidence lists, sparse score maps and equations have $`O(N)`$ nonzero entries with $`O(N\log(2N))`$ indexed bits. The stated probe coefficients have $`O(\log n)`$ bits. In the original ring chart product prices can be cleared by doubling **all** prices and values. TDI here concerns the stated state and flow formulations with integer coefficients on their variables. No claim is made about total unimodularity of the signed simplicial boundary matrix, gate counts, bit-time for arbitrary real descriptions, or the minimum number of triangles for a single unweighted boundary request.

## Reproduction

[pieces.py](pieces.py) instantiates the two complexes, their edge cofaces, sheet connectivity, sparse links, primary words and half tables for $`4\le n\le9`$. It checks the raw products and tied third sums separately. For $`n=4`$ it gives $`1466`$ triangles, three true winners at $`149`$, a unique relaxed value $`301/2`$ by the proof, and one early winner at $`294`$. [Section.lean](Section.lean) checks the reader inequalities, three-edge error bound given its pair premises, strict price conclusion and half equations. All four declarations use `propext`, `Classical.choice` and `Quot.sound`. The topology, general LP and incidence transfer are hand arguments. Use the commands in [faces.md](faces.md#verification-boundary) with `pieces.py` and `Section.lean`.
