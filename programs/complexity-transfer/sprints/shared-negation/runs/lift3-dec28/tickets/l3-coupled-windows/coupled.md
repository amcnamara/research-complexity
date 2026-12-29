# What a shared signed projection forces one rank away

**WINDOW · circuit · candidate.** Keep the [rank-indexed exterior equations](../l3-window/proof.md#passing-the-exterior-equations-down-once) and allow a monotone circuit to combine the actual terminal answers arbitrarily. For the ordinary reduced equations, every nontrivial terminal on one negative necessarily **accepts at every strict exterior surplus**. Just two matched subwords per terminal suffice. All these acceptances hold on the **same input**, including for shared producers. This replaces the independent substitutions of the [earlier count](../l3-window/limit.md#what-the-final-computation-may-use).

The resulting size obstruction holds for polynomially many overlapping terminals of up to $`P^{1-\epsilon}`$ groups at gap $`g=\lceil\log_2\log_2 P\rceil`$, for every fixed $`\epsilon\gt0`$. It also holds for a specified forward elimination order. The [escape](#a-change-of-coordinates-without-an-extra-equation) changes a coordinate and works with a basis even after redundant equations have been removed. No unrestricted NOT bound changes.

## Interface and claim

Use the [ordered split host and conventions](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison) including the labels, constants, trees, request order, matching and singleton first-core charge fixed before the circuit. There are $`P=16v`$ ports. Accept the full upward closure of coherent edge addresses and reject the full downward closure of satisfying common two-entry edge tables. Other answers are free. Circuits are deterministic, nonuniform and exact. Count physical binary AND and OR and unary NOT gates once, including input complements, with free inputs, constants, fan-out, wires and depth.

Use the [reviewed grouping](https://github.com/amcnamara/research-complexity/blob/de55634e3846fbf18b511be095f06b05d4f2645f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets). All that matters here is a partition into $`N=\Theta(P)`$ bounded groups. Groups can be disconnected. A group lists the boundary strings admitting internal assignments using present tuples. On live words all lists are nonempty. Write $`r_i`$ for the affine dimension of list $i$, $`r(U)=\sum_{i\in U}r_i`$, $`R=r([N])`$, and $`D_U`$ for the number of crossing incidences belonging to $U$. Distinct groups have distinct incidence variables even on the same edge. Impose equality across each such edge.

Fix the flags of **one** selected rank interval. The following conditions define the cut at which the lower bound applies.

1. Above the cut is an arbitrary monotone circuit of the individual scores in unary, liveness and terminal answer bits. Arbitrary increasing observations of these scores are allowed. Count every physical gate, including those below the cut. For a terminal let $`\varnothing\ne U\subseteq[N]`$ be its active groups, $`E=r(\bar U)`$ and $h$ a fixed nonnegative exterior index. Set $`h=a-t`$ for the indices of the earlier construction with anchor $a$. We deal with negative indices below.
2. At $`E=h`$ the exterior producer gives both signs of every entry of the reduced row echelon equations on $U$, in fixed incidence coordinates, for the projection of all equalities with **only** the exterior hulls imposed. Use pivots as row labels, zero rows for absent pivots and a contradiction slot. A consistent projection has the usual unique reduced system. One can supply multiple copies with different column orders. For each sign the producer is monotone on the whole live domain with the interval flags fixed. Exactness at equality is required even when a hypothetical input with those fixed flags has total rank outside the interval. The producer can use any gates shared with any other producer subject to these conditions.
3. The terminal reads those signs and the active data by a monotone test, accepting on matched coherent words. It can simply check feasibility by listing active assignments as in the [original terminal](../l3-window/proof.md#passing-the-exterior-equations-down-once). At $`E\lt h`$ require the terminal low on the positives used below. Gating by $`[E\ge h]`$ suffices. For $`E\gt h`$ impose **no answer condition**. The terminal has no other input from the exterior. This is a cut at decisions. The combining circuit does not get all intermediate raw entries from different sets as separate inputs.

Let $c$ be the number of connected components obtained by splitting every group internally and put $`R_*=D_{[N]}-c`$. Suppose the interval contains $`R_*-g,\ldots,R_*`$ with $`1\le g\lt N`$. For the active sets $`U_i`$ of the terminal inputs that reach the decision and a circuit of size $s$,

```math
\binom{N}{g}\le\sum_i \binom{|U_i|}{g}
\le (2s+1)\binom{L}{g}, \qquad L=\max_i |U_i| . \qquad (1)
```

The first inequality retains the individual mask sizes. The second counts at most two input sockets per binary gate and the output itself. Repeated uses of one terminal can be charged once. No sum over circuits or paths occurs. A full active set is allowed and pays the whole incidence count in the middle. An empty active set would already ask for the entire decision in the exterior and is excluded.

## One actual negative

Let $y$ contain exactly the tuples of prescribed parity at every vertex. Use the identity table on every edge. This is a negative. Each internal connected component of a group has a positive even number of crossing incidences. Connectivity gives positivity and four-regularity gives evenness. The boundary list of that component consists of all strings of the prescribed total parity. Necessity follows by summing, and sufficiency by fixing nontree internal edges to zero and solving a spanning tree from the leaves. Components are independent. Thus all lists are live, every group has rank at least one and $`R(y)=R_*`$.

Fix a proper nonempty $U$ and take any $`0\le h\lt E(y)`$. Write $b$ for one incidence in $U$ of an edge to the exterior. The following construction simultaneously handles all signs in a reduced projection, even at loss one.

* Choose global addresses $`z_0`$ satisfying all charges except at the active endpoint of this edge. Flipping that charge makes the sum even, so the tree argument on the connected host supplies the addresses.
* The exterior vertex component facing $b$ has at least two edges to the active vertices, by the same cut parity. Flip the chosen edge, a path within that component and another cut edge at its other end. The path may have length zero. The resulting $`z_1`$ still satisfies every exterior vertex and has the opposite bit at $b$.
* At the exterior end of the chosen edge pin its incidence to its value in $`z_j`$, for each $`j\in\{0,1\}`$. Extend this to **exactly** $`E(y)-h`$ pins on exterior group boundary incidences, at most the degree minus one in each internal component. Use the same incidence positions in the two words and the respective values in $`z_j`$. These are restrictions of port lists at exterior vertices. Two ends of an exterior edge can be pinned separately. Within each component of a group every chosen pin costs exactly one rank by the boundary parity description. There is capacity $`E(y)`$ in total. Leave the active lists at $y$.

Call the resulting words $`w_0,w_1`$. Both are below $y$, have $`E=h`$, and have consistent exterior projections. In each projection $b$ is pinned. A reduced basis contains **that unit equation**. Indeed the unit functional is a consequence, so it is in the coefficient row space. Its pivot coefficients in the reduced basis must select just the row of $b$. No other row uses $b$.

Toggle just the right side of this row in the first system. The active incidence assignment of $`z_0`$ with $b$ flipped now works. It satisfies the active lists of $y$, the other projected rows are unchanged and the new pin is satisfied. This mixed system is itself an **exact matched projection** on a positive word. Toggle the bit at the exterior end in every surviving tuple there in $`w_0`$. This translates the corresponding list without changing its dimension. The only effect on the projection is translation in $b$. The altered global assignment witnesses positivity. The argument uses the same changed word in every column order.

At $y$ each sign present at either $`w_0`$ or $`w_1`$ is physically high by monotonicity. In particular the right side of the pin has **both signs high**. Every sign needed by the changed system comes from $`w_0`$ except the new right side, supplied by $`w_1`$. With the active data unchanged, the terminal must accept. This uses a coordinatewise comparison with the accepting evaluation on the positive word. No signal has been reset. The witnesses can depend on the terminal because the upper input $y$ is fixed. There is no need for one matched subword common to the terminals.

### From a forced answer to physical cost

For each $g$-set $S$ of groups use a positive $`x_S`$ with **even** parity at every vertex, pinning one crossing incidence to zero in each selected group, at the chosen end only. All-zero addresses work. The group scores are those of $y$ less one exactly on $S$, and

```math
E_i(y)-E_i(x_S)=|S\setminus U_i| .
```

The upper circuit accepts $`x_S`$ and rejects $y$ at the same flags. Its score and liveness inputs only increase. Some actual terminal therefore falls from one to zero. The below-match condition gives $`h_i\le E_i(x_S)`$. The forced surplus answer gives $`E_i(y)\le h_i`$. For $`U_i=[N]`$ the latter holds trivially. Hence both scores equal the index and $`S\subseteq U_i`$. Counting the covered sets proves (1).

For $`g\le L`$ the ratio of binomials is at least $`(N/L)^g`$ by taking the product. At the proposed growing gap, no fixed degree works with $`L\le P^{1-\epsilon}`$. More generally size $`P^a`$ needs $`L\ge N/(2P^a+1)^{1/g}`$. At the **literal eighth power** substitute eight here. For bounded $L$ already $`g=9`$ fails at all sufficiently large orders and the exponent comparison alone leaves $`g=8`$ open. For $`L\le P^{1-\epsilon}`$ it suffices that $`\epsilon g\gt8`$ by a fixed positive margin. With $`L=O(g)`$ and the growing gap the lower estimate is $`P^{(1-o(1))g}`$. These conclusions apply on every sufficiently large order to this interval. A selector can split this particular interval. This alone is not a lower bound on its number of flags.

## Application to the earlier gate recurrence

Use one chosen incoming parent for each child as in the [projection recurrence](../l3-window/proof.md#passing-the-exterior-equations-down-once). The guard on dropping $B$ into the exterior at child index $h$ is

```math
G_j=[E_{\rm parent}\ge h-j]\land [r(B)\ge j] .
```

Gate **both** signs of the selected parent entries and local equations by these choices. The signs for a local hyperplane are a point outside it and the intersection test in the earlier proof. Use dual AND and OR for calculation on signed data. Exactly one choice passes at a match. Below, every guard fails. The signed inputs selected for the last projection are then bottom pairs, possibly followed by fixed constants. Every output of that calculation is below the result on any legitimate signed inputs to the calculation. In particular take a parent system with a contradiction and any local equations. The terminal feasibility circuit rejects on those data, proving the needed below-match condition even without the final guard. The root with constant equations can instead be masked, or treated as the full active set at once in (1).

The signed computation also extends formally to every integer $h$. At the root use $`[0\ge h]`$ and the fixed equalities. The guards and both signs are nonincreasing in $h$ by induction, since local signs at choice $j$ do not depend on $h$. There is no index-dependent simplification of the signed circuit in this argument. At an actual index every required parent is present by $`0\le t+j\le D_{U\cup B}`$. For a negative $h$, comparison with the formal index zero gives acceptance on $y$ whenever the exterior is nonempty. This extension adds no gates. Alternatively one can discard impossible indices at the outset if the consuming recurrence permits it.

Reducing pivot rows back to front after each elimination fits the cubic per-index allowance. In fact **forward echelon insertion alone** suffices with the following choices in the [checked update](../l3-review-windows/review.md).

* Keep one fixed order of the incidence variables. Move dropped columns to the front at each projection, preserving the relative order on the survivors. Insert the parent rows first. In each batch of local equations insert all unary ones before any wider ones. Use the uncombined disjoint edge equalities at the root.
* Take $b$ to be the first cut incidence among the final active coordinates. While both ends of its edge survive, the disjoint equality stands alone. At the first drop of its exterior end, this equality pivots on the dropped variable. No other parent row uses either end. The matching unary constraint on that end produces a pure pin at $b$ before any wider local row can involve it. Subsequent insertions do not change stored rows.
* A pure pin at a surviving pivot stays pure through all later drops. Before its own reinsertion, a combination of other parent rows cannot have leading entry $b$ in the new order. Such a combination would vanish on the dropped columns and every earlier survivor. Its leading entry would already have been $b$ in the old order, impossible with the $b$ pivot row omitted. Thus the pure row stores unchanged. At the final projection rows with earlier pivots can only be the disjoint equalities internal to the active union. Later pivots cannot touch $b$.

This proves the pin and isolation facts on both matched words. For this order use the stated assignment-enumerating terminal. The mixed row list certainly has the displayed satisfying assignment, whether or not it is the list reached by inserting the translated equations. For arbitrary readers the common translated word argument above uses **canonical** reduction. This distinction matters if several noncanonical arrays are combined.

### Price and sharing

With $M$ one plus the number of parent incidences, selecting the guards, local equations and parent bits and eliminating the rows cost $`O_d(M^3)`$ per child index, for fixed group bound $d$. A row addition conditioned on a bit uses a constant number of gates per entry also in the signed version. There are $`O(M)`$ indices. Only one incoming edge computes a child's data. The upward score recurrence can use every child at all its parents. The split schedule of the [earlier bound](../l3-window/proof.md#reusing-the-same-union) uses $`\binom{b-1}{g-1}`$ splits at $b$ bins with $`M=O_d(gN/b)`$, and $`\binom Ng`$ terminals. Directly retaining the dependence on $g$, one anchor costs at most

```math
O_d\left(P^2+2^{O_d(g)}\binom Ng+
 (g+1)^5\sum_{b=g}^{N-1}\binom{b-1}{g-1}(N/b)^4\right).
```

Indeed there are $`g+1`$ outgoing edges per split, and the unary score sum and the maxima fit in this allowance. Enumeration on $`O_d(g)`$ bits absorbs polynomial factors at the terminals. With $`D=D_{[N]}`$, all ranks need $`g+1`$ such computations, one per offset. Share the $`O(D^2)`$ rank thresholds, one padded selector on $`K=\lceil(D+1)/(g+1)\rceil`$ intervals using $`4(2^{\lceil\log_2 K\rceil}-1)`$ gates of which $`\lceil\log_2 K\rceil`$ are NOTs, and $`O((g+1)(D+1))`$ output routing. This is the earlier variable-degree upper estimate including the equations and all parents. Neither changing the insertion order as specified nor reducing the rows changes its powers. For fixed $`g\ge5`$ it is $`O_{d,g}(P^g)`$, including $`o(P^8)`$ for six and seven. The [reviewed comparison](../l3-review-windows/review.md) saving seventeen on every sufficiently large order remains available. For the growing gap this schedule would save an unbounded number **if** the cost could be made polynomial. The actual count prevents doing so by changing just the monotone decision above these terminals.

## A change of coordinates without an extra equation

First consider the cheap raw test in [the earlier limit](../l3-window/limit.md). For each edge require an address value available at both ends. Computing the two value flags at each end takes fourteen ORs per end. Two ANDs and an OR combine them, then AND over edges, at most $`64v-1`$ gates. This defeats the earlier single conflict and accepts the full parity column $y$ here.

There is another raw test. At each vertex OR the eight tuple flags of either parity separately. A pair of flags represents possible bits. For the parity of two independently chosen bits use two products and an OR per output value. Fold over the vertices and read the even flag. The cost is $`14v+6(v-1)`$ gates. A coherent choice is always even because every edge contributes twice. The test rejects $y$, hence AND with any full separator preserves both closures. There is also a way to make the **projection answer itself** reject $y$ at every surplus.

For every nonempty active union replace one coordinate by the parity $p$ of **all** active incidence bits, keeping the others. This is invertible. Order $p$ last among variables in the reduced calculation. Store the earlier pivot rows and the two bits

```math
B_0=[\text{the projection admits }p=0],\qquad
B_1=[\text{the projection admits }p=1]
```

with both signs. Use canonical empty output on inconsistency. The two bits replace the final variable and contradiction slots. In a consistent reduced system the last variable is either free or pinned. The four pairs encode free, the two pins and empty. Both statuses of the variable need to be read by the assignment test, which uses $`B_{p(z)}`$ along with the earlier rows on each assignment $z$. There is no additional parity equation or appended decision. Conversion in either direction uses fixed linear operations, signed Boolean gates and reduction, within $`O_d(M^3)`$ per index.

Narrow the **positive** $`B_i`$ wire by AND with a necessary condition. At the root require zero total parity. On dropping $B$, take the two positive bits of the selected parent, and the two possible parities of the incidence strings separately allowed at each dropped group. Convolve these flags by the same six-gate operation and require the resulting parity $i$. A child witness extends to a parent witness whose parity is its parity plus the dropped parities. This proves necessity at a match. The local flags can use the original lists, since a linear form constant on a nonempty list stays constant on its hull. Leave the negative wires unchanged. Matched signs remain exact and all the additional gates are monotone.

On $y$ the exterior groups have fixed total parity. At every index only that parity can have a high positive bit, by induction from the root through **all** passing guards. Equality of the two boundary parities follows from cancellation of interior edges. The active groups require the opposite parity. Every terminal rejects $y$, even when its exterior is strictly above the index. This costs $`O_d(M)`$ additional gates per index after selection and conversion. The upper size and NOT estimates just given hold, with the same parent sharing. Exactness at matched terminals is all the earlier score recurrence needs, so this is an explicit correct full separator, including the eighth-power examples. It has no extra report to discard. The first failed step in the lower proof is that a physical incidence pin may now be a combination of rows. Changing that incidence alone changes $p$ too. The two matched words cannot supply the forbidden parity flag.

This escape handles the adverse inputs. It gives no fixed-degree construction at the growing gap. The count also does not cover arbitrary cross-terminal reading of signed data, an unmasked independent signal below the index, or a new selector. Those possibilities must be assessed on the full promise.
