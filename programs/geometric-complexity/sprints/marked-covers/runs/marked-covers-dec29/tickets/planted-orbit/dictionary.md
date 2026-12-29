# Recovering the supplied orbit from short traces

**TRANSFER · planted.** Work over each fixed base, without quotienting by homeomorphisms of the base. The first result specifies the data needed for transport. The second gives a way to obtain the full based dictionary from just one direction of computation and scalar checks. A counterexample on a two-summand filling shows why joint readings matter. These are structural results about supplied actions. The geometric output is a separate premise.

## Exactly what has to match

Let $X,Y$ be closed connected integral homology spheres with explicit based presentations. A labeled action means a homomorphism to $`S_5`$ specified on the generators. Write $A,B$ for their transitive action sets. Conjugation by $`g\in S_5`$ relabels every generator together. Path lifting identifies each orbit with one connected five-sheeted cover up to isomorphism over its base. Conversely the covering with the prescribed fiber action is obtained from the universal cover times the fiber by the diagonal action. An isomorphism on one fiber extends precisely when it intertwines all monodromies.

Both groups are perfect. The image lies in $`A_5`$ and is trivial or all of $`A_5`$. Indeed an intransitive subgroup fixes a point or preserves a split of sizes two and three, so is solvable. A proper transitive subgroup has order five or ten by divisibility and simplicity (indices two through four are impossible), hence is also solvable. An element centralizing $`A_5`$ in $`S_5`$ fixes each letter because the stabilizer of that letter in $`A_5`$ fixes just that letter. Thus the action on each transitive tuple is free. On either side

```math
\#\mathrm{Hom}(\pi_1 X,S_5)=1+120\,\lvert A/S_5\rvert.
```

Here are three distinct specifications.

1. For the **truth value** of existence of another class, a supplied valid output action and agreement on whether the number of classes exceeds one suffice. Even equality of the total above suffices given that action. It is impossible to add an extra transitive class without losing another at fixed total in this model.
2. For **transport of each cover and return up to equivalence**, the exact requirement is a bijection of the two orbit sets carrying the designated class to the designated class, with polynomial procedures in both directions on representatives. If the output plant is free to choose, print the forward image of the input plant. Necessity follows by descending equivalence-preserving maps with both composites equivalent to identity. Conversely both composites of representatives then agree up to the permitted relabeling. In particular an alternative cannot return to the plant. Equivalently one may give equivariant maps whose composites return to the input orbits.
3. For **scores**, use the same class matching throughout the list. Equality of the entire response vector is necessary and sufficient for score equality on each matched action for all signed linear objectives, by testing coordinate objectives. It carries all optimizers and fiber sizes in both directions. Equality of the responding sets alone suffices if one asks only for the maximizing vectors. Exact element evaluations of arbitrary based words are a stronger specification.

For item 2 even a strict equivariant bijection costs no extra hypothesis here. Take the lexicographically least representative of each tuple under all 120 permutations. Write the input uniquely as $`g a_0`$ for its least representative $`a_0`$. Send it to $`g b_0`$ for the least representative of the matched class. The reverse recipe inverts this on the nose. If specific labeled plants on both sides are prescribed, use them as the two representatives on that one class instead. Computing these choices only needs the supplied maps and enumeration of 120 permutations per tuple. Extend by trivial to trivial for the full homomorphism sets. This choice alone gives no based-word identity. For a strict map preserving chosen generators the label of the output plant is forced.

## One direction and traces of length at most three

Let $X$ be $1/15$ surgery on a knot, with a generating list of $r$ based meridians $`m_i`$. The action tuple on these is the source encoding (or a polynomially interchangeable presentation). For each connected action every entry is a double transposition. Meridians normally generate the knot group, so a trivial meridian image would force the trivial action. With order three or five the centralizer in $`A_5`$ is cyclic of that order, so the longitude to power fifteen is trivial, contradicting the filling relation. Inverses make no difference for the remaining involutions.

Print words $`v_i`$ in the presentation of $Y$ independently of the action. For a tuple $u$ let $T(u)$ consist of the numbers of fixed letters in the single entries, products of distinct pairs and products of distinct triples in index order. Use $`x(a)_i=a(m_i)`$ and $`y(b)_i=b(v_i)`$.

**Criterion.** Under polynomial literal word size, the following suffice for an efficient equivariant bijection with efficient inverse preserving every based word by the substitution $`m_i\mapsto v_i`$.

* The target has at most as many transitive classes as the source. Equality of the full scalar counts is one way to certify this bound.
* Given each $`a\in A`$, one can produce in polynomial time some $`b\in B`$ with $`T(y(b))=T(x(a))`$. The procedure need not commute with relabeling or provide a reverse routine.

The two conditions are also necessary for such a bijection with these substitutions. If a preassigned output class is required, impose the profile equality on that class for the source plant. If exact labels are required too, impose equality of the generator tuples on those representatives.

**Separation lemma.** If $u$ generates $`A_5`$ and consists of double transpositions, and $v$ is an even-permutation tuple with the same profile, there is exactly one simultaneous relabeling sending $v$ to $u$.

Each entry of $v$ fixes one letter and is even, hence is a double transposition. Pair and triple traces are symmetric in the entries by cyclicity and inversion of products of involutions. Repeated indices reduce by cancellation and cyclicity. Among the entries of $u$ take a noncommuting pair. They generate a dihedral group of order six or ten, maximal in $`A_5`$. For order six the only possible intermediate order is twelve, hence a point stabilizer $`A_4`$, which has no subgroup of index two since it is generated by 3-cycles. For order ten there is no possible intermediate order. Add an entry outside that subgroup to get a generating triple.

Here are the two finite facts used for that triple. Write $p,t$ for the fixed counts of pair and triple products.

* Among ordered triples $`(a,b,c)`$ the four readings $`(p(a,b),p(a,c),p(b,c),t(a,b,c))`$ identify each generating orbit even against nongenerating triples.
* For each such generating triple, the three pairs and three triples involving a fourth entry $d$ and distinct positions of the triple distinguish all fifteen choices of $d$.

[Finite proof](trace_check.py) runs over all $`15^3`$ triples, removing their entire simultaneous conjugacy orbits. Closing each representative under right multiplication by its entries gives the following numbers.

| Image order | 2 | 4 | 6 | 10 | 60 |
|---|---:|---:|---:|---:|---:|
| Triple orbits | 1 | 4 | 4 | 6 | 19 |

Only $`(0,0,0,1)`$ repeats, on three orbits of order-ten image. Appending each of the fifteen entries gives fifteen different extended profiles in each of the nineteen generating cases. Thus align the triple, then apply the second fact separately to each remaining coordinate with the **same** relabeling. Freeness gives uniqueness.

**Proof of the criterion.** Distinct source classes have different profiles by separation. Their nonempty sets of matching target classes are disjoint. The upper bound makes them singletons exhausting the target. Given $a$, take any returned $b$ and conjugate it by the unique permutation aligning $y(b)$ to $x(a)$. There is just one such output across the whole target, so simultaneous relabeling commutes with the map. Given any $b$, read $y(b)$ as the source generator tuple. By separation and exhaustion this is a relabeling of a valid matched source action. It is the exact inverse. Both maps extend across the unique trivial actions. Substitution of the same $`v_i`$ everywhere preserves products and inverses without separate choices for different marks. With total length $L$ in the $`v_i`$ and $W$ in the source list, at most $`W\max_i |v_i|`$ letters are needed for the translation, plus word boundaries. The profile uses $`r+\binom r2+\binom r3`$ constant-size traces after $`O(L)`$ permutation operations. No action enumeration enters the map.

[Lean](ShortTraces.lean) proves the arbitrary-index alignment from the two finite properties, an available generating triple and invariance. It then proves an abstract lift from a relation covering both sides, single-valued on target orbits for each source, closed under relabelings on each side, with aligned observations, separating source labels and free source stabilizer. The relation here is equality of profiles. The counting step, group facts, finite inputs, topology and time bounds are outside Lean. On the pinned Lean 4.19.0, `ShortTraces.align` uses no axioms and `ShortTraces.lift` uses only `Classical.choice`. The proof above gives the algorithm.

**Two variants.** The fixed tests can ask only whether an evaluation is the identity. For each word $w$ in the profile test $w$, $`w^2`$ and $`w^3`$. Elements of $`A_5`$ have orders $1,2,3,5$ and these tests determine the order, hence the fixed count $5,1,2,0$ respectively. This uses at most nine letters per query and the same supports.

When checking one already supplied source tuple, find the generating triple by a scan for a noncommuting pair and then an entry outside its subgroup. Singleton counts, the four readings on the triple and the six readings per remaining position suffice. This takes $`O(r)`$ readings but chooses the positions from that action. It gives no fixed short list working simultaneously for all actions.

## Sharpness on two actual covers

Use $`J=T(3,5)`$ and $`X=(J\#J)_{1/15}`$. The [cap table](../../../../../../PROBES.md) at revision `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6` gives exactly two transitive classes, with only the second or only the first cap active. The first of these is padding only. Swapping the two summands gives an equivariant class swap preserving the scalar count. If the designated output plant is kept as padding, the other class now maps to it. If the plant is moved too, this is a valid unmarked transport, yet it exchanges the two responses for the unchanged first mark. Even a map sending both classes to padding can be made equivariant by using the least representatives above. Count equality does not make that map invertible.

**Lower bound for universal tests.** Fix a template of word traces in $r$ indexed meridians before choosing their basings and generating list. Suppose it distinguishes every pair of inequivalent connected actions for every such list. For all sufficiently large $r$, every three positions must occur together in the support of at least one word. If each word uses at most $k$ positions, this implies at least $`\binom r3/\binom k3`$ words for $`k\ge3`$, and impossibility for $`k\le2`$. Thus the cubic order for fixed $k$ is sharp. The bound concerns oblivious templates. It does not restrict tests chosen after inspecting the presentation or the actions.

Take
```math
a=(23)(45),\quad b=(24)(35),\quad c=(12)(45),\quad
d=(14)(23),\quad e=(15)(23).
```

Compare $`(a,b,c,d)`$ with $`(a,b,c,e)`$. Omitting the second, third or fourth entry permits conjugation by $`(45)`$, $a$ or the identity respectively. Yet $`t(b,c,d)=1`$ and $`t(b,c,e)=0`$. The script also checks that $a,b,c$ generate $`A_5`$.

Use the padding and nonpadding actions as a pair. Their joint image is $`A_5\times A_5`$ since the commutators of each summand map onto its active factor and trivially on the other. Every desired pair of double transpositions is therefore realized by **one conjugate of the common meridian**. Choose four such meridians with the displayed paired values. They already generate the joint image. The first three generate the diagonal and the last, multiplied by a diagonal element, gives a nonidentity element of the second factor. Conjugates generate that factor by simplicity.

To ensure generation of the **source group**, append a fixed meridional generating list, conjugating each appended entry by a word in the first four to give values $`(a,a)`$. This is possible by joint generation. Undoing these conjugations using the retained four recovers every original generator. Pad further with copies of the first entry. All these word choices on the fixed filling have constant length. Put the entries with values $b,c$ and $d$ versus $e$ at any proposed three positions. A word missing even one of them has conjugate evaluations, because every other position carries $a$ on both sides. This proves the support requirement, even allowing arbitrary powers and inverses.

## Replay and attribution

From the repository root run the following.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/planted-orbit
python3 -B "$d/trace_check.py"
(cd lean && ~/.elan/bin/lean "../$d/ShortTraces.lean")
```

The orbit interpretation and free action are standard. Compare [Kuperberg and Samperton, 2018, Corollary 1.3](https://doi.org/10.2140/gt.2018.22.3623) on connected covers and [their 2021 knot paper, equation (1) and the remark after the proof of Theorem 1.1](https://doi.org/10.2140/agt.2021.21.1479) on free orbits and witness bijections. [Dalla Volta, Gill and Spiga, Definition 2.1](https://arxiv.org/pdf/1705.05150v2#page=2) discuss relational complexity using complete subtuple orbits. Here the readings are individual fixed counts, with a generation promise. In particular the three nongenerating orbits above share their readings. The short-trace criterion and template obstruction are deductions for this task. Priority is open.
