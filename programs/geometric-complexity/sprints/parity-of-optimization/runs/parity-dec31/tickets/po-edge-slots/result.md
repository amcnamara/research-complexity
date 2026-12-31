# Two physical maxima suffice for every change of the two terminal inputs

**Author result for [signed](../../../../../../OBLIGATIONS.md). Unrestricted size remains open.** Fix $`n\ge2`$, $`N=2^n`$, $`D=n(n+1)/2`$ and one [valid graph](../../../../SPRINT.md) for all signed integer prices including ties. Its inputs are the prices and zero, and every binary addition and maximum costs one, with exact values, unlimited reuse, depth and redesign. Require parity of the support of the hull of the word vectors $`a_x=p(x)`$ of singles and pair products. Allow any lattice summand in $`C_n+2Q`$ at no separate description cost.

Assume the [reviewed terminal property](../po-check-wall/review.md). At generic true walls every earlier wire has even length and the final maximum switches strictly. At a generic facet **inside** a strict winner cone call it a test if either of the two input slope residues changes, including simultaneous changes. Let $J$ collect **all** earlier physical maxima with odd length on any test, including inactive ones. Keep the same two slots and the same graph across all prices.

**The sharp minimum of $`|J|`$ is two.** On every exposed triangle some one sector already needs two. Yet the same two can serve all tests on all triangles and throughout all interiors, with exactly one earlier odd maximum per test. This holds at polynomial overhead relative to any supplied valid graph. The conclusion concerns the set of comparisons charged at these changes. The whole remaining prefix is still paid.

| Question | Answer |
| --- | --- |
| What must continue from the boundary? | Every pair of incident collars prescribes the net change of the sum. In some sector per triangle the two separate changes are independent. Each fixed input has at least $`\binom N3`$ distinct odd lines supported on three words. [Triangle proof](triangle.md) |
| Must a nonzero sum persist? | It can pass through zero in every sector of every generic triangle. In each strict cone the two displaced winners agree on a connected open set meeting every line through that cone in one common direction. Different nonzero labels have disjoint relative closures there in the strict cone. [Price maps](transport.md#the-same-two-slots-on-the-entire-fan) |
| Can the comparison labels repeat? | One fixed earlier maximum per slot suffices for all its changes. Each test goes from an open tie to strict loss of the changing slot or the reverse. At strict final choices all earlier residues are locally constant in this graph. [Physical accounting](transport.md#what-every-physical-predecessor-does) |
| How much work survives deletion? | With two labels and $`n\ge3`$, even deleting both columns and every test leaves at least $`D-2`$ independent rows in each strict winner. In the audited graph those remaining rows consist of two disjoint copies of the old interior rows inside the open agreement set. [Deletion proof](accounting.md) and [exact transport](transport.md#exact-physical-rows-including-the-hidden-changes) |

## Why a fixed interior probe can miss every boundary label

The following quantitative point uses **unchanged** constants of [the reviewed radius](../po-edge/radius.md#scale-and-separation). Suppose the supplied graph for one pass has $s$ gates of which $m$ are maxima. In the resulting graph, at **every** integer price $u$ with a strict target winner $x$ and

```math
                   \lVert u\rVert_\infty\le D\,2^m ,
```

both slots have residue $`a_x`$ on all nearby full cells. Their sum is zero. The price itself can be a tie at other wires. This statement concerns the target winner and permits unequal input values.

Indeed put $`A=2^{s-m}`$, $`R=2^m`$ and $`V=\lVert v\rVert_\infty`$, using the published displacement vector $v$. Every formal old wire slope has one-norm at most $A$. A choice at a maximum only selects an earlier form, and each addition at most doubles the running bound. Consequently every gap at $`2u`$ is bounded in magnitude by $`4A\lVert u\rVert_\infty`$. The other trial is $`16\lVert u\rVert_\infty`$, so $`\rho(u)\le16A\lVert u\rVert_\infty`$. The base bound is $`B_0=4AR`$ and $`K=12(1+DB_0V)+1`$. The sum of the powers in $v$ is less than $`2V`$. For any rival $y$,

```math
   \rho(u)\lvert(a_x-a_y)\cdot v\rvert
    \le 32 A D R V \lt \tfrac23 K .
```

The initial score gap is at least one, so the winner remains strict at both displaced prices in [equation (1)](transport.md#the-same-two-slots-on-the-entire-fan), and on neighborhoods by continuity. For a terminal supplied graph and $`n\ge3`$ one already has $`m\ge D+1`$ by the [local rank bound](../../reports/local-rank.md#within-one-open-cone) and the root's zero interior column. The agreement on this box is compatible with all the required odd lines, since the latter can occur arbitrarily close to true walls. The model permits unbounded signed prices.

## The missing inequality and its falsifier

Let $`S_2(n)`$ be minimum total size requiring terminality and $`|J|=2`$. Let $`S(n)`$ be the unrestricted minimum. The [reviewed terminal pass](../po-edge/result.md) followed by [the audit of the same pass on a terminal graph](transport.md) gives an absolute constant $C$ with

```math
       S(n)\le S_2(n)\le C(S(n)+D+1)^{36}.
```

Each pass charges the full supplied graph, its copies, the guard, positive pair operations, integer multiples, additions and closing comparison. If already terminal, just one pass of exponent six suffices. There is no claim of small absolute size or preservation of a minimum.

One sufficient missing inequality can be stated on **arbitrary** terminal graphs. For a physical maximum $`j\in J`$ let $`P_j`$ count its distinct strict ancestor gates including additions. Let $`L_j`$ count the distinct triples on which it jumps oddly at a test of some reversing sector. Set $`L_j=0`$ if its column of the [fixed path matrix](accounting.md#one-projection-for-all-prices) is zero. A sufficient bound would be

```math
   L_j\le (1+P_j)^c\,\binom N3\,2^{-\epsilon n^\delta}
```

for absolute positive $`c,\epsilon,\delta`$. The triangle proof gives $`\sum_j L_j\ge2\binom N3`$. For total size $s$, use $`P_j\le s`$ and $`|J|\le s`$ to obtain $`(1+s)^{c+1}\ge2^{1+\epsilon n^\delta}`$. This does not assume the ancestor sets are disjoint. In the two-label case **both** labels are necessary on every triangle, so $`L_j=\binom N3`$ for each. Even a bound on the joint ancestor cost just for minimizers defining $`S_2(n)`$ would suffice if it forced stretched exponential size. The polynomial relation then transfers the bound to the unrestricted minimum. To exclude every polynomial family it would suffice to beat each polynomial on arbitrarily large lengths.

The proposed shortcut through distinct labels fails even if one checks every eligible location, both actual faces, the two changes separately, their sum, inactive comparisons and a fixed number of further levels of the same test. The [iteration argument](transport.md#a-transverse-view-and-iteration) bounds the labels at depth $q$ by $`2^q`$ in a single graph for any fixed $q$ at polynomial relative overhead. Excluding the pattern **at all polynomial budgets** is itself an unresolved size question. The audit supplies no counterexample to the displayed size-dependent inequality.

**Decision.** Retire growth in the number of these physical labels as an unrestricted charge. Reopen on a cost lower bound for the remaining common computation, or an argument specific to minimum size that survives these examples. No solver, class separation or implication for real lifts follows. [Replay, scope and attribution](checks.md) distinguish the hand proofs from the verified steps and the earlier review.
