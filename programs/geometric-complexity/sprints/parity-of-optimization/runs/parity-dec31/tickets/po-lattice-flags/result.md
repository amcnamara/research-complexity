# How much does the first changing index cost?

**Decision for [signed](../../../../../../OBLIGATIONS.md) — the count is sharp, unrestricted size is open.** Fix $`n\ge2`$, $`D=n(n+1)/2`$, $`N=2^n`$. Use the [sprint](../../../../SPRINT.md) graph on the prices and zero. Pay for each physical addition and binary maximum once. Allow arbitrary depth, fan-out, repeated inputs and redesign. Require exact parity at all signed integral prices including ties, with no charge for describing the lattice summand $Q$ in $`C_n+2Q`$ and no bound on its complexity. There is no error allowance or randomness.

At a generic center exposing a positive-dimensional target face, look at all sufficiently near refinements. Mark the earliest physical maximum attaining at least two slope residues, including **every** earlier gate in the test whether or not the output reaches it at that price. Count different marks over all centers. Fix one topological order before testing the centers.

| Quantifiers | Result |
|---|---|
| Every valid graph, every order | [One nested flag](flags.md) uses $D$ distinct marks with independent differences modulo two. Each level above an edge has an odd internal wall already at its mark. |
| One flag specified first | [One comparison](patches.md#a-flag-chosen-in-advance) can remain first all the way to the edge. Any interval pattern of equality between marks is possible by padding. |
| All generic centers at once | [Exactly one mark per dimension](reuse.md) suffices after polynomial relative overhead on any supplied valid graph. This works in every order, preserving the sole odd terminal on generic true edges. |
| One relative patch per triangle | [Absolute polynomial cost](patches.md) suffices for one shared first maximum with all predecessors quiet and no odd gate on any generic true edge of this prefix. A second patch on the same triangle can be missed. |

The minimum number of distinct marks is therefore exactly $D$. This concerns a graph modified at polynomial cost in its supplied size, which could be very large. The graph need not be a size minimizer. In particular, the theorem provides no polynomial bound in $n$ for a valid output.

## The failed compatibility step

A surviving first change has the same two residues at both levels. This necessary condition does not force survival. At a triangle a single segment in direction $`a+b-2c`$ changes inside two winners and disappears on all three sides, even though its reduction is the color of the $`ab`$ side. In the full-cone result the same gate does this simultaneously on every triangle, with at least $`\binom N3`$ different odd internal lines. To see the two winners in the latter case, the dominant row has three nonzero coefficients summing to zero on the triangle labels. For each side choose a bounded probe from the proof that annihilates its direction but detects the row. Orient it to lower the remaining word. The sign of the dominant row on this probe is opposite the coefficient of that word. The smaller guard term cannot reverse it, by the chosen bound on its slopes. Thus the three true side rays have both signs. In each of the two intervening winner sectors with opposite boundary signs a generic path must cross an odd wall at the same first gate. One cannot charge that gate independently at different centers.

The [rank guard](guards.md) measures the dimension of the whole exposed diagram by the reference rows of its tied comparisons. At tight rank it distinguishes the ties from the strict comparisons with a margin. Two shifted readings of the supplied diagram can then place an otherwise dispensable first change while keeping every physical predecessor monochromatic. Balancing common even translations forces the order of the blocks by ancestry. This explains why the full-cone claim controls more than a collection of separately chosen terminal pairs.

## An unrestricted inequality that would suffice

Let $G$ be a **minimum-size** valid graph, with $`s=S(n)`$. For a fixed order, choose one generic center independently on every word triangle and assign the triangle to the first maximum there. The graph itself must stay fixed. Let $`b(G)`$ be the smallest possible peak number of triangles assigned to one gate, over these choices and the order. The sets of possible marks are finite.

An unproved sufficient bound, for one absolute $`c\ge1`$ at all large lengths and every such minimum, is

```math
 b(G)\ \le\ 2^{(1+\log_2(s+2))^c}.
```

Indeed $`\binom N3\le s\,b(G)`$ by the physical count, giving $`\log_2(s+2)=\Omega(n^{1/c})`$. This would exclude every polynomial. A finite adverse witness for a proposed capacity $b$ is a certified minimum graph in which **for each order** some family of triangles has fewer than its cardinality divided by $b$ possible first gates in total, even allowing every generic patch. The family may depend on the order. This is a direct counting contradiction. A fixed length tests one instance. For an asymptotic refutation one needs violations beyond every proposed constant and threshold.

In the unrestricted class without minimality, [the relative control](reuse.md) forces peak $`\binom N3`$ in every order. A size-dependent upper bound of the displayed form for those padded graphs would already imply the desired size theorem on the starting graphs. Thus the control defeats counting distinct marks alone. It does not disprove such an inequality as a function of size. A reopening needs a cost for the shared work making the marks possible or a genuine restriction proved for size minima. No consequence for arbitrary real affine lifts follows.

## Controls

* **Invisible terms.** The brief's ternary expression has support $`2\max(0,w_i)`$. If its first binary comparison is $`\max(0,w_i)`$, this wire changes at $`w_i=0`$. If it compares zero with $`2w_i`$ first and then takes the maximum with $`w_i`$, both exposed output vertices are even at both maxima. The same final support permits different marks. Deleting a term inside the exposed segment gives no accounting for earlier wires.
* **One varying comparison.** At $`w_1=\sum_{j\ge2}\max(0,w_j)`$ with the other prices nonzero, all preceding hinges are strict. The final segment has $`2^{D-1}`$ possible residues. The [published control](../po-edge/controls.md) at `58e79607de3566a74d20a3c89838a24322654a5c` checks which are actual correlation walls. The triangle examples enforce the location and earlier-gate conditions together.
* **Matching.** Two independent alternating squares of a bipartite matching give four vertices with equal diagonal sums. Completeness and distinct pair differences fail. The proof forcing internal changes uses both, and the facet chain uses the correlation coordinates. The external [Kolman, Koreček and Tiwary preprint, v1, 13 December 2026, Corollary 1.3](https://arxiv.org/pdf/2612.21167v1#page=4) gives polynomial signed cost on the matching control. With the reviewed pair conversion this gives polynomial parity cost there. The [Hertrich and Stargalla preprint, v2, 19 October 2026, Theorem 1.1](https://arxiv.org/pdf/2607.11540v2#page=3) concerns exact positive computation. Neither premise is needed for the first-index results.

## Proof, verification and attribution

The first-index question extends [the volume quotient](../po-lattice/propagation.md) at `70b9362cc6b03793df1bca4908053e0dfcc3fa8d`. The [local rank control](../../reports/local-rank.md) at `f20e268ed2e98ddc95ea437661feca568985152f` gave a simultaneous direction count even under inexpensive full local rank. The [SUM forest](../po-sum/profiles.md) and [GLUE support test](../po-glue/triangles.md) are used at `b46df4ee0da53fe7b8cdae180bb7cb3a48c289c5`. The earlier signed extrapolation, reviewed terminal theorem, selector factors and opening review are pinned in the proofs. The previous reviews do not cover this ticket.

* The four notes give exact replay commands. The checks include all allowed-pair patterns through five bits, $7200$ nonzero rank fixtures, two simplex diagrams with all $60$ ordered flags apiece, $2048$ chart prescriptions and a failed chart patch on eleven bits. They are finite tests.
* [Flags](Flags.lean), [rows](Rows.lean), [mask algebra](Masks.lean) and [patches](Patches.lean) formalize the indicated steps. [Prefix](Prefix.lean) proves monochromaticity by induction over physical slots given the local wire rules, the least-index conclusion given opposite selections and distinguished input residues, and the finite capacity count given a load bound. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked all five files. The $21$ named axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The geometric embeddings, simultaneous price margins, hypotheses of the slot induction, bit accounting and graph transformations are written arguments. No formalization of the full theorem or independent confirmation is claimed.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-lattice-flags
for f in facets guards masks patches; do python3 -B "$d/$f.py"; done
for f in Flags Rows Masks Patches Prefix; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
node graph/github_math.cjs "$d"/*.md
```

### Search limits

The neighborhood facet uses [Padberg's 1989 clique inequality](https://doi.org/10.1007/BF01589101) in the form given by [Letchford, 2022, (4.10)](https://leeds-faculty.colorado.edu/glover/532-en_maevex_6020_panopto_datasheet_0.pdf#page=112). The original article's numbering was not checked. For comparison [Masden, v1, 2022, Theorem 14 and Lemma 16](https://arxiv.org/pdf/2207.07696v1#page=4) distinguishes coding cells by signs from reading codimension by counting zeros under genericity and supertransversality. Here even repeated and identical ties are allowed. We use ranks of frozen rows. [Zhang, Naitzat and Lim, ICML 2018, Proposition 5.1 and Theorem 5.2](https://proceedings.mlr.press/v80/zhang18i/zhang18i.pdf#page=6) give background on paired tropical expressions. The prefix requires the physical residues of the two slots separately.

On 31 December 2026 I searched published program evidence and the semantic index for first comparisons, repeated ties, prefix cones, guards and small-gap rank. The legacy local shard warned of staleness. I checked the original published paths above. [Academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) checks included Boolean quadric polytope terminology, references and citing records by DOI for the older papers, and both arXiv and publication identifiers where located for the network comparisons. The CS subset was dated November 10 with citing year at least 2020. The arXiv snapshot was release 316 with updates through December 29, Crossref links through July and selected OpenAlex records cached December 30. Deza, Laurent and Poljak had no local links, several sources lacked outgoing matches, and the December preprint postdates the CS subset. I did not reconcile all other editions, including [Masden's journal version](https://doi.org/10.1137/24M1646996). **Priority remains open.**
