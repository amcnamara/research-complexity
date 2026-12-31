# A bound per physical sum with the outside terms retained

**SUM · signed obligation · author result.** The decomposition exists. At a common price with $L$ distinct winning words, any selection of one generic refinement per word forces a large matching of residue pairs at **one physical input of one addition** when the graph is small. Each pair records that input and the rest of the output. There is no unconditional upper bound proved here on this matching that would exclude polynomial size.

## The estimate

Use one valid [sprint DAG](../../../../SPRINT.md), fixed before prices, with $s$ binary gates in total and $a$ additions. The only leaves are coordinates and zero. Work over $`\mathbb F_2^D`$ on slopes, while evaluating prices and comparing values at full precision. Fix the base price $w$. Select any $L$ distinct maximizing words and for each word $x$ one arbitrarily close generic refinement at which it uniquely wins. Use that same refinement throughout the graph for $x$. Follow a winning child at each maximum and both slots at each sum, fixing any derivation ties consistently. By [the exposure argument](crossing.md#three-observations-at-a-price), the resulting output vertex has residue $`p(x)`$. All selected terms and all substitutions below tie at the original $w$.

At an input slot $e$ of a reached addition, mark one occurrence of that slot in the selected expansion. If that input has slope residue $u$, record the edge

```math
(u,\,p(x)+u)
```

in a bipartite graph for $e$. The right endpoint is the residue of all remaining contributions, including the sibling, all contributions along the chosen path and **every other occurrence** of the marked wire. Repetition does not give several charges. Every occurrence at that slot in this derivation gives the same pair, since the input has a unique optimal slope. Different words cannot give the exact same pair. The sets on the two sides may overlap as residue sets and a residue may be reused many times.

Let $`m_e`$ be the matching number, the largest number of these edges with distinct left endpoints and distinct right endpoints. Put $`m=\max(\{1\}\cup\{m_e\})`$. Then

```math
L\le s+1+a m^2+\binom{1+2am}{2} \le (s+1)(2s+1)m^2. \qquad (1)
```

At zero take all $`L=2^n`$ words. If the resulting lower bound on $m$ exceeds one, some **single** physical input slot has at least $`2^{n/2}/\sqrt{(s+1)(2s+1)}`$ disjoint pairs. Each unordered pair in this matching has at least one crossed substitution with a nonword residue, by [the distinct-pair test](crossing.md#what-remains-true-in-smaller-faces). Both substitutions are formal maximizing terms in their respective contexts. Neither physical consistency of mixed choices nor output extremality was assumed. This counts failed substitutions by their sources, not distinct hidden slopes.

## Covering the chosen words

For each input slot $e$ of each sum choose any sets of left and right endpoints that together cover its recorded edges. Write $`A_g,B_g`$ for the left-endpoint sets of the two slots at gate $g$. Pool all right-endpoint sets into $H$ and include zero. Let $U$ be the set of leaf residues in the output subgraph. Define

```math
T=U\ \cup\ \bigcup_{g\text{ an addition}}(A_g+B_g).
```

**Cut.** Every selected word label belongs to $`T+H`$. Start at the root with outside residue zero. Maintain the condition that the outside of the current occurrence belongs to $H$. A maximum passes to its chosen input with the outside unchanged. At a sum, if either slot has outside in $H$, descend there. Its outside includes the other input. If neither does, their input residues must lie in $`A_g,B_g`$, respectively. Stop and use this sum with its current outside. If descent ends at a leaf, use $U$. The graph is acyclic, so this ends. Choosing one such stop per word gives at most $`a+1`$ pieces, the physical additions and a single leaf piece. The unfolding only justifies the descent. All copies of a physical gate use the same endpoint sets.

**Count.** Suppose a set of labels with unique nonzero unordered pair sums is contained in $`I+J`$ in characteristic two. Fix one representation per label and group by its first summand. Keep one representative per nonempty group. Each additional label uses the unordered pair of its second summand and its representative's second summand. They are different. Their sum equals the sum of those two labels, so the pair cannot be used again in another group or for a different additional label. The count is at most $`|I|+\binom{|J|}{2}`$. In particular each sum piece has size at most

```math
\min\left\{ |A_g|\,|B_g|+\binom{|H|}{2},\ |A_g|\,|H|+\binom{|B_g|}{2},\ |B_g|\,|H|+\binom{|A_g|}{2} \right\}.
```

Counting **once** with $`I=T,J=H`$ instead bounds the total by

```math
L\le |U|+\sum_g |A_g|\,|B_g|+\binom{|H|}{2}. \qquad (2)
```

No distinctness of the contributing terms or of the outside residues across pieces is needed. The [matching control](crossing.md#other-controls-and-verification) shows exactly why the count cannot be applied there.

For (1) take both endpoint sets of a maximal matching at each slot. Every recorded edge meets one of these endpoints, since otherwise the matching could be enlarged. Each set has size at most $m$. Thus $`|H|\le1+2am`$. The connected subgraph feeding the output has at most $`s+1`$ different leaves, by counting the two incoming slots of each gate against the edges needed for connectivity. This proves the first inequality. For the second use $`a\le s`$ and $`m\ge1`$.

**What varies in a matching.** Write a sum's actual three residues as $`u,v,c`$ for left, right and outside the whole sum. A left-slot edge is $`(u,v+c)`$. Among $k$ disjoint such edges with at most $t$ different $c$ values, some fixed $c$ gives at least $`k/t`$ pairs with both $u$ and $v$ distinct. For that group the residue calculation uses one outside value, but its actual slopes and paths can still vary. Requiring the very same outside derivation would need a separate bound on their number. The [two-bit example](crossing.md#two-failures-at-the-same-proper-face) and the following test already work with fixed consumers.

## A single terminal sum can hide all off-diagonal terms

This is an adverse test on an arbitrary **given** valid circuit, with its entire cost retained. Take $`n=k+1`$. Use one anchor bit and $k$ payload bits. At price $w$ paying one for the anchor and zero elsewhere, the $`2^k`$ incident words are $`(1,x)`$. Put $`A=\sum_{i=1}^k[0,e_i]`$ on the payload singles. Compare the two actual inputs of the terminal sum in

```math
A+(P+3A)=P+4A,
```

where $P$ is the original output polytope. This is even padding with $`O(k)`$ additional gates. One may take independent segment gates in the two branches, using $`[0,3e_i]`$ in the second. Only price leaves need be shared between these added parts. The terminal outside is identically zero.

Perturb the payload singles by a common small magnitude with signs prescribed by $x$, then take a sufficiently small generic refinement. The anchor and payload are forced by the signs with a positive gap. This chooses the corner $`r_x`$ of $A$ whose payload singles are $x$. The two input residues are $`r_x`$ and $`p(1,x)+r_x`$. Projecting onto payload singles and anchor-payload products gives $`(x,0)`$ and $`(0,x)`$. The anchor in the sum remains one. Thus the two lists are injective and the direct-input matching has size $`2^k`$. For distinct $x,y$ the crossed projections $`(x,y)`$ and $`(y,x)`$ contradict the required anchor products. Both crosses are hidden.

More explicitly, for the actual old slope $`z_y`$, one cross is $`z_y+r_x+3r_y`$. It is a strict convex combination of $`z_y+4r_x`$ and $`z_y+4r_y`$ with weights $`1/4,3/4`$. Both points belong to the same output face at $w$. The other context gives the opposite cross. Distinct derivations, accidental ties and additional old representatives have no effect on this certificate.

This defeats a bound derived just from the terminal addition, its consumers, the distinct-pair condition or the cost of the added padding. It does not make the original $P$ cheap. It uses specified refinements. Indeed the payload singles can instead all be made negative, with larger positive anchor products for the selected payload bits. With the anchor fixed this can expose every incident word while using just the zero corner of $A$. Thus the example does **not** defeat an existential choice of representatives for a small graph.

## Unrestricted gap and falsification test

A sufficient missing implication is that every valid graph of size $s$ at zero admits one simultaneous selection for all words with

```math
m\le 2^{(\log_2(s+2))^{O(1)}}.
```

By (1) this would bound $n$ by a fixed power of $`\log_2(s+2)`$ and give the requested stretched exponential. Conversely such a lower bound at all large lengths would already give an estimate of this form from $`m\le2^n`$. Thus (1) localizes the burden to a physical sum, with no claim that this burden is easier. To falsify the implication itself one needs a family violating every proposed exponent even after minimizing over selections. One favorable selection is insufficient to establish a universal failure. To falsify a proposed **local proof** of it, test the terminal sum above and the linear padding in [the joint record test](profiles.md#turning-the-obstruction-into-one-at-physical-sums). The latter defeats simultaneous pairwise compatibility for every selection, but a large number of conflicts can be concentrated on very few endpoint values. Neither test pays for the original graph by counting incompatible prices. Any normalization used to exclude them needs a cost bound under full sharing.

## Verification and origin

[Pieces.lean](Pieces.lean) checks `Trace.cut` with a fixed physical name at each sum, arbitrary repeated occurrences, the coverage hypotheses at both slots and an inherited outside value. It also checks `count`, the cardinal inequality in doubled form with an injection reserving the diagonal positions. This assumes injective labels, the distinct-pair property and exponent two. The [joint record proof](Profiles.lean) checks unordered recovery from the correlation coordinates. The passage from the circuit to a covered trace, maximal matching argument, connectedness estimate, application to the sets and padding are hand proofs. The [projection replay](profiles.py) at five payload bits checks 32 disjoint pairs and 992 forbidden ordered crosses. Replay from the checkout root.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum
python3 -B "$d/profiles.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Pieces.lean"
)
```

Both declarations print only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0. The checks are author verification. Independent review and priority remain open.

[Jukna's inside-set argument, Theorems A and B and Lemma 10 in ECCC TR16-123](https://eccc.weizmann.ac.il/report/2016/123/download/) and [Claim 1 in the companion note](https://web.vu.lt/mif/s.jukna/tropical/sidon-inside.html) are the closest comparison. Theorem B assumes small projections on one side of every allowed ambient rectangle. Here the cover uses only the selected incidences at physical sum slots. A matching of size two can cover two arbitrarily large opposite stars, with both projections large. The price of pooling the outside list appears explicitly in (2). Only the final visible labels obey the characteristic-two pair condition.
