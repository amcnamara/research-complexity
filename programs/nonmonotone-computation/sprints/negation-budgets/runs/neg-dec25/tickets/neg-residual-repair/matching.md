# Which matching squares admit correction?

**Yes for the median with linear overlap.** Keep the entire side-$`m`$ panel. For $`m\ge5`$ and $3m$ shared bits the correction merely checks that each row and column is nonempty. It saves a NOT, keeps every input of that panel and pays at most $`2m^2+3`$ additional binary gates. Making the signal constant by fixing data always loses bits.

**No universal recovery of the whole panel.** At any positive overlap, even a shared input literal can force the correction to cost at least as much as monotone matching of side $`m-1`$. A different signal bounds the worst-case recoverable side by $`m-\lceil t/2\rceil+O(\log m)`$ at fixed polynomial cost, where $t$ is the smaller shared shore. These lower bounds concern access to the continuation on unchanged data. The logarithmic term uses the external exponential monotone lower bound specified below.

## Installation and resource to minimize

Use the [two panels](https://github.com/amcnamara/research-complexity/blob/8a38be06a53dfe79cdd0849087f42779dbc6d9fc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/matching.md) of the parent. Each of $`P,Q`$ has $`m\ge2`$ rows and $m$ columns, $t$ row names and $u$ column names in common, $`0\le t\le u\le m`$ after transposition. The $r=tu$ common cells are identified, with one independent bit per edge. Thus $`N=2m^2-r`$ and

```math
T=\mathrm{PM}(P)\lor\mathrm{PM}(Q).
```

A side-$`k`$ installation leaves the $`k^2`$ individual edge bits of a square in one panel free and fixes every other bit by a constant. It must give $`T=\mathrm{PM}_k`$ for **every** assignment to the square. Installations can depend on the original circuit. Only the square varies during evaluation. Every cell is essential by taking a permutation through it and deleting it.

Use the [shared correction criterion](interface.md). On the resulting face write $g$ for the input of the first NOT. Price the smallest monotone $M$ satisfying $M=T$ whenever $`g\ne T`$. It costs $`\mu(T,g)`$ binary gates from the retained data. For every continuation, feeding $M$ to all former consumers of the NOT and applying (2) there gives an exact circuit of binary size at most $`B+\mu(T,g)+4`$ with $`q-1`$ NOTs in place of $`q\ge1`$. In the opposite direction, a single legal continuation $`H_*`$ forces any monotone circuit using even adaptive calls on the same data to spend at least $`\mu(T,g)`$ gates outside calls, including any reused prefix. The ordinary Boolean complexity of $T$ is polynomial by polynomial-time bipartite matching. Hence $`H_*`$ has a polynomial realization for the signals below. This converse permits arbitrary later NOTs and gives them no fixed small bound.

## The median reduces exactly to dense negative tests

Take $`h=\lfloor N/2\rfloor`$ and $`g=[|x|\gt h]`$ on the **original** input. It costs at most $`N(N+1)`$ binary gates by prefix threshold tables. [The parent weight argument](https://github.com/amcnamara/research-complexity/blob/8a38be06a53dfe79cdd0849087f42779dbc6d9fc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/faces.md) leaves at most $`h=m^2-\lceil r/2\rceil`$ free bits if $g$ must be constant. Consider any $`k\le m`$ with $`k^2\gt h`$. Define

```math
w=k^2+m-k-h-1.
```

Let $`S(k,w)`$ be minimum monotone size to accept every permutation matrix and reject every nonmatching matrix with at most $w$ missing cells on side $k$. Other answers can be chosen subject to monotonicity. Then

```math
\min_{\text{side-}k\text{ installations}}\mu(T,g)=S(k,w). \qquad (3)
```

* **At least that much is forced.** Call the chosen panel $P$. At least $`m-k`$ exterior ones are required, since a free permutation must yield some full matching with $m$ edges. Hence every matrix with at most $w$ missing cells has $g=1$.
* **Every permutation has low weight.** At least $k$ exterior zeros are forced when $`k\lt m`$. Number the free rows and columns first in their respective orders. Every nonidentity cyclic shift in $P$ takes some free row outside the free columns, since a proper nonempty consecutive interval on the cycle has trivial translation stabilizer. If all exterior edges of this shift were present, turn on just its internal free edges. Panel $P$ would be perfect while the free square has an empty row. Thus all $`m-1`$ disjoint shifts need separate exterior zeros.
* For $k=m$ and $`t\lt m`$, set just the common rectangle of $P$ to one, leaving its other cells zero. A private row is empty. Panel $Q$ must fail even with all its common bits high. Its $m$ disjoint cyclic matches each require an exterior zero. In both cases, if $a$ exterior ones occur, a free permutation has weight $`a+k\le N-k^2\le h`$. When $k=m=t$, the panels coincide and $`m\le h`$ directly. Thus (1) of the interface forces acceptance of each permutation and rejection on the specified dense negatives.
* **Attainment.** Put a diagonal on the $`m-k`$ remaining rows and columns of $P$ and set every other exterior bit to zero. The target is exact. Either $Q$ has an empty private row or the panels coincide. Now $g=1$ exactly for at most $w$ missing cells in the free square. Accepting permutations forces acceptance on all positives by monotonicity. These two tests are sufficient for (1), proving (3).

This minimizes over all completions, including those where either panel might supply a particular positive answer. The argument assumes neither that the correction is a threshold nor that the original circuit treats both panels symmetrically.

## Cost and an example with errors in both directions

Put

```math
d=\max\big(\{0\}\cup\{j:1\le j\le\lfloor(k+1)/2\rfloor,\ j(k+1-j)\le w\}\big).
```

Write $`C(\ell)`$ for the binary monotone size of $`\mathrm{PM}_{\ell}`$, with $`C(0)=0`$. Then

```math
C(\min(k,2d))\le S(k,w)\le O\left(k^2\sum_{j=1}^{d}\binom{k}{j}\right). \qquad (4)
```

These are the Hall tests and comparable embeddings from [family 040, two edge counts](https://github.com/amcnamara/research-complexity/blob/bc2e3e66e254a389460b2be0dd24cb67bd12f316/branches/monotone-matching-between-two-edge-count-layers.md), used here on the precise one-sided promises in (3). There is no public information input in the corrected circuit.

**Upper bound.** Test all sets of sizes $1$ through $d$ on both shores for at least as many distinct neighbors as their size. Use OR at each possible neighbor followed by a threshold table and combine tests by AND. Every positive passes. By [Hall's theorem](https://doi.org/10.1112/jlms/s1-10.37.26), a negative has an empty rectangle with shore sizes summing to $k+1$. At most $w$ missing cells force its smaller side to have size at most $d$. This side fails the test. At $d=0$ the test is the constant one.

**Lower bound.** Take $`\ell=\min(k,2d)\ge1`$. Feed $M$ a diagonal block of an arbitrary side-$`\ell`$ matrix $Y$ and an identity on the remaining names. Permutations force the right answer when $Y$ is positive. A negative $Y$ has an empty rectangle with sides summing to $`\ell+1`$. Its smaller side $j$ is at most $d$. Extend its larger side by all $`k-\ell`$ extra names on that shore. This misses the dummy diagonal. Fill every cell outside that enlarged rectangle. The resulting supergraph remains negative and is missing $`j(k+1-j)\le w`$ cells, since the area increases up to the midpoint. It forces rejection of the embedded input below it. The resulting projection computes $`\mathrm{PM}_{\ell}`$ exactly.

**Full side.** For $k=m$ and $`r\gt0`$, $`w=\lceil r/2\rceil-1`$. For $`r\le2m`$, $d=0$, so $`g\le T`$ on the padded face and the one-OR correction works. For any $`r=O(m)`$, $`d\le 2w/m=O(1)`$ and the cost is polynomial with one exponent depending only on the linear bound.

In particular take $`t=3,u=m`$ with $`m\ge5`$ and set every private bit of $Q$ to zero. Now $`m\le w\lt2(m-1)`$ and $d=1$. A permutation is a positive below the median, whereas the graph missing exactly one row is a negative above it. Thus neither constant meets (1). Use the AND of the $2m$ row and column nonemptiness tests. The test costs $`2m(m-1)+2m-1=2m^2-1`$ binary gates. With the four output gates, at most $`2m^2+3`$ extra gates and one fewer NOT suffice for **every** continuation. A full hard panel survives with $`\lceil3m/2\rceil`$ more independent positions than freezing allows. With the reconverging example in [the interface](interface.md), the permutation and the complete graph also witness failure of pure substitution without the output correction.

**Range.** Use $`C(\ell)\ge 2^{\Omega(\ell)}`$ for all sufficiently large $`\ell`$ as detailed below. Since $`d\ge\min(\lfloor w/k\rfloor,\lfloor(k+1)/2\rfloor)`$, at full side $`r=\omega(m\log m)`$ forces superpolynomial cost. More generally at any polynomial cost, (3)–(4) imply $`k\le\sqrt h+O(\log m)`$. Indeed $`k=\Theta(m)`$ above the freezing cap, so $`d=O(\log m)`$ forces $`w=O(k\log m)`$ and $`k^2-h\le w+1`$. Conversely any fixed additive excess above $`\sqrt h`$ gives $`w=O(k)`$ and a polynomial correction. This leaves a gap for growing excess up to logarithmic order.

## A different first signal defeats the full-panel repair

Suppose $`r\ge1`$. Take $g$ to be one particular shared edge. In **any** full-panel installation that edge belongs to the free data. Give its row a one in another column and make every other entry of that column zero. Keep the rest of the row zero except for the chosen edge. Install an arbitrary square $Y$ on the other $`m-1`$ rows and the other $`m-1`$ columns, excluding the compulsory column. Toggle the chosen edge off and on. In both cases the reserved column must be covered by the chosen row, so the two comparable assignments both give $`\mathrm{PM}_{m-1}(Y)`$. The paired test in the interface forces

```math
\mu(T,g)\ \ge\ C(m-1).
```

In fact $`M=\mathrm{PM}_m`$ with the chosen cell fixed to zero works, since all positives at $g=0$ stay positive and deletion cannot turn a negative positive. The lower bound can coexist with a polynomial original circuit. This rules out a polynomial repair of **every** first signal in this interface even when exactly one bit is common. When only one bit is common the median on those same panels needs just the one-OR repair.

## How far can a nested majority be corrected?

Let $`1\le t\le u`$. Use the parent's strict majority of the $t$ strict row majorities on the common $t$-by-$`u`$ rectangle. This costs at most $`tu(u+1)+t(t+1)`$ binary gates. Put

```math
a=m-\lceil t/2\rceil,\qquad p=\lfloor t/2\rfloor+1,\qquad s=m-t.
```

The parent freezes this particular signal on side $a$ and on no larger square. Consider side $`k=a+\Delta\le m`$ for $`\Delta\ge1`$. Set $`\ell=k-p=s+\Delta-1`$. Apart from the exception below,

```math
C(\ell)\le\min_{\text{side-}k\text{ installations}}\mu(T,g)\le O\left(k^2\sum_{j=1}^{\ell}\binom{k}{j}\right). \qquad (5)
```

**Exception.** For $`\Delta=1`$, $t=u$ odd and $`s\lt p`$, the minimum is zero. The signal can be corrected with just one additional AND.

**Lower bound.** Work inside any installed square. It meets at least $`t-(m-k)=p+\Delta-1`$ shared rows and some $`c\ge u-(m-k)=u-\lceil t/2\rceil+\Delta\gt u/2`$ shared columns. Reserve exactly $p$ shared rows for padding. Pick $p$ distinct columns and match these rows to them bijectively. The remaining $`\ell`$ rows and columns form a core $Y$.

At the lower point put the chosen padding matching and $Y$ in the square with zeros elsewhere. At the upper point fill the reserved rows throughout the square. The core rows can only use core columns, so both answers equal $`\mathrm{PM}_{\ell}(Y)`$. No restriction is imposed on edges of $Y$.

At the upper point the reserved rows see a strict majority of common ones and suffice to force $g=1$. At the lower point each reserved row has at most $`u-c+1\le\lceil t/2\rceil-\Delta+1`$ common ones even with the worst exterior. If this is at most $`\lfloor u/2\rfloor`$, these $p$ rows force $g=0$. Otherwise $`\Delta=1`$, $t=u$ odd and $c=p$. Outside the exception $`s\ge p`$, so $k=p+s$ leaves at least $p$ columns outside the common set. Use those for the padding matching. Each reserved row then has at most $`u-c=p-1`$ common ones, again forcing $g=0$. The [paired restriction](interface.md) proves the lower bound. Choosing the padding rows **inside** the shared rectangle leaves the other rows completely available to the core.

**Upper bound.** Take ordinary diagonal padding with no other exterior ones. If $`u\ge2`$, no shared row outside the free square can vote one. If $u=1$, then $t=1$ and $k=m$, so there are no such rows. Thus $g=1$ entails at least $p$ rows with at least $`\lfloor u/2\rfloor+1\ge p`$ free neighbors each. Any empty Hall rectangle either avoids those rows and has at most $`k-p`$ rows, or includes one of them and has at most $`k-p`$ columns. The Hall tests through size $`\ell=k-p`$ therefore reject every high negative and accept all positives, as required by (1). This proves the upper bound including $`\ell=0`$.

**Construction for the exception.** Here $`t=u=2p-1`$ and $`k=p+s\le t`$. In $P$ choose all $k$ free rows among the common rows. Use $p$ common columns and all $s$ private columns as the free columns. Give the remaining $`p-1`$ rows only a matching to the omitted $`p-1`$ common columns. Add **all** edges from the free rows to those omitted columns. All other exterior bits are zero. The omitted rows still require the omitted columns. As before, $Q$ is either disabled or identical, so the target is exactly $`\mathrm{PM}_k`$. On a positive, $p$ different free rows must match to the $p$ free common columns. Each already has $`p-1`$ common exterior ones. They force $g=1$, proving $`T\le g`$. Take $M=0$ and return $`g\land H(x,0)`$. Counting only exterior weight would miss the direction of these edges.

**Consequences for fixed polynomial repair cost.** With the exponential premise below, (5) allows a side above $a$ only in the exception or when $`s+\Delta=O(\log m)`$. Bounded $`s+\Delta`$ suffices by the upper bound. In particular if $`s=\omega(\log m)`$, this **specific** signal has an exact largest side admitting polynomial repair for every continuation. It is $a+1$ when the exception applies, and $a$ otherwise. For example when $`1\le t\le m/2`$, the largest side for this signal is $a$ for large $m$. This last conclusion holds also when the installation may be chosen after reading the continuation, since $`H_*`$ works simultaneously on all installations.

For a guarantee over **all** first signals of size at most $`N^D`$, fixed $`D\ge2`$, this gives the upper bound $`a+O(\log m)`$, since the exhibited signal fits that budget for large $m$. For $t=0$ the geometric upper bound is already $a=m$. The parent obtains at least $`a-O_D(\sqrt t\log m+\log^2 m)`$ for all such first signals by freezing alone, using its separate [Rao rank-gap premise](https://github.com/amcnamara/research-complexity/blob/8a38be06a53dfe79cdd0849087f42779dbc6d9fc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/matching.md#quantitative-input-and-cost). Thus correction keeps the leading worst-case side bound in this interface. A prescribed small budget for **all** later NOTs could exclude the adverse witness.

## Dependencies and scope

Only the asymptotic lower bounds on correction cost use [Cslib Frontier, `degreeThree_lower_bound` at 377e003c](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107). A dense test of size $`C(\ell)`$ also works on all subgraphs of the selected host. Add at most $`\ell^2+2`$ nodes for inputs and constants in the gate graph. The theorem gives $`C(\ell)+\ell^2+2\ge2^{\kappa\ell}`$ for some fixed $`\kappa\gt0`$ at all large $`\ell`$. See the [source audit](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) and [build receipt](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md). This uses neither a uniform generator nor a randomized lower bound. That external build was not repeated here.

The equations price an unchanged-data interface with literal square installations for deterministic total matching. They do not address rewrites inside the continuation, access to other data assignments, arbitrary encodings of the square, or uniform NOT savings for general circuits. The signal-specific gain cannot be iterated as an arbitrary-prefix theorem. The tests and formal coverage are in [the replay record](checks.md).
