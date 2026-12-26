# A tree-dependent prefix forces mixing in any one-call recovery

**Result.** For the [same K3 and OR face](graph.md), a different polynomial prefix rules out a whole class of positive one-call transformations, even after seeing the circuit and changing every pin. On infinitely many lengths it limits them to $`D+o(D)`$ independent words. The class includes moving whole words anywhere among the seed positions with arbitrary repetitions and simultaneously routing arbitrary repeated positive wires to the graph. A correct response after postprocessing suffices. The projected K3 answer itself need not be the requested OR.

We give an inequality for **all** polynomial positive encoders. Its two error terms measure the cases where the bound still permits success. In particular it leaves arbitrary positive preprocessing open.

## Physical model and the new prefix

As in the face construction, leave any $`r\le2D`$ bottom words free. Write $x$ for these $`rm`$ bits, with target $`G(x)=\bigvee_i h(x_i)`$. The positive encoder assigns one $n$-tuple $`\pi(x)`$ to all physical inputs and one pair of proposals to every consumer of the two complemented signals. The positive decoder gets $x$ and one reply. All extra gates, including proposals and any exposed prefix computations, are counted in polynomial size in $n$. The continuation may be redesigned before the test. Only its response is available. A proposed universal method must work for the [wrapped reply](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/cuts.md#a-converse-for-adaptive-calls) used here. The wrapper costs eight binary gates and no NOTs on top of any legal completion. This statement needs no small completion at a prescribed budget.

Call every physical seed position a leaf of the ternary majority formula, including each fresh test. For a leaf word $y$ set $`s(y)=[2|y|\ge k]`$. The true test implies this threshold. In each of the two trees propagate the integer score

```math
s(\mathrm{node})=\max(0,s_1+s_2+s_3-1).
```

A true node has score at least one since two children pass. The maximum on $`T_i`$ is $`2^i`$, by induction with a fresh score at most one. Write $S$ for the sum on the two trees, so $`0\le S\le2D`$. With $Z$ the supplied graph choose

```math
U=\lceil\sqrt D\rceil,\qquad
W=QS+U|Z|,\qquad P=Q(D/2+U),\qquad
V=\lfloor W/P\rfloor . \qquad (7)
```

Every edge contributes and no graph total is clipped. Padding is ignored. We have $`0\le V\le3`$. Use $`a=[W\ge2P]`$ and $`b(u,z)=[W\ge3P]\lor(z\land[W\ge P])`$ on supplied data $u$. The legal input transcript is $`2a+b(u,1-a)=V`$. All scores admit positive unary tables. Concatenate child tables, compute thresholds and omit the first unit at each majority. Repeating each unary tree bit $Q$ times and each edge $U$ times yields the final thresholds. There are $`O(n)`$ nodes with lists of length $`O(n)`$ and one list of length $`O(n^2)`$. The elementary prefix recurrence for all thresholds is quadratic in list length. These are polynomially many binary gates and two NOTs. Each surviving original gate is charged once.

## Two quantities for unrestricted encoders

The base input has all $r$ source words zero. On **isolation** of source $i$, only that word varies, over its full cube. These are probes of the same map. They impose no promises on the final circuit.

1. Choose a set of $E$ exceptional sources so that the following holds on the remaining sources. A leaf with base score zero can reach score one on isolation of **at most one** remaining source. A leaf with base score one and base answer zero cannot turn its answer on in any remaining isolation. A leaf already true stays true. Take the smallest possible $E$, or use any verified upper bound. In particular $`E=0`$ for constant words and whole source words in arbitrary order, with repetitions. This also permits positive processing within a word that starts below the threshold and arbitrary changes requiring several sources together.
2. On a physical edge record the set of distinct source coordinates essential to its value on their respective isolated cubes. If the set has size at least two call that edge mixed. Let $M$ be the number of distinct source coordinates in the **union** of these mixed sets. For positive wire projections, repetitions included, $`M=0`$. A nonconstant edge with just one isolated coordinate is that coordinate on its own isolation and zero on every other one. This follows by monotonicity and agreement at the base.

For all sufficiently large lengths every polynomial positive one-call recovery against this prefix and wrapper satisfies

```math
rm\ \le\ (D/2+2U+10+E)m
       +\binom{w-K+m+1}{2}+M . \qquad (8)
```

Only behavior on isolated cubes enters $`E,M`$. The encoder can make arbitrary additional consistent changes on joint inputs. The proof uses its positivity there.

## What the reply permits

Let $C$ denote the original continuation and $F$ the original K3 answer. The wrapper is

```math
R(u,z,z')=\mathrm{Maj}(a(u),z,\mathrm{Maj}(b(u,z),z',C(u,z,z'))).
```

It equals the same expression with $C$ replaced by $`F(u)`$ everywhere. At equality of a proposed bit and the corresponding input the majority ignores the rest, and otherwise both proposals are legal if the continuation matters. Thus we may view the whole decoder as a positive circuit around a single extra bit $`F(\pi(x))`$. This observation also applies after any restriction of source data.

There is a second way to replace the response, independent of $F$. For a cut $`j'=1,2,3`$ let $J$ be respectively $`z\land z'`$, $z$, $`z\lor z'`$. The actual reply is at most $J$ below that cut of $V$ and at least $J$ at or above it. Indeed the correct proposal as an integer is $`3-V`$, smaller proposals give zero and larger ones give one. The proxy $J$ tests $`2z+z'\ge4-j'`$. Consequently replacing the response by $J$ preserves acceptance below the cut and rejection at or above it. This costs at most one positive gate beyond the decoder.

## How many words can use the trees?

For a nonexceptional source $i$, form a positive upper bound for each tree on isolation of $i$. At leaves with base score one use the **constant base answer**, exact on this isolation by the definition of $E$. At leaves with base score zero use their threshold scores. Apply the actual majorities. This dominates the true tree and agrees at the base. The base answers are nonuniform constants, so both upper bounds cost polynomially many positive gates. Let $`L_i(y)`$ test if either upper bound rises from zero to one at isolated word $y$. Disregard trees already true at the base.

Put $i$ in a set $I$ if some **losing** $`y_i`$ with $`h(y_i)=0`$ gives $`L_i(y_i)=1`$. Fix one such word for each member. For every subset $`J\subseteq I`$, put those words simultaneously in their own source positions, the rest zero. We claim an increase of at least $`|J|`$ over the base score $`S_0`$.

To prove this charge each node with the number of indices in $J$ for which that node rises in the isolated upper-bound calculation. At a leaf at most one index can cause a rise and its threshold persists on the joint input. At an internal node every charged index causes a child rise. If the sum of the base child scores is positive, no child increment is lost to truncation. If the sum is zero, all base child answers are zero, so each charged index causes at least **two** child rises. For a positive charge of $t$ this leaves at least $`2t-1\ge t`$ units after the subtraction. For zero charge monotonicity suffices. Induct up the two trees and sum, since each index causes at least one tree to rise. The base answer and the base score need not coincide.

Write $`f=|I|`$. If $`f\gt D/2+2U+10`$, some pivotal $`i\in I`$ can raise at most seven leaf scores on its isolated cube. Indeed the sets of possible rising leaves are disjoint and there are only $`4D-2`$ leaves. The node rule increases by at most the sum of child increases. Put $y$ at position $i$ in two installations. In the low one keep all other inputs zero. In the high one put the chosen losing words on $`I\setminus\{i\}`$, the rest zero. These inputs are ordered for the same $y$ and both targets equal $`h(y)`$. On all low inputs and all high inputs respectively,

```math
W_{\rm low}\le Q(S_0+7+U),\qquad
W_{\rm high}\ge Q(S_0+f-1).
```

The bounds differ by at least $P$. Hence there is one common cut strictly above the low range and at most the bottom of the high range. Replace the response by its positive proxy. On the low installation every positive is accepted. On the high one every negative is rejected. Evaluating only at the low installation preserves the rejections by monotonicity. This would compute $h$ in polynomial positive size, impossible by [the separation estimate](essential.md#separation-estimate), since a product set of density $p$ passes $h$ only with probability $`o(1)`$. This proves $`f\le D/2+2U+10`$.

## What the graph must supply

There remain $`b=r-E-f`$ other sources. On isolation of each such $i$ we have $`L_i\le h`$. Form a new decoder there by freezing both tree answers to their base answers in the positive expression around $F$ and ORing its output with $`L_i`$. This is exact. When $`L_i`$ is zero neither tree has changed, and when it is one the target is one. All the other computations, including queries, proposals and the true prefix inputs at those proposals, are retained. This decoder is a polynomial positive computation around **one bit**, the graph answer on that isolation. By [the essential-coordinate lemma](essential.md) that graph answer must depend on **all** $m$ coordinates of $i$.

Consider those $`bm`$ coordinates except the at most $M$ that occur in mixed sets. For each choose a pivotal edge of its source cube for the graph answer, and a $K$-clique at the upper endpoint. Some physical edge of this clique changes, or the clique would survive at the lower endpoint. Select one such physical edge. It reads just that coordinate on isolation and is zero on every other source's isolation. Thus the selected physical edges are different, and the chosen clique contains no selected edge from another source. Repeated labels and arbitrary unused edges cost nothing in this argument.

For each selected edge $e$ shrink its chosen clique by deleting one vertex from every other selected edge of its own source that is still inside, always keeping both ends of $e$. This is possible for distinct unordered pairs and deletes at most $`m-1`$ vertices. Let $`B_e`$ be the complement of what remains, so $`|B_e|\le w-K+m-1`$. Then $`e\cap B_e`$ is empty and every other selected edge meets $`B_e`$. The [Bollobás two-families inequality](https://www.cslib.io/cslib-frontier/CslibFrontier/Foundations/Combinatorics/SetFamily/Bollobas.html) gives

```math
bm-M\ \le\ \#\{\text{selected edges}\}
\ \le\ \binom{w-K+m+1}{2}.
```

For completeness, in a uniform vertex order the event that both endpoints of $e$ precede all of $`B_e`$ has probability $`1/\binom{|B_e|+2}{2}`$. Two such events are inconsistent by the opposing cross intersections. Sum their probabilities. This bound uses the ceiling $`K=\lceil w/2\rceil`$ and charges physical pairs even when vertices are shared. Combining with the tree count proves (8).

## Lengths and scope

Write $`n_j`$ for the **first** sufficiently large integer $n$ with $`Q(n)/m(n)\ge2^j`$, for increasing integer $j$. These lengths exist since $m$ is polylogarithmic and $`Q\sim n/16`$. From $`n_j-1`$ to $`n_j`$, $m$ cannot decrease and $Q$ increases by at most $`w-1`$, so the ratio at the crossing is $`(1+o(1))2^j`$. In particular the benchmark logarithm really is $j$, and $`Q=(2+o(1))Dm`$ there. Since $`m=o(w)`$,

```math
\binom{w-K+m+1}{2}=(1/4+o(1))Q=(1/2+o(1))Dm.
```

Thus (8) gives $`r\le D+E+M/m+o(D)`$ along this sequence. To keep $`D-1+\Omega(D)`$ at all large lengths requires $`Em+M=\Omega(n)`$ there. This excludes, for example, every placement that keeps whole seed words in the trees and uses raw wires in the graph, even with duplications, arbitrary changed pins, arbitrary positive address and output correction, and any placement chosen after seeing the wrapped implementation. It includes both concrete packings in [the first construction](graph.md). The new prefix is outside the sufficient aggregate class of [the ordered result](ordered.md), as also follows from these incompatible guarantees on that sequence.

The **necessary condition** leaves open the price of producing that much mixing. Even a cheap positive map could prefill one false seed above the score threshold or put ORs of many inputs on graph edges. The argument does not exclude such a map conveying enough information. Nor does it constrain algorithms with internal access to the continuation. If every seed were one literal the decoder could compute the entire requested OR with positive gates and ignore the response. The essential-coordinate step and the pivotal contradiction both use the hard seed.
