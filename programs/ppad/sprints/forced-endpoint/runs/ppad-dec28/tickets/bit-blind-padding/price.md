# One changed position or two

Together [the subdivision](two.md) and [the detached construction](detached.md) give a sharp distinction. Consider the exact [source and colour promise](../../../../../../CONTROL.md). Call an embedding canonical here if every old mutual edge $`x\to y`$ is present as $`(x,0,\ldots,0)\to(y,0,\ldots,0)`$. Even just this inclusion on all source-valid inputs suffices below. A subdivision need not satisfy it.

**Claim.** For old locality two there is no transformation satisfying all of the following conditions.

1. At fixed old length and wiring use a common output width and layout. Each output coordinate has fixed arity, an ordered list of **distinct** binary names and its explicit table. Names may vary with the old tables.
2. Preserve the canonical edges even on mixed inputs. On promised inputs output a source-valid graph with the old forced bit. Make both directed crossing counts functions only of old length and this bit.
3. If two source-valid old inputs with the fixed wiring differ in one table entry, their outputs differ in at most one printed bit.

This conclusion allows arbitrary preprocessing. It even permits a whole single name to change in lieu of one bit of its field. In particular a projection using each old truth bit at most once cannot do this. The two-copy projection in [detached.md](detached.md) achieves distance at most two for the same requirement, including the distinct-name convention after padding. Its largest expansion of distance on single-entry pairs is therefore optimal. This proves a **worst-case** requirement. For projections a [separate bound](many.md) forces duplication at linearly many different positions.

## How to pin a record

Write $q$ for the first coordinate in the output and let $z$ be its zero word. Write $r$ for the word with a one just at $q$. If a retained old edge from a fixed tail changes its head in one coordinate, the new successor proposal at that tail must change there. Under condition 3 the **entire** change lies in that successor record. All predecessor records are unchanged.

Two facts apply to the successor colour record. They concern all words of the new graph, including the auxiliary portion.

- Suppose the value at $z$ changes and the value at $r$ stays fixed. Changing only a name cannot affect a table read at $z$. Thus one table entry changes. The record must name $q$ or its argument tuples at $`z,r`$ would coincide. The changed row is the all-zero row, so the two evaluations agree at every red tail.
- Suppose instead the value at $r$ changes and both records are already known to name $q$. A change in one name cannot move the unique occurrence of $q$ between two list positions while retaining it. Every other coordinate is zero at $r$. Thus the change again must be a table entry. In this case the evaluations agree at every blue tail.

These are the two [Lean lemmas](OneBit.lean). The use of $r$ with no noncolour ones is why changing a name to an auxiliary address cannot evade the second test.

## Eight tables at the same wiring

Take three-bit old labels $`0,\ldots,7`$. In **every** record name the high and middle bits, in that order. Specify the four rows of all three outputs together as integers. The listed order is $`00,01,10,11`$. Let $e$ be zero or one. Old labels zero and four embed at $`z,r`$.

| Family | Successor rows | Predecessor rows |
|---|---|---|
| $`B_e`$ | $`(2+4e,0,4,0)`$ | $`(0,0,4,0)`$ |
| $`H_{v,e}`$ for $`v\in\{4,5,1\}`$ | $`(v,0,2+4e,0)`$ | $`(0,4,0,4)`$ |

Only zero and four can have mutual exits because the predecessor has just these possible outputs. In each case both exits are mutual and zero is a valid source. The $`B_e`$ graphs have $`0\to 2+4e`$ and a loop at four. The $`H_{4,e}`$ graphs have $`0\to4\to 2+4e`$. Both pairs are promised with bit $e$.

Write $`A(e),D(e)`$ for the output counts from blue to red and red to blue. The following comparisons are all at Hamming distance one in the old printout.

1. Compare $`B_0,B_1`$. At $z$ the retained head changes only in colour. At $r$ the loop is fixed. By the first record fact the outputs agree on every successor at a red tail and on every predecessor. Thus $`D(0)=D(1)`$.
2. Fix $e$ and compare $`H_{5,e},H_{1,e}`$. The retained edge at zero changes only its head colour, while the retained edge from four stays fixed. The first fact forces the output successor colour record to name $q$ in both descriptions. Compare $`H_{4,e},H_{5,e}`$. Now the head of zero changes only in its **third** coordinate, so the colour record is unchanged. It therefore names $q$ in $`H_{4,e}`$ as well. These comparisons use edge inclusion on mixed inputs. No answer is assumed there.
3. Finally compare $`H_{4,0},H_{4,1}`$. At $r$ only the head colour changes. Both colour records name $q$, by step 2 for the two choices of $e$. The second record fact fixes every successor from a blue tail, and again every predecessor is unchanged. Hence $`A(0)=A(1)`$.

This contradicts $`A(e)-D(e)=e`$ on promised outputs. For fixed output names the two promised pairs alone suffice. The opposite fixed tail forces a read of $q$ in each case. For the variable-name proof both the mixed comparisons and the distinctness convention have specific roles.

The obstruction persists at larger widths. Keep the first three coordinates and reset any added suffix in both proposals. Nonzero added suffixes have no incidence. At any fixed $`K\ge2`$ one can also add distinct old arguments to fill arity $K$ at widths $`m\ge K+1`$. Choose the extra names on zero suffix positions. Use the table above on rows with those arguments zero and constant zero elsewhere. The eight cases at locality two already disprove a transformation for all lengths.

## Coverage

[pairs.py](pairs.py) checks all sources, the full mutual edge lists, colours and six specified single-entry comparisons. [OneBit.lean](OneBit.lean) verifies the two arbitrary-width record facts with Lean 4.19.0, using `propext`, `Classical.choice` and `Quot.sound`. The reduction to these facts and the crossing-count contradiction are by hand.

```sh
dir=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-blind-padding
python3 -B "$dir/pairs.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/OneBit.lean")
```

This obstruction concerns transformations with fixed record arities, stable coordinate positions and canonical inclusion. A general endpoint bijection permits [one positive copy](two.md) at locality two. Neither statement forces a separator to act by a transformation of this kind.
