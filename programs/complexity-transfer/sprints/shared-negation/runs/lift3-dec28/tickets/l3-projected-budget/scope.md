# What the projected answers can force

[Decision and matching lower comparison](budget.md) at `496ffd047fbec9d7ef5a71c5f7fc8cc7779cf20f` · [Larger scales](scales.md) and [truth tables](finite.py) at `267b8654e80896fdf7ddae1f697216f2dd9ca205` · [Affine responses in Lean](Responses.lean) at `13250636180a4b028f5ae5a63bdd9055bc0a9ba6`

## Limit on a proof using only these tests

For the direct cubes of [PRODUCT](../l3-product/product.md) at `86682b0a0c758623998ecc4f32f4378a58c4789a` with maximum piece order $`C\ell`$ in skeleton owners, the minimum at $`P^8`$ is $`\ell-\log_2\ell+O_C(1)`$ on each of

```math
 (U_*,V_*),\qquad (U,V_*),\qquad (U_*,V).
```

Here $C$ is any sufficiently large constant and the lower comparison assumes the same three Lift2 premises. The upper comparison alone rules out a growing gain over counting from any of these three collections of required answers. Maps, exteriors, which blocks to certify, and the order of the observations may all depend on the proposed circuit. The network simultaneously covers the entire union and already achieves a growing saving. It computes the decisions exactly without any annotations on the word. This applies even to arguments that inspect its internal gates or change the words they certify, provided they use only such correctness requirements and otherwise apply to this circuit.

There is a quantitative necessary condition on an extension of the method. Let $T$ bound the maximum original piece size used by the proof and set $`X=\max(1,T/\ell)`$. Suppose correctness on one of the three collections alone forced $`2^k\ge A(P)P/\ell`$ on every circuit at the cap. The [scaled upper bound](scales.md) gives

```math
 A(P)=O(1+\log_2 X).
```

In particular a lower target $`k\ge\ell-\beta\log_2\ell-O(1)`$ for fixed $`0\le\beta\lt1`$ would need $`T\ge\ell\,2^{\Omega(\ell^{1-\beta})}`$, unless the proof uses additional correctness or other structure. This concerns the largest size used at each order, including all alternative layouts. It suffices that the union of possible demands lie in the stated collection, whether chosen before or after inspecting the circuit. A proof from a still smaller assumed NOT count need not apply to this implementation.

**First missing implication.** Neither output has the simultaneous guarantee on both full sides. Their joint answers, every local flag and the shared NOT inputs agree on the two labels of the [larger parity example](budget.md#a-necessary-distinction-at-larger-scales). This rules out any final decision based only on those data. A different use of physical inputs, a different class of maps, or a lower argument using additional positive **and** negative requirements remains possible. In particular this does not compute the optimum for all scales up to the entire skeleton. The gate bound does not change the standing of the [circuit obligation](../../../../../../OBLIGATIONS.md) on the complete host.

## Prior controls and the first failed premise

All Lift2 links here use `c060812c806717c8acbca153a2de1d39121b3dfc`. The old statements are evidence at those paths. No independent review of the new application is claimed.

* [Coupled groups](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-coupled-groups/result.md) already required actual **answers** on the generated closures. Its [overlap proof](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-coupled-groups/overlap.md) aligns a walk count for compatible equal profiles. Its [joint proof, (9)](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-coupled-groups/joint.md) treats polynomially many such maps, order $`\Theta(\log^2 v)`$ blocks, $`2^k\asymp v/\log^2 v`$, and size $`2^{O(\log v\log\log v)}`$. That estimate alone does not certify the eighth power. Its [two outputs](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-coupled-groups/sides.md) keep either full side with protected roots or the stated compatibility assumptions. Our direct products differ from its OR and AND gadgets. We make no claim of a polynomial bound at that smaller NOT count.
* [Joint cost](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/host.md) already proves the fixed partition comparison, including full sides separately. Its [overlap and outer circuit rule](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/bands.md#other-overlaps-and-outer-circuits) handles incompatible faces by paying for the faces and permits the shared weight construction used here. A whole direct packing can have linearly many free bits. The new proof localizes the tests before charging them and does not enumerate the product faces.
* [Hidden layouts](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/nets.md) already gives the logarithmic covering argument. Its [messages](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/messages.md) include the regional affine tests with free boundary and individual shifted outputs. Thus $`F_+`$ follows from these controls. The additional step for $`F_-`$ is to homogenize all stars except one in each trial and combine witnesses from arbitrary overlapping supersets by addition. This uses the special direct installation, with one nonzero requirement per piece. The scaled estimate varies the radius with the maximum piece size.

### Two different scales really can collide

At every integer scale from $`T_0`$ to $`2T_0`$ take a guaranteed packing. Its sets contain at least $`\rho n`$ owners in total. Eventually $`(T_0+1)\rho n\gt n`$. Some owner occurs at two different scales. Use the two corresponding sets individually and choose the same reserved socket and anchor at that owner. Let a lower guard mean that the word contains the corresponding zero-permission image, and an upper condition that it lies below the all-permission image.

Both lower guards hold on the union of the two bottom words. That union is **negative**. Use slopes one precisely on the common selected unit tree and right side one only at its anchor. Every tuple vertex has just zero in both bottom words, the marked tree interiors obey even parity and the anchor has the unit star. The other slopes and right sides vanish. To obtain physical tables with this right side and the original charge, put offset one on a path between the anchor and the first core vertex, zero elsewhere. Both upper conditions also hold together on a word with **no empty list**, namely just the unit star at this anchor and zero stars elsewhere. Thus two of the earlier disjoint-root implications fail here. The conditional claims of the earlier proof remain valid.

The initial test was to pool counts from the logarithmic pieces. Without a certified layout those supports can change, and a shared rank alone supplies no decision. Parsing optional links from nonzero tuple ports was another possibility. Missing ports on downward changes and extra ones on upward changes would require separate justification. The present construction leaves that parsing question unused. The raw physical weight works because each individual local count is corrected with its **own** outside ports. Only the corrected answers are combined. Distinct local witnesses can occupy overlapping regions without any layout agreement.

## Relationship to the earlier prefix result

The [PREFIX obstruction](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` and the width-four part of the earlier PRODUCT proof overlap. Count the loss on fresh minimizations once. It is an obstruction to a universal short-prefix gain for all eligible common wire products, including hardness at actual size or at the cap. That example solves the full promise while saving a constant number of NOTs. Alone it leaves open arguments assuming a growing saving, changing the certified words or changing the maps. The present obstruction assumes a smaller class of required inputs, uses a growing saving and does not use minimization for its upper bound. Only the inherited lower comparison needs the descending sequence. Neither argument establishes a stronger full-promise lower bound.

## Literature and verification

[Kardeş v1, Lemma 5.1, page 10](https://arxiv.org/pdf/2612.00464v1#page=10) gives the clipped monotone simulation for an interval of width $d$ at cost $`n^{d+O(1)}(s+1)`$ on $n$ bits of ordinary size $s$. Its recursive zero restrictions and the threshold combination in Section 5 are predecessors. Directly inserting global logarithmic width in that bound would lose the fixed polynomial degree. The shared-set implementation, separate outside corrections, and their combination with monotone outer gates are already in the cited Lift2 work. The parity distinction uses elementary incidence equations. No priority claim is made.

I checked the linked local proof statements and the versioned primary PDF, searched published programs and the older local index with lexical and vector search for affine hulls, regional solutions, directions and overlapping tests, and checked offline academic titles for limited negations. I checked references and citations for `arxiv:2612.00464` and `doi:10.48550/arxiv.2612.00464`. The index reports S2AG CS v2 of 10 November 2026, Crossref to arXiv through July 2026 and arXiv metadata through 25 December 2026. There was a dated OpenAlex citation update on 26 December. The history index was stale, the identifiers gave no resolved S2AG corpus ID, the references were incomplete, and I did not establish a separate published edition. Priority and independent checking remain open.

**Formal scope.** Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` verified `ProjectedBudget.sum_meets_hulls` and `ProjectedBudget.rejects_table` with trust zero. Both report `[propext, Classical.choice, Quot.sound]`. The predicates are stated by all valid affine equations and their homogeneous versions. Linear projections to stars, the zero extension of each response, cancellation of a covering table on global assignments and its odd sum are explicit inputs. Region coverage, application to the installation, linear algebra identifying the spaces, physical gate counts, parity examples, the lower premises and the asymptotic comparisons are hand arguments.

**Finite scope.** On the triangle with three pairs as regions, `finite.py` enumerates all 4,096 port words and direct rows and columns. It checks both output guarantees for six toy placements, including 968 upward words and 31 downward words in their respective unions. There are 102 accepted words of $`F_-`$ outside $U$ and 112 missed negatives of $`F_+`$. The former are allowed because no such word is in $V$. A two-label four-socket cycle checks matching cell sums by enumerating allowed coefficient choices. All 16 parity patterns work as predicted and each of the 15 proper socket subsets admits the same observations on both labels. The clipping test uses all 168 increasing four-bit truth tables, widths one through seven and six possible exterior counts. It compares 112,896 selected answers, also checking the intermediate unary bits and the padded selector's transcript. These tests do not instantiate the asymptotic host.

Replay from the repository root.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget
python3 -B "$d/finite.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Responses.lean")
node graph/github_math.cjs "$d/budget.md" "$d/scales.md" "$d/scope.md"
node --test graph/test_markdown_math.cjs
```

**Next decision.** Test a growing weight interval on a single direct block occupying a fixed positive fraction of the owners, with arbitrary permission words beyond the parity slice. Keep the cap and physical ports and permit the continuation to read all of them. A method that sees only the regional responses, regional feasibility and the per-socket counts cannot decide this case. The parity slice by itself is easy once complementary signals can be read. A new lower argument would need to address those signals on general permissions.
