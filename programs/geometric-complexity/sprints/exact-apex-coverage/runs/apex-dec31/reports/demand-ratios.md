# A high rank away from the contacts using the columns

**Supervisor application of [the demand test](demand.md).** The [independent review](../tickets/ac-check-projection/review.md) at `5e96e5465b70c9aef832a035c4ad8de9f92d6b3b` confirms that one large graph keeps almost all of its rank after every allowed projection and simultaneous pruning. The rank test changes substantially if each column only has to be correct on the patches where a later witness uses it.

Put $`N=2^k`$, $`m=\lceil N^{4/5}\rceil`$ and let $`b=O(N^{1/4})`$ bound group size. Use ESCAPE's [graph](../tickets/ac-escape-pruned-rank/pruned-rank.md) and [weight choice](../tickets/ac-escape-pruned-rank/incidence.md) at `c934d1e0d30bc7d91e5072061d61d592fdf33ef9`. Write $g$ for its original $`(1+o(1))mN`$ maxima. Take **any** of the exposures, common rational projections and further simultaneous prunings in that theorem for $`k-\lceil\sqrt k\rceil\le n\le k`$, requiring exact smaller coverage. The identity with no pruning is included.

| Measurement on the resulting graph | Bound |
|---|---|
| Value rank over whole smaller walls modulo raw forms, as reviewed | At least $`(1-2^{-\Omega(k)})g`$ |
| Increases of value rank on strict downstream demands among the ratio comparisons | Zero |
| Ambient slope increases on those demands among ratios | At most $2m$ |
| Ambient increases plus designated witnesses outside them, for a suitable assignment | $`O(N+mb+k^4b^2)=O(N^{21/20})`$ |

In particular the last count is $`O(N^{-3/4}g)`$. There is also a direct redesign at this comparison cost. It preserves the signed group sums locally at the assigned terminal contacts and supplies every required wall. This goes beyond fixed bypasses and discards. The reviewed rank bound still applies to the original pruned graph on all simple walls.

The test is about the source of high rank. Separate raw segments already use only $2^n$ comparisons if no old contact behavior is prescribed. Neither count bounds the cost of a genuine minimum from below at a new rate.

## Where the columns are needed

Use the [physical model and assignment](demand.md#data-in-the-physical-graph). In each group the two side quantities $f,h$ feed up to $N$ ratios

```math
                      P_j=\min(f,jh),\qquad 1\le j\le N .
```

They feed **only** their shared sum, used by incident terminals. The actual maximum columns equal the negatives of the ratios plus raw linear shifts. In the supplied realization the second slots are raw linear and this remains so under projection and bypass. The joins and pair blocks computing the sides cost $`O(mb)`$ maxima in total, and there are at most $N$ terminals.

The [exposure argument](../tickets/ac-escape-pruned-rank/pruned-rank.md) supplies the key sign premise. A retained terminal was tied at the high center. At its tie on a smaller wall, the lifted gap and every incident term after all bypasses are nonnegative and sum to zero. Indeed a side is the minimum of a surviving sublist of positive combinations of at most two weighted gap images. Any side of value zero at the center can only use tight labels in that sublist. Their images are nonnegative on the smaller cone by hypothesis. A retained ratio feeding a retained terminal was zero and tied at the center, hence **both** its sides had value zero there. A redirected contribution uses the attaining side. Slack branches elsewhere can have arbitrary signs after projection. No nonnegativity is used for them.

Choose one earliest witness per generic patch. Order the side computations before the ratios, and all ratios before terminals. In each group let $S$ be the surviving ratio indices, excluding the ones redirected to fixed arms. Their only possible strict downstream witnesses are retained incident terminals. Either none of those is assigned or the demand sets for the entire group coincide, since the common sum retains every unredirected ratio. On each demanded patch the ratio values are all zero, proving the second assertion in the table.

If there are at least two different surviving indices, at a demanded patch there are only three possibilities.

1. If $`f=0\lt h`$, every ratio locally equals $f$.
2. If $`h=0\lt f`$, every ratio locally equals $jh$.
3. If both vanish, their ambient slopes $a,c$ satisfy $`a=jc`$ for every surviving index. Indeed every ancestor of the assigned terminal has point face, and each ratio ties. Two different indices force $`a=c=0`$.

Consequently the slope columns as functions on the **whole common demand** have the form $`A+jB`$, including where the active side changes from patch to patch. The first two surviving columns suffice by interpolation, also for physical columns modulo raw inputs. Empty and singleton groups need at most one. This proves the third assertion.

## How many ratios must themselves be witnesses?

There may be ratios that are first at other patches. This is essential after an oblique projection, especially for groups unused by retained terminals. Include all side comparisons, and choose the first two surviving indices per group as preferred ratio witnesses, or all if fewer. At a first ratio crossing the side slopes $a,c$ are fixed locally and $`a-jc`$ is a nonzero multiple of the wall normal. We can remove the proper cuts of all formal differences for this argument.

If the two slopes are linearly dependent, their span is precisely the normal line. Both sides evaluate to zero. At least one of two preferred indices $l$ gives $`a-lc\ne0`$ and is also a genuine crossing. Thus at most two indices ever need to be selected for such patches.

For independent slopes there are two more restrictions.

* Each side at a patch is one of $O(b)$ basic expressions. In the plane of two fixed independent slopes there are at most two smaller word lines. Three different normals are independent by their height and singleton entries, since three cube vertices cannot be collinear. For a fixed line at most one $j$ works by independence of $a,c$. This bounds the number of needed indices by $`O(b^2)`$ per group, irrespective of the list length.
* The [independent weight lemma](../tickets/ac-escape-pruned-rank/incidence.md) bounds the number of groups with a listed alignment having an off-line participating image by $`D_k D_n=O(k^4)`$, with $`D_i=1+i(i+1)/2`$. An independent slope pair giving a crossing must have such an image, since otherwise both sums lie on the wall line. The row of the pair occurs on the original list even if some choices were forced by the center or subsequent bypasses. The two sides use disjoint occurrences. The [review](../tickets/ac-check-projection/review.md) checks the weight argument for a common map chosen after the graph.

Thus in all, at most $`2m+O(k^4b^2)`$ ratio witnesses suffice. For the rest choose first crossings at the earlier side gates or terminals. Preferred crossings can be used whenever available without changing any ancestor requirements since one ratio is never an ancestor of another. This proves the final table entry by [the ambient substitution](demand.md#two-replacements). Even omitting the weight lemma gives $`O(N+mb^2)=O(N^{13/10})`$, using the two-dimensional count alone.

## A direct preservation test

There is a more specific way to see the separation. Keep the side circuits, also keeping each selected ratio witness as a physical comparison, even if unused. Leave the redirected terms in each incident sum as fixed multiples of the sides. In the part from $S$ replace

```math
       \sum_{j\in S}\min(f,jh)
       \quad\text{by}\quad
       \min\left(|S|f,\left(\sum_{j\in S}j\right)h\right).               \qquad (1)
```

This uses at most one additional maximum per group. At every assigned terminal patch the two expressions agree on an **ambient neighborhood** of each generic price. For one index it is the identity. In the first two cases above all ratios prefer the same side strictly. In the third, both functions $f,h$ are locally linear with zero slope, hence locally zero. The terminal input difference therefore retains its exact local expression. A genuine terminal bend persists unless some earlier maximum already supplies a bend. All other assigned witnesses still have their original computations. The same finite closedness argument as in [the demand test](demand.md) gives coverage everywhere required. No rearrangement across different projections or prunings is assumed. The changed graph is fixed over all smaller prices for the given residual.

Only one sum of coefficients for redirected right arms and one count for redirected left arms are needed per group. These and the coefficients in (1) have $O(k)$ bits. Use the prescribed occurrence weights of at most $`k^6+1`$ bits. The original side circuits, $N$ raw gaps, terminal incidences, selected ratio tests and the new sums cost

```math
                  O(Nk^2+mbk^6+mk+k^5b^2)
```

physical gates given the projected linear input slots. One can take the unneeded slots or comparisons as discarded wires at this same cost. To supply the signed slots of a rational map of entry length at most $u$, a shared positive denominator has $`O(k^4(u+1))`$ bits from at most $`D_kD_n`$ entries. Doubling and adding positive and negative parts costs at most $`O(k^8(u+1))`$ further additions. No uniform bound on that map's bit length is presumed. These costs do not identify the total size of a minimum.

**Where (1) fails.** At $`f=2h\gt0`$ with indices $1,2,3$, the original sum is $5h$ and the replacement $6h$. These changes on unrelated patches are the mechanism behind the rank difference. For another failure test take a non-collinear pair of local expressions $`f=h_x+3h_y`$, $`h=h_y`$ near a simple $x$ wall. The third ratio alone crosses there. Dropping all but the first two would lose it. This is why the exceptional comparisons are counted separately.

## Checks

[Demand.lean](Demand.lean) checks the induction on declared demands, substitution of an eligible linear reading, the tight slot at a first error, the one-line calculation, vanishing summands, the double-zero slope case, the common-arm identity, interpolation and the two kinds of ratio crossing. Eleven Lean 4.19 axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The choice of patches, physical realization, universal quantifiers in the geometry, packing and asymptotic arguments are written proofs.

[Exact replay](demand.py) uses the [parent fixtures](../tickets/ac-escape-pruned-rank/fixtures.py) and the [review's six-bit controls](../tickets/ac-check-projection/stress.py) at the two pins above. It tests 59,157 projection masks, 114,752 three-price agreements at individual terminal ties, 196 masks preserving both contacts and 588 changed differences on a third wall. In the six-bit control the two endpoint columns recover the demanded ratio slopes on 64 incidences. All 64 individual changes at the unrelated probes disappear from the one combined test. Other checks include 20,736 collinear cases, three independent exceptions and the two lost marks under a zero substitution. These finite checks do not prove the incidence hypotheses.

The reviewed result concerns rank of the entire residual graph. The formulas here are a supervisor candidate on the same object, using different permitted replacements. No independent verdict on this extension or priority claim is made. With the exact subtraction, unlimited reuse and irrelevant-break controls retained, the cost of unrestricted coverage remains open.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/demand.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports/Demand.lean")
```
