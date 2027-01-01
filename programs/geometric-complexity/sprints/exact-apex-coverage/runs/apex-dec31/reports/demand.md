# Which changes of slope does a later contact actually use?

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** Charge each comparison on just the open wall patches where it is an ancestor of the chosen witness. On that domain one can replace it by a fixed rational expression even if this gives arbitrary wrong answers elsewhere. The domains can differ from wire to wire. This gives a necessary independence test on genuine minima, a quantitative packing test and a lower bound that ignores all variation after a contact has already been supplied.

The [application to ESCAPE](demand-ratios.md) separates this test from the [confirmed obstruction](../tickets/ac-check-projection/review.md). Even after the allowed projections and prunings, the dominant columns in that obstruction have **zero value** modulo raw prices on their respective demands. Two slope columns per group suffice there. A separate comparison of two sums preserves the local behavior of the whole group at the designated terminal contacts. The original lower bound on the rank of the pruned graph stands. We allow changes to the comparisons, which pruning alone prohibits.

## Data in the physical graph

Use the [exact model](../../../SPRINT.md) with $`D=1+k(k+1)/2`$, $`H_x=(1,-p(x))`$ for the singleton and pair indicators of a binary word, and $`h_x(w)=H_x\cdot w`$ for height and base prices. One acyclic graph on all real prices takes raw coordinates and zero, counting every physical binary addition and maximum once, including unused wires, with unlimited depth, repetition and reuse. A simple wall has just one zero gap and all others positive. Away from proper cuts of that wall by within-wire vertex equalities require an actual nonpoint maximum face. There is no output.

Let $g$ count maxima in the given graph, $s$ all physical gates, and $`M(k)\le L(k)`$ the respective minima. Use a topological ordering of the maxima and retain both branches when defining ancestry through sums and maxima. We allow rational signed input forms for the comparison count, using the [physical realization](wall-rank.md#eliminating-dependent-columns) and charging additions separately below.

Partition a dense open part of each simple wall into finitely many relatively open patches by the formal linear choices. At each patch $P$ assign **one** witnessing maximum $`w(P)`$ with point faces at every strict ancestor and two attaining input slopes differing by a nonzero multiple of $H_x$. The earliest nonpoint maximum always works. One may use a different assignment on finer open patches. Define

```math
 W_i=\{P:w(P)=i\},\quad
 U_i=\{P:i\text{ is a strict ancestor of }w(P)\},\quad
 J_i=\{j\lt i:U_i\subseteq U_j\}.
```

Call $U_i$ the demand on comparison $i$. A true ancestor of $i$ is in $J_i$ and is demanded also on $W_i$. Every comparison has point faces where it is demanded. Slot use is deliberately conservative, including the predecessors of losing inputs. A maximum outside the ancestry can be allowed in $J_i$ because the new expression only needs its value where that maximum is also demanded.

On $U_i$ compare column $i$ against the raw linear forms and columns in $J_i$, with **one fixed rational combination** for the entire domain. In the following two tests put $i$ in the indicated set if no combination works.

* $A$ tests equality of the ambient slopes of all these locally linear functions.
* $V$ tests equality just of their values on the patches. Equivalently compare slopes modulo the respective $`\mathbb Q H_x`$ on each patch.

Thus $`V\subseteq A`$. Empty demand gives neither charge. These counts use different row sets and are not the rank of a single rectangular matrix. Real and rational dependence agree for these tests by the finite rational slope equations. Let $`F=\{i:W_i\ne\varnothing\}`$.

## Two replacements

**Preserving slopes.** There is a graph with a prefix of $`|A|`$ comparisons and at most $`|F\setminus A|`$ parallel terminal comparisons that supplies the assigned contacts. In particular

```math
             M(k)\le |A\cup F|\le g .                                  \qquad (1)
```

Process maxima in order. At a selected index keep one comparison on the substituted inputs. Otherwise store the linear expression supplied by the test, recursively substituting earlier expressions. Use zero if the demand is empty. All expressions are in raw inputs and earlier selected comparisons. The substituted expression for $i$ has the original ambient slope on $U_i$. For a linear substitution this follows from $`U_i\subseteq U_j`$ at every used earlier column. For a retained maximum it follows from exactness of its two inputs there. They are locally linear, and a tie at a demanded maximum has equal slopes. This inductive statement concerns signed functions. Any intervening physical bend at the price already gives coverage.

On $W_i$ the two input expressions have the correct slopes because their ancestors are demanded. If $`i\in A`$, its comparison is present. Otherwise put this comparison of substituted inputs in the final layer, even if the stored expression for its output is zero. A nonzero gap slope survives on the wall. At a point where all earlier physical faces are points, a comparison of signed pairs has the specified slope difference up to a common positive scale. We obtain actual coverage. Coverage on these patches suffices for the new graph, since a nonzero multiple of $H_x$ has nonzero height and the union of attainment loci with positive height width is closed for a finite graph.

**Preserving only values.** There is another graph with a prefix of $`b=|V|`$ comparisons and a single parallel terminal layer of size at most

```math
                     t=|F\setminus V|+2|A\setminus V| .                \qquad (2)
```

Use value substitutions at every omitted index, choosing an ambient substitution whenever available. On all demanded patches this preserves values by the same induction. Supply each omitted witness's input comparison as above. For each $`i\in A\setminus V`$ also compare each of its two substituted inputs against its substituted output. These are two tests on the prefix alone.

Fix a patch and work on a smaller open part avoiding proper cuts. If the prefix has not bent, consider the first demanded index on this patch whose substituted ambient slope is wrong. At this index all used earlier slopes are correct by inclusion of demands. It cannot be an ambient substitution or a retained maximum. An attaining old input equals the substituted output in value there, yet has different slope. The corresponding extra test therefore bends with the wall direction. If there is no error, the designated witness works as in (1). This proves (2) without requiring compatibility of substitutions off demand. In particular earlier comparisons need not have a common domain of accuracy.

A small control shows why extra tests can matter. Use two distinct raw gaps $u,v$ at two bits, with $`q=\min(u,v)`$ feeding $`\max(0,-q)`$. Use separate raw segments for the two other labels. On the simple $u$ and $v$ walls the value of $q$ is zero. Direct zero substitution kills the terminal change on both. The two tests of the arms against zero restore these contacts. This only refutes that particular substitution without tests.

**Physical accounting.** The columns in the tests are old columns. For slopes their entries have magnitude at most $2^s$. For values restrict to the wall by substituting its equation for height. With $`p=D+g`$, nonzero minors give a common denominator and integer numerators of $`O(p(s+\log p))`$ bits for each chosen dependence by determinant expansion. A maximal independent set of columns suffices. Store signed pairs without expanding substituted occurrences into paths. For example take the product of the at most $g$ denominators and increase its exponent once per topological step including additions and final tests. Clear the current denominator against the spare factor. Using unit factors when all denominators are one works as well. Each new coefficient has polynomial bit length in $s+D$, and binary doublings and sums for each of the polynomially many references give polynomially many physical additions. Each signed maximum uses one physical maximum. These are comparison savings. There is no corresponding claim of a fractional saving in total gates.

## Consequences of actual minimality

In **every** comparison minimum, for every assignment and order, a comparison outside $F$ must be in $A$. Otherwise (1) reduces the count. Among comparison minima choose one with the fewest internal maxima, meaning maxima feeding another maximum through any path. In this minimum **every internal maximum is in $A$**, even if it is also a chosen witness elsewhere. Indeed terminal maxima never lie in $A$. If an internal maximum were missing, (1) either decreases the total or preserves it with fewer internal comparisons, because the whole new terminal layer has no later uses. This would contradict the second minimization.

There is a simultaneous version for the last comparisons of a prefix. It also applies to an antichain by taking its downward closure as the prefix.

**Common test on all patches missed by a prefix.** Fix a downward closed prefix of the given ordering. Take just its maximal internal members having no successor in the prefix. On the patches where no comparison in this prefix has bent, these members' slopes are independent modulo raw prices and the other prefix columns. To see this, assign first contacts in the given ordering. A selected prefix member is demanded only beyond the prefix, on patches where the entire prefix has point faces. Declare **all prefix comparisons** demanded on all such patches in addition to their previous demands. Each selected member now has precisely this common domain. Inclusion along dependencies is preserved because the prefix is downward closed. The proofs of (1) and the secondary minimization still apply. In particular the restriction of a putative relation to the last selected member with nonzero coefficient would contradict its test, after ordering the incomparable maximal members last within the prefix. Reordering within the prefix preserves the missed patches. One may keep the original assigned witnesses.

**Packing across labels.** For $`2\le n\le k`$ let $`H=\sum_{j=0}^{k-n}\binom{k}{j}`$. Fix all original sets $J_i$. A certificate for $i$ is one of its own witness patches or a failed system expressing its ambient column via raw and $J_i$ columns on demanded patches. At most $`D+g+1`$ scalar rows suffice for failure by linear algebra, hence at most that many patches. For every set of $`m\gt g-M(n)`$ comparisons there are at least

```math
                          \frac{H}{D+g+1}                               \qquad (3)
```

certificates for members of the set with pairwise disjoint **label sets**. Members may repeat. Otherwise remove the labels of a maximal packing. Fewer than $H$ labels were removed. On the remaining family no member has its own witness or an obstruction to the ambient substitution, even using the fixed old eligibility lists. Applying (1) on that family drops all $m$. By the [trace projection argument](../tickets/ac-charge-pruning/traces.md#the-size-of-the-exceptional-label-set) the remaining labels project fully onto some $n$ positions by Sauer's bound. Substitute zero on omitted prices and approach the lift on a retained simple wall. Positive exposed height width survives, contradicting $M(n)$. Unlike a marked input slot, the second kind of certificate requires failure of a simultaneous linear identity on actual downstream demands.

If $M(k)$ is polynomially bounded, fix an exponent $a$ greater than a bounding degree. At arbitrarily late record lows of $`M(k)/k^a`$, every comparison minimum has $`M(n)\ge(n/k)^a g`$. For $`n=k-\lceil\sqrt k\rceil`$ only $`O_a(g/\sqrt k)`$ indices can each have packing number below $`H/((D+g+1)(g-M(n)+1))`$, by (3) and the pigeonhole principle. This threshold is at least $`2^{(1/2-o(1))\sqrt k\log_2 k}`$ under the polynomial hypothesis. A saving beyond the stated exceptional fraction at all sufficiently large sizes would reopen the unrestricted argument. None is proved.

## Large value demands are necessary

For the two counts in (2), put $`p=\log_2(k/(1+\log_2(2+t)))`$. Then

```math
                  p\to\infty \quad\Longrightarrow\quad
                  b\ge(\tfrac12-o(1))k^2p .                             \qquad (4)
```

In particular if $g$ is polynomial, even this count of comparisons increasing **values on strict downstream demands** is at least $`(\tfrac12-o(1))k^2\log_2 k`$. Variation confined to the comparison's own designated contacts or other unrelated patches gives no credit. If $`b=O(k^2)`$ the number of terminal tests in (2) must be exponential by the subsequence argument. When there are no later demands at all, separate raw comparisons for every word indeed give $b=0$ with exponentially many terminal tests.

Here is why the [value-rank counting proof](value-rank.md) extends to a prefix of $b$ arbitrary comparisons with $t$ parallel terminals. Record the ternary signs of the entire prefix. Take three high boundary prices with the same record. For every word tight at the first, approach inside its simple wall preserving the strict signs at the first. Refine to fixed choices. Every resolution there yields the correct prefix values at both other prices by the identical record. If the prefix supplies a first bend, two resolutions at that comparison differ by a nonzero multiple of the word normal, so both other gaps must be zero. Otherwise a terminal supplies a nonzero normal on the open patch. Its signed gap at the two other prices is a nonzero multiple of their gap pair, by the same resolution argument. Therefore there are at most $t$ nonzero rays of such pairs. No correctness of the eliminated expressions on those other prices is needed. Only the actual replacement graph is tested.

Use the [order centers](value-rank.md#many-independent-orders-with-a-full-cube-remaining) with $m$ selector rows and $a$ blocks of length $`\ell`$ in each row, writing $`n=a\ell`$ and $`Q=\ell!`$. When three orders differ pairwise in $j$ blocks of one row, two prefix choices per such block and fixed generic positive block weights yield $2^j$ distinct rays for $j$ positive. Thus truncate the triple budget at $`J=\lceil\log_2(2+t)\rceil`$. The [row induction and support count](value-rank.md#counting-records-and-losing-rank) apply verbatim to the actual prefix. With $T$ the maximum number of strict prefix decisions and $`d=1+ma(\ell-1)`$, they give

```math
                 Q^{ma}\le 2^T\binom{d+T}d(3^a Q^{3J})^m .
```

At that center expose and project onto the payload and height. All payload words have tight extensions. The [finite closure argument](one-bit.md) gives a smaller cover with at most $b-T$ prefix maxima and at most $t$ parallel terminals. A strict terminal can pass a prefix input and needs no replacement. With the initial $p,J$ fixed use $`a=\lceil Jp\rceil`$ and at current size $`K\ge k/p`$ set $`\ell=\lfloor(K-\lceil K/\sqrt p\rceil)/a\rfloor`$ and $`m=K-n-a\lceil\log_2(\ell+1)\rceil`$. Uniformly $`\log_2\ell=p-O(\log p)`$, $`m\sim K/\sqrt p`$ and $`n\sim K`$. When $`T\le mnp`$, the log binomial costs $`O(mn\log p)`$, giving $`T\ge (1-o(1))mnp`$. Larger $T$ suffices directly. Sum until below $k/p$, using $`mn\sim(K^2-n^2)/2`$, to obtain (4).

## Scope and remaining gap

The [ordered pairs](boundary-pairs.md) used identities on the entire boundary. Here smaller domains isolate comparisons that matter to a specified contact. The [common column example](common-columns.md) creates independent changes on every wall, but on its probe patches the auxiliary graph supplies a contact first. Assign that contact and the later artificial changes are absent from the demands. This does not establish that the same columns are dependent elsewhere. The explicit [ratio test](demand-ratios.md) shows that an obstruction surviving both complete pruning and ordinary rank can lose almost all of its count under (1).

These changes concern the signed reuse obligation. The [strict comparison](strict.md), [projection](../tickets/ac-charge-rank/transfer.md) and [terminal packing](shared-layer.md) inputs are project arguments as published at `9676285ff9568f8a63d7e8e373fd780b59b74c6f`. The counting argument is a modification of [value rank](value-rank.md) at `0efd26c263c2bf72a72c94051cdb4ae1cb9a4dc8`. The only set-family bound in (3) is the Sauer inequality proved by the union and intersection induction in [the layer test](shared-layer.md#what-a-minimum-forces-after-dropping-positions). Independent review and priority of this extension remain open.

The tests use true open patches at all positive margins. Approximate support with an open miss does not suffice. The exact summand identity gives no budget for the residual. The assignments allow multiple witnesses and a shared last comparison. Unrelated breaks can occur before or after a designated comparison. Nothing forces the new dependence test to remove enough comparisons of a minimum after projection. No superpolynomial rate for $L$, algorithmic transfer or class consequence follows. [Verification and replay](demand-ratios.md#checks) cover both notes.
