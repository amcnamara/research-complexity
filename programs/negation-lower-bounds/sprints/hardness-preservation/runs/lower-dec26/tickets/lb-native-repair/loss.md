# A joint repair can require losing quadratically many essential labels

There is a positive projection to native HALF-CLIQUE with a linear number of disjoint, exponentially hard perfect matching outputs for which **every** repair loses $`\Omega(v^2)`$ essential labels. This charges logical inputs that cease to affect the Boolean function, even if they still occur on live wires. The repair may pin any variable edges individually, choose new disjoint outputs and choose their small vertex covers afterwards. Setting all possible helper reads to one eliminates **every** hard output, even if arbitrary other pins are allowed. The example still has a repair by fixing independent address choices.

## Conventions and projection

Let $`d=4^r`$ and $`m=\lfloor d/3\rfloor`$. Use the [audited sparse matching premise](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) on $m$ vertices per shore. After pruning edges in no perfect matching as in [the star restriction](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md), let $`m\le e\le3m\lt d`$ be the number left. Use $d$ owners numbered from zero, equivalently by vectors of $r$ base-four digits. Each block tests perfect matching on a disjoint union of the following graphs.

* The hard core has flags $`x_{b,t}`$ indexed from zero through $`e-1`$.
* Two sets of $d$ isolated edges each have mandatory flags $`z_{b,i},w_{b,i}`$.
* A further $`6d`$ disjoint four-cycles have $`24d`$ flags $`u_b`$. A choice of one perfect matching per cycle gives a binary word.

All $`e+26d`$ flags in a block are essential because each occurs in a minimal perfect matching. They belong only to that block. Setting the extra flags to one recovers the hard core, so each block needs $`2^{\Omega(d)}`$ monotone gates, counting binary AND and OR once each in an arbitrary DAG, with wires, constants and fan-out free.

The core flags occur **once**, in the [access layout](access.md). All other flags have one occurrence on a star at a private selector $`S_b`$. In addition there is one more occurrence $`y_{b,j}`$ of $`w_{b,j}`$, at the pair $`L_j R_{b\oplus j}`$ as in the [earlier two-bank example](https://github.com/amcnamara/research-complexity/blob/6cf1a8d4f8dce8df617f1d23606f57fcee6e16f0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-joint/construction.md). The $L$ and $R$ vertices are disjoint banks of $d$ vertices. The operation is bitwise exclusive OR on $`2r`$ bits. For fixed $b$ these pairs form a matching, and across owners no pair repeats.

## Certificates

Use the Walsh decoder of the earlier construction with **three** addresses $`j,a,t`$ in the range from zero to $`d-1`$. Here are the exact conventions. Set $`q=2^r`$. Organize the choices into six arrays of $`q^2=d`$ bits. Take majorities with ties to zero in each of the $q$ rows of each array. In each array decode the resulting vector to the index of a Walsh word at distance strictly below $`q/4`$. A Walsh word of index $h$ has bit $`h\cdot s\bmod 2`$ at each $r$-bit string $s$. Two words differ in $`q/2`$ positions, so the index is unique when present. If **any** array fails to decode, use a single default mode. Otherwise concatenate the six half-indices in pairs to get the three addresses. Every address triple can be forced in spite of $`d/64`$ changed cycle choices, by taking repeated Walsh words. Each changed majority costs at least $`q/2`$ changes, giving at most $`q/32`$ changed majorities per array.

A certificate of $b$ always reads a full perfect matching of the core, the indicated cycle flags, and all $`z_b`$ at the selector. The remaining requests are as follows.

| Mode | Requests from $`w_b`$ at the selector | Dispersed read | Extra core flag |
|---|---|---|---|
| Default | All | None | None |
| Ordinary, decoded | All | $`y_{b,j}`$ | None |
| Mixed, first choice | All | None | $`x_{a,t}`$ |
| Mixed, second choice | All except $j$ | $`y_{b,j}`$ | $`x_{a,t}`$ |

Only decoded words permit mixed choices, and then only if $`t\lt e`$ and (1) in [the layout](access.md) holds for $a,b$ and the slot of $t$. There is no other way to read a foreign flag. On the original wiring every certificate implies the matching test of its owner. For each successful test some default or ordinary certificate succeeds with no foreign requests. This gives the exact OR on the full cube. The isolated certificates of $b$ have all requests incident to $`C_b\cup\{S_b\}`$ except possibly one.

Use the layout guards and leaves, one independent part for the selector, binary on/off parts at the selector for the $`26d`$ flags, and two index parts with dummies for the dispersed pair. Primary core requests are the guessed matching vector, checked by degree-three constraints. Verify all requests by the same [linear-size certificate implementation](https://github.com/amcnamara/research-complexity/blob/6cf1a8d4f8dce8df617f1d23606f57fcee6e16f0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-joint/construction.md) with the new address and access tests. The majority and Walsh distances use $`O(q)`$ sums on $q$ bits per array. Each sum has linear cost by balanced binary addition. All index expansions cost $`O(d)`$, including the omission of position $j$. Guess and gate-row parts enforce the circuit, and pairs to index and request parts enforce their values. All such checks are constants. The full cliques are exactly the certificates by the cap in the layout.

If there are $P$ noncenter parts, the core clique cap is $`K=P+r+2`$. The graph before padding has $`N\le Cd`$ vertices for some fixed $C$. For every sufficiently large $v$ choose the largest power of four $`d\le v/(4C)`$. Thus $`d=\Theta(v)`$. Add $`\lceil v/2\rceil-K`$ mutually adjacent fillers joined to the core, then isolate all remaining vertices up to $v$. These counts are nonnegative. Every clique of the native threshold must saturate the cap and take all fillers. There are exactly $`d(e+27d)`$ variable edges among the $`\binom v2`$ inputs.

## Where a hard new group must get its labels

Now allow individual pins of any variable edges, keeping all other wires and original constants unchanged. Suppose the result is an exact OR of functions rejecting zero on disjoint groups of labels, including at least $`\alpha d`$ groups of monotone cost at least $`2^{\beta d}`$, for fixed $`\alpha,\beta\gt0`$. For each such hard group require a set of $`o(d)`$ vertices meeting every remaining variable edge of its labels, uniformly. We only need this for essential labels of the group. The groups and sets may both depend on all the pins.

A minterm is a minimal accepting set of live labels. Every minterm lies within one group, and a minterm on a group slice with the other labels zero is a global minterm. This follows by turning off all labels outside a passing group. Each group equals its slice and hence is monotone.

**Claim.** For each hard group there is a minterm $`D_b`$ there with a certificate of some owner $b$ using at least $`\eta d`$ live primary core flags, for some fixed $`\eta\gt0`$ depending only on $`\beta`$.

First, existence of a feasible cycle word of any one specified address triple, or of default mode, has polynomial monotone cost even after arbitrary pins. The two availability bits per cycle are conjunctions. Require at least one available option at every cycle. In each row, attainability of a prescribed majority value is a threshold on the number of positions allowing this value, accounting for ties. Reachability of a specified Walsh ball is again a threshold on attainable correct majority values, since the rows are independent. All thresholds have polynomial binary monotone circuits by dynamic programming.

For default mode the attainable majority vectors of one array form a nonempty subcube. Distinct Walsh balls are at Hamming distance at least two for $`q\ge4`$. A connected subcube contained in their union must lie in one ball. Thus a point outside the union exists exactly when **for each** Walsh word some attainable vector has at least $`q/4`$ mismatches. This is an AND of monotone threshold tests on attainable mismatches. Take the OR over arrays. The cost of this argument is for redesigned output circuits, separate from the graph verifier.

On the group slice, enumerate the polynomially many choices of owner, mode and addresses. Each gives a conjunction of the cycle test, mandatory reads, at most one extra flag, and a primary core test. Replace the last test by its DNF of matching witnesses using fewer than $`\eta d`$ live primary bits, dropping impossible witnesses and duplicate supports. This loses no minterm if the claim fails, and never creates a new positive. The circuit would cost at most
```math
d^{O(1)}\sum_{i\le\eta d}\binom di\lt 2^{\beta d}
```
for small enough fixed $`\eta`$ and large $d$, a contradiction. In particular setting every possible helper flag to one, even followed by arbitrary further pins, leaves no hard group whatsoever. Indeed every primary flag can be borrowed by some owner, by changing just its slot symbol by one.

Select one such minterm and witnessing owner per hard group. Each owner supplies at most $`1/\eta`$ groups since these primary labels are disjoint. Keep one group per distinct selected owner to get $`|I|\ge\alpha\eta d`$ owners represented in different groups. For each, specify the $`\ge\eta d`$ primary flags appearing in its chosen certificate. Every singleton from $`D_b`$ loses since $`|D_b|\ge2`$. This remains true even with arbitrary fixed ones elsewhere.

## Loss of essential labels

Let $`\ell_b`$ count the original labels of $b$ that are **inessential for the pinned graph**, including labels with no remaining occurrences. This count uses the whole function, independently of repartition. Set
```math
A=\{b\in I:\ell_b\le d/64\}.
```
For every $`b\in A`$ there is a nonempty set $`Z_b`$ of live mandatory $z$ flags required in every certificate owned by $b$. They all belong to $`D_b`$. Indeed they have single occurrences and the chosen certificate exists. Every essential $`w_{b,j}`$ must belong to the same group as $`Z_b`$. It occurs in some minterm, and only a certificate of $b$ can read it. Such a certificate requires $`Z_b`$. By the cover for this group only $`o(d)`$ of those essential $w$ labels can have a live dispersed occurrence. This uses only that those occurrences form a matching, regardless of the locations of the covering vertices.

There can be at most one $w$ flag pinned to zero at the selector since the chosen certificate omits at most one. A $w$ flag pinned to one there with its dispersed read also pinned is inessential. If no selector flag is fixed to zero, choose $j$ with a live selector flag and a fixed dispersed read. Otherwise let $j$ be the one position fixed to zero. Its dispersed read must be available in $`D_b`$ by the second mixed choice. Also, at most $`d/64`$ cycles are touched by pins because each cycle label occurs once.

Suppose $`|A|\ge\alpha\eta d/2`$. By the [access lemma](access.md) some $`b\in A`$ can borrow a specified flag $`x_{a,t}`$ of another $`a\in A`$. Force the addresses $`j,a,t`$ for $b$ as above. On untouched cycles set only the selected matching high. On touched ones use an available matching from $`D_b`$. Then some word is feasible and every feasible word has the required addresses.

Use only the primary core flags of $b$ in its chosen certificate, giving a full matching with the pins. Supply the live $`Z_b`$ and all live selector $w$ flags except as specified below. If the selector flag at $j$ is fixed to zero and the dispersed read is live, supply its label. In every case set other live labels to zero unless specifically requested.

* For the fixed zero selector case, ordinary acceptance fails on that zero. Adding $`x_{a,t}`$ permits the second mixed choice.
* Otherwise for a dispersed zero, keep the chosen live selector flag high. Ordinary acceptance fails on the dispersed zero. Adding $`x_{a,t}`$ permits the first mixed choice.
* Otherwise for a dispersed one, turn the chosen live selector flag off. Ordinary acceptance fails on that flag. Adding $`x_{a,t}`$ permits the second mixed choice.

Call the assignment before adding the helper $X$. No certificate of $b$ passes on $X$, because only the forced addresses are possible and the one admissible helper is absent. No other owner can pass either. It could use only a single live core flag of $b$, whose singleton loses, or no live flags at all. After adding the helper, an owner outside $`\{a,b\}`$ still sees at most one such singleton, and owner $a$ cannot win since its nonempty $`Z_a`$ is absent. Thus every winning subset of $`X\cup\{x_{a,t}\}`$ requires both the helper and $`Z_b`$. A minimal such subset crosses two hard groups, which is impossible.

It follows that at least $`\alpha\eta d/2`$ selected owners lose more than $`d/64`$ essential labels each. This proves the quadratic loss, charged to owners supplying the surviving hard groups. It strengthens a [quadratic physical pin cost](https://github.com/amcnamara/research-complexity/blob/6cf1a8d4f8dce8df617f1d23606f57fcee6e16f0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-joint/cost.md), which by itself allowed every logical label to stay essential.

## A repair that pays the loss

Fix all cycle flags at the selector in each block to one prescribed matching per cycle, specifying an address with $`t=e`$ outside the core range. Pin the one requested dispersed occurrence to one and the others to zero. Mixed modes are impossible. The outputs are the original hard cores with mandatory $z$ and $w$ flags, all covered by $`r+2`$ vertices per owner. Exactly $`24d^2`$ logical inputs cease to be essential. Hence the order of the necessary loss is sharp on this family. The separate word is the remaining escape. Its removal here does not decide whether a repair exists when the only available address information comes from the hard inputs themselves.
