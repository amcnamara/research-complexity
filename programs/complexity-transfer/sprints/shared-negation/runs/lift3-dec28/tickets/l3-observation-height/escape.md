# One observation escapes all the switch tests together

There is a **single** sufficient monotone observation of size $`O(P^4)`$ on the [whole fixed graph](decoder.md) that, on the [switch tests](installation.md), is constant along every fixed-parameter chain of either one sign. Its height on these chains is zero. Across both signs at fixed parameter it changes at most once. This holds simultaneously for all routings, local equations, basis choices, permutations, parameters and coherent baseline translations in the construction below. In particular the equation choices may be made **after** this observation is fixed.

This strengthens the [one-installation guard](changes.md#why-the-test-stops-at-this-hypothesis). Even the simultaneous tests used to force [expensive change predicates](price.md) cannot prove linear height on their switch chains from the physical size bound alone. The observation itself has linear height elsewhere.

## A general sufficiency rule on the original vertices

First select a set $T$ of omitted vertices using data $D$ with the following properties.

* $D$ is a monotone vector of $`L=O(P)`$ bits. It determines $T$ and the complete enabled lists of all vertices outside $T$.
* Given both signs of $D$, the set and these lists can be recovered in $`O(P^3)`$ gates. The construction below needs only linear size for this recovery.

Use one address bit per physical edge. At every vertex outside $T$ require the address tuple to lie in the binary affine hull of its enabled list, retaining the empty set. Leave $T$ unconstrained. Denote the resulting affine solution set by $Z$. Project $Z$ to all addresses incident with $T$, recording both occurrences if necessary.

* An empty $Z$ forces rejection.
* For a singleton projection, let $a_v$ be its tuple at each $`v\in T`$. The decision can be the single conjunction $`\bigwedge_{v\in T} x_{v,a_v}`$.
* For a larger projection give the decoder all raw ports.

A positive witness lies in $Z$ and supplies every indicated port in the singleton case. If the conjunction passes, any extension realizing the projection meets every local affine hull, including at $T$. On a negative, each common-table equation is affine in the four address bits, hence still holds throughout each hull. Summation on any extension would give zero equal to one. This proves the rule on the entire promise, even when the omitted raw lists are **not** affine. The larger-projection branch can use the [column decision](../l3-interfaces/columns.md#the-forced-vector).

Here are explicit monotone outputs for the rule. For each data weight $`j=0,\ldots,L`$ give one flag for a larger projection, the forced answer (zero for empty or larger projection), and each raw port gated by the larger-projection flag. Clip each such bit $B$ as

```math
 [|D|\ge j+1]\lor([|D|\ge j]\land B).
```

Also report $D$. At equality use $`[\sum_{\ell\ne i}D_\ell\ge j]`$ to supply the other sign of $D_i$. Thus every operation on data has both polarities, and all appearances of raw inputs in the selected conjunction and fallback are positive. To select a tuple for the conjunction, OR its port AND the data selector over the sixteen possible tuples and allow the vertex to be skipped outside $T$.

The full and omitted-coordinate threshold tables cost $`O(P^3)`$ gates. At each exact data weight, take all parity equations valid on each supplied list, retaining contradiction on the empty list. Gate the unused equations to the zero equation. Compute consistency, one solution and a basis of homogeneous directions by binary row reduction, keeping free-coordinate coefficients. With $`O(P)`$ columns and equations this costs $`O(P^3)`$ gates including both polarities. Test whether every basis direction vanishes on the indicated incidences. Thus all slices together cost $`O(P^4)`$ physical monotone gates.

The decoder can select the correct slice by searching the unary data weight with $`\lceil\log_2(L+1)\rceil`$ NOTs. Gate slice outputs by the resulting leaf flags. For the fallback compute both signs of the selected raw vector by a second weight search with $`\lceil\log_2(P+1)\rceil`$ NOTs and omitted-coordinate tables. At a chosen weight $r$ the other sign of raw bit $i$ is the threshold $r$ on the remaining bits. The column computation now needs only the supplied signs. OR its result gated by the larger-projection flag with the forced answer. Total cost including this decoder is $`O(P^4)`$ and at most $`2\log_2 P+O(1)`$ NOTs. This is an explicit price for the escape, with no proposed improvement of the best NOT count.

## Finding the switches without seeing the installation

Use the socket **tuple vertices** of the [fixed Lift2 host](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once). These are vertices, each with sixteen physical ports. Every such vertex $v$ has a neighbor $u$ in the cell tree of its preceding cycle edge. This is a trivalent tree interior before completion to degree four. Use this public predecessor convention throughout. No data about assigned cell banks, routes, variables, local subspaces or the translation are used by the observer.

Report all ports of every nontuple vertex, and at each tuple vertex the bit $b_v$ indicating an enabled pair of address tuples at Hamming distance at least two. This takes constant size per vertex. From just $b_v$ and the sixteen ports at $u$, omit $v$ exactly when

1. $`b_v=0`$,
2. $u$ has exactly two enabled address tuples differing in at least two positions, including the incidence towards $v$.

This rule defining $T$ need not be monotone. Put $`c_v=b_v+\sum_a x_{u,a}`$. In $D$ also give, for each tuple port $`x_{v,a}`$, all positive unary thresholds of

```math
 2c_v+[v\notin T]x_{v,a} .
```

These are monotone. An increase of $c_v$ outweighs the last bit. At equal $c_v$ on comparable inputs all local data defining $T$ agree. Each threshold depends on a bounded number of raw bits, so enumeration of minimal true assignments uses a fixed constant of binary gates. This completes $D$ at linear cost and length. The two displayed requirements for recovery hold by local truth tables.

## Checking every installation in the stated family

Take the unpinned [physical realization](installation.md#on-the-actual-tuple-vertices), with arbitrary common translations on the two ends of every edge. Use the stated equality on the minimal copying subtrees, parity on all three tree incidences at each equation interior, and zero on unused incidences before translation. Use the one-leaf convention with just a free incident bit for an isolated copy. All vertices not assigned any role have singleton zero lists before translation. The claim about simultaneous evasion uses these conventions. In particular an arbitrary extra exterior with supersets is outside this claim.

An actual switch leaf has either a single allowed address or two differing only on its variable incidence. Its variable has at least two designated leaves, the permission and a coefficient in the displayed equation for that coordinate. Its adjacent copying interior has exactly two addresses, differing towards the leaf and along at least one more tree edge. Hence the vertex is omitted in both states.

Conversely, at a preceding-tree neighbor, a parity interior has four enabled tuples. An unused interior is a singleton. An isolated free endpoint varies on just one incidence. At a copying interior with variation towards the leaf, that leaf must be designated, since unused incidences there are fixed. For every designated tuple other than a switch, including a transmission or a bridge endpoint, equality is imposed on at least two incidences. Its two permitted tuples therefore set $`b_v=1`$. These cases exhaust the wiring. The tests are invariant under the translations, which preserve differences and cardinalities. Consequently $T$ consists precisely of the switch leaves and **all of** $D$ is independent of the enabled switch set $S$ at fixed parameter.

With the switches omitted, all remaining lists are affine. The only free incidence of each omitted vertex is its variable incidence. The others are fixed at their opposite ends by the unused zero-label trees, unit trees and completion vertices. The active equations now say exactly

```math
 y+\sum_{i=1}^m z_i e_i\in U ,
```

after undoing the translation. Independence modulo $U$ gives **at most one** vector $z$ satisfying this condition. Existence and extension when it holds follow from the installation. Thus the fallback is never needed. At fixed $y$ the forced answer is constant zero or the conjunction of exactly the switches with $`z_i=1`$. This is the full sign on the installed inputs. Every other output either is constant or is clipped to a constant. The same vector works over all the specified installations.

In particular for the moving law of [the height bound](changes.md#one-chain-for-all-the-steps) the change probability is one, and on **each** fixed law it is zero. This persists for the equation choices in [the spectral test](price.md). The hypothesis that some such installation must fool every small physical comparison fails. Meanwhile the raw nontuple outputs alone have linear height, even by adding ports above the all-zero coherent row. This rules out using this escape itself as an upper bound of sublinear height. A new test could allow dependent switch directions and several live alternatives after removing the permission leaves. It would then have to recover the simultaneous critical-edge property used by the moving law.
