# How much value rank is visible near one balanced tie?

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** The leading lower bound on value rank already holds in an arbitrarily small neighborhood of a single price, even if the graph only has to cover a shrinking fraction of the middle labels there. For polynomially many comparisons one may sample just one suitably chosen price per label and obtain disjoint batches of almost optimal leading size, each giving independent rows. All batches may reuse the same columns. This leaves unrestricted superpolynomial growth of $`L(k)`$ open.

## Quantifiers

Use the [exact model](../../../SPRINT.md) with zero, height price $a$ and base prices $y$ for singles and distinct pairs. Count each physical binary addition and maximum once, including discarded wires, with unlimited reuse and no output requirement. Write $`D_K=1+K(K+1)/2`$, $`H_x=(1,-p(x))`$ for the singleton and pair indicators $p(x)$ of a binary word, and $`h_x(w)=H_x\cdot w`$ at $`w=(a,y)`$. A high price has nonnegative gaps. A simple wall has exactly one zero. Coverage requires an actual nonpoint maximum face on generic simple walls, with only the prescribed proper within-wire cuts removed.

Write $`\Lambda_K`$ for the words of weight $`t_K=\lceil K/2\rceil`$. Fix any high price $c$ whose zero labels are exactly $`\Lambda_k`$ and any open neighborhood of it. A prefix of the graph may have fixed point faces throughout this neighborhood. For instance take [BUILD's price](../tickets/ac-build/repairs.md#one-region-for-the-whole-middle-layer) with gaps

```math
            (t_k-\textstyle\sum_i x_i)(t_k-\textstyle\sum_i b_i x_i)
```

for generic coefficients near one. This puts any finite bank of two-coordinate subgraphs, including the precision control, in one linearity region for large $k$. Indeed every two distinct price coordinates are nonproportional affine forms of the coefficients, and all gaps off the layer are positive.

Let $`g\ge1`$ count maxima after that prefix, at arbitrary depth. Let $`Y\subseteq\Lambda_k`$ have relative density $`\alpha`$. Require exact coverage only on the selected simple walls in the neighborhood. On any dense sample of those portions take the real rank $r$ of the wire values as functions modulo the raw price columns. No height readings are used. The prefix adds zero to this rank and $`r\le g`$. All physical costs remain in the original model.

**Claim.** With logs to base two unless marked otherwise, put $`B=1+\log(2g)`$ and $`H=\lceil\log(k/B)\rceil`$. Uniformly as $`H\to\infty`$,

```math
       \alpha\ge 1/H\qquad\Longrightarrow\qquad
       r\ge \tfrac12 k^2(H-O(\log H)).                              \qquad (1)
```

For polynomial $g$ this gives the leading term $`\tfrac12 k^2\log k`$. For fixed positive density a bound $`r\le(\tfrac12-\epsilon)k^2\log k`$ with fixed $`0\lt\epsilon\lt1/2`$ forces $`g\ge 2^{k^{2\epsilon-o(1)}}`$. Indeed (1) bounds $H$ from above along every subsequence on which it diverges, and bounded $H$ already forces exponential cost.

In a full cover take $R$ to be the floor of the right hand side of (1) with a sufficiently large absolute constant in the error. While the remaining labels have density at least $`1/H`$, a sample from one remaining label can increase the row rank of any unfinished batch of fewer than $`D_k+R`$ independent rows. The whole remaining sample has at least this rank including raw columns, since open pieces of two distinct walls span price space. Remove that label and begin a new batch whenever the current one fills. Thus one price per distinct label suffices for disjoint batches of $`D_k+R`$ independent rows, leaving at most $`|\Lambda_k|/H+D_k+R`$ labels unused. Each full batch has rank at least $R$ modulo raw columns. Prices can be chosen generically at arbitrarily small positive normalized margins by shrinking around $c$. The [arbitrary patch estimate](wall-directions.md) applies to a different quantifier, with one prescribed open patch per word. Here the observation set is dense near the common tie before the rows are chosen.

## Passage to a layer

Expose at $c$, keeping the graph of face supports on directions and bypassing strict maxima. The prefix is now linear. Work on the high cone defined by the layer alone, ignoring all other labels. For a direction $v$ simple there at a selected word, $`c+\delta v`$ is simple at that word in the original neighborhood for sufficiently small positive $`\delta`$. Every fixed value relation there extends by continuity to the whole selected portion and to $c$. Its right derivative gives the same relation on the new supports, since supports are finite maxima of linear forms. Hence rank cannot increase.

On a generic wall a nonpoint face has positive height width, since slope differences there are parallel to $H_x$. This property for some wire persists at a limit by finiteness of the graph and vertex sets. For small positive steps the faces are successive exposures. Width descends through a bypass to its child and through a sum to at least one child, so a surviving maximum supplies the required face. These arguments also apply to limits on several selected walls, or to any tie including one selected word. To approach through that word's simple wall add a small Hamming distance from it to all gaps, a legal affine penalty, then avoid the proper cuts there.

At a current size $K$ we therefore have a graph covering the selected layer walls, raw linear forms, and the rank on these walls. In physical order choose a basis of maximum values modulo the raw forms. Express every remaining wire using earlier basis values and raw forms. Record left strict, tie or right strict only at the basis maxima.

**Three prices.** As in the [boundary argument](value-rank.md), at three layer prices $`w,w',w''`$ in the closure of the selected walls with the same record, the nonzero pairs

```math
                      (h_x(w'),h_x(w''))
```

from selected words tight at $w$ give at most $2g$ rays. To see this, approach along such a word's simple wall keeping all strict signs of $w$. On an open patch with fixed attaining choices the first nonpoint maximum offers two slopes differing by a nonzero multiple of $H_x$. For a nonzero pair some resolution must mispredict a wire value at one of the two other prices. The first mismatch is a maximum. Its chosen slot attains at $w$, so at a basis maximum it would attain at both other prices by the record. At a nonbasis mismatch subtract from its resolved slope its fixed expression in raw and earlier basis slopes. This vanishes on the open patch, hence is a multiple of $H_x$. Evaluating at both test prices gives the negatives of the actual chosen slot slacks by minimality of the mismatch. This slot thus determines one ray. The argument allows the first contact and all trace choices to vary with the word.

## Centers preserving a whole smaller layer

Keep $B,H$ fixed. While $`K\ge k/H`$ set

```math
\begin{aligned}
 b&=2\lceil BH^{12}\rceil,\quad
 \ell=\left\lfloor (K-\lceil K/H^6\rceil)/b\right\rfloor,\quad n=b\ell,\\[0pt]
 d&=\lceil\log(\ell+1)\rceil,\qquad m=K-n-2bd-2 .
\end{aligned}
```

Uniformly $`\log\ell=H-O(\log H)`$, $`bd=o(K/H^6)`$, $`m\sim K/H^6`$ and $`n\sim K`$, since $`K/B`$ lies between $`2^{H-1}/H`$ and $`2^H`$. Partition positions into $b$ payload blocks of length $`\ell`$, $m$ selectors $y_i$, two fillers $f$, and $d$ pairs of counter bits per block. Each pair must sum to one. First bits encode a binary integer $`0\le u_j\le2\ell`$ in each block. Fix a selector mask of weight $`W=\lceil m/2\rceil`$. Write $z_i$ for the affine indicator of disagreement with the mask and $`z=\sum z_i`$.

With $`Q=\ell!`$ take all $`Q^{mb}`$ arrays of rank permutations $`\pi_{ij}`$. For payload bits $`x_{jh}`$ with block sums $s_j$ prescribe the gap

```math
\begin{aligned}
 \sum_j A_j\bigg(&u_j^2-2u_js_j+2\ell(1-z)u_j+
       \sum_{i,h}(2\pi_{ij}(h)-1)z_ix_{jh}
                   +8\ell^2\binom z2\bigg)\\[0pt]
 &+\sum_{\text{pairs }p,q}(p+q-1)^2+(|y|+|f|-W-1)^2 .
\end{aligned}
```

In this display $y$ denotes only selector bits and $`|f|`$ counts the ones among the two fillers. These are quadratic prices with positive weights fixed below. For $z=0$ the blocks vanish exactly at zero counters regardless of payload. For $z=1$ at row $i$, the least sum of $s$ distinct positive odds is $s^2$, so equality requires and suffices for a prefix of each order with $`u_j=s_j`$. For $`z\ge2`$ each block divided by $`\ell^2`$ is at least $`-1-4(z-1)+4z(z-1)\gt0`$. The last square allows one filler at the mask and either zero or two after a single flip. Since $`t_K=n/2+bd+W+1`$, all tight layer labels project to the smaller layer, and every smaller label has a fixed extension using the mask, zero counters and a specified single filler.

Permute all $K$ positions together. Select a smaller label if its fixed extension is selected. This set is independent of the permutation array of ranks. Whenever nonempty, all centers are in the closure needed above. Expose at any center and project to height and payload. For any smaller selected simple direction, a small step along its zero lift stays on the boundary with that designated extension tight. Other extensions may tie. The Hamming perturbation, width and derivative arguments still apply, since projection retains height and commutes with second exposure along the lift. The new graph covers the selected smaller walls. If $T$ basis comparisons are strict at the center, their derivatives are those of earlier inputs. Eliminating them in order from the differentiated relations gives

```math
                         r_{\rm next}\le r_{\rm current}-T .            \qquad (2)
```

## Counting with missing labels

Pair the $b$ blocks. For one selector flip in row $i$, take tight prefixes of complementary lengths $`u,\ell-u`$ in each pair, with the prescribed counters and fillers. Independently per pair sample $u$ from the equal mixture of the two endpoints with probability $`1-\theta`$, and uniformly from all lengths otherwise, where $`\theta=H^{-3}`$. Let $d_i$ be the probability of a selected label for this center and row. Call the row good there if $`d_i\ge\tau/2`$, with $`\tau=H^{-2}`$.

For three rank permutations in a block, list the gap pairs of all first-order prefixes at the other two orders before weighting. These are twice the partial sums of the rank differences from the first order in its own sequence. Call the triple dispersed if no line through zero contains more than a $`1-\theta`$ fraction of the list, including the empty prefix.

Take three centers with a common record and a row good at the first. For any two test choices giving total pairs on the same line, the two pairs in each block must also be collinear. Indeed an independent block would give a nonzero coefficient of $`A_j^2`$ in the determinant of the totals. Fix positive weights once avoiding all finitely many such nonzero polynomials over all tests and triples. Thus within one total line all possible lengths in a dispersed block map into one block line, even allowing zeros. Its probability is at most $`1-\theta^2`$ by the uniform component, also for reflected lengths. If $l$ blocks are dispersed, at least $l/2$ independent block pairs are constrained. The slot bound including an extra line for zero gives

```math
 \tau/2\le(2g+1)(1-\theta^2)^{l/2},
 \qquad l\le J=\left\lceil 2\theta^{-2}\ln(2(2g+1)/\tau)\right\rceil .
```

A set of permutations without any dispersed ordered triple has size at most $A$ with $`\log A=O(\ell+\theta\ell\log\ell)=O(\ell)`$. Indeed, if all are within $`4\theta(\ell+1)`$ symbol differences of the first, count subsets of positions and assign the exceptional ranks freely. Otherwise fix two farther apart. For every third, some line contains all but $`\theta(\ell+1)`$ cumulative pairs. It has a point with nonzero first coordinate, since otherwise consecutive differences give at most $`2\theta(\ell+1)`$ disagreements between the first two. Its slope has polynomially many possibilities from integers of magnitude $`O(\ell^2)`$. Consecutive points on the line determine the third rank from the first two and the slope except on at most $`2\theta(\ell+1)`$ positions. The same subset count proves the bound.

Within one record the row strings of centers good in that row number at most $`(A+1)^b Q^{3J}`$. Induct on length. Count the first $A$ last-symbol choices per prefix freely. The excess is at most the number of dispersed ordered triples available at that prefix, by deleting one member at a time until none remain. For each fixed triple the prefixes allowing it have budget $J-1$ by appending it to any three prefixes. For zero budget no such prefix exists. Otherwise multiplying the shorter bound with budget $J-1$ by $Q^3$ accounts for at most one more copy of the shorter bound with budget $J$.

Let $e$ be the fraction of bad center-row incidences, setting $e=1$ if current density is below $`\tau`$. If $`e\lt1/4`$, at least half the centers have at most $2em$ bad rows. Let $T$ now be the maximum strict basis count over centers and $`D=1+mb(\ell-1)`$, bounding their span by fixed rank sums. There are at most $`2^T\binom{D+T}D`$ records. Indeed a binary completion makes the basis gaps linear via substitution of basis choices and nonbasis relations. Their nonzero supports of size at most $T$ have at most the indicated binomial count by splitting on one form, decreasing dimension on zero and budget otherwise. Each record admits at least a $`2^{-T}`$ fraction of completions, as in [strict profiles](strict.md). Counting bad-row masks gives

```math
 Q^{mb}/2\le 2^T\binom{D+T}D\,2^m Q^{2emb}
                \left((A+1)^b Q^{3J}\right)^m .
```

Here $`J/b=O(H^{-6}(1+\log H))`$. For $`T\le mnH`$ the log binomial is $`O(mn\log H)`$ by the elementary factorial bound. Using $`\log Q=\ell\log\ell-O(\ell)`$ yields $`T\ge mn(H-O(\log H)-O(eH))`$, immediate also for larger $T$. Since $`mn/((K^2-n^2)/2)=1-O(H^{-6})`$ uniformly, (2) at a maximizing center gives a drop at least

```math
              \tfrac12(K^2-n^2)(H-C\log H-CeH) .                       \qquad (3)
```

Choose the absolute constant $C$ large enough that nonincrease suffices when $`e\ge1/4`$. We only need (3) for nonempty descendants.

## Why a random permutation suffices

Fix a node of the reduction, hence its selected set of density $a_0$, and permute the positions uniformly. For each fixed center and row, $`\mathbb E d_i=a_0`$. We claim

```math
                       \mathrm{Var}(d_i)=O(H^{-6}).               \qquad (4)
```

Here is an elementary version of the needed slice averaging argument. Put $`t=t_K`$. On the uniform layer of $t$-subsets let $P_j$ average over neighbors with intersection $j$. On mean-zero functions its operator norm is at most

```math
              O\left(|j-t^2/K|/K+K^{-1/2}\right).                       \qquad (5)
```

Indeed filter functions by the span of membership monomials of degree at most $q$, up to $`\min(t,K-t)`$ where they span everything by using a set or its complement. The averaging is self-adjoint. A degree $q$ monomial is sent to a function of the count on those $q$ positions, hence to a multilinear polynomial on the positions with a top coefficient common to every such monomial by symmetry. Consequently on the orthogonal difference at each degree it acts by a scalar. Test that scalar on the product of $q$ bit differences on disjoint pairs, orthogonal to lower degrees by swapping an untouched pair. Evaluate at a word containing exactly the first member of each pair and fill the remaining positions to weight $t$.

A neighbor samples $j$ members from inside and $t-j$ from outside independently without replacement. For $`1\le q\le\lfloor\sqrt K\rfloor`$, condition on the first $q-1$ pairs. The conditional mean of the last difference differs from $`j/t-(t-j)/(K-t)`$ by $`O(K^{-1/2})`$ uniformly, and the preceding product has magnitude at most one. This gives (5). For higher degrees a nonzero product requires all first $`\lfloor\sqrt K\rfloor`$ pairs to split. If $`|j-t^2/K|\le K/32`$ and $K$ is large, both conditional inclusion probabilities stay in $`[1/4,3/4]`$ throughout these steps. Conditional independence gives split probability at most $`5/8`$ each time. For larger deviations the trivial norm bound one suffices.

Draw two independent test labels before rotating. Conditional on intersection $j$, their common rotation gives a uniform ordered pair at that intersection. Thus (4) follows by applying (5) to the centered selected-set indicator and averaging. In detail, each payload bit has inclusion probability within $`\theta/2`$ of half, with exactly half the payload bits set in every draw. Summing the squares of these probabilities gives expected payload overlap $`n/4+O(n\theta^2)`$. Independence across block pairs gives expected absolute fluctuation $`O(\ell\sqrt b)`$ by the variance bound. The rest contributes at most $K-n$ and $`t^2/K=K/4+O(1)`$. The average in (5) is therefore

```math
              O(\theta^2+b^{-1/2}+(K-n)/K+K^{-1/2})=O(H^{-6}).
```

When $`a_0\ge\tau`$ a bad row deviates by at least $`\tau/2`$. Chebyshev and averaging over the fixed arrays and rows give conditional expected $`e=O(H^{-2})`$. There is no need for simultaneous concentration over all centers.

## Weighting the paths

Independently permute positions at each reduction, then use a maximizing center. Continue the label process even on empty sets. The size sequence is deterministic. Densities form a martingale because each canonical extension rotates uniformly on the parent layer, and the maximizing choice has no effect on these extensions. Let $Z$ be the terminal density when the size first falls below $`k/H`$. Then $`\mathbb E Z=\alpha`$. At each step,

```math
                  \mathbb E[Ze]\le\tau+O(H^{-2}).
```

Indeed at nodes below threshold the conditional mean of $Z$ is below threshold. At all others use $`Z\le1`$ and the expected bad fraction. This avoids conditioning the next permutation on retention of a large descendant.

Multiply (3) along each path by $Z$ and sum the drops. Paths with positive weight have nonempty descendants at every step. Take expectations, then divide by $`\alpha\ge1/H`$. The loss inside the parentheses from $eH$ averages to $O(1)$, and the differences of squares telescope leaving at most $`k^2/H^2`$ at the end. Nonnegative final rank proves (1).

## Evidence and boundary of the result

The comparison is with [value rank](value-rank.md) at `0efd26c263c2bf72a72c94051cdb4ae1cb9a4dc8`, [arbitrary patches](wall-directions.md) at `711844780eff717548d8eee5c3bdeff041432448` and [BUILD](../tickets/ac-build/repairs.md) at `295ad06ef56a1fa1d7df17912c4d9484b592f5d0`. The balanced counters, dispersed prefix count with missing labels and weighting by terminal density are the proposed extension. The slice calculation uses the standard intersection operators of the Johnson scheme, with the estimate proved above. No external compiler or sensitivity theorem is assumed. Priority and independent review of this extension are open. The [linked review](../tickets/ac-check-projection/review.md) concerns a separate obstruction on a large graph.

Exact subtraction gives no extra charge. Approximation that misses thin walls cannot be substituted for contact. Multiple witnesses and arbitrarily many irrelevant breaks are permitted. A direct terminal comparison for every label has zero value rank on the high boundary after quotienting by raw forms, with exponentially many maxima. Conversely a single collection of columns can have full rank in many disjoint row batches. An unrestricted gain would require a bound on such simultaneous reuse in cheap graphs or another cost. There is no class implication.

[Lean](SliceRecords.lean) checks ten local facts on the selector cases, consecutive differences, the row count arithmetic, split and overlap estimates, bad rows and weighted summation. The geometric reductions, probabilistic argument, counting applications and asymptotics are written proofs. The [finite tests](slice_records.py) cover 98,304 binary assignments at two sizes, 13,824 permutation triples, 12,236 slice character equations and 1,440 weighted paths. The earlier [slot fixtures](value_rank.py) are replayed separately. These are component checks only.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/slice_records.py"
python3 -B "$D/value_rank.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports/SliceRecords.lean")
```
