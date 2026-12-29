# One hyperbolic filling at a prescribed even modulus

**Confirmed for the stated geometry and conditional implication.** Given any literal based oriented knot plat with $`m\ge1`$ pairs, $t$ letters and positive even $P$, put $`b=\max(m,4)`$ and $L=t+b-m$. One mark-independent $2b$-plat has $4(L+b)-1$ rows, at most $24Pb(L+b)$ crossings, bridge number $b$ and displayed distance $`\lceil 2(L+b)/(b-2)\rceil`$. Its preferred $1/15$ filling is a closed hyperbolic integral homology sphere. The transfer of filled actions and word readings uses the separate port and peripheral hypothesis in the question.

I reviewed [one-filling, proof.md](https://github.com/amcnamara/research-complexity/blob/0051039becb4fdd6ebca6909520c2a414ef57506/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/one-filling/proof.md) at `0051039becb4fdd6ebca6909520c2a414ef57506`, the entire default pin. My previous `check-fibers` review exposed the sprint, the proposed distance and surgery route, relevant program records and some ticket names and commit subjects. I had not read this proof or its code. Before disclosure I froze tests of row placement, caps, peripheral basing, distance, minimality and the exceptional slopes. The independent calculation below uses alternating sums of reflection colors to test the central rows. Later parent additions fall outside this verdict.

## Stabilization, slots and cost

Append a new capped pair on the right and one last crossing between positions $2j$ and $2j+1$ at width $j$. Following the old rightmost strand traces an outside detour through both new caps and then returns across the same crossing. The added strip contains no other strands. Shortening the detour gives one removable kink. With $`R(g,h)=(h,h^{-1}gh)`$ the last four labels $`(u,v,c,c^{-1})`$ become $`(u,c,c^{-1}vc,c^{-1})`$. Bottom closure imposes $`c=u^{-1}`$ and $v=c$. Thus restriction and unique extension are inverse even for noncommuting labels. The two added labels belong to the old image subgroup, which therefore stays fixed. Orient the detour by continuity and transport the preferred framing by isotopy. Old ports can be taken above the crossing, with paths from the common exterior point in front. Even the empty one-pair input stabilizes to indices $(2,4,6)$ with one component.

Write $X$ for all even generator indices and $Y$ for all odd indices. Check the pinned $2L$-row prefix $`(XY)^L`$ by giving each letter its own row pair. Independently, placing each next letter in the earliest compatible row after the preceding letter also fits, since letter $j$ uses row at most $2j$. Either leaves every crossing separately accessible. Mirror the row types after a center $`(XY)^b(YX)^b`$ with the middle $YY$ merged. This gives $4(L+b)-1$ strictly alternating row types from $X$ to $X$.

For prefix exponent $`e\in\{-1,0,1\}`$, take $4P+e$ and in its initially empty mirror take $(2e-4)P$. The center has $-2P$ per slot before merging, so $-4P$ at the merge. Every residue is correct, including all idle slots. Evenness preserves the permutation of each pair of strands. The same cap matchings then give the same number of components and directions at retained ports. Every magnitude lies between $4$ and $6P$, including at $P=2$. There are at most $b$ boxes in each row. Hence the crossing count is bounded by $6Pb(4(L+b)-1)$, strictly below the required budget. The check also recovers the pinned exact count by adding $8P+(1-2P)e$ per mirrored pair and $4Pb(2b-1)$ in the center. Signed indices, port locations, cap data, orientation and the preferred slope can all be printed by simple loops over these rows and literal crossings, with counters of logarithmic bit length. This is polynomial in literal plat length and numerical $P$. There is no search or dependence on marks.

## Independent bridge certificate

Put $q=2P+1$ and take colors in $`\mathbb Z/q`$. The reflections $`z\mapsto 2x-z`$ are distinct since $q$ is odd. The crossing sends $(x,y)$ to $(y,2y-x)$ and each integer power $a$ adds $a(y-x)$ to both. The two exponents of a mirrored pair sum to $qe$. Reversing row order and commuting disjoint crossings therefore undoes the prefix if the center fixes the arriving tuple. Each unmerged center layer acts as positive single crossings since $`-2P\equiv1\pmod q`$.

To check the center, let $h=2b$ and use coordinates $`s_i=\sum_{j=1}^i(-1)^{j-1}x_j`$ for $`0\le i\le h`$. Equal cap colors give $`s_0=s_h=0`$. A positive crossing at $i$ changes only the internal coordinate $`s_i`$, by the rule

```math
s_i\longleftarrow s_i+s_{i-1}-s_{i+1}.
```

This follows by substituting $y$ for $x$ in the prefix ending at $i$. The total stays zero. The same conservation holds for inverse crossings, so the incoming boundary condition holds regardless of the prefix.

A half consists of $h$ successive layers updating alternate parities. Encode the values at sites updated first at time $0$, the other sites at time $1$. Update at time $2$ the first parity, at time $3$ the other, and continue. With both initial time slices set to the given vector, use zero endpoints and the reversible recurrence

```math
U_i(t+1)=U_i(t-1)+U_{i-1}(t)-U_{i+1}(t).
```

One can extend to all integer times by solving for the $t-1$ term. Each actual update reads exactly the neighbors of the preceding layer. The other parity of space-time entries does not enter those updates.

For $`0\le i\lt h`$ put $`V_i(t)=U_{i+1}(t)-U_i(t-1)`$ and $`Z_i(t)=U_i(t)+U_{i+1}(t-1)`$. Substitution gives $`V_i(t+1)=-V_{i+1}(t)`$ and $`Z_{i+1}(t+1)=Z_i(t)`$ for $`i+1\lt h`$. At the right endpoint $`V_{h-1}(t+1)=-Z_{h-1}(t)`$. Following the two identities to that endpoint and back yields

```math
V_i(t+h)=(-1)^{h-i}Z_{h-1-i}(t).
```

Starting at $`U_0=U_h=0`$ and expanding the differences inductively in $i$ gives

```math
U_i(t+h)=(-1)^{h-i+1}U_{h-i}(t).
```

Since $h$ is even, reversal preserves index parity. At the end of $h$ layers the first parity reads time $h$ and the second $h+1$. Both therefore implement this same signed reversal, whichever parity started. Repeating with the opposite starting parity restores every partial sum, hence every color. This proves the required identity on total-zero tuples without assuming primality or a braid reversal formula.

The bottom tuple now equals the top. There are $`q^b`$ distinct based reflection maps, one per independent top cap assignment. For any $j$-bridge position the $j$ meridians of one trivial tangle generate the knot group. The other handlebody is generated from its punctured boundary, so gluing adds only relations. Every meridian still maps to a reflection, giving at most $`q^j`$ maps. Thus $`j\ge b`$. A horizontal sphere in the printed plat gives the matching upper bound, since adjoining a braid to a trivial tangle changes its boundary parametrization.

## Geometric hypotheses and the indexing issue

1. **Exact distance.** [Johnson–Moriah, AGT 16 (2016), Theorem 1.2](https://msp.org/agt/2016/16-6/agt-v16-n6-p08-p.pdf#page=2) uses width $b$, actual bridge number at least three, and absolute half-twist counts at least three. All hold. Their introduction and [§3, pp. 3365–3366](https://msp.org/agt/2016/16-6/agt-v16-n6-p08-p.pdf#page=5) give $n-1$ physical rows for parameter $n$. Here $n=4(L+b)$ is even, so both cap matchings are adjacent. Reversing the vertical reading order preserves row types. No sign alternation is required. The distance is $`\lceil n/(2(b-2))\rceil`$, strictly greater than two since $`L+b\gt b-2`$. The stronger sufficient threshold for uniqueness is unnecessary.

   **Coordinate check.** The numerical tube centers in §3 are displaced by one strand relative to their cap coordinates. Literally taking the left indices there as $2j$ in the full rows would use point $2b+1$. I use the standard plat of their Figures 1–3. A full disjoint adjacent row on positions $`1,\ldots,2b`$ must start at $1$, and the staggered row then starts at $2$. This is explicit in [Lazarovich–Moriah–Pinsky, §2, pp. 2–3](https://arxiv.org/pdf/2111.14231v1#page=2) and [Lazarovich–Moriah–Pinsky–Purcell, Definition 2.1 and Remark 2.2](https://arxiv.org/pdf/2508.07303v1#page=3). Those papers count physical rows. Here even replacing $n$ by $n-1$ inside the ceiling would give the same value since $n$ and the denominator are both even. The displayed result uses the original $n$.

2. **Exterior.** Johnson–Moriah Definitions 2.1–2.2 use the curve graph of the punctured bridge sphere with disjointness edges and ordinary compressing disks. These are precisely the sets for $`d_T`$ in [Jang, Pacific J. Math. 267 (2014), §2, pp. 123–124](https://msp.org/pjm/2014/267-1/pjm-v267-n1-p04-s.pdf#page=4). There are at least eight punctures. Her Corollary 1.5 applies to the minimal sphere just proved and gives hyperbolicity of the knot itself. Independently, [Lazarovich–Moriah–Pinsky, v1, Theorem 1.1](https://arxiv.org/pdf/2111.14231v1#page=1) also states hyperbolicity for this many twist regions and this twist bound. The latter comparison is optional.

3. **Actual filling.** The compact orientable exterior now has one torus boundary and complete finite-volume hyperbolic interior. The exceptional meridian $(1,0)$ fills to $`S^3`$. In the meridian and zero-linking longitude basis its absolute determinant with $(1,15)$ is $15$. [Lackenby–Meyerhoff, Theorem 1.2](https://arxiv.org/pdf/0808.1176v1#page=1), [published in Invent. Math. 191 (2013)](https://doi.org/10.1007/s00222-012-0395-2), bound this number by eight for two exceptional slopes. Thus the specified closed filling is hyperbolic. In integral homology the longitude vanishes and the attached meridian kills the generator. Poincaré duality and universal coefficients give the remaining homology of $`S^3`$. A slope taken relative to the blackboard framing would not justify the homology calculation.

## What passes to marked actions?

Under the stated bijection, equality of the based peripheral evaluations gives equality of the relator $`\mu\lambda^{15}`$, so both directions restrict to filled actions. A solid torus adds no free choice since a complementary slope generates its group. Restriction keeps equivariance, the image subgroup and thus transitivity.

For a literal Wirtinger word with standard front basings, choose a regular port for each arc generator. An old arc either meets a cap or is incident to an old crossing and has a representative immediately outside that letter's slot. A cap can be read at its adjacent port, inverting when the geometric orientation reverses. At the stabilized end use the old level above the detour. The port correspondence thus sends each generator to one output arc letter with the required sign. Substitute throughout, including explicit conjugating paths for other basings. This is linear in the number of word letters apart from index costs after a polynomial diagram scan. The same correspondence works simultaneously on the full list and does not affect the diagram. No expansion of recursively conjugated top words is needed. Equality of filled action counts alone would leave this implication open.

## Replay and scope

[Reflection.lean](Reflection.lean) verifies the two traveling identities, endpoint reflection and the composition across the center seam for any additive commutative group. Both `Wave.reflect` and `center` report only `propext` and `Quot.sound`. The interpretation by prefix sums, extension to integer times, identification of the two layer schedules, group count and topology are outside Lean.

[replay.py](replay.py) independently expands signed powers one crossing at a time for $P=2,4,12$, including composite auxiliary moduli $9,25$. Both placements pass all $1{,}248$ cases combined, up to $94{,}691$ crossings. These include the empty single pair, long runs of one parity, rightmost indices, negative letters and widths through twelve. The script checks signs along the knot, boundary permutations, exact cost and the independent top color basis. For four small examples at $P=12$ it also checks stabilization by restriction and reads every slot forward and backward on $`S_3`$ exterior maps, including six noncommuting maps for the three-crossing two-pair example. An idle prefix box at $P=2$ changes the pair $((12),(23))$ under eight crossings. Evenness alone cannot replace the port hypothesis. These tests do not certify any peripheral period.

Run from the repository root with Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/check-filling
python3 -B "$d/replay.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Reflection.lean")
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

## Comparison and next decision

The coloring lower bound is classical. See [Clark et al., §7, Bridge index](https://arxiv.org/pdf/1312.3307v2#page=14) and their reference to Przytycki. [Samperton, v4, Propositions 8 and 10](https://arxiv.org/pdf/2201.00857v4#page=8) uses periodic padding for a ribbon invariant with a larger height threshold. The [archived HD-PLAT construction](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/high-distance-cover-transfer.md#L5-L25) makes each box separately invisible to an auxiliary prime and studies the double branched cover. Here the auxiliary coloring is restored only after the whole word, giving a bound linear in numerical $P$ while leaving a separate hypothesis for the target actions.

The 29 December 2026 comparison used program search for “exceptional slopes”, local vector and lexical search for “highly twisted plat”, academic search under that name, and public checks for corrections and later formulations. I traced the preprint and journal identifiers for Johnson–Moriah, Samperton and Lackenby–Meyerhoff and the journal DOI for Jang. OpenAlex returned 19, 5, 63 and 6 citing records respectively. The academic snapshot used arXiv 316 with updates through 29 December, July Crossref and November 10 S2AG CS. Outgoing reference coverage is partial and several Semantic Scholar updates were throttled. I found no correction changing the invoked bounds. Priority remains open.

**Next test.** Audit the peripheral premise independently for the proposed target period on mixed orientations with a nonabelian centralizer. This verdict covers no proposed value for that period and no later implementation.
