# Verification, dependencies and literature comparison

## Replay

Use the repository root and the pinned Lean 4.19.0 toolchain.

```sh
set -e
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-mixed
python3 -B "$d/audit.py"
for f in "$d/Mixed.lean" "$d/Budget.lean" "$d/../lb-residual-dags/Stages.lean" \
    "$d/../lb-residual-one/Charge.lean" "$d/../lb-residual/Cuts.lean" \
    "$d/../lb-residual-threshold/Groups.lean"
do
  (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$f")
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

The four earlier Lean files replayed and matched the pinned bytes of [the graph stages](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/Stages.lean), [the tree score](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/Charge.lean), [the two cuts](https://github.com/amcnamara/research-complexity/blob/d96f4ed54dbc6db10fd09581d10872f16844850f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/Cuts.lean) and [the clique placement](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/Groups.lean).

## Formal boundary

[Mixed.lean](Mixed.lean) checks five implications.

* `combine` proves the marked score inequality at a majority from its three child invariants. Each marked bit implies its upper bit. Hence at a passing majority any marked child belongs to a passing pair, as required by the definition in [the high-leaf argument](high.md). The list counts each selected source once in the application. There the leaf inequality follows from the unique designation and a simultaneous losing installation.
* `carry` proves preservation of actual truth when there is no mark, given the analogous child implications. It assumes the upper bits dominate the actual truth on the positive probe. The row bounds and the high readouts supply the premises.
* `pins` and `tags` check the hitting count and incompatible selector tags for [the triangle](triangle.md). `propagate` carries a strict score increase through a passing pair in [the local test](local.md).

[Budget.lean](Budget.lean) checks `charge` and `bound` for the recursion of [the joint argument](joint.md#counting-physical-positions). It takes the leaf bounds and emptiness of the isolation list when the active score is zero as premises. For [the triple count](panels.md), `slots` uses the capacity inequality scaled by 32, `minority` checks the sparse threshold arithmetic, `designated` counts sources with two designations, and `lists` proves the singleton conclusion from exclusion of unequal cross pairs.

The Lean runs succeeded with warnings as errors. The declarations `pins`, `tags` and `lists` report no axioms. `carry` reports `propext`. `propagate`, `slots`, `minority` and `designated` report `propext` and `Quot.sound`. `combine`, `charge` and `bound` also report `Classical.choice`. The earlier checks use no other axioms. These are local formal checks. The circuit interpretation, selection of lists, analytic estimates, asymptotics, connections among the lemmas and the full theorems are hand arguments. Independent review is open.

## Finite counterchecks

[audit.py](audit.py) enumerates the seed at $`m=11`$, $`k=6`$, $`c=3`$. There are 539 distinct qualifying supports, 122 losing words and 55 maximal losing words.

* On the quadratic minimum support split into one and two positions, the projected tag answer equals its threshold on every slice. With zero through three winning selectors the maximum numbers of simultaneous requirements are respectively one, two, two and three. Each of the 732 single losing pins leaves a one-winner activation. Two positions are needed to hit all triples.
* Take six maximal tags, require three occurrences and use two maps given on zero-based indices by integer quotient and remainder on division by three. They separate every set of at most two addresses. Enumerating all $`7^6=117649`$ losing tag patterns gives 72 and 36 false passes for the individual maps and none for their conjunction. Untagged losers can be represented by zero here. With at most one active address every bucket loses, and with two active addresses all six words are tagged. Each of the 22 pin sets of size less than three still permits a one-winner activation. The small parameters test the two-address implication in [the address example](address.md). The growing family uses the different bounds on map size proved there.

These checks use no sampling. They test local implications without giving a large-length threshold or a small circuit for any completion.

## Points for independent review

1. In [the weighted estimate](sparse.md) the conditional distinctness error is uniform for one, two and three fixed draws. At fixed order each overlapping collision pattern costs a vanishing term. The error in transferring the row variances is summed using the bound on total weight. Separate per-row additive errors could be too large.
2. The reserve and the minimizing support are dependent. In both (4) and [the hit estimate (26)](holes.md) the concentration is over the original reserve for **all** pairs of points before limiting the set of discarded or extra points. The reserve probability multiplies the error in this calculation. Choosing the mask density using a lower bound which itself depends on that density would be circular.
3. The original clique and every auxiliary signal must persist under one deletion set. [The transfer argument](capacity.md) uses the set-pair count only on physical graph edges. The second label reduction and the outside-word estimate apply to every listed signal. The chosen support need not be a uniform polynomial image. The image bounds use the independent envelope and the pair estimate uses a new affine map.
4. In [the second charge](joint.md), the probability of any inactive score passing is taken before conditioning on a successful stage. Its proof uses clearing a bounded set for functions of moderate probability and the squared bound for rare tests. In (28) the pinning step precedes classification of the high leaves. It can alter classifications even in the other tree.
5. A prefilled leaf can require many positive signals on isolation while making no difference at the root. The [constant-score local test](local.md) needs exact seed computation on the full cube. An address test or a true upper estimate does not meet that premise.

## Scope relative to earlier work

* [Kardeş v1, §3, Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) supplies the fixed recursive family and budget. [Cavalar, Kumar and Rossman v2, Lemmas 2.10–2.18](https://arxiv.org/pdf/2012.03883v2#page=7) supply the seed and the closure and trimming method. The small-density estimates and the two different label widths used here are as in [the pinned graph proof](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/checks.md#prior-work-and-limits-of-the-search). That proof also details the use of [Friedgut's junta theorem in O'Donnell §9.6](https://arxiv.org/pdf/2105.10386v1#page=268) and [Margulis–Russo in §8.4](https://arxiv.org/pdf/2105.10386v1#page=225). Here the intermediate-density approximation is used again on tests of whole leaf thresholds.
* [Sheshadri v2, Lemma 18](https://arxiv.org/pdf/2608.07611v2#page=31) concerns packing with separate variable edges. [Nunley v1, §14](https://hexagonmath.org/pdf/2612.04373v1#page=23) discusses shared positive gates for edges. The problem here keeps the arbitrary shared graph and changes which bits feed the recursive seed words. The [earlier exception count](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/tree.md#two-quantities-for-unrestricted-encoders) and the [whole-word comparison](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/result.md#applying-the-graph-theorem) are the direct controls for this change.
* The separating maps in the address example use the familiar perfect hash property of [Naor, Schulman and Srinivasan, introduction](https://www.wisdom.weizmann.ac.il/`naor/PAPERS/splitters.pdf#page=2). The elementary existence proof suffices with nonuniform wiring. The application here is to the number of losing pins needed to force a tree answer. The candidate contributions are the adverse installations and the simultaneous one-direction comparisons for mixed tree inputs.

The search covered the program and public collections using mixed projections, Harnik–Raz seeds, threshold and negation limits, monotone circuits and robust sunflowers. Some public vector collections were stale. The academic graph had S2AG CS dated 10 November 2026 with field and year restrictions, Crossref-to-arXiv through July 2026 and arXiv metadata changes through 25 December 2026. I checked reference and citation directions for the CKR [preprint](https://arxiv.org/abs/2012.03883) and [journal record](https://doi.org/10.1007/s00453-022-01000-3), the [splitters paper](https://doi.org/10.1109/SFCS.1995.492475) and the Kardeş and Sheshadri arXiv records. The Kardeş record lacked an S2AG match and the Sheshadri record had conflicting metadata. The Nunley PDF is a platform-specific locator. The primary texts above control the comparisons. No priority conclusion follows.
