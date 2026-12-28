# Counting large monotone rows without a bound on input exposure

28 December 2026 · Supervisor deduction · [Decision](../../../../../OBLIGATIONS.md) · candidate

**Receiving decision.** Retain [PRIOR's exchange test](https://github.com/amcnamara/research-complexity/blob/86e6266ef53b7a99813dbabfef9ea826bacb4c63/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-panels/exposure.md). One can drop both the maximum row size and the exposure assumption under the CLOCK address bound. The argument below fixes the same input positions across the entire family. It uses concentration only for rows with few dependencies. This also locates many maps with a positive fraction of large rows.

## Statement

Take $`N=2^n`$, dyadic $`q=2^b\ge16`$, $`2q\mid N`$ and $`0\lt\delta\le1`$. Each of $M\ge1$ fixed maps has $N$ monotone Boolean rows on the same $N$ input bits. For each pair of strings with equal weight in $`[N/4,3N/4]`$ and relative Hamming distance $1/q$, suppose some map separates their outputs by relative distance at least $\delta$. Use the finite condition
```math
 4M(N+1)^3 \exp\left(-\frac{2\delta^2 N}{441 M q^2}\right)\lt 1.
 \qquad (1)
```
For each map erase **any fixed** set of at most $`\delta N/4`$ rows. Call a surviving row large if it depends on at least $`(\delta q/8)^2`$ distinct inputs in the original function. A dependency means that changing this input alone can change the row on some assignment. Then the maps with at least $`5\delta N/12`$ surviving large rows contain, between them, at least
```math
 \frac{35}{256}\delta qN\gt\frac{\delta qN}{8}
 \qquad (2)
```
such rows, counted with their map indices. In particular there are at least $`\delta q/8`$ such maps and at least $`\delta^3 q^3 N/512`$ incidences between large rows and distinct input positions.

For fixed $\delta$ and [CLOCK's address range](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md), $`M\le2^{20b+O(\log^2(n+2))}`$, $`b=\lceil\tau n\rceil`$, $`0\lt\tau\le1/128`$, one has $`M q^2\log(M(N+1))\le N^{22/128+o(1)}`$. Thus (1) holds eventually. The conclusion is compatible with $q^4$ leaves.

## A common restriction

Count the total $I$ of incidences of unremoved **small** rows across all maps. It is at most $`MN\delta^2 q^2/64`$. Choose the $N/8$ most frequent input positions in this count, breaking ties once. Fix half of them to zero and half to one. The remaining $B=7N/8$ positions have at most $`8I/N\le Mq^2`$ incidences each, even across the full family of small rows. This counts accesses before restriction, so any simplifications merely reduce the bound.

Set $a=N/(2q)$. Partition the interval $`[B/4,3B/4]`$ into $`7q/16`$ consecutive intervals $`[w-a,w+a]`$. For each midpoint $w$, choose two random subsets of the free positions of size $w$ with intersection of size $w-a$, uniformly over such pairs. Adjoin the same fixed bits on both sides. The original weights are $`w+N/16`$ and the relative distance is exactly $1/q$. All these pairs are covered by the hypothesis.

## Concentrating just the small rows

First draw the $B$ free coordinate pairs independently, with probabilities for $00,01,10,11$ proportional to
```math
 (B-w-a,\ a,\ a,\ w-a).
```
These are the desired expected counts. The intersection and union of the two free supports have product laws of densities $`(w-a)/B`$ and $`(w+a)/B`$. A monotone row can disagree only if its values on the intersection and union differ.

For the restricted row let $g(z)$ be its mean at product density $z$ on its $t$ remaining arguments. Differentiating the finite sum over words gives
```math
 z(1-z)g'(z)=\mathrm{Cov}_z(f,H),\qquad H=\text{number of ones on these arguments}.
```
Since $`\mathrm{Var}_z(H)=tz(1-z)`$ and $`\mathrm{Var}_z(f)\le1/4`$, we have $`0\le g'(z)\le2\sqrt t`$ on $`[1/4,3/4]`$. A small row therefore has disagreement probability at most
```math
 2\sqrt t\,\frac{2a}{B}\le \frac{2\delta}{7}.
```

For a fixed map use the $N$ disagreement indicators with constants zero outside the surviving small rows. Every independent input pair is used at most $`Mq^2`$ times. By [Gavinsky, Lovett, Saks and Srinivasan, Theorem 1.1](https://arxiv.org/pdf/1205.1478#page=2) the probability that the average exceeds $`2\delta/7+\delta/21=\delta/3`$ is at most the exponential in (1). In natural logarithms the binary divergence from the mean is at least twice the squared gap, by its second derivative of at least four in the first argument. Zero mean is immediate. Equivalently use the [product proof](quarter.md#from-independent-draws-to-exact-balance) with a tilt at this threshold.

The expected integer count vector is a multinomial mode. Moving one occurrence from a coordinate above target to one below target increases probability by the ratio of the old first count to its target times the ratio of the second target to its incremented count. Thus the exact target has probability at least $`(B+1)^{-3}`$. Condition on it to recover the specified uniform pair. By (1) and a union bound over maps, with probability at least $3/4$ **all** small-row distances, normalized by $N$, are at most $\delta/3$. This holds separately at each midpoint. We do not need a common permutation across midpoints.

## Charging large rows

On this event some original map separates the pair. Erasures cost at most $\delta/4$ there. Its surviving large rows account for at least $`\delta-\delta/4-\delta/3=5\delta/12`$ in normalized disagreement. In particular the map belongs to the fixed subfamily with at least $`5\delta N/12`$ surviving large rows. The expected sum over that subfamily of normalized large-row disagreements is at least $`(3/4)(5\delta/12)=5\delta/16`$. This step needs no concentration for a large row.

For any such row write $\mu_j$ for its mean on the uniform free slice of weight $j$ with the fixed bits adjoined. Its expected disagreement for the exact pair is at most $`\mu_{w+a}-\mu_{w-a}`$ by monotonicity and the uniformity of intersection and union. Each row pays at most one in total when summing these nonnegative differences over the partition, since the restriction is identical at every midpoint. Reversing summation therefore gives (2) from $`(7q/16)(5\delta/16)`$.

## Comparison and checks

[Gopalan and Guruswami, Definition 8 and Lemma 11, pp. 9–10](https://www.cs.cmu.edu/~venkatg/pubs/papers/det-NP-journal.pdf#page=9) use neighbourhoods of size $`\Theta(\log n)`$ at $N=2^n$ before the inner operation. Those rows cannot meet the separation requirement here unchanged, even if grouped into arbitrary fixed panels of the allowed count. Their stated distance scale differs. [PRIOR's literal comparison](https://github.com/amcnamara/research-complexity/blob/50a8b16a1a08ca01f95c17c81ee7621e228874c2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-panels/sources.md) remains separate. The proof concerns the cost of this representation. It gives no requirement on arbitrary decoders seeing source code or on graph decision time.

[UnrestrictedRows.lean](UnrestrictedRows.lean) verifies five arithmetic implications. The four [original declarations](https://github.com/amcnamara/research-complexity/blob/86e6266ef53b7a99813dbabfef9ea826bacb4c63/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-panels/Exposure.lean) also passed at trust zero with warnings as errors. [unrestricted_rows.py](unrestricted_rows.py) checks 1,773 product derivative cases and 296 threshold telescopes. Its deliberately concentrated family goes from maximum exposure 49,152 to 120 on the remaining variables. Run `python3 -B unrestricted_rows.py` here. The original exchange replay passed 6,698 slope checks and 120,960 permutations. All finite checks are local controls. The asymptotic application and probability arguments are by hand. Independent review and priority are open.
