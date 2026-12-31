# The rank of values and height slopes on wall contacts pays for comparisons

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** In the output-free apex model, the least possible number of physical maxima is exactly a minimum rank on the walls. Only values and two scalar height readings per wire are needed. The records need not describe open neighborhoods. One may mix the two readings of the inputs at any tie. On projection one may change the full word and the supplying comparison from price to price.

This gives an unconditional $`(\tfrac12-o(1))n^2\log_2 n`$ rank bound on every such table for $n$ retained bits. It gives a stronger deletion test than counting surviving slots alone in one explicit family. A superpolynomial rank bound is open.

## Price records

Use the [brief](../../../SPRINT.md). A graph on $k$ bits takes the price $`(a,y)`$ and zero. Count each physical addition and maximum once, allowing arbitrary depth, reuse, repeated inputs and discarded wires. Let $`M(k)`$ be the minimum number of physical **maxima** alone among the same finite exact covers. Thus $`M(k)\le L(k)`$. All costs in $L$ still include additions. A rank saving below pays for a new graph in the first measure, with a separate cost estimate for additions.

Fix $`2\le n\le k`$ retained positions. Lift $n$-bit prices by putting zero on all omitted coordinates, keeping height. Sample an arbitrary dense set on each entire relatively open simple wall. Its equation is $`a=p(x)^\top y`$ strictly above all competing words, where $`p(x)`$ lists the bits and distinct pair products. At each lifted price record the **actual value** of every wire in the original graph. In addition record two scalar assignments of heights, subject separately to the following rules.

* Height input has reading one. Other inputs and zero have reading zero.
* Add readings at sums. At a strict maximum use the reading of the larger input. At a tie allow any rational convex combination of the two readings. Use one reading per physical wire throughout each assignment.
* At least one wire has different readings between the two assignments at this price.

The last requirement is feasible for any exact cover. The full labels extending $x$ all tie at the lift. Choose any one of them. Perturb toward a simple contact of that label by adding a small Hamming penalty against other labels, adjusting height for the constant. Approach within its wall avoiding all proper within-wire cuts. At each such price some maximum has two exposed slopes of different heights, since the difference is a nonzero multiple of the word normal with height coordinate one. Finiteness gives a fixed pair at a fixed maximum along a subsequence. Both still attain at the lift. The maximum and minimum heights of each exposed face propagate by the rules above with pure choices, even at reconvergences. This proves feasibility, including at arbitrarily small margins. Sampling all prices also works.

Stack the values and both readings in a single column per wire. The columns may have infinitely many rows. Take their rational rank modulo the span of the raw input columns. Call this $`\rho`$. Addition columns are already determined. For every allowed table of a graph with $g$ maxima,

```math
                              M(n)\le \rho\le g .                         \qquad (1)
```

In particular when $`k=n`$, **every** such table of **every** minimum-comparison graph has rank $`M(n)`$, even if only one chosen contact per sampled price supplies the difference. The minimum rank over all covers and tables is exactly $`M(n)`$.

## Eliminating dependent columns

Traverse the graph in order. Retain a maximum column exactly when independent of the raw columns and previously retained columns. There are $`\rho`$ retained maxima. Each input of each retained maximum has a single rational linear expression in the raw prices and earlier retained outputs that is true **on the whole stacked table**. Fix one expression for each input. The omitted coordinates are zero. Use a comparison of the two expressions at each retained maximum.

At the sampled prices the resulting signed expressions reproduce all retained values, by induction. They also accept both sets of recorded readings algebraically. An input expression uses the same coefficients on values and on readings. The retained comparison obeys the original strict or tie rule at that sample. No claim is made that a substituted expression equals the original function off the sampled prices.

To realize the expressions with the physical gates, represent a signed variable by a pair of wires whose difference is a positive integer scale times that variable. Start with raw pairs $`(w_i,0)`$. At each retained comparison choose a common positive scale clearing both rational input expressions and all earlier scales used. Build both input pairs with additions, swapping the two slots for negative coefficients. Integer multiples use doublings and sums. For common-scale pairs $`(u^+,u^-)`$, $`(v^+,v^-)`$ use the output pair

```math
                 \big(\max(u^++v^-,v^++u^-),\ u^-+v^-\big).
```

This uses exactly one physical maximum per retained column. Repeated references use the same wires. Unused wires may be counted as well.

Suppose all physical maxima of this new graph had zero exposed height width at a sample. Every wire would then have a unique exposed height. At a retained comparison with equal signed inputs, both cross sums attain, so their exposed heights agree. Subtracting the common second-slot height and dividing by the positive scale gives **equal** input readings. Induction now forces both recorded readings at each retained column to be its unique pair difference of heights divided by scale. At a strict comparison this is immediate. At equality even two different convex mixtures give the same number. Since all columns are in the span, both readings agree everywhere at this sample, a contradiction.

Thus positive height width occurs on a physical maximum at every sampled price. For any fixed finite graph this condition is closed, by taking the finite union over maxima and pairs of vertices of different heights of the loci where both attain. Hence every simple wall is covered, in particular every generic part for the **new** graph. This proves (1). Extra comparisons elsewhere, or several witnesses at one price, cannot invalidate this argument.

## A bounded-cost version for pure choices

For pure readings, one can bound addition cost independently of the denominators of sampled prices. Each complete choice gives every wire a formal linear slope with integral entries of magnitude at most $`2^s`$ for original total size $s$. Restrict these vectors to the retained coordinates, including height. Use both choices at every sample. Here pure means selecting one attaining input at every tie.

For each label separately, group samples by the pair of complete choices. Drop groups whose prices do not linearly span that wall hyperplane. Only finitely many groups occur, so removing these proper subspaces leaves a dense sample in each wall. Use only the remaining groups. For any linear relation among columns on this table, equality of values implies the same relation of projected slopes on the full wall hyperplane for each choice. The height readings give the missing independent direction. Conversely a relation on all those slope coordinates implies the table relation. This works for real coefficients too, since the slope matrix is integral and has the same rank over the rationals and reals.

Raw columns in the slope matrix are constant across choices and span every such constant vector. Subtract each wire's slope at one reference choice from its slope at every choice. The rank of the resulting matrix is the quotient rank $`q\le\rho`$ on the remaining groups. This centering also explains the difference between counting slots and counting independent changes.

Put $`N=1+n(n+1)/2`$. The matrix before centering has rank $`p=N+q`$. In expressing either input of any retained maximum, use all raw columns and the earlier retained columns. They are independent in this matrix. Choose a nonsingular row minor of their size. By determinants, each expression has a common denominator and integer numerators of bit length $`O(p(s+\log(2p)))`$, since each determinant has magnitude at most $`p!2^{sp}`$. Use as scale at step $i$ the running product of the two denominators per step through $i$. Thus every required integer multiplier has bit length $`O(qp(s+\log(2p)))`$ for $`q\ge1`$. Including the cross sums and both slots, total physical cost is at most

```math
                          O\big(q^2p^2(s+\log(2p))\big) .                  \qquad (2)
```

This is a polynomial overhead. A fractional saving in total physical cost remains open. For the first measure the new graph uses just $q$ maxima.

## Consequences for minima

The [simultaneous strict bound](strict.md) charges strict maxima alone. Its surviving graph retains at most the original number of maxima minus the strict count. The same proof therefore gives

```math
 M(k)\ge M(n)+mn\big(\log_2 n-O(\log\log(n+2))\big),
 \qquad k=n+m+\lceil\log_2(n+1)\rceil .
```

For integer sizes $t$ decreasing from $k$, take $`n=t-\lceil\sqrt t\rceil`$ and $`m=t-n-\lceil\log_2(n+1)\rceil`$. Uniformly at large $t$, the increment is at least $`(1-o(1))\sum_{n\lt i\le t}i\log_2 i`$, since $`n/t\to1`$ and $`m/(t-n)\to1`$. Sum down to $`\sqrt k`$. With (1) this proves

```math
                \rho\ge M(n)\ge(\tfrac12-o(1))n^2\log_2 n              \qquad (3)
```

for tables with $n$ retained bits.

If $L$ has a polynomial upper bound, so does $M$. Take $b$ greater than the polynomial's degree. At arbitrarily large record lows of $`M(k)/k^b`$, every graph with $`g=M(k)`$, **every** choice of $n$ retained bits and **every** table satisfy

```math
                           \rho\ge (n/k)^b g.                            \qquad (4)
```

The same conclusion applies after first exposing any center with a full projected cube and bypassing strict maxima, by [CHARGE's restriction argument](../tickets/ac-charge-pruning/pruning.md#the-choices-in-the-infimum). Form the table in that residual graph on the smaller prices. The center must be common to all prices. This also charges lost columns at strict gates without charging them twice.

For $`n=k-\lceil\sqrt k\rceil`$ it would suffice to prove a rank loss of $`g f(k)/\sqrt k`$ in some such table of one minimum-comparison graph at every large size, with $`f(k)\to\infty`$. This contradicts (4) for every fixed $b$. With $`f(k)=\Omega(k^\delta)`$, $`0\lt\delta\le1/2`$, telescoping over $`\Theta(\sqrt k)`$ steps down to half size would give $`L(k)\ge M(k)\ge2^{\Omega(k^\delta)}`$. No such loss is established. The minimization here differs from minimizing additions and maxima together.

## A test against simultaneous bypasses

Here is a family where the distinction matters even when counting only maxima. Use $`K=2^k`$ words with linear base scores $`s_x=p(x)^\top y`$. For each unordered pair of distinct words introduce $`D\ge1`$ separate physical copies of $`\max(s_x,s_z)`$. Let $`U_{xz}=U_{zx}`$ be their sum, shared between the two incident labels. The terminal comparison for each word is

```math
               \max\left(a+\sum_{z\ne x}U_{xz},\space
                                 (1+D(K-1))s_x\right).                 \qquad (5)
```

All scores and multiples use paid additions. The terminal has a unit jump at every simple contact of its word. This is a structural control of total size $`O(D4^k+2^k(k^2+\log(D+1)))`$, without an output.

After any projection to $n$ bits the least number of remaining maxima under global bypasses and discards as in [CHARGE's origin test](../tickets/ac-charge-pruning/traces.md#what-the-origin-permits) is exactly

```math
                             2^n+D\binom{2^n}2 .                         \qquad (6)
```

Indeed all pair comparisons are horizontal. For each retained word $u$ take a generic wall price, also avoiding accidental coincidences of distinct projected base scores. There must be a terminal for some full label $x$ with a height jump there. The formal linear equality between its arms is forced on the entire wall hyperplane, by excluding finitely many additional proper cuts. In each retained singleton coordinate its slope identity reads

```math
          u_i + \sum_{j=1}^{D(K-1)} b_{ji}
                          =(1+D(K-1))x_i,\qquad b_{ji}\in\{0,1\},
```

with $x_i$ indexing the retained bit. Thus the projection of $x$ is $u$, and every incident copy must contribute that very same projected bit vector. Choose one such terminal per projected word. Between any two of the chosen full labels, **every** one of the $D$ shared comparisons must be kept. A fixed bypass could not give both different projected labels. This proves the lower bound. For the converse keep those terminals and their mutual comparisons, bypassing a comparison with just one chosen endpoint toward that endpoint. Delete unused wires. The chosen terminals witness all corresponding walls. At $`k=n`$ this proves global pruning irredundancy after trimming dead additions.

In contrast choose the two pure records at each lifted simple contact by comparing all pairs consistently. Resolve the tied terminals for the winning projected label toward opposite inputs in the two records. Other terminals attain at their first input. Projected pair columns depend only on the unordered projected labels. Equal projected labels give a raw linear form. Projected terminal slopes depend only on the projected word, because each projected word has equally many extensions. Hence

```math
                       \rho\le 2^n+\binom{2^n}2,                         \qquad (7)
```

independently of $D$. The large discrepancy with (6) is a property of this presentation. Ordinary reuse could merge identical gates in a redesign. A genuine minimum need not have any such duplicates.

## Verification boundary

[WallRank.lean](WallRank.lean) checks uniqueness of tie readings with equal input slopes, scale arithmetic, cross sums, recovery from wall and height, centering and two binary endpoint implications. Eight Lean 4.19 reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact fixtures](wall_rank.py) compare rational rank using scalar records, full projected slopes and centered slopes over all 24 orders on two retained bits. They give rank ten for four graphs with 10, 22, 64 and 148 maxima, including two projections from three bits. They also check 531,441 paired comparison masks and 81 choices of terminal sets. The latter counts test the discrete endpoint requirements. The full compression, geometry and asymptotics are written arguments.

Supervisor work after [CHARGE's physical trace test](../tickets/ac-charge-pruning/traces.md) at `1c036bbe003699f0c16056dcef9b60bfc53c1580`. That argument counts marked physical slots. Here dependencies use values and height readings simultaneously across all samples and permit new physical sums. [SUBTRACT's span control](../tickets/ac-subtract-span/shear.md) at `4c39ead3a19d7b08f3add3036c3397481c70ede2` concerns convex functions with a small Jensen gap, a different requirement. No intersection cost follows from exact subtraction. Approximate contacts do not supply the required two readings. Independent review and priority remain open. No class conclusion.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/wall_rank.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/WallRank.lean")
```
