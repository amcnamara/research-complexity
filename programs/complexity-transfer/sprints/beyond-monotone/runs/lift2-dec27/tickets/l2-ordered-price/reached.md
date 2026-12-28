# Reordering the same thresholds for the actual path

Use [the enlarged lists](feature.md), **their original uniform means** $p,q$, and every original first-score midpoint comparison. The same reasoning works on [the shorter lists](weights.md) if a raw middle test is allowed. We can keep the score and the multiset of decisions exactly, change their order and compute the correct index cheaply. On the enlarged lists the branch tests themselves need only listed bits. This clarifies both restrictions in the actual-index lower bound.

## An ordered index with one rise at the pivot

Take $`J=8/\epsilon=524288M`$ bins and $Q=J/4$. For every legal positive $`p\ge q+1/J`$, and for every legal negative $`p\le q-1/J`$. Use the decisions

```math
d_j(p)=[p\ge(\pi(j)+1/2)/J],\quad 0\le j\lt J,\qquad
\pi(j)=\begin{cases}
J-1-j & Q\le j\lt 3Q,\\[0pt]
j & \text{otherwise}.
\end{cases} \qquad (19)
```

This reverses the middle half of the thresholds. At the uniform pivot $1/2$ their Boolean answers have just one rise, between $`J/2-1`$ and $J/2$. For the enlarged lists the old pivot used in [the proof of (17)](feature.md#why-independent-weights-still-fail) differs from $1/2$ by at most $`5/(512T+5)`$, less than half the bin width for large orders. The same rise occurs there.

At omitted-port weight $h$ the second score is between $1/4$ and $3/4$. Indeed the old slots have that property and two of the five new bits are one. Below $h$ both scores are at most $1/4$ and above $h$ both are at least $3/4$. The extra entries are all zero below and all one above.

Use $I$ from [the raw-bit construction](escape.md), or on the enlarged lists compute it as $`(a\land b')\lor(c\land d\land e)`$. The two forms agree on the entire cube by the five-bit definition, even on invalid middle encodings. The new second entries supply the cuts $E,G$. For $`1\le i\lt J`$, take

```math
t_i=\begin{cases}
 E\lor[q\ge i/J] & i\lt Q,\\[0pt]
 E & i=Q,\\[0pt]
 I & Q\lt i\lt 3Q,\\[0pt]
 G & i=3Q,\\[0pt]
 G\land[q\ge i/J] & i\gt 3Q.
\end{cases}\qquad (20)
```

These are nested raw monotone tests. For the first line use the count of just the outside quarter $`v_0\lor E`$ divided by full length when $E=0$. For the last line at $G=1$ use the count of the quarter $`v_0\land G`$ plus all other slots, divided by full length. The enclosing OR and AND make these substitutions exact everywhere. Thus sorting just the outside counts suffices. At a middle word the cut $I$ reads first-list outputs as well. The index is ordered on comparable words and can differ on paired copies with identical second vector.

Let $r$ count the true cuts. This is also the leaf found by ordinary balanced search along (20). Below $h$ it lies in the lower quarter and selects the usual bin of $q$, capping a tie at $1/4$ in the last lower bin. Above $h$ it lies in the upper quarter and caps a tie at one in the last bin. In either case the chosen midpoint differs from $q$ by at most $`1/(2J)`$, so (19) is correct. At $h$ the only possible ranks are

```math
\begin{aligned}
r=Q &: \quad I=0,\quad p\le 3/4-1/J\lt (3Q-1/2)/J,\\[0pt]
r=3Q-1 &: \quad I=1,\quad p\ge 1/4+1/J\gt (Q+1/2)/J .
\end{aligned}
```

Thus even at the middle layer the selected answer is exactly the prescribed threshold value on every legal input.

## Which requirements were dropped

The endpoints remain correct by the margin. On a middle positive the adjacent implication for split $i$ fails exactly when $`Q\le i\lt 3Q`$ and $`p\lt(J-i-1/2)/J`$. On a middle negative it fails exactly when $`Q\lt i\le 3Q`$ and $`p\ge(J-i+1/2)/J`$. This follows by inserting (19) and (20) into [the adjacent conditions](decision.md#why-changing-just-the-tests-fails). Outside those ranges the cut points in the required direction or the margin forces the decision. On outside layers all adjacent conditions hold by the ordinary bin check in the active quarter and the score bounds in the other quarters. In particular middle calibration words have scores within $`\epsilon/4+5/(512T+5)`$ of $1/2$, so the two failures at $Q$ on positives and $3Q$ on negatives really occur.

The original threshold order has no rise. Even finding just a correct ordered index at that order costs $`\Omega_b(PM^2s)`$ for the chosen lists. The changed decisions are still nondecreasing in the first score separately. One rise suffices **here** because a branch test can look beyond the second vector and only the reached answer is requested. Requiring all adjacent separations or allowing only a second-vector index still incurs the lower bound, including for this permutation.

## Charge for the reached answer

Generate the [balanced active flags](https://github.com/amcnamara/research-complexity/blob/5219a27e2db614cd4cc92c3671e4c28d5094e50a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/conversion.md#converse-at-the-exact-not-count) with $`\log_2 J`$ adaptive NOTs, or negate all $J-1$ cuts in parallel and form interval flags. The cuts in (20) are computed once. In each outside quarter, compare just the corresponding outside first count with the prescribed midpoint, using the same offsets as for the second counts. AND with the appropriate flag. In the middle, contribute only the flag for $3Q-1$. OR all contributions. This computes the exact selected answer on the promise. There is no requirement to materialize the other threshold values at an input where they are unused.

The cost of the index and the answer together is $`g+O(P^3+PM^2\log^2 P)`$ for outside cost $g$, including the selected listed producers, sorts and flags. The NOT counts are the same as for the original uniform bin construction at this margin. The [explicit outside choice](escape.md#a-concrete-cost-separation-at-the-eighth-power) gives $`O(P^4)`$ in total when $`M=2^{\lceil\log_2(P+1)\rceil}`$. Merely switching between adaptive and parallel search is immaterial to this example.

[Reached.lean](Reached.lean) checks the scaled midpoint inequalities and selection identity. [Finite checks](checks.py) cover 413,280 cases with both list-length conventions, including endpoint ties, all score pairs subject to the tested layer and margin bounds on the chosen grids, balanced search versus counting, and the pivot rise. They also identify exactly 1,449,900 adjacent violations and check the two failure formulas above. These checks do not verify the gate count.
