# Vertex width and the addresses reached by variable names

Take the [fixed literal model](uses.md) with [exactly balanced old references](controls.md). The tests used here all have one or three old edges, the same zero source edge and blue endpoints. For the target successor $F$, distinguish the fields that read a **fixed address** throughout those tests from those that vary. Let $B$ be the size of the union of possible addresses of the varying fields. Count an address once even if many fields read it. Include all name fields in the print. This union is over the whole test family stated below, before selecting any particular switches.

**Claim.** At old width $m$ and target width $n$,

```math
                          n+B\ge (4-o(1))m .
```

Thus if all varying names read a common set of at most $m$ coordinates, the width is at least $`(3-o(1))m`$, allowing arbitrary extra fixed reads. More generally $`B\le(3/2-\gamma)m`$ for any fixed $`\gamma\gt0`$ yields the requested strict gap. At $`n\le(5/2+o(1))m`$ the layout must expose at least $`(3/2-o(1))m`$ possible successor addresses through variable fields alone. This is an additional necessary condition. An unrestricted literal layout may have $`B=n`$.

## Tests with one common witness

Use the [two-exchange tests](controls.md#two-exchanges-control-the-existence-of-a-path) as well as the following simultaneous tests. Add $`O(s)`$ reserved core positions if necessary before fixing the common truth vector. Now take the optional witness $r$ with $`S_r=\hat t\land u`$ and $`P_r=r\oplus Z`$. Choose a dedicated **core** zero for $u$ in the previous tests and $r$ in this one. Reserve a first copy and a binary distribution tree for $r$ as for $t$. The witness has at most two internal uses and two at the first copy. It vanishes at tag zero. At tag one it agrees across a mutual pair and may choose either bit before the flag test.

A switch takes four distinct ordinary indices and uses the same chosen map, column and low digit $d$ at all four. Take disjoint sets of indices for the switches. Use up to $`s/4`$ switches, all at the same map, column and level. Give each switch two **different** pairs in an aligned bank of size $s$, each pair differing precisely at $d$, with no cell shared between switches. One exchange per pair is implemented as in the two-exchange test, with the second index masked. An exchange can be idle or turned on. Index the two exchanges by $`a=0,1`$.

- With the positive column, place zero at the idle address and $r$ or $`t\oplus r`$ at the other address according as $`a=0`$ or $`a=1`$.
- With the negative column, place $t$ at the idle address and $`t\oplus r`$ or $r$ at the other address in the same order.

The companion at the observed index is a later zero or earlier tag respectively. The masked index takes a later tag or earlier zero. Every observed value agrees at the two ends by the self return. At tag one the observed value is zero when idle and the indicator of $`r\ne a`$ when on. At tag zero all are zero. The bank uses the XOR of two distinct dedicated supplies in both lists to obtain any of its four signal types. Its names are set **once** for the chosen group of switches. Its truth tables are fixed even when disabled.

At the first level of the [reserved tree](controls.md#paired-permutations-and-many-paths) take one XOR of the two observed indices per switch, leaving spare gates at zero with two core zero arguments. OR the outputs. Take $`S_f`$ to be the XOR of a tag copy and the root. The tree returns still copy themselves. A switch is idle when neither exchange is on, and asks for $a$ by turning on just its exchange $a$. Thus the flag at tag one permits exactly those $r$ satisfying all requests. No per-assignment choice of the wiring of the flag is needed.

All bank cells have at most one user each before filling deficits. Every exchange merely permutes two names. Opposite records, retired neighbours, tree references and supplies obey the previous use bounds. The exact vector of deficits is unchanged throughout **every** setting of this group, including idle settings. Hence all added zero triples keep the same external names. Only the designated old digits change. An activation from idle changes two digits and passing between the active settings changes four.

Each passing witness gives one detached path, with the same data at both red incidences as in the [controls](controls.md). Different witnesses are disjoint. When two switches alone ask for $a$ and $`1-b'`$ there is no such path if $`a=b'`$ and a unique one otherwise. Include all such choices in the test family. No correctness on the all-idle print is required.

## Charging fixed reads

Suppose $`n+B+5b\le4m`$ for $`b=\lfloor\rho m\rfloor`$ with fixed small $`\rho\gt0`$. The embedding gives $`n\ge m`$. Let $`w=\lceil\log_2n\rceil+O(1)`$ include any bounded name padding. By [the exchange count](uses.md#one-or-three-edges-suffice-for-the-successor), only $`o(mw)`$ counted old digits are omitted by $F$. Discard these, the $`O(m)`$ further digits occurring at non-name positions of $F$, and any digit with more than $`D=\lceil100/\rho\rceil`$ printed occurrences in $F$. This last exclusion costs at most $`2nw/D`$ distinct digits. For all sufficiently large $m$ there are at least $`(4m-b)w`$ different digits left.

Each remaining digit occurs only in varying fields of $F$. Indeed the exchange test changes that digit, so its particular literal position changes even if other bits change as well. If $J$ fields are fixed, counting positions gives $`4m+J\le2n+b`$.

Use the [fixed read argument](../bit-bounded-old-names/width.md#2-stop-the-propagation-through-fixed-fields) at `c30f4e5ade2d1ffea50403ae3de8a8334c8beb5e` as follows. Draw an arrow from a fixed field's read address to its output row. Mark all $B$ addresses, the colour index, and any coordinate with more than $`\lceil100/\rho\rceil`$ outgoing arrows. There are at most $`B+b`$ marks. Beginning with all rows, repeatedly keep only those marked or having a fixed arrow into the remaining set. For some round among a constant number, the next round removes at most $b$ rows, by summing removals. Call the set at this round $U$. Every row outside it has a bounded set of descendants by fixed arrows, all outside $U$, including the starting row itself. This follows because each step reaches an earlier removal round. Also each row belongs to boundedly many such descendant sets since indegree is at most two.

Write $`j,H`$ for the fixed and varying field counts in rows of $U$. Except for the marked rows and the next boundary of size at most $b$, each row of $U$ has a fixed outgoing arrow into $U$. Distinct rows use distinct fields. Consequently

```math
 \begin{aligned}
        |U|&\le B+j+2b,\\[0pt]
        H&=2|U|-j\le2B+J+4b,\\[0pt]
        H+4m&\le2(n+B)+5b .
 \end{aligned}
```

At least $`(4m-b-H)w\ge4bw`$ of the remaining digits have **every** successor occurrence outside $U$, since each other digit occupies at least one of the $Hw$ positions. This step does not require realising any prescribed changes in the fixed fields. In particular it does not need a spare destination in the old graph.

## Safe exchanges

Some map, column and digit level has $`\Omega(m)`$ such digits at distinct indices, by the $4k$ choices. For each take all output rows of its occurrences and their descendants by fixed arrows. These sets have bounded size by the multiplicity cutoff and the preceding argument. Each row belongs to $`O(w)`$ of the sets since a record has at most $2w$ name positions and boundedly many possible ancestors. A greedy selection gives $`\Omega(m/w)`$ disjoint sets. Group by fours to obtain $`A=\Omega(m/w)`$ switches, reducing the count to at most $`s/4`$ if necessary. Each switch owns the union of its four sets, which avoids the colour index.

For two tested settings differing only in one switch, the successor iterates from zero agree outside its set. Indeed no changed print position is outside that set. A varying address always reads one of the $B$ marked rows, and a fixed field reading inside the set has its output there. This proves the induction for any number of steps.

Use the [predecessor address lists](../bit-bounded-old-names/width.md#7-use-the-actual-predecessor-addresses) at the same pin. In each row list its coordinate's owner if any, all switches with designated digits in the row and the owners of idle input names. Add the owners at either active choice of each switch represented in the record when the other switches are idle. Inspect raw words for this enumeration, ignoring invalid addresses. The length is bounded by $`3+5C`$ for full record length $`C=2w+O(1)`$. For large $m$,

```math
                        A(A-1)\gt n(3+5C)^2 .
```

Choose two switches sharing no list. For their four active settings every predecessor row sees at most one switch in its print. All addresses with an owner are therefore covered by the enumeration.

Compare the off-diagonal successor iterates to those of each diagonal. Colours agree. For each predecessor output coordinate choose a diagonal differing at a switch missing from its list. The record and its actual arguments agree, as does the previous word at that coordinate. Thus all predecessor returns succeed through the shorter diagonal source path. The off-diagonal source segment spends every crossing while its detached path still requires two. This contradiction proves the claimed inequality since $`\rho`$ can be taken arbitrarily small.

## Checks

[Reach.lean](Reach.lean) checks the charge, remaining mass, witness condition and list arithmetic. The five axiom reports use at most `propext` and `Quot.sound`. The earlier [closure](../bit-bounded-old-names/Closure.lean), [list](../bit-live-digits/Footprints.lean) and [segment](../bit-live-digits/Segments.lean) lemmas apply under the stated conditions, the latter two at `5b7a7298b5c918b3cc38992efcabe36fd978db87`. Placement, interpretation and asymptotics are by hand.

[shared.py](shared.py) uses $`1{,}647`$ old coordinates, $`6{,}588`$ references and $`85{,}644`$ bits in the name and truth fields. It tests both maps, columns and levels. The two switches share bank pairs in this small example, consuming two uses per cell before deficit balancing. It verifies all exchanges preserve exact loads and change the stipulated positions. The $72$ prints include $16$ with only the source edge, $48$ with three edges and $8$ idle diagnostics with five edges.
