# Replay and scope of the two-input test

## What has been verified

The [joint result](result.md) is an author deduction. Only the earlier terminal statement has the [independent wall review](../po-check-wall/review.md) at `56ca805054e5d2316c346e0f40436257aa7b86bd`. That review does not certify the present extension. The general geometry, gate accounting, rank estimates and costs are hand arguments, with exact finite tests and partial Lean coverage below. The estimates concern one supplied graph and all signed prices with zero error and no randomness. There is no algorithmic claim.

Run from the repository root with assertions enabled. The scripts use the Python standard library. The replay of the published controls uses a pinned source. The transport replay checks the digest of its imported integer jet arithmetic from that same revision.

```sh
set -e
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31
d=$r/tickets/po-edge-slots
git show "36f62235494ea83b670c2282df818456ce933f81:$r/tickets/po-edge/controls.py" | python3 -B -
for p in triangle transport account margin
do
    python3 -B "$d/$p.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
(
    cd lean
    "$HOME/.elan/bin/lean" --version
    for p in Sector Transport Accounting Margin
    do
        "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$p.lean"
    done
)
```

* [Earlier controls](../po-edge/controls.md) check the comparison $`\max(w_1,\sum_{i=2}^D\max(0,w_i))`$ through $`n=8`$, single-cycle matching prices through order seven and invisible offsets at sixteen odd gaps. The counts are $`2^{n-1}`$ attained word pairs and $`(m-1)!`$ cycle witnesses in the two controls. Neither forces the two physical input wires to change on a whole cone. Doubling a comparison after it switches can even violate the premise about earlier wires.
* [triangle.py](triangle.py) uses all differences of the five chart forms, including losing comparisons. It checks three true rays, the internal swap, a direct change of a nonzero sum, the common even shift, disjointness of the three matching indicators and 343 integral lifts. The all-price identity is algebraic. The complete graph on four vertices tests the three-sector inference only.
* [transport.py](transport.py) fixes this chart, takes the coefficient bound $`B_0=16`$ for formal coordinates of magnitude at most three, and checks both signs and both dilations. For the sixteen original rays of the arrangement of form differences, each inverse ray proposed by a one-sided slope is checked by exact substitution. This gives 64 distinct inverse rays. The code checks the rank gate against frozen minors, the physical cross sums and positive and negative entries, both coordinate jumps, and full-cell samples in the sectors between successive rays. It finds six tests, two root labels, and the triples of ranks (old, on agreement, all) $`(1,2,3),(2,4,6),(2,4,5)`$. All six changing slots go between equality and strict loss. The guard has additional even subdivisions. Completeness of the list of possible **odd** changes relies on the hand proof of (1) and invertibility.
* [account.py](account.py) tests all 64 orientations on four labels and 32,768 on six, recording the number of different winning sides at each label. This is a lower bound for the local two-bit rank. The minimum totals are six and ten. It tests all rank-two restrictions and subsets of test and other rows in four physical columns, with two or three designated columns. The 5,376 cases for two give exact rank deletion. Both possible excess dimensions occur among 84,672 cases for three. These abstract binary masks need not be realizable.
* [margin.py](margin.py) checks a different quantitative issue at the published scale for the planar chart with eight additions and four maxima. Both signs at the largest trial preserve each of the 4,128 strict winners in the box of radius 32, so all smaller displacements preserve them too.

**Formal boundary.** Pinned Lean 4.19.0 with `Std` checks twenty declarations with `#print axioms`. [Sector.lean](Sector.lean) covers the three flips, binary totals outside a two-element span and the one-column contradiction. [Transport.lean](Transport.lean) checks coordinate arithmetic for the two dilations, physical cross sums and the closing slots, an order inequality after clearing denominators, isolation given the terminal and separation conditions, and block uniqueness. [Accounting.lean](Accounting.lean) covers the orientation exception and invertibility in two columns. [Margin.lean](Margin.lean) covers the cleared score bound and strict integer gap. The reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. None of these files formalizes the normal fan, the graph conversion, the full real homeomorphism argument or the unrestricted complexity question.

## Attribution and comparisons

* The graph, cost and guard come from [the preceding EDGE proof](../po-edge/result.md) and [radius](../po-edge/radius.md) at `36f62235494ea83b670c2282df818456ce933f81`. That proof credits the earlier [WALL concentration argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/surviving-jumps/concentration.md) at `c691460ccd4b460f8770211cf61912e67aab2ca0` and the [pair identities](../../../../TRANSFER.md#1-the-two-algorithmic-implications). This audit concerns its **existing** consecutive dilations, including the parity of each physical input and the inverse images of every old row.
* [GLUE](../po-glue/loops.md) at `40d12e06629791bd3d170fb2f43b9eeea364ee46` supplies triangle exposure, the intrinsic support of lines and the diagonal segment example. The ordered slot requirement, the path calculation and the three-matching grouping are the present tests. [LATTICE](../po-lattice/propagation.md) at `12d5245c2635903313df457c080db142713644ef` and [the local rank control](../../reports/local-rank.md) at `f20e268ed2e98ddc95ea437661feca568985152f` supply the physical row viewpoint and the existing $D$ bound under terminality.
* Compare [the rank guards](../po-lattice-flags/guards.md) at `27e4510bb42a88f23d6bf958002dea910a8193d0`, [reuse by face dimension](../po-lattice-flags/reuse.md) at `8b70bbb2980ca954f2520d6d4011de8acc33c1df` and [the triangle patch control](../po-lattice-flags/patches.md) at `70391010d014f30ea06d1662f69f43540de18b50`. They concern first changes at face centers or selected patches. [The slice control](../../reports/boundary.md) at `285725ed56b0e401d6d5f87d0e5d1df6a5d836fa` matches specified block differences with zero net parity contribution. The present test follows both actual final slots and all earlier maximum columns at every generic change of either slot. It pays polynomial overhead in the supplied size.
* [Behrmann et al., ICML 2019, Theorem 1](https://proceedings.mlr.press/v97/behrmann19a/behrmann19a.pdf#page=2) give invertibility for residual blocks with a strict Lipschitz bound. Here a one-direction estimate suffices because the displacement preserves each line. The bound for the selected widths, integral parity and exact transport of physical rows require separate arguments. [Zhang, Naitzat and Lim, ICML 2018, Proposition 5.1 and Theorem 5.2](https://proceedings.mlr.press/v80/zhang18i/zhang18i.pdf#page=6) describe integral-weight layers by tropical rational functions. Such a difference alone leaves the parity of the two physical parts unspecified. [Masden, v1, Lemma 16](https://arxiv.org/pdf/2207.07696v1#page=4) assumes genericity and supertransversality for a codimension count. The present proof permits repeated comparisons and open ties and only takes generic prices relative to actual facets.

## Priority remains open

The comparison on 31 December 2026 used published program evidence, indexed history, semantic paper search, the offline academic graph and public primary texts. Queries included concentration of wall changes, hidden rank, joint slot residues, tropical circuits, activation hyperplanes and invertible residual maps. The legacy history index reported staleness. The academic snapshots reported arXiv 316 updated through 29 December 2026, S2AG CS through 10 November 2026 and Crossref to arXiv through July 2026 with selected dated updates.

Reference and citation samples included arXiv `1811.00995` and `1805.07091` with their arXiv DOIs, and `2207.07696` with journal DOI `10.1137/24M1646996`. The first two had incoming records but no outgoing matches in the local CS or Crossref lists. The last journal identifier had incoming OpenAlex data without a resolved CS corpus identifier. The PMLR papers and Masden preprint were checked directly. Editions and citation neighborhoods are incomplete. These comparisons establish no priority claim.
