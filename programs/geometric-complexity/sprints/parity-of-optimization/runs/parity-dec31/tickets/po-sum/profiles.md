# Wall transitions form a forest on the joint wire records

**Necessary condition and failure test for SUM.** Fix one valid DAG from the [sprint](../../../../SPRINT.md) with $s$ physical gates. At any one price $w$ with $L$ maximizing correlation words, the joint residues of all physical wire slopes under generic refinements have at least

```math
  1+\binom L2
```

different records. This includes inactive wires. In particular the bound is on records, not on gates or even on distinct vertices of the original output. For the original DAG, *any* simultaneous choice of one record per word has at most $`L-1`$ pairs compatible on all wires. In the presence of linear-cost even padding these incompatibilities force hidden substitutions at actual sum gates through the same consumers, for **every** simultaneous choice of representatives. The size question remains open.

## Records and transitions

The [model and exposure argument](crossing.md) hold here. All labels and slope residues below add in $`\mathbb F_2^D`$. Refine $w$ by a common sufficiently small displacement in a generic direction, so every gate and the target have a unique optimal slope. Slopes may have many derivations. Retain the tuple $R$ of residues at all physical gates in topological order, including the output. Input residues are fixed. The output field is $`p(x)`$ for the incident winning word $x$. Every maximizing word is represented, since its single bits allow strict exposure in that face. One can append the output as a fixed coordinate if it was an input.

Two records with distinct output labels $`p(x),p(y)`$ are **compatible** if on each wire $g$

```math
 R_g+R'_g\in\{0,d_{xy}\},\qquad d_{xy}=p(x)+p(y).
```

Equivalently, either their wire residues agree or their output residues with that one occurrence removed agree. The latter comparison has a formal context interpretation when that wire is reached in both expansions. For inactive wires it is just an equality of vectors.

**Every unordered pair has at least one compatible edge.** For tied words $`x\ne y`$, use minus the product of Hamming distances to $x$ and to $y$ as a perturbation of $w$. Dropping a constant and replacing squares of bits by bits makes this a price. It selects exactly the two words. Within their wall choose a nearby point avoiding every equality between distinct terms of any wire unless the equality contains the wall. This is possible by finite avoidance in a relatively open set. Retain the previous strict gaps. All tied differences are parallel to $`p(y)-p(x)`$ over the integers. The direction has a unit coordinate, hence every such difference is an integer multiple. Refining to each side gives the two records, and reducing modulo two gives compatibility. This argument also works for the zero-dimensional wall of a segment. The records can vary independently from one pair to another. The geometric input follows the [pre-launch argument, section 3](../../../../TRANSFER.md#3-which-physical-gates-can-contribute-an-odd-change), pinned at `c691460ccd4b460f8770211cf61912e67aab2ca0`. It does not require the proposed compiler or a bound on the extra summand.

**Different unordered pairs give different nonzero differences.** Choose a changed bit. Orient the pair by the word having a one there. Its other bits are the pair products with that bit in the difference. Recover the second word from the singles. This is the only step requiring distinct pair differences. For example the two disjoint swaps in [the matching control](crossing.md#other-controls-and-verification) violate it.

## Why the edges cannot cycle

In any set of records agreeing on a prefix, the next gate has at most two possible residues. Addition gives one, a maximum chooses between the two fixed input residues. Equal residues need not mean equal slopes, scores or branching decisions. This statement remains true under arbitrary reconvergence.

Take **any** compatible edges with pairwise different differences. If a cycle existed, take the earliest coordinate varying over its vertices. At that coordinate the vertices split into two nonempty groups. At least two cycle edges cross, and every crossing edge has the same nonzero difference of the two residues, contrary to distinctness. This proves acyclicity, including when several vertices of the cycle have the same output word. Equivalently, split recursively at the first varying coordinate. At most one chosen edge crosses each split. This gives at most $`N-1`$ edges on any nonempty set of $N$ records.

Choosing one actual wall edge per unordered pair proves the lower bound on records. It holds on every subset of incident words by the same proof. In a selection of **one** record per word all compatible pairs automatically have distinct differences. Thus at least $`\binom L2-L+1`$ pairs in that selection are incompatible. The inequality for all records and the inequality for one selection have opposite uses. There can be a compatible pair of records for every request without one compatible selection for all requests.

## Turning the obstruction into one at physical sums

For the following failure test start with any given valid DAG. Write $P$ for its output polytope and $`P_g`$ for its gate polytopes. The even padding

```math
 P^*=P+\sum_{g=1}^s (P_g+P_g)
```

costs at most $`2s`$ additional binary sums by reuse. It changes every integer value by an even amount. Each old gate now has two direct slots at a physical sum. No new optimizer or description of the underlying $P$ is assumed.

A vertex of the new output determines a unique maximizing point in each summand. Indeed, changing just one of two distinct maximizing points would give two different maximizing outputs for an exposing price. Any decomposition of the vertex uses only maximizing points for that price. In particular all its refinements select the same original slopes. Distinct old records give distinct new vertices as long as they come from generic refinements. Every output vertex of the face can be selected this way. Hence the profile lower bound now holds for actual vertices.

Choose any one such vertex for each incident word. For each incompatible pair, some gate $g$ has unequal residues with unequal outside residues. One can take the first gate violating compatibility, which is a maximum since the set $`\{0,d_{xy}\}`$ is closed under addition. At a fixed slot of its doubled sum, write $a,b$ for the two different actual slopes of $g$ and $c$ for all other contributions except the two slots. In the first record the substitution in that slot gives

```math
 c+a+b=\tfrac12(c+2a)+\tfrac12(c+2b).
```

Both endpoints are different feasible points in the same output face. The second endpoint uses both replacements, even if further occurrences of $g$ are frozen in $c$. Membership follows from the independent formal expansion at sums. The opposite context gives the reverse substitution and the same midpoint argument. Thus **both substitutions are hidden** and still tied. At least one has a forbidden residue by the distinct-pair argument of [the crossing test](crossing.md#what-remains-true-in-smaller-faces). All contexts are taken from a single DAG at the single price $w$. For $`L\ge3`$ and $M$ original maxima, one fixed added sum receives at least $`(\binom L2-L+1)/M`$ different incompatible pairs. This counts pairs, with no assertion of disjoint endpoints.

**No large clique of representatives survives this padding.** If two selected vertices are adjacent in the padded output, their difference is an integer multiple of a primitive direction. In a price exposing that edge, every summand face has differences parallel to it, by varying one point at a time. The selected vertices have distinct residues so this multiple is odd. Each wire change modulo two must therefore be zero or their output difference. Adjacency among one representative per word is a subgraph of the forest.

In fact the full graph of the padded polytope has no triangles, even with repeated labels. On three pairwise adjacent vertices take the first original gate with varying **actual slopes**. Such a gate exists since the vertices are determined by the summands. A maximum with two fixed input slopes gives exactly two groups. Its same nonzero change would be parallel to both edges from the singleton to the other group. Three distinct collinear points cannot all be vertices. This last observation uses no parity.

## What the count does and does not cost

At the common price zero, $`L=2^n`$. Recording one binary branch per physical maximum gives at most $`2^M`$ profiles, so the forest count alone gives only $`M\ge\log_2(1+\binom L2)`$. A single comparator can change in many directions, as in the [control](crossing.md#other-controls-and-verification). A record is not a physical maximum. Nor can one charge the number of representatives as a gate count. At zero fix a word by unit-magnitude single prices with the prescribed signs. All pair prices can have either sign independently with total absolute value below one. The padding $`2\sum_{i\lt j}\max(0,w_{ij})`$ therefore supplies at least $`2^{\binom n2}`$ different vertices per word with quadratic overhead, by uniqueness of the decomposition of exposed vertices. The same test holds at a nonzero price fixing one bit, with compatible choices of the other bits. This does not account for the required wall transitions.

The forest retires the inference that an optimal simultaneous choice can restore all but a few compatible pairs at the supplied sum gates. A genuine size argument would have to measure something more selective, such as disjoint pairs of inside and outside residues after accounting for padding. No lower bound on all signed circuits or on real lifts follows.

## Checks and comparison

Replay from the repository root.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum
python3 -B "$d/profiles.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Profiles.lean"
)
```

[Lean 4.19.0](Profiles.lean) proves the hereditary edge count `forest` from the binary prefix rule, a differing coordinate on every edge, the fixed nonzero-change rule and injectivity of the assigned differences. The separate `recover` theorem proves unordered recovery for arbitrary Boolean index types, with diagonal products equal to singles and the symmetric entries repeated. Both use only `propext`, `Classical.choice` and `Quot.sound`. The geometric inputs, their translation to these hypotheses and the padding implications are hand proofs.

[Exact replay](profiles.py) uses [the earlier controls](controls.py) and the four slopes of `base` in [Cross.lean](Cross.lean) at `80e3285b4a97406211ec01f80d4da1361720497b`. At zero it checks all 24 orders and the wall obtained by swapping the top two, eight joint records, eight wall edges with six distinct differences, every choice of one edge per difference and all 16 selections of one record per word. The selections have zero to three compatible pairs. It checks the forbidden residue and midpoint identities in every incompatible case. This is finite coverage.

The recursive cut argument is standard in graphs with no rainbow cycle. Compare the [proof of Theorem 1 and binary tree construction in *On Rainbow-Cycle-Forbidding Edge Colorings of Finite Graphs*](https://cs.du.edu/~paulhorn/pap/rcf-jl.pdf#page=4) and [Bérczi and Schwarcz, arXiv v3, introduction](https://arxiv.org/pdf/2012.05037v3#page=1). Here the ordered physical gates force monochromatic cuts for the **actual** compatible transitions. The comparison is independent of the mathematical proof. Author result, independent review and priority open.
