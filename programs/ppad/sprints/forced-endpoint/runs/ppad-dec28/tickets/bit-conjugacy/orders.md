# Knowing one bit versus representing every endpoint

**Counterexample for [structure](../../../../../../OBLIGATIONS.md).** A coordinate permutation can turn constant width into exponential width in the printed order. A two-input involution can make even the **best** order expensive. Both maps before and after use at most two inputs per row. Both colours occur, and the same table entry still displays the answer throughout this family. On blue instances the width separation already occurs with one input per row. On red instances that last statement would be false.

Here width measures the complete predicate $`E_D(x)`$ that $x$ is an endpoint other than zero for a fixed description $D$. In an order of the **vertex** bits, count the distinct Boolean residual functions of the unread bits after each prefix length, including a zero residual when present. Take the maximum. This counts states required by an exact deterministic read-once scan in that order. Histories with different residuals cannot share a state, and equal residuals can be merged. An ordered binary decision diagram with skipped tests also needs a distinct node or terminal for each residual at a cut. The separator instead sees all bits of $D$ and owes a single bit on promised inputs.

## Two layers of copies

Let $n$ be a positive even integer. Take three permutations $`\sigma_*,\sigma_0,\sigma_1`$ of $`[n]`$, with $`\sigma_*`$ the identity. Let $`u,w`$ be $n$-bit strings and give $v$ one coordinate for each pair $`(i,r)`$ with $`r\in\{*,0,1\}`$. Define the two copy maps

```math
A(u)_{ir}=u_i,\qquad C(w)_{ir}=w_{\sigma_r(i)}.
```

Write a vertex in logical blocks $`(c,t,d,u,w,v)`$, where $c$ is colour, $t$ a tag and $d$ a side. The following formulas use multiplication by a bit for gating and zeros of the appropriate lengths. For either $`b\in\{0,1\}`$ let $B$ be either the zero map or $C$. Set

```math
S_B(x)=(b,t,1,0,tu,B(tu)),\qquad P(x)=(tb,t,0,tw,0,A(tw)).
```

The change of names $`H(x)=(c,t,d,u,w,v\oplus C(w))`$ is a zero- and colour-fixing involution of locality two. The proposals ignore the input $v$. On successor output the new $w$ is $`tu`$, and on predecessor output it is zero. Hence $`H S_0 H=S_C`$ and $`H P H=P`$ exactly. This particular pair stays at cap two. The [universal jump](conjugacy.md) concerns a maximum over all pairs.

When $`t=0`$ the two proposals are constants, making just the edge from zero to $`(b,0,1,0,0,0)`$. In particular $`P(0)=P(S_B(0))=0`$ and $`S_B(0)\ne0`$. When $`t=1`$ all genuine edges are

```math
(b,1,0,a,0,A(a))\ \longrightarrow\ (b,1,1,0,a,B(a)),\qquad a\in\{0,1\}^n .
```

Indeed the equations for a mutual pair force the displayed sides, data and copies, and substitution checks every such pair. Every edge is a separate component and all other vertices are isolated. There are $`1+2^{n+1}`$ allowed endpoints, all of colour $b$. The nonzero answer predicate on tag one is a choice between two sets of copy constraints. No answer is inferred just from the path out of zero.

## What the printed order costs

For $`B=0`$ take the first three bits in order $`c,t,d`$, then read groups $`(u_i,w_i,v_{i*},v_{i0},v_{i1})`$. Width is at most five. After the header keep rejection, the all-zero payload test, the sink test requiring zero $u,v$ with arbitrary $w$, or the source test requiring zero $w$ and remembering the current $`u_i`$ until all its copies are checked. These last two values account for two states. The shorter header cuts also fit.

A simultaneous permutation of row positions and wire names can instead place all $u$ immediately after the header. It fixes the colour bit. On $`(c,t,d)=(b,1,0)`$ every $u$ gives a distinct residual since its required copies determine it. Thus width is at least $`2^n`$. Even the number of distinct earlier input names needed by later rows peaks at most at two in the grouped order (the tag and one current data name), and at least at $n$ in the separated order. Repeated uses of the tag count once in this last quantity. Optimizing order erases both effects of the permutation.

## An obstruction in every order

Now take $`B=C`$. Consider an arbitrary vertex order and cut immediately after half the $u$ bits have appeared. Let $L$ denote their indices. Suppose one of the two permutations other than the designated identity sends $s$ indices from $L$ to its complement. For each such $`j=\sigma_r(i)`$ use this path of **coordinate equalities** across the two layers.

```math
u_i \;-\; v_{ir} \;-\; w_j \;-\; v_{j*} \;-\; u_j .
```

The outside edges belong to the source layer, the inside edges to the sink layer. These are constraints on different vertex assignments. We will only require equalities from a single layer at a time. The paths are vertex-disjoint because the chosen map is a permutation, the two index sets are disjoint and the slots are distinct. Each path crosses the cut. Choose one crossing per path, then keep a layer containing at least $`s/2`$ chosen crossings. Restrict the header to that layer and the unused data block to zero, irrespective of where those bits occur in the order.

For the resulting matching of size $a$, write arbitrary messages in $`\{0,1\}^a`$ into its distinct free data positions. Complete all copies consistently and use zero elsewhere on free data. A prefix from one message and suffix from another satisfy the chosen layer exactly when the messages coincide. A differing bit violates its crossing equality, regardless of the copy's side. Fixing header or unused bits cannot increase the number of residuals at the corresponding cut. This proves width at least $`2^a`$ in the original order, even though the order could be chosen after inspecting the entire description.

Two choices of wiring give quantitative bounds.

* **Uniform.** For $`n=2^k`$, $`k\ge1`$, rotate a $k$-bit index left and either keep or toggle its last bit. Each choice is a permutation. Together they give the two possible shift-and-append steps. From each start to each target append the target bits in order over $k$ steps. For a fixed directed labelled arc and fixed step, the old index and appended bit determine $`k+1`$ of the $`2k`$ start and target bits, leaving $`n/2`$ routes. All $`n^2/4`$ routes from $L$ to its complement must leave $L$, so at least $`n/(2k)`$ arcs leave. One label supplies $`s\ge n/(4k)`$. Thus minimum width is at least $`2^{n/(8k)}`$.
* **Existence with a linear exponent.** Let $`n=32q`$ for positive integer $q$. Take two independent uniform permutations. If some half-set $L$ reaches fewer than $q$ distinct outside indices, both images of $L$ fit inside $L$ plus $q$ outside indices. A union bound gives probability at most

```math
2^{32q}\binom{16q}{q}\left(\frac{\binom{17q}{q}}{\binom{32q}{16q}}\right)^2
```

The two numerator binomials are each at most $`2^{6q}`$ by $`\binom{a}{q}\le(ea/q)^q`$. The central denominator is at least $`2^{32q}/(32q+1)`$. Thus the bound is at most $`(32q+1)^2 2^{-14q}\lt1`$, already less than one for $`q=1`$ and decreasing. Fix a successful pair. Some label gives $`s\ge q/2`$ at every cut of this form, with the label allowed to depend on the cut. Minimum width is at least $`2^{q/4}`$. This is an existence proof. No random bits are used after fixing the wiring.

## The boundary at one input per row

**Blue.** Drop $t$, set $`b=0`$ and use the tag-one formulas. Zero is the source at $`a=0`$ and still satisfies all source requirements. Every proposal row now reads at most one input, both before and after the same two-input involution. The allowed predicate excludes the single source zero. In the grouped order before the change, track whether the source data seen so far are nonzero. Inside a group the feasible source states are expecting zero with or without a previous one, or expecting one. Together with rejection and the sink test, width is at most five. The separated order has at least $`2^n-1`$ residuals. After the involution discard the zero message if needed in the chosen layer, retaining at least $`2^a-1`$ residuals in every order.

**Red.** Every unary proposal is affine over $`\mathbb F_2`$. Let $`U=\mathrm{Fix}(PS)`$ and $`W=\mathrm{Fix}(SP)`$. These are nonempty affine spaces of the same dimension $r$ because $S$ and $P$ are inverse on them and $`0\in U`$. Their symmetric difference consists of the endpoints, with zero only in $U$. On red instances the blue slices of $U$ and $W$ must differ in cardinality by exactly one. If $`r\ge2`$, both sizes are in $`\{0,2^{r-1},2^r\}`$, impossible. Thus $`r\le1`$, with at most three endpoints besides zero. Every order has width at most four since at most three prefixes can have nonempty residuals at a cut. The answer count is sharp on three bits with $`S(c,a,d)=(1,c,1)`$, $`P(c,a,d)=(a,0,0)`$, whose other endpoints are $`100,101,111`$.

Consequently two is the first cap permitting this best-order obstruction on **both** colours. For the relabelling itself one input would only permit coordinate permutations, which preserve minimum width by transporting the order.

## Scope and replay

With $`m=5n+3`$ bits, the fixed-slot format in [the cost calculation](conjugacy.md) at cap two gives $`N=2m(2\lceil\log_2(m+1)\rceil+4)+O(\log m)`$. The tagless version uses $`m=5n+2`$ and cap one. Print permutations and $H$ by their names and tables in $`O(n\log n)`$ bits as well. Rotation wiring is computable uniformly by index operations. All widths refer to exact recognition, with no extra coordinates or approximation. The uniform and existence bounds grow as at least $`2^{\Omega(N/\log^2 N)}`$ and $`2^{\Omega(N/\log N)}`$, respectively.

Throughout the two-colour tagged family the first successor row is the constant $b$. Its first table bit is a common colour certificate at a fixed offset for that dimension. The family includes both values at the same length. Thus no family-wise polynomial bound on this width follows from cheap access to the forced answer, even after minimizing over orders. This refutes a requirement to encode the entire endpoint predicate in an ordered scan. A theorem about one machine correct on the full promise would still need a separate implication to a quantity it cannot discard. In particular the first table entry has no general guarantee outside this family.

[Lean](Cut.lean) verifies the tagged source, exact endpoint formula, involution, both conjugation equations and the crossing-copy equality test given a matching encoded by the data owners. Lean 4.19.0 reports no axioms for the source, `propext` for the predicate, `Quot.sound` for the involution and conjugation, and both for the matching. Finding the matching, counting residuals, the graph estimates and the cap-one boundary are hand proofs.

[Finite checks](orders.py) exhaust the full cube and minimize over orders by subset recurrence at $`n=2`$. For tagged blue and red the minimum widths before and after are four and six. For untagged blue they are four and five. At $`n=4,8`$ the replay checks the displayed edges and orders directly. It checks the routing inequality and disjoint paths on every half-set through $`n=16`$, and the three-answer example. These are tests of the constructions.

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-conjugacy
python3 -B "$p/orders.py"
(cd lean && "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "../$p/Cut.lean")
```

The [comparison record](comparison.md) credits the concurrent WIDTH result on the unary red bound and copy layers, and discusses prior separations by linear transformations. It also shows how to simplify both layers for arbitrary unary pairs with a separating phase.
