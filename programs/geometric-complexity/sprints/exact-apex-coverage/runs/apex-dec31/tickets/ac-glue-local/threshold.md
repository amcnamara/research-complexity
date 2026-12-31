# The direct comparison forest needs exactly one level per flag

This strengthens [the published forest construction](https://github.com/amcnamara/research-complexity/blob/4c1e2fe2871d3ac57cf2c83585a611d4b0bd1709/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-glue-local/forest.md) without changing any gate. It concerns the same exact model, with one vector for prices and all physical wires per prescription. Write $r(G)$ for the least level at which **every** feasible empty price belongs to $`\mathcal X`$. This is at most the number $g$ of physical maxima. At full level every positive cell obeys the entire weak cone of a high choice, and these cells add to the empty vector.

Let $G$ be any exact cover and $`G'`$ its redesign in (4)–(9) of [forest.md](forest.md), with $`m\ge4`$ flags. Then

```math
                  m\le r(G')\le m+r(G).                                    \qquad (10)
```

**For the direct comparisons between $a$ and the individual word forms, $`r(G')=m`$.** This holds for the disjoint forest and for the forest with one shared internal separator. The lower bound admits every specified outside price at level $m-1$, with one fixed graph for all balanced columns, as in the parent. Thus $m$ is also the first level excluding each of these prices in the direct example, individually. The positive and negative results still involve arbitrarily small wall margins. None uses approximate coverage.

## Lower bound with a single surviving row

Here $Z(w)$ lists one, the raw price and every physical wire value at $w$. Set $`B=A\gamma`$. Keep the ordinary rows $`w_j=w^*+\gamma\Delta_j+Bv`$ and center $`w_0=w^*+mPBv`$ of (5). Use a second price in the center chamber and the following **formal vector** instead of the center row.

```math
 \widetilde w_0=w^*+(2mP+m)Bv,\qquad
 \widehat Z_0=2Z(w_0)-Z(\widetilde w_0),\qquad
 \widehat w_0=w^*-mBv.                                                     \qquad (11)
```

The last term is the price coordinate of $`\widehat Z_0`$. Both actual center prices are strictly high and have the same complete choice. Indeed all flag forms annihilate $v$. Every nonzero old comparison row oriented by $v$ stays strict as the coefficient of $v$ increases, even after the shifts. A zero comparison row keeps the same tie choice. The same argument works on neighborhoods by (7). The high-cone argument in [the parent](forest.md#why-the-vector-tests-all-pass) applies to both. Only the two actual prices are claimed to lie in that chamber.

Use the $m+1$ complete records of the center and ordinary rows. For each prescription sum the vectors of matching records, taking (11) at the center and $`Z(w_j)`$ otherwise, and divide by $m+1$. In particular the mass is the marginal of the **uniform probability** on those actual records. The full price and wire moments split additively on every further choice. The linear equations including all prescribed equalities hold term by term. Zero mass means no terms. Every positive cell has a high extension. The ordinary perturbations sum to zero and the $m$ lifts cancel the negative lift in (11), so the empty price is exactly $`w^*`$.

A cell containing the center retains at least one ordinary row through level $m-1$. Each of its prescribed comparisons can disagree with the center on at most one ordinary row. To check both slot inequalities at every maximum it therefore suffices to check $`\widehat Z_0+Z(w_j)`$ for **each** $j$.

* Every flag slack is unchanged between the two actual center prices. Thus its extrapolation is still nonnegative.
* A copied slack identically zero along the specified choices stays zero. For the other slacks use a nonzero old oriented row $R$ and divide by $`R(v)\ge1`$. Put $`x=R(w^*)/R(v)`$ and $`y=R(w^*+\gamma\Delta_j)/R(v)`$. Both have magnitude at most $B/2$ by the estimate leading to (7). The shift $S$ is constant on lines parallel to $v$. The normalized pair slack is

```math
        (x-mB+S(w_0))+(y+B+S(w_j)) .                                     \qquad (12)
```

For a positive-part copy $`S(w_0)=T\beta\gamma d_i\ge2mB`$. For the residual copy $`S(w_j)=3T\beta\gamma\ge6mB`$. The other shift in (12) is always nonnegative. Hence (12) is at least $mB$. This pays simultaneously for all the unprescribed comparisons as well. Adding further ordinary rows preserves nonnegativity. This proves the lower bound, with the same physical cost and width as before.

## Inherited equalities

A physical slot slack is a linear functional of the vector. If it vanishes in a cell, splitting into nonnegative slacks forces it to vanish in **all** descendants within budget. In particular, a choice forced by every high resolution gives a zero slack already at the empty cell at level one. Split on that gate, using zero vectors for the impossible bit and equality for the possible bit.

More generally, if a particular pattern forces a bit in all its high extensions, that prescribed equality holds in the pattern cell whenever the bit is already present or one more level is available. The same splitting argument works. Descending from this cell does not require another spare level.

Take one representative physical flag comparison per index. These exist because an exact cover must have a raw occurrence leading to a gate. All copies of a flag compare the same two raw linear forms in the same order. Opposite choices on two copies would restrict the weak cone to the proper hyperplane $`\ell_i=0`$. Thus high resolutions agree on duplicates. Starting at a singleton representative cell, level two forces the matching equality on each duplicate. The equality persists at every later refinement, even one at the full budget.

Fix all $m$ representatives. In each positive cell some **one** copy has zero shift on the cell and all descendants. If a flag takes its second input, its positive-part copy has $`U=V`$. Otherwise the residual copy has $`U=V`$. This uses all duplicate equalities. It applies separately at every physical raw occurrence in that copy.

## Upper bounds

**General graph.** At level $m+r(G)$, take any such flag cell of positive mass and its zero-shift copy. Condition on the cell by restricting the next prescriptions to at most $r(G)$ old maxima in this copy and dividing all data by the flag cell's mass. Undo (9) on vectors by subtracting $`b_f V`$ from each translated old wire. The raw values are now exactly the original coordinates since $`U=V`$. Sums hold by additivity of $`b_f`$. At every old maximum the translated inputs had the common offset $`(b_{f_1}+b_{f_2})V`$. Thus removing it preserves both slot inequalities and any prescribed equality. These operations are linear on vectors and commute with splitting. No subtraction gate is added.

For support, take a full high extension in the new graph of any positive descendant. On its entire weak cone the selected copy has zero shift by the fixed flag pattern. The old resolution from that copy therefore has a weak cone containing the new cone, in particular an open set in the high interior. It must itself be high. Otherwise the interior of the old cone would cross a generic simple wall while all old wires are affine there, contradicting exact coverage of $G$. This is where the full-cover assumption matters.

The resulting conditional table is feasible for $G$. Its price lies in $`\mathcal X`$ by $r(G)$. Summing over flag patterns gives the desired empty price in $`\mathcal X`$. This proves (10). There are at least $m+g$ physical maxima in $`G'`$, counting the representatives and one copy of the old graph.

**Direct forest.** In each copy the terminal comparison for $x$ has first minus second input equal on actual prices to

```math
                         H_x w+H_x(v)S(w).
```

This is strictly positive in the high interior, so every full high resolution takes the first input. The resulting first-slot equality is inherited from the empty cell by all flag patterns. In the zero-shift copy the second-slot inequality now gives $`H_x w\ge0`$ on that cell vector, by the linear correction formula. This holds for every $x$. Summing the cells proves the upper bound $m$ with no further levels. Sharing the indicated flag between the two trees changes neither the implications nor the calculation.

## The additional hypothesis for arbitrary sharing

Here is a sufficient condition stated only in terms of high choices and linear implications. For each tested word $x$, suppose a set of at most $h$ maxima is fixed. For every high-extendible pattern on that set, impose the following constraints on one price and wire vector.

1. Impose the input and sum equations and both inequalities of every physical maximum.
2. Impose equality at each slot selected in **all** high extensions of the pattern.

Suppose these constraints imply $`H_x w\ge0`$ in each case. Then level $`\min(g,h+1)`$ forces this inequality at the empty vector. Apply inherited equalities in each pattern and sum, using full resolution if capped. Level $`\min(g,\max(2,h))`$ suffices if the necessary equalities are already prescribed, universal or each forced by a single bit of the pattern. This is exactly the mechanism in the direct upper bound. Arbitrary fan-out is allowed. Only one vector per pattern is used.

Such a hypothesis needs a separate bound on the number of choices required to force the inequalities. Internal treewidth by itself cannot supply it. Even a common law on complete high choices does not bind the continuous price moments to that law, as (11) demonstrates. For a quantitative comparison see the [supervisor's conditional estimate](https://github.com/amcnamara/research-complexity/blob/0bc42c03e2ea1365e3260790fdeeb1fd3ab6b591/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports/local-choices.md#what-a-size-proof-would-need). Under that estimate, the condition for a fixed positive fraction of balanced columns would give

```math
                    (h+2)\log(2+g)=\Omega(n/t).                           \qquad (13)
```

At $`t=1`$ and $`n=4\lfloor k/4\rfloor`$, a bound $`h=O(k^{1-\delta})`$ for fixed $`0\lt\delta\lt1`$ in a minimum cover would suffice for the desired stretched exponential. Our redesign can make $h$ large even when given a polynomial cover. The existence of such a cover and the case of a minimum are open.

## Comparison with other width statements

The [reviewed scalar cut bound](https://github.com/amcnamara/research-complexity/blob/0bc42c03e2ea1365e3260790fdeeb1fd3ab6b591/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-cut-sum/review.md) concerns a **single output** approximating a specified support function within a finite additive constant on all real prices. It allows signed affine gates. Scaling removes the error, and at a common exposed simplex the output forces a span of tied rows. That span can be charged to signals crossing a separator after controlling the direct raw contributions. It yields a product bound $`G_{\rm max}(b+1)=\Omega(d^2)`$ for the physical maximum count and internal treewidth, with $d$ the price dimension there. Our question is about the *level* needed to constrain first moments. It has no such output or derivative identity. The same physical separator can carry perfectly consistent choice probabilities and wire sums while the conditional raw price vectors vary. The direct forests also have large physical costs, compatible with a polynomial product lower bound.

For a discrete comparison, [Wainwright and Jordan, Berkeley TR 671, Theorem 1(a), p. 8](https://people.eecs.berkeley.edu/~jordan/papers/671.pdf#page=8) use the canonical constraint hypergraph on Boolean variables for their Sherali–Adams bound at treewidth plus one. [Bienstock and Ozbay, CORC 2003-09, March 2004 version, Definition 1.1 and Theorem 1.2](https://www.columbia.edu/~dano/papers/tr-2003-09.pdf#page=1) treat valid inequalities of binary packing sets, with width measured on the column graph of rows sufficient for validity. Here raw prices are continuous and deleted from the width graph. Only their first moments are shared across restrictions. Neither discrete statement gives the proposed bound.

These are comparisons, with no external theorem needed for (10). Searches of published program evidence, semantic paper matches and the academic graph included treewidth, Sherali–Adams, overlap and continuous variables. The local snapshots were arXiv 316 with changes through 2026-12-29, S2AG CS v2 of 2026-11-10 with citing years from 2020, and Crossref to arXiv of July 2026. The local record for [the packing article](https://doi.org/10.1016/j.disopt.2004.03.002) returned five incoming edges and no outgoing edges. A linked preprint record and a graph match for the Berkeley report were unresolved. The two direct texts above were checked. The citation search is incomplete and priority remains open.

## Verification and replay

[Threshold.lean](Threshold.lean) verifies twelve lemmas for retaining one row, summing its slack estimate, extrapolation, the empty price, (12), negativity on a pair, inheritance under refinement, removing offsets, a zero shift, the direct implication, common bits and counting separated records. All twelve axiom reports use only `propext`, `Classical.choice` and `Quot.sound` in the [parent environment](forest.md#verification-boundary). The full table, passage between graph cones, the size implications and the choice of representative flags are written proofs. These are author checks. Independent review is open.

[replay.py](replay.py) uses exact integers on the two physical graphs with $`k=2`$, $`m=4`$ and the second target of the parent. It checks the internal forest property, fan-out, the four fixed wall contacts by one-sided slopes, chamber signs, all slot and sum conditions, empty price and splitting. Prescriptions are counted by size and retained row set. All vectors depend only on that set. For equality the test includes **every** slot common to that set, covering even different prescriptions with the same retained rows. Counts below include empty and zero-mass cells.

| Graph | Gates | Maxima | Through level two, (2) | Through level three, (11) |
|---|---:|---:|---:|---:|
| One shared flag | 18,984 | 91 | 16,563 | 988,443 |
| Disjoint trees | 19,176 | 92 | 16,929 | 1,021,569 |

In both graphs an all-positive prefix one level further breaks the respective table. This failure of a particular table is separate from the general upper bound. All ten pairs of records also pass the common-bit obstruction test in each graph. Removing the fourth terminal type leaves all remaining comparisons strict at the fourth wall contact, giving a missed open patch. Separately the script checks (3), both perturbation directions and the exact gap $-1/32$ on all 70 balanced columns at $`n=k=8`$, $`t=1`$, $`C=32`$. The balanced test checks the price identities only.

```sh
ticket=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-glue-local
node graph/github_math.cjs "$ticket/threshold.md"
python3 -B "$ticket/replay.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/Threshold.lean"
)
```
