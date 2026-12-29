# How much of one hard trajectory survives removing easy cases?

**Candidate lower statement.** Keep [the common chain](common.md) and all its quantifiers, including the three original lower inputs, arbitrary overlapping positive filters and the full positive and negative closures. One may use its [joint comparisons](paired.md), [shared changing tree](shared.md) at `b2ac7284e5fa6348e3741c1abdaa3ac38e047da6` or [the large peripheral transmission](cuts.md). After $Q$ take away cases of the form $A_i=1,D_i=0$ with increasing flags as in (9). For this result require that all their decisions $B_i$ themselves, and the flags, have **positive** circuits of one fixed polynomial total size. A much higher polynomial than the cap is allowed in this hypothesis. Correctness is needed only while active and on promised signs in $Z_Q$.

Give any polynomial bank of positive observations separately sufficient just on the remaining fixed points $Z^\circ$ by arbitrary decoders. Optionally distinguish one sufficient ordered record $W$ given by its cuts. Let $b$ bound the number of strict changes of the **joint flag vector** on positive chains in $Z_Q$. One can take the total number of flags. Then at least $m-b$ of the $m=\Theta(P/\ell)$ simultaneous comparisons can still be made with **all three actual words** in $Z^\circ$.

* The retained steps come from **one** descending positive chain. Every supplied observation drops strictly on each such step. The common intermediate negative, strictly between the two values of $W$, is also in $Z^\circ$.
* If $b=o(P/\ell)$ the remaining problem at any fixed polynomial degree still needs $k\ge\ell-L-O(1)$ NOTs. For example, this holds for removing all the decisions of (9) and (15) at any fixed logarithmic scales, even if the larger experiment of this proof differs from the earlier tests only by the constant in the hard size. There is no assertion of one universal size constant working against every degree.
* Any polynomial number of tests having **only** an upward condition can first be combined with one flag, including the whole collection of [two-edge tests](cuts.md#at-most-two-coupled-boundary-edges-per-region). In fact take the OR of their flags and the OR of their answers gated by their flags. For downward conditions alone use the AND of the failure flags $D_i$ and the AND of $D_i\lor B_i$. Both transformations preserve polynomial positive price. These observations can be applied before counting $b$.

The conclusion about removing classes at the lower price uses genuinely positive answers. It does not follow just from the signed decision on the branch. At fixed logarithmic size, use the whole truth tables of the local increasing predicates, at most $P^{O(1)}$ gates even for large fixed constants. The outer combinations in the exhibited decisions are positive. Thus this assumption holds. For the growing subpolynomial regions in (8) we have no such bound from truth tables.

## Prevent extra reports from absorbing the changes

Use the total flag count $h$ of (10). For a supplied vector $V$ form the following vector on the entire cube.

```math
 \widehat V=\left(V,\ (A_i,D_i)_i,\ (D_i\lor(A_i\land B_i))_i\right).
```

This is positive and sufficient on $Z_Q$ by using any active bit if available, else the original decoder. When the flags are unchanged and none is active, the entire added part is unchanged even when the raw answers $B_i$ change.

We must also keep the **negative** in the reduced promise. Its flag count could fall without any loss at all on the positive chain. Use the following priority in the distinguished observation rather than assuming that such losses are rare. If no $W$ was requested, use the ordered cuts of the known seven-rank circuit as an auxiliary $W$, so a polynomial-size positive implementation exists. Take $W$ nonnegative and choose $M$ polynomial with $W+2\lt M$ on every word. This is possible by using consecutive indices for its ordered cuts. Define

```math
 \widehat W = Mh+
 \begin{cases}
 \bigvee_{i\ {\rm active}} B_i & \text{if any are active},\\[0pt]
 W+2 & \text{otherwise}.
 \end{cases} \qquad (17)
```

Every cut is positive with polynomial total price. Use the omission simulation of [the plateau construction](plateau.md#put-aside-the-fine-transcript-on-the-active-set) at every proposed count $j\le h$, implemented by gating with $[h\ge j]$. Within each proposal combine the gated answers by maximum. Invalid proposals can enable many masks but all tails are in $[0,M-1]$. Thus the true proposal wins. Decode from the remainder alone, taking a literal answer below two and otherwise the decoder of $W$ after subtracting two. This is sufficient on $Z_Q$. This auxiliary calculation is only for the lower argument.

Apply the simultaneous selection to these extended vectors and (17). It permits their larger but fixed positive exponent. Consider any hard step whose **two positive** endpoints have the same flags. The integer $h$ is the same, so the strictly intermediate value of $\widehat W$ at the selected negative forces its $h$ to be the same as well. That word is contained in the upper endpoint. Monotonicity gives equality in every flag. An active decision would force the tails of (17) to be one on **both** positives, contradicting strict descent. Consequently no decision is active at any of the three words. The strict intermediate comparison holds for $W$ itself. Each extended vector's strict drop is now a drop of the supplied vector alone.

There are at most $b$ exceptions, even with arbitrary inserted positive steps. Keep the remaining triples in their original order. Their endpoints remain nested. If consecutive retained steps were separated by exceptions, pass from the previous retained lower endpoint to the next retained lower endpoint. It lies below the latter step's original upper, which in turn lies below the previous retained lower. The negative remains under the previous retained lower. Strictness of all the comparisons follows by monotonicity across the gap. The same exterior on a triple is guaranteed at the **original** retained steps. Compressing a gap can of course change additional pieces. This distinction avoids treating independently chosen paths as one path.

For a signed circuit on $Z^\circ$ use $W=2t+G$ from its actual NOT-input integer $t$ and answer $G$. As in the [common comparison](common.md#choosing-the-same-comparisons) one can assume $k\le\ell$ for this deduction. Its cut exponent is fixed, with no restrictions on shared layers. The tail is odd along the retained positive sequence. Hence

```math
 2^k\ge 1+m-b . \qquad (18)
```

If weak growth in $b$ is replaced by $b$ as large as $m$ this bound alone need not imply anything. Even at $b=0$ it gives no growing factor over the original chain length.

## Boundaries of the conclusion

The apparent clash with the branch upper bounds is resolved by quantifiers. Given one fixed scale and the branch algorithms, the lower argument chooses a **larger** fixed constant for its hard pieces, paying for all local positive truth tables. With that new constant fixed, the signed or shifted construction can again cover the new trajectories at the same asymptotic degree. This is an obstruction to claiming uniform extra drops from any one bounded range of those geometries. It does not construct a single low-height record on the unrestricted residual.

[Remaining.lean](Remaining.lean) proves the ordered comparison, equality of the middle count, masking and the numerical deletion rule. [remaining.py](remaining.py) verifies 320 words, 960 ordered flag or answer changes, 210 intermediate values and 45,057 retained steps over 8,190 deletion masks. The hard selections, application of the positive gate bounds and general descent are hand proofs.
