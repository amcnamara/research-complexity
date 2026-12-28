# Two separate budgets

The observation limit concerns the **union of names at one time**. The bit bound concerns the **accumulation of absolute errors** over many uses of such unions. This distinction is essential because the computation can revisit the same observations many times.

## Names

Take the [checked scalar allowance](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#levels-and-costs) and [row experiment parameters](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/rows.md#conditional-limits) with extra room. Use

```math
 \begin{aligned}
 J&=j+2,\qquad L_0=2\lceil\log_2(6s+1)\rceil,\qquad
 t_*=\lceil\log_2(j+2)\rceil,\qquad m=\lceil(j+1)/t_*\rceil,\\[0pt]
 a&=10^5(J+1+(m+20)(L_0+1)),\\[0pt]
 h&=10^5(c+2)(2\lceil\log_2(2^{15}n)\rceil+2).
 \end{aligned}
```

It is sufficient to use

```math
 k\ge h+100(c+d+10)a+100 \qquad (1)
```

or full observations if this is larger than $n$. Here $d$ is the fixed exponent and $c$ the fixed port cost. Use the following accounting beyond the finite thresholds discussed below.

* The initial scalar inequality uses $h$ in the original law. Restricting to a corner and weighting costs at most two more positions. Each application of a missing local rule can be tested by adding the owner and one eligible tail. When many rules are needed simultaneously we bound their individual failure masses on common projections and sum. None of those extra tests has to be carried through a later step.
* In [the path proof](path.md#the-lists-to-be-charged) a persistent base includes the corner, the path of $`j+2`$ representatives, up to $`j+1`$ marked names and one cut reading. These fit in $`4(J+1)`$ positions, since each numerical time uses at most $`J+1`$ positions. A rank improvement keeps the old cut while testing the extra name and measuring the new cut, then projects away everything no longer needed. No succession of these cuts is retained. The count proof compares a pair of name times with the cut held fixed. The $q$ separate time masses in its sums do not cost $q$ paths at once.
* Count estimates are through external size $`3a`$, and moment estimates through external size $a$, including the persistent base. A wrong top is first restricted to its own reference, head, neighbour and strips with the base. The [list proof](prefix.md#retain-a-whole-list) then uses at most $m$ marker strips with one extra for replacement. The witnesses retained to invoke a moment fit through $a$. At a moment summand a pivot, up to $m$ farther markers, an arbitrary nearer cell and their strips fit with the earlier conditioning through $`3a`$ for invoking the count. In both estimates an allowance of $`20(J+1)+10(m+20)(L_0+1)`$ beyond the previous names covers references and strips, including trial directions. Once a bad top witness is bounded, its larger occurrences are bounded by projection. The list used for this purpose is never appended to the next tick's external observation.
* For jointly comparing a tuple at two times, allow $`20(J+1)+2000(3m+40)(L_0+1)`$ additional positions by [the transfer accounting](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/rows.md#cost-check). This includes adjacent time readings, the simultaneous orders of source and image tuples, heads and neighbours, and extra comparisons. The auxiliary time and strip estimates are proved with these terms retained. They use the [two directions of strip tests](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#horizontal-comparisons), at most two paths of length $`2L_0`$ for a short vertical return, and one or two prefixes of length at most $`J+1`$ for the clock. A short horizontal return keeps the closed list but needs strips only for a disputed member and its neighbour at a time. The multiplier word passes along two strips by testing each height's diamond separately. No calculation retains a rectangle of $J$ by $L_0$ cells.
* More explicitly, the last displayed allowance is less than $a$ and takes a conditioning through $`3a`$ to size below $`4a`$. For the nested justifications one can add that same allowance once each for index comparison, clock projection, a retained order-induction violation with the two endpoints of another step, prefix alignment, order transport, interval coverage, common-word testing, short returns and a disputed local inverse. These are successive types of tests, each with a bounded number of paths as above. Each use of the row or head identity adds an anchor, source and target and their local neighbours. Even allowing an extra $a$ per tape of the fixed power timer and $`(c+2)a`$ for tail and incidence tests fits (1). Physical tapes of the test routine are checked separately against the same indexed tag. Projections to fix an error event can keep the entire previously tested tuple. These estimates allow that extra copy too.

Thus the simultaneous names are covered even at a maximal external size. An assertion with a large external conditioning is either a count at that **same** conditioning, or a fact about a small observation already established and used by projection. In particular a wrong-top proof never starts by retaining an arbitrary external transcript of size $`3a`$ and then appealing to a moment only available through $a$.

Since $`s\le3(j+2)^d`$, $`n\le18c(j+2)^{2d}`$, $`m+20\le21(j+1)/t_*`$ and $`L_0\le2(5+dt_*)`$, the right hand side of (1) is at most an effective constant times $`j+1`$. Choose an integer multiplier at least this large. Use the [scalar size condition](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#choose-the-row), $`s\gt\max(2L_0,J)`$, $`s\ge64`$, $`m\ge2`$, and the [effective marker threshold](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#an-effective-cutoff) for the [physical marker estimate](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/clock.md#a-bound-on-actual-markers). Only the genuine comparison prefix uses that estimate. Increase the multiplier to reach full observations over the finite initial range, including the bit threshold below.

## Bits

Here is a deliberately loose degree bound to make effectivity explicit. Write $`M_*=9(6s+1)^4`$. For fixed scans and compiler every constant in the following estimates is effective. The estimates are independent of the multiplier used to make enough names available. They count only actually queried positions, always at most $n$.

An elementary operation is a sum of error estimates with fixed weights, an incidence change of summation, an insertion of a representative into a tested term, or a direct integral-gap inference. Bound the **logarithm** to base two of the loss factor for any fixed number of such operations by $`O(n^8)`$. Here are bounds verifying this convention.

1. An answer or adaptive record can be encoded in $`O(n^4)`$ bits as in [the mass accounting](loss.md#absolute-errors). To label terms before summation one can allow even $`O(n^2)`$ such records, for a tuple of at most $n$ named positions with their paths, positions on those paths, endpoint tests and refinements. In fact one union reading with its path and role indices usually suffices. Roots, times, markers and cuts range over at most $n$ names or times or $`M_*`$ residues, and the strip words have length $`O(\log n)`$. Thus even the redundant term labels cost $`O(n^6+n^2\log(M_*+1))`$ bits. A maximum over observations costs no addition at all. No sum uses sets of subsets of all transcripts as its indices.
2. Normalizations by factorials do not enlarge an error. The other numerical weights are counts, heights, timer values, digit and carry parameters, factorials and binomials with at most $n$ arguments or factors of polynomial magnitude in $n$, and the fixed degree clock powers. They have logarithms bounded by $`O(n^2)`$ for each displayed operation. The exceptional scalar strip only supplies the factor three. The one local determinant contributes at most $`(m+1)!\,2^{n(m+1)}`$, also with logarithm $`O(n^2)`$. Real feature counts in that argument enter the inequalities as variables. We do not use their reciprocal as a weight.
3. Combine losses along a derivation by **adding logarithms** on successive linear transformations. For a repetition of length $r$ with the uniform input-to-output loss $K$ per step, the recurrence in [rule 4](loss.md#absolute-errors) costs at most $`(r+1)(1+\log_2 K)`$ in this accounting. A sum over all choices in a single step costs the logarithm of their count. It does not create that many successive steps.

For clarity the following table overcounts depths by treating even some successive loops as nested. A factor in the right column multiplies the **logarithmic** cost. Constants are suppressed. The table groups operations at the same fixed outer observation.

| Repetition | Upper factor |
| --- | --- |
| Local path errors and two strip directions, then uncertainty on short returns | $`(n+1)^2`$ |
| Coverage recurrence on residues for the common word and for the full row, also usable for two-row comparison | $`(M_*+1)^3`$ |
| Initial setup updates, index masses, and comparison to an observed index | $`(n+1)^3`$ |
| Exposing a tuple, summing farther choices and calculating the binomial update at one transfer | $`(n+1)^3`$ |
| Replacing a farthest key | $`M_*+1`$ |
| Reindexing tuple coordinates and advancing one tick, then repeating through the clock | $`(n+1)^2`$ |
| Improving decision lists | $`s+j+2`$ |

The first line allows path length up to $n$ twice. A short closed list is checked by a sum over roots at a fixed list. Coverage for a horizontally invariant subset is one circuit of the residues. It is used for common fields, then the first and last endpoint comparisons, then for disagreement between the two time orders. A short horizontal return uses the same invariant-subset test separately. The clock's backwards-closed violations use a single prefix subtraction. The $d$ relays contribute only fixed depth. The repetitions on markers, names and times in the last four lines are exactly the displayed linear recurrences in [the reading proof](prefix.md) and [path proof](path.md). In particular the local determinant is applied to a **fresh absolute input error**, without putting its logarithm into the dimension of the minor. The outer list rank never enters the number of clock ticks.

Multiplying the right column into the elementary cost, allowing an extra constant for the final summation, gives

```math
 \log_2 K_{\rm total}
   \le O\!\left(n^8(n+1)^{11}(M_*+1)^4\right)=O(n^{35}).
```

This uses just $`s\le n`$ and $`s+j+2=O(n)`$. Here $`K_{\rm total}`$ includes the original and weighted mass sums and the passage to $`1\le K_{\rm total}Q`$ on rejection. All factors are upper bounds from finite alphabets, path lengths, direct sums and the displayed recurrences. To compute a threshold one may count the fixed fields in the redundant record bounds, use products of the stated cardinalities for each sum, and the recurrence bound at each line. No unknown rate of convergence or smallest supported atom enters. The degree slack therefore allows $`K_{\rm total}\le 2^{n^{40}}`$ beyond an effective finite threshold. The integer 40 is only a convenient exponent.
