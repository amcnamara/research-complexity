# What any one circuit must reveal through its gates

Use just the forward extension property. On $n$ vertex labels suppose there is a family of partial bijections through $k$ pins, containing the empty map, closed under restrictions and preserving source edges. At every state with a place free, a bijection of free vertices must offer all its individual extensions within this family. There is no price, upper degree, surplus or gain condition in this argument.

The starting point is [SYNTH's transfer (1)–(3)](https://github.com/amcnamara/research-complexity/blob/4d8bad3df2c8e5c096185c9f2b75cb20eac9f25e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-invariants/transfer.md). Credit that work for gate tables on the promise, separate transport and counting a backwards traversal in a shared circuit. Its two-way partial isomorphisms transport equality with signed scores. In the pairs here even the edge means differ. We transport inequalities through positive pieces and also give an elementary binary proof of the orbit estimate.

For a gate $u$ take its Boolean **table only on the two promised orbits**. Let $`o(u)`$ count the distinct tables obtained by permuting the physical vertex labels in its arguments. These are mathematical functions, whether or not realized elsewhere in the circuit. Put $`n\ge12`$, $`6\le k\le n/4`$ and $`q=\lfloor k/2\rfloor`$.

Every separating binary positive circuit, allowing any sharing, size and redesign, satisfies

```math
\max_u o(u)\ge\binom n{q+1} . \qquad (20)
```

More precisely, for each $`3\le j\le q+1`$, let $`b_j`$ count the actual gates with $`o(u)\ge\binom nj`$. Then

```math
(b_j+2)(j-1)\gt k . \qquad (21)
```

The first conclusion applies even to unbounded gates testing nonnegative weighted sums against fixed thresholds. No symmetry of the circuit or its wiring is assumed. For binary gates we give a proof without a group index theorem.

If the set of gate tables, augmented by input and constant tables, is closed under vertex relabellings on the promise, **then** (20) implies a lower bound of

```math
\binom n{q+1}-N-2 \qquad (22)
```

on the number of gates, where $`N=\binom n2`$. It suffices even that the orbit of each table be covered by these tables together with $R$ others, at cost of subtracting $R$ from (22). The condition concerns only the computed tables. It does not ask for automorphisms of the circuit.

## Transport of truth between small supports

A support for a table is a set of labels such that every permutation fixing it pointwise preserves the table. We will also use an even support, for which the same is required just for even permutations. Suppose all gates have supports of size at most $q$. The argument works as well with even supports throughout. Input bits have supports of size two and constants have empty support. At the output take empty support since the separator is constant on each orbit.

Fix a support at each gate. For any two placements, one of the source and one of the target, the vertices occupying any specified labels define a partial bijection. We claim inductively that if the partial bijection on a gate's support is retained, the value at the source is at most the value at the target. At an input use its two endpoint labels and forward preservation.

For a binary AND or OR gate keep the two placements on its support. Consider one child. Enlarge the retained matching to include the child's support, using the offered bijections successively at the new labels. This fits since the union has size at most $`2q\le k`$. Keep the source placement and choose a new target placement realizing these matches. This can be done by an even permutation fixing the parent support, since there are at least two positions left to adjust parity. The parent value on the target cannot change. The child values are ordered on the resulting placements by induction. If an OR passes below, take a passing child. If an AND fails above, one can instead keep the target fixed, extend using inverse bijections and choose a failing child. Either choice contradicts a drop at the parent. Thus the claimed order propagates and is impossible at the output.

### Nonnegative weighted thresholds

Here is the argument with many children and arbitrary nonnegative weights. Suppose the parent passes on one source placement and fails on a target placement with the retained correspondence on its support. Each value persists on all even relabellings fixing that support. Average on each side over those permutations.

For each child **separately**, expose the additional labels of its support in a fixed order. At each step pair all unused source choices with all unused target choices along the currently offered bijection. This gives a bijection of complete lists of exposed choices, retaining the correspondence after each step. Each list has the same number of completions on each side, half the factorial of the number of leftover positions, since at least two are left. Pair the completions arbitrarily for that child. Induction gives ordered child values in every matched pair.

Thus for every child the source mean is at most the target mean. The two parent means of the **weighted sums before thresholding** are ordered too. But one mean must reach the threshold and the other must be strictly below it. This rules out the drop. No joint pairing across children or averaging of the gate design is required.

## Counting relabellings

For the binary case take a topological ordering. By the preceding proof with ordinary supports there is a first gate whose minimum support size is greater than $q$. Its children have minimum support sizes at most $q$, and their union supports the parent, so this gate's minimum size is at most $`2q`$.

Every table of minimum support size $`a\lt n/2`$ has a **unique** minimum support. Indeed, for two minimum supports $S,T$ there is a label $z$ outside their union. Every label outside their intersection can be swapped with $z$ preserving the table, by one of the two supports. Conjugating gives every transposition outside the intersection, so the intersection is itself a support. Uniqueness follows. Relabelling carries this support to the unique minimum support of the relabelled table. Therefore the table has at least $`\binom na`$ distinct relabellings. Since $`2q\le n/4`$, this proves (20) on the first large gate.

### Many actual tables in a single traversal

For (21) take $`s=j-1`$. Call gates of minimum support size at most $s$ small, also counting inputs and constants as small with the indicated supports. Choose minimum supports for all internal gates. From any other gate trace backwards through nonsmall gates only, stopping on each path at the first small bit. Call the stopped bits the boundary. We claim some such traversal has more than $`k-s`$ distinct labels in the union of its boundary supports, and every traced gate in it has support size below $`n/2`$.

* If any gate has minimum support size above $`k-s`$, start at the first one. Its minimum size is at most $`2(k-s)\lt n/2`$ by its children, and earlier gates have even smaller sizes. The boundary union supports the starting gate by composition. This proves the claim in this case.
* Otherwise every minimum support has size at most $`k-s`$. Suppose all the indicated boundary unions have size at most $`k-s`$ too. Prove the order assertion above just for the small gates. At a small parent with a drop, choose the passing OR child below or failing AND child above. A small child uses its own support. For a nonsmall child take its whole boundary. Along with the parent support this fits within $k$ labels. Extend the matching as before, keeping the source placement in the OR case and the target placement in the AND case. All boundary values on the resulting placements are ordered at once, by induction on earlier small gates. The intervening circuit is positive, so the chosen child is ordered too. This contradicts the drop, hence would prove order at the output. That is impossible.

In the claimed traversal each traced gate therefore has at least $`\binom nj`$ relabellings. If there are $a$ traced gates, at least $`a-1`$ of the at most $`2a`$ incoming wires have their other end in this traced set. Hence at most $`a+1`$ wires arrive from outside and the boundary union has size at most $`(a+1)s`$. Together with $`a\le b_j`$ this proves (21). Shared uses were counted by wires, with each traced gate counted once. The same numerical bound works for the number of distinct such **tables** by first replacing each repeated table on the promise by its earliest occurrence. This substitution preserves every later table there.

### Beyond binary gates

For unbounded weighted thresholds, use the [small index theorem, Dixon and Mortimer, Theorem 5.2A](https://doi.org/10.1007/978-1-4612-0731-3), also proved [in this parameter range by Pokutta](https://lemmata.iol.berlin/small-index-subgroups). For $`4t\le n`$ and $`n\ge10`$, a subgroup of the alternating group of index below $`\binom nt`$ contains the even permutations fixing some set of fewer than $t$ elements pointwise. Take $`t=q+1`$, which satisfies the bound since $`k\le n/4`$ and $`n\ge12`$. Apply this to the stabilizer of each table inside the alternating group. Its index is at most the full orbit size. If (20) failed all tables would have even supports of size at most $q$, contradicting the threshold argument. This step does not transfer the binary incoming wire bound to unbounded gates.

## Consequences and limits

* In [the connected examples](footprint.md#the-simultaneous-test) the forward strategy alone works for a fixed positive fraction of all vertices. Take $k$ that large, decreasing the fraction to at most one quarter. This gives $`2^{\Omega(n)}`$ relabellings of one gate table in **every** positive separator. In particular this holds in the polynomial circuit that recognizes the cyclic part. That circuit witnesses that these exponentially many relabellings need not physically occur.
* In [the examples on paths and their clique products](stars.md#reservations-and-extension-bijections), $`k=\Theta(\log n)`$ gives $`n^{\Omega(\log n)}`$ relabellings. The same estimate holds for [the degree-one control](pairs.md). Closed sets of tables cost at least (22). In arbitrary binary circuits (21) gives a distributional constraint on how many actual gate tables must have large orbits. It gives no superpolynomial price for the actual circuit.

Compare [Anderson and Dawar, section 3](https://arxiv.org/pdf/1401.1125#page=5) and [Dawar and Wilsenach, Theorems 6.2–6.4](https://www.theoryofcomputing.org/articles/v021a014/v021a014.pdf#page=17) on structural circuit symmetry, supports and counting width. The argument here uses only forward preservation, which allows strictly more edges on the target, and the action on gate truth tables on a promise. Arbitrary wiring can attach different weights to children. Invariance of the output or of a [redesigned rank](https://github.com/amcnamara/research-complexity/blob/d68c9ac7a5ce0ba8d709dccd7eebb2311368992a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-redesign/result.md) alone does not impose the closure used in (22).

[Gates.lean](Gates.lean) checks the separate-pairings sum argument for nonnegative integer contributions, the intersection step given the transposition relation and its conjugation rule, and the binary wire count. All three declarations pass at trust zero with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. The extension to real weights by the same finite sums, construction of the pairings, permutation and circuit arguments and estimates are by hand.
