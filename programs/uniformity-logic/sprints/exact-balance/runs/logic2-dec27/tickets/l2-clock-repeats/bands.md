# One consistent sequence with a short record per band

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Premise, syntax and counts](windows.md) · [Fitting inequalities](Fit.lean) · [Finite checks](bands.py)

**Normal form at the same coefficient.** Assume exactly [the image and the pointwise hypothesis (2)](windows.md#premise-and-coordinates). Use $`q=q_\ell`$, $`J=2^\ell`$, $`W_\ell`$, $`\varepsilon_\ell`$ and the raw rate $`\mu`$ from that proof. Write

```math
 \gamma=\frac{\mu}{3-\mu}\simeq0.475,\qquad
 s=(a-\lfloor\log_2\ell\rfloor)_+ .
```

One may require all horizons to use prefixes of **one fixed sequence of zeros and ones**. There is a uniform polynomial transformation of the premise procedure with the following simultaneous properties.

* The computable short-history contributions are exact. All other predicted jumps occur on syntactically valid index positions in the image polynomial. For all large bands they avoid **every** position with
```math
 (1-\mu)k+s/2\ \ge\ q.
 \qquad (8)
```
* Beyond the short part, one record per band of length at most
```math
 2^{\gamma q-\Omega(\sqrt q)}\ \text{bits}
 \qquad (9)
```
  specifies **all** positions and values. The records are computed in time $`2^{O(\ell+1)}`$ per band with a common exponent. They are internal computed data. No advice is supplied.
* A second version preserves (9) and forces **all** residual window readings (4) above the [leading cutoff (1)](windows.md) to zero. It uses some positions with invalid frames for the displaced jumps. It still gives consistent prefixes with increments zero or one, supported at values of $S$. The premise only asks for integer estimates.

A zero in the first version at an omitted position is a prediction. It need not equal the true answer. The result bounds what can be forced from prefix accuracy and syntax. It does not assert that the records contain no indirect information about omitted computations.

## Which positions can be discarded

For $k$-bit valid tables there are at most $`2^{\mu k-c_0\sqrt k}`$ spellings up to a fixed constant, with $`c_0\gt0`$, by [the count with incomplete fields](windows.md#counting-full-and-partial-spellings). The full residual capacity in the band is $`O(W_\ell)`$ by (3) and summation. When $`k\ge30q`$ discard all residuals. The resulting missing total is $`O(\varepsilon_\ell)`$ since $`30(1-\mu)\gt1`$ by the [rational tests](Windows.lean). For $`k\lt30q`$ use (8), replacing $`\mu`$ in the actual test by the lower estimate $`j/q`$ computed in [the cutoff proof](windows.md#sharp-cost-and-horizons). This only enlarges the discard set, by $`O(1)`$ in the exponent. Use the construction for $`q\ge1`$.

For a nonempty discarded subset of one such table at fixed $k$, use $`H_*`$ in (3). If $`s=0`$ at its least deadline then $`(1-\mu)k\ge q-O(1)`$ and (3) gives a bound. If $`s\gt0`$ use $`\sqrt{\ell/H_*}\le\sqrt2\,2^{-s/2}`$. In both cases the discarded population divided by $`W_\ell`$ is at most

```math
 O\left(\sqrt{k+1}\,2^{-k}2^{-q+(1-\mu)k}\right).
```

After multiplying by the number of spellings the remaining series $`\sum_k\sqrt{k+1}\,2^{-c_0\sqrt k}`$ converges. Thus replacing **all** those residuals by zeros changes even the final total by only $`O(\varepsilon_\ell)`$ per band. This is a joint price for all literal aliases and all data lengths. It does not use the number of distinct semantic predicates.

For comparison the total omitted under a rectangular rule $`k\ge K`$, $`s\ge S_0`$ for nonnegative integers $`K,S_0=O(q)`$ with $`K\to\infty`$ can be as large as

```math
 W_\ell\, 2^{-(1-\mu)K-S_0/2-\Theta(\sqrt K)} .
```

The middle and last bounds of (3) give the upper order. The waiting family at $`k=K`$ and exponent $`\lceil\log_2\ell\rceil+S_0`$ or one higher gives the lower order on the complete instance. This is the cost of deletion in **total count**. Relocating mass can be cheaper for mean error.

## Grouping and quantizing what remains

Put $`t=\lceil q/(3-j/q)\rceil=q/(3-\mu)+O(1)`$. In a fixed band form an ordered list of groups of all retained potential positions, without deciding their actual success.

1. At widths $`k\lt t`$ use one group per literal bin.
2. At $`t\le k\lt30q`$ use one group per $k$ and initial $`t-1`$ bits of the literal table. Keep the remaining literal bits arbitrary within the group.

Keep groups with at least one retained position. They occupy disjoint index intervals. For small widths the sum of counts through $t$ is at most $`2^{\mu t-\Omega(\sqrt t)}`$ by splitting at $`t/2`$ and absorbing polynomial factors. For larger widths use the [prefix count](windows.md#counting-full-and-partial-spellings) with maximum length $`30q=O(t-1)`$ eventually. Hence the number $g$ of groups satisfies

```math
 g\le 2^{\mu t-\Omega(\sqrt t)}=2^{\gamma q-\Omega(\sqrt q)} .
 \qquad (10)
```

For each group the record gives a **multiple** of a unit $U$ specifying a count from zero to the number of available positions. Use

```math
 U=2^{\max(0,\lfloor(\ell-\lfloor\log_2\ell\rfloor)/2\rfloor-2q)} .
```

Eventually $`U=\Theta(W_\ell 2^{-2q})`$. The capacity bound $`O(W_\ell)`$ implies that the multiple's integer index needs only $`O(q+1)`$ bits. Fixed field lengths can be computed from the group's capacity by counting its permitted positions. Group order, capacities and the unit depend only on syntax and parameters. The total record length satisfies (9). The first version decodes each count by placing unit jumps at the **first** that many retained positions of its group. No invalid index or known short position is used.

**Existence of a close record.** For comparison only, round each true retained group total down to a multiple of $U$. Rounding loses at most $`gU=O(\varepsilon_\ell)`$ in total. The error of deleting these successes is bounded by that number at every position. Compare the remaining successes with the decoded placement of the same counts. Moving one jump between positions $`u,v`$ costs at most $`|u-v|`$ in the sum of absolute prefix discrepancies over any interval of arguments. This also bounds a partial move through a horizon.

For $`k\lt t`$, move both configurations through the bin's right endpoint. For each data length $`n'`$ the index distance to that edge is at most $`D/2^{n'}`$ because of the $`n'`$ leading ones of the word frame. Each placement uses at most $`2^{n'}`$ such indices. The [placement calculation](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/batch.md#placement-and-the-cost-of-the-whole-batch) gives $`O(J^p(\ell+1))`$ summed over these bins, using disjointness and the upper bound on consecutive size gaps.

For $`k\ge t`$ the first $`1+k+1+(t-1)`$ bits of the numeral are fixed. A group has physical diameter $`O(J^p 2^{-k-t})`$. Its entire mass may move that far. By (3) and the full spelling bound, the sum of displacement costs divided by $`J^p W_\ell`$ is at most

```math
 C_1\sum_{k\ge t} 2^{-k-t}2^{-k}\sqrt{k+1}\ 2^{\mu k-c_0\sqrt k}
 \le 2^{-(3-\mu)t-\Omega(\sqrt t)}=O(2^{-q}).
 \qquad (11)
```

This calculation is the reason for the depth in (10). It charges the $`2^{-k}`$ strip width, the $`2^{-(t-1)}`$ fraction of that strip and the $`2^{-k}`$ mass per spelling. In total, on any interval of length $`O(J^p)`$ the comparison record's local cumulative error is $`O(J^p\varepsilon_\ell)`$. The short-width displacement is absorbed since $`q=o(\log_2\ell)`$.

**Version with zero window readings.** For each group at $`k\ge t`$ place its count instead in the last half of the final literal bin of the group, still at distinct values of $S$. The group contains both possible last bits and its final literal ends in one. This half is invalid and is past all the upper windows in the group, which stop within the first quarter of the relevant odd bin. Its $`2^{\ell-2k-2}`$ positions exceed the entire $`O(W_\ell)`$ residual capacity eventually since $`k\lt30q`$. The displacement bound (11) still applies. No other group uses these positions. The predictions at both windows then differ only by the known short part. This is a separate realization of the record format, fitted with its own placement rule. It retains the deletion of actual wide and late valid positions in (8).


## Computing the record without the true counts

Choose one fixed $`h_0`$ large enough that $`2^{p\ell+h_0}\gt S(3J)`$ for every band. Fit only on

```math
 I_\ell=[S(J),S(3J)),\qquad
 I_\ell^-=[S(J),S(3J/2)),\qquad
 I_\ell^+=[S(2J),S(3J)).
```

Each interval has length $`\Theta(J^p)`$. There are no true or candidate jumps in the two margins $`I_\ell^-,I_\ell^+`$. They are first halves of index bands, with the first bit after the sentinel equal to zero, hence no valid table length. In the second version all extra jumps are still in the positive table-length strips. Work with only this band's residual prefix, initialized to zero before the band and continued constantly to the right. Denote the true such function by $`F_\ell`$ and a record's function by $`G_\ell`$.

Take the input array at the **canonical** horizon $`2^{p\ell+h_0}`$ and subtract the entire computable short prefix $B$. Its restriction $A$ to $`I_\ell`$ satisfies

```math
 \|A-(z+F_\ell)\|_1=O(J^p\varepsilon_\ell),
```

where $z$ is the actual earlier residual total, an unknown integer in $`[0,J]`$. Here the norm is a sum on $`I_\ell`$. This uses the full absolute error in (2) at the chosen horizon, with $`L(p\ell+h_0)=L(\ell)+O(1)`$. No local distribution of errors is assumed. Minimize

```math
 \|A-(v+G_\ell)\|_1
```

over every candidate record and every integer $`0\le v\le J`$, with lexicographic ties. The comparison record with $`v=z`$ proves an objective $`O(J^p\varepsilon_\ell)`$. Thus the fitted function and the truth have distance $`O(J^p\varepsilon_\ell)`$ by the triangle inequality. On the first margin their difference is $`v-z`$. On the last it is $`v-z`$ plus the difference of the two local final totals. The positive lengths of the margins therefore imply

```math
 |v-z|=O(\varepsilon_\ell),\quad
 |G_\ell(\infty)-F_\ell(\infty)|=O(\varepsilon_\ell),\quad
 \|G_\ell-F_\ell\|_1=O(J^p\varepsilon_\ell).
 \qquad (12)
```

The last norm follows by removing the fitted offset. **Discard that offset.** It would cost order $`\ell`$ bits if saved verbatim. [Fit.lean](Fit.lean) checks the comparison, the margin argument using equal-sized subintervals, and removal of the offset.

Use just the selected record for the band, independently of the horizon where the answer will appear. For each $X$ concatenate the prescribed increments in order and restore the entire known short part. Sum final errors from completed earlier bands using

```math
 \sum_{j=1}^{\ell}\varepsilon_j=O(\varepsilon_\ell),
```

by the same geometric split as [equation (7)](windows.md#sharp-cost-and-horizons). Thus the incoming cumulative error adds $`O(J^p\varepsilon_\ell)`$ on the current band. Use (12) there even if the output cuts off part way through it. Summing the absolute costs by (7) and dividing by $`X=2^h`$ proves exactly (2), with the **original** $b$. This bounds the sum of errors over all prefix arguments. Every $X$, including nonpowers, can use the same fixed sequence.

## Resource and converse checks

All arithmetic to choose the masks uses integer operations as in [the cutoff computation](windows.md#sharp-cost-and-horizons). List the syntactic positions by scanning indices in a band. No test of a residual history is used. There are at most $`2^{o(\ell)}`$ candidate records since (9) is $`\ell^{o(1)}`$ **bits**. The $`J+1`$ possible offsets, placements and scans of all array entries and their bit strings take $`2^{O(\ell+1)}`$ total time, including construction of the unary input and the polynomial batch call. Even if individual estimates have length polynomial in that unary input, exact comparison of the sums fits. The one-time computation of the short part within this call has the same bound. Parameters depend on the fixed image, $`\alpha,b`$ and the one input procedure.

Explicit finite preprocessing conventions suffice. Use the zero residual on bands with $`q=0`$, $`t\lt2`$ or a failed capacity check for the second placement. The empty band of exponent zero has no valid code. The asymptotic estimates show that only finitely many bands can fail these checks. No advice about the onset is necessary. For arbitrary $X$ only bands through $`\lfloor\log_2 X/p\rfloor`$ can contribute. The procedure may look beyond $X$ in a canonical call, but every such unary input is at most $`2^{h_0} X`$. All work and writing the $X$ answers use a single polynomial in $X$.

Conversely, a uniform algorithm producing a record of this format per band in time $`2^{O(\ell+1)}`$ with the last two guarantees in (12) implies (2) by the same concatenation. This is a characterization at **unchanged precision**, under the exact image. No easy procedure for producing the required records is inferred from their size. [bands.py](bands.py) tests the two empty margins, the need to price the final count, displacement, rounding, shifted horizons and the arithmetic control. The asymptotic construction and time bounds are hand proofs.


## A late answer at a fixed small table

Here is a direct failure on actual CLOCK answers, even if the extractor searches many lengths for repetitions. Write $`R=r+1`$, $`m=\lceil\log_2 R\rceil`$ and let $`u(m)=\omega(m^\alpha)`$ be any integer extra deadline allowance. Use one fixed deterministic table. On reading the input through the first blank, count its length, compute $m$ and

```math
 v=\left\lceil(2b+1)m^\alpha\right\rceil.
```

Wait at least $`2^{m+v}`$ ticks, then accept. For concreteness start with one mark, perform $`m+v`$ doublings with two alternating work tapes and finally scan the whole block to the end before accepting. Each round reads the old block, clears it, writes two marks per symbol and returns to marked origins. Fixed one-sided tapes, unary lengths of the blocks and binary counters suffice. The total time is between $`2^{m+v}`$ and $`2^{m+v}(m+1)^{O(1)}`$, including preparation. The exponent $`m+u(m)`$ therefore suffices on all large inputs. Every word counts. Swapping the accepting transition for rejection gives an equally easy negative control.

Every sufficiently large accepting residual frame of the waiter is discarded by (8) or the width cutoff. To see this uniformly, use the actual word length $r$ in the frame, and allow any padding with the same behavior and first possible acceptance time. For $`k\lt30q`$ and $`a\le\ell/4`$, we have $`R=\Theta(\ell)`$, hence $`m^\alpha=L(\ell)+O(1)`$. Acceptance forces $`a\ge m+v`$ and therefore $`s\ge2q`$ eventually. If $`a\gt\ell/4`$ that conclusion holds immediately. For the wider tables the discard is automatic on the residual. This applies even when the length carried by the copy changes.

A fitted count could otherwise put spurious early successes in a thin bin. In the first placement version exclude **all** residual positions of the waiter family from the allowed list before fitting. One can use a syntactic family with arbitrary increased alphabet, duplicate and permuted rows, extra blank tapes with inert triples and new states unreachable by the control graph. For example, identify an embedding of the fixed reachable states taking initial and accepting states to the designated ones, verify that their outgoing row sets are exactly the prescribed ones on the old tapes, and require blank stationary triples on the rest. Retain the original order of the old tapes. This check has polynomial cost in $`k+1`$ since the reachable state list is fixed. It permits arbitrary rows outside the copy with no entrance from it. All members have identical legal times. Removing these extra options costs no true retained mass eventually. More generally the same argument works for **any** recognizable family whose residual successes outside the mask total $`O(\varepsilon_\ell)`$ per band, with recognition charged within $`2^{O(\ell+1)}`$.

In the resulting single consistent batch all these literal bins have exactly their known short counts at every sufficiently large band, throughout every prefix interval, with no false early jumps. At fixed width (or $`k\lt30q`$) even the short count for the delayed test vanishes eventually, since its necessary deadline is superlinear in $R$ when $`R=\Theta(\ell)`$. Thus reading the old residual totals or their shifted differences as copies of the promised one can return only zeros. This construction can start with **any** machine satisfying (2). It uses no assumption that the label is hard. The gap bit on the waiter can be answered by arithmetic, and another table could encode it by a much earlier success.

For the still simpler square control with accepted sizes $`2c(i+1)^2`$ at every nonnegative $i$, exact prefixes through $n$ equal $`\lfloor\sqrt{n/(2c)}\rfloor`$. Nothing here precludes using that formula. [bands.py](bands.py) checks 9,216 finite fits with 2,888 changed offsets, 432 cuts through grouped placements of 212,544 jumps in total, 5,304 slow-wait positions and 196,611 square prefixes.
