# One expected vote total suffices on the ordered laws

Supervisor · 28 December 2026 · [Realization](../../../../../OBLIGATIONS.md) · candidate for independent review

Take the common named balls and joint row preorder of [REALIZE](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) at the one-isolate universal scans. Keep the same local tests, simultaneous graph extension for each queried tuple and exact restrictions. The sole isolate is name one and wins. Supply **no** other winner classes, inventory or global vote condition. Write $B_i$ for the vote of name $i$ and $`B=\sum_i B_i`$. A linear functional $L$ evaluates local terms under their own tables, including every diagonal. The full sum need never be a random variable on one space.

**Claim.** At sufficiently large scheduled sizes $`n=2cs^2`$, $`s=2j+4+(j+2)^d`$, set

```math
 \ell=2\lceil\log_2(2^{15}n)\rceil,\qquad
 h=10^5(c+2)(\ell+2),\qquad k\ge h+1 .
```

Use the size condition (4) in [the strip proof](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md). For every such family put

```math
 g=n-2L[B],\qquad P=L[(n-2B)(n+1-2B)],\qquad Q=L[(n-2B)^2].
```

Then

```math
 0\le g,\qquad 0\le P=Q+g\le(n-1)g,\qquad
 \frac{g}{2}\le Q\le(n-2)g .\qquad (1)
```

The **single first moment** $`L[B]\ge n/2`$, the split test $`P\le0`$ and the centred test $`Q=0`$ select precisely the same families, including their highest tables. On the invariant system the new condition reads $`L[B_2]\ge (n/2-1)/(n-1)`$. It uses one marginal. The level for extracting an accepting history remains $`\min(n,C(j+1))`$ for an effective $C$ by [CHECK](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md). Thus the new condition there tests existence of a single balanced graph at the given size under the same local compiler and scan premises. The reverse implication uses its point laws. Initial sizes may use full observations. The order tests, conditioning budget and difficulty of obtaining those laws remain.

## The input to the new estimate

I use the accounting and strip identities in [equations (3)–(7)](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#charge-failed-steps-explicitly), including the [independent charge check](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/potential.md). The new step bounds the **subtracted** remote coverage by testing the signed identity against each remote hit. The published inequality $`0\le P\le3Q`$ alone allows a negative $g$. For example, a formal defect taking values zero and one equiprobably gives $`P=0`$ and $`Q=1/2`$. These numbers supply no ordered strip model.

Let $`D=A+U+2F`$ count corners, uncovered nonisolates and twice the number of failed eligible votes. Put $`\Delta=D-1`$. The signed ownership count gives $`\Delta\doteq n-2B`$, where the symbol denotes equality in the permitted joint expectations. The first experiment at name two in the cited proof either witnesses two defect units, exhausts at most $`2\ell`$ observed rows with conditional $`L[D]\ge3`$, or retains a good uncut vertical strip. Only the last case can give negative mean deficit. In this case write $L$ temporarily for the conditional law of that leaf.

The strip of a particular multiplier word has a retained interval starting at $p$ on a circle of $m$ residues with $`m\ge2^{\ell/2}`$. Count intervals of that word covering $z$ by $`C_z`$. Each runs for one to six residues. Its end mark is **after** its last residue. Thus $`\sum_z L[C_z]\le6n`$, also under additional conditioning. Keep the intact horizontal joins of the cited proof. For a proper arc $`I=(u,v]`$, let $`S_w(I),E_w(I)`$ be the start and end counts of that word on the arc. Write $S$ for all starts, including other words. We have

```math
 C_v-C_u\doteq S_w(I)-E_w(I),\qquad D\doteq S+J ,
```

where $J$ consists of nonnegative terms. In particular a break along the predecessor strip is charged to its first bad root only once. Comparison with the retained strip identifies the height, and the inverse ports recover the charged start. This is where dropping the order would require new evidence.

Average over **all** integers $`m/3\le t\le m/2`$. Set $`r=p-t`$ modulo $m$, $`I=(r,p]`$, and let $Z$ be the average of $`C_r`$. Average the following expression to obtain $`R_*`$, deleting the retained contribution in the last term.

```math
 J+S_{\ne w}+S_w(I^{\mathrm c})+E_w(I)+(C_p-1).
```

The resulting identity and uniform conditional bound are

```math
 \Delta\doteq R_*-Z,\qquad L[Z]\le1/4 .\qquad (2)
```

Indeed any band of at least $`m/16`$ distinct residues costs at most $`96n/m\le1/4`$. Both $Z$ and $`R_*`$ expand as nonnegative sums of observation events.

## Charge a remote hit on two disjoint arcs

Retain **one contributing event of $Z$**, including its distance $t$ and the observed interval covering $r$. Under this further conditioning, the cover counts at $p$ and $r$ are both at least one in expectation. Take lengths $a,b$ in $`[m/8,m/4]`$. The arcs

```math
 (p-a,p],\qquad (r-b,r]
```

are disjoint. In backward residues from $p$ they occupy $`[0,a)`$ and $`[t,t+b)`$. This includes the endpoints when $`2t=m`$. The two start counts together cost at most $S$ since a given start mark cannot lie in both arcs. Applying the arc identity twice gives, with $L'$ denoting this further conditioning,

```math
 L'[D]\ge L'[S]\ge
 L'[C_p+C_r-C_{p-a}-C_{r-b}] .
```

Average both short lengths over their entire integer bands. Each subtracted expectation costs at most a quarter, even after retaining the hit. Consequently $`L'[\Delta]\ge1/2`$. No bound on the coverage of the **particular** retained remote residue was used.

Sum with the event weights of $Z$, test (2) with that same sum and then condition in the other direction. This gives

```math
 \tfrac12 L[Z]\le L[Z\Delta]
   = L[ZR_*]-L[Z^2]\le L[ZR_*]\le\tfrac14 L[R_*]. \qquad (3)
```

Here $`L[Z^2]\ge0`$ follows by joint nonnegative summands. The last bound uses the full independent average in $Z$ on each event of $`R_*`$. The two cuts in this product must not be identified. We have $`L[\Delta]\ge L[Z]\ge0`$. Averaging the first experiment proves $`g\ge0`$.

All products above use the union of requested names and sum out unspecified cross-comparisons. The long leaf, one remote hit and a term of a single arc identity at a time suffice. The two short-arc inequalities add expectations. They require no extra simultaneous list of endpoints. The budget $h$ in the cited proof allows ten copies of the path tests and their inverses. It therefore covers this application even with adaptive tests. At full level an actual graph suffices directly. Zero defects would require $`n-1=2cM`$ for the integer number $M$ of checked roots, impossible for even $n$.

## From the ceiling to the whole face

Spend one further name. After each positive answer with $`B_i=1`$ the same ceiling holds by applying the argument to the law on unions with that name and then projecting. Hence $`L[B_i(n-2B)]\ge0`$. The isolate wins surely. Expanding the pair functional now gives

```math
 P=(n-1)g-2\sum_{i\ne1}L[B_i(n-2B)]\le(n-1)g .
```

The earlier $`0\le P\le3Q`$ gives the remaining lower bound in (1). The upper constant is sharp. On a path of $`n-1`$ vertices beside the isolate no checked hub exists. The empty order is legal, only the isolate wins and $`P=(n-1)g`$. This works even at the arithmetic waiting sizes. At an accepted size mixing with the point law of a balanced graph keeps this ratio at arbitrarily small positive deficits. The inequalities transfer precision up to a polynomial factor, without proving an inverse-polynomial separation on rejected sizes.

With $`g=0`$, every observation through $`k-h`$ names has conditional vote total exactly half. Its conditional deficit is nonnegative by the same argument, and the weighted average on any fixed query set is zero. This gives another route to [COUNT's conditional identity](https://github.com/amcnamara/research-complexity/blob/de79836ba4a894ce417ba13e5aaa143cc7e63e4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-free/corners.md). The [last-deletion counterexample](https://github.com/amcnamara/research-complexity/blob/a68305216a9932eb0f48bce30060ba262014c42d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-free/last.md) still prevents imposing it through $`k-1`$.

For invariant laws this supplies [PRIOR's placement premise](https://github.com/amcnamara/research-complexity/blob/8470a4dc0a4550dfed4d1e6c201875eb7b4a9277/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-order/placement.md). Put $`b=3\cdot2^R-2`$ for radius $R$. Prescribed-class laws averaging back to the given laws exist through $`\lfloor(k-h+1)/b\rfloor`$ centres. This conversion has a useful description on **orbit totals**. Sum probabilities over all labelled answers in an orbit, including their queried sets. Take every source orbit through $`k-h+1`$. In one representative, run over subsets of its queried set whose retained balls display exactly the original queried names, including the isolate if present. Only keep target sizes within that smaller level. Colour every visible name by its source vote, restrict to the retained centres and add the original orbit total once for each such subset to the resulting colour-preserving orbit. Every target determines its set of visible names, so summing over the omitted data amounts to querying exactly that set and projecting. The fraction of the decorated orbit compatible with the prescribed partition cancels the reciprocal placement factor in PRIOR's calculation. A new centre already on a rim needs no fresh-name factor. Conversely, starting with invariant prescribed-class laws through the higher level, averaging and applying this rule returns their smaller tables. Indeed all visible colours then equal the prescribed ones before averaging. Enumerating subsets costs at most $`2^{k-h+1}`$ choices per source orbit. This is an affine conversion on listed data and gives no subexponential bound.

## Evidence and remaining review

[MeanVote.lean](MeanVote.lean) checks the two arc inequalities, the finite mixed-mass argument in (3) and the moment implications conditional on their inputs. Lean with trust zero reported only the standard axioms. [mean_vote.py](mean_vote.py) tested 111,843 choices of arc lengths and separations, 576 finite chain families including 960 remote hits, and 32,895 integer vote totals. In 2,088 mixture comparisons a product of means would have given the wrong mixed moment. I also replayed PRIOR's placement test including 324 visible, 214 fresh and 142 isolate extensions. These finite examples do not simulate the universal compiler.

Independent review should check the common charging of both starts after fixing a hit, the conditioning on a winning name, and the distinction between same-level scalar equivalence and lower-level placement. The geometry and the new implication are hand arguments. [The split inequality precedent](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#attribution-and-verification-limits) on an integral lift assumes more global structure than these local tables. Priority is open. There is no general coupling, uniform decision bound or claim for unordered tables.
