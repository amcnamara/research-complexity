# Relative accuracy for the original digit count

CLOCK · [Realization](../../../../../../OBLIGATIONS.md) · [Computation](weights.py) · [Priority and checks](audit.md)

**A polynomial list of cut states loses almost all of the weight, even with every schedule and exact sums for the retained states.** This holds on the literal square with both ends free, including all terminal choices. Conversely, matching polynomially many labels at a cut while admitting all true joins overcounts exponentially. Both estimates hold for each realized schedule separately. They block two ways of making the retained weights cheap.

I obtain a deterministic lower sum at the requested relative accuracy with **exponential** bit time. The same upper bound works for the exact count. I have no polynomial unary procedure, and the concentration of the unrestricted whole-schedule weights on the best polynomial list remains open.

## Denominator and accuracy

Use [the original fields](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/schedules.md) and [the same machine](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md). A word $s$ of length $w-1$ gives the consecutive multiplier pairs $`D=(2,1)`$ and $`N=(1,3)`$. Each digit lies in $`\{1,\ldots,6\}`$. Between successive digits $u,v$ of a column the shifted left and right carries $a,b$ in $`\{0,1,2,3\}`$ satisfy $`pu-qv=b-a`$ for the indicated pair. The right carry is the next column's left carry. No wrap is imposed. Let $Z(s)$ count the digits and all nonterminal carries, including every choice at both ends. The terminal pair and terminal carry string are free. Write

```math
 F_w=2\cdot4^{w+1},\qquad W(s)=F_w Z(s),\qquad A_w=\sum_s W(s).
 \qquad (1)
```

Positivity follows from taking slopes in $[1,6)$, doubling below three and dividing by three otherwise, then using successive differences of floored prefixes as digits. For slopes $x,y$ with $px=qy$ the unshifted carry $`p\lfloor ix\rfloor-q\lfloor iy\rfloor`$ lies strictly between $-p$ and $q$. All choices of starting and final digits consistent with the rules contribute to (1).

Apply [the labelled product identity](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md) with the [indexed path convention](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md). A labelled simple subcubic graph on $[n]$ counts once if exactly half the singleton marks on that **one graph** satisfy the original fixed sentence. For a fixed cell constant $c$, a fixed integer timer exponent $d$ greater than one and positive tally $j$, the premises are

```math
 w=T(j)+1=2j+4+(j+2)^d,\qquad n=2cw^2,\qquad
 C_n=n!\,A_w H,\qquad 0\le H\le2^j .
 \qquad (2)
```

Here $H$ counts accepting histories at exactly $w-1$ steps. Use the sentinel, unique tally path, deterministic parse, separate tags even for identical-effect instruction indices, forced continuation and single stop. The timer excludes all other tallies. The digit estimates themselves are independent of the graph compilation. Neither the [changed background](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/canonical.md) nor the [two-size calibration](https://github.com/amcnamara/research-complexity/blob/4a70f20aa09be422c22b8b3af738978037c16c1a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-moments/coefficient.md) is used.

Use $D$ for a numerical denominator when outside a multiplier word. For a positive lower sum $D$ the requested inequality is equivalent to

```math
 D\le A_w\lt(1+2^{-j})D
 \quad\Longleftrightarrow\quad
 0\le A_w-D\lt\frac{A_w}{2^j+1}.
 \qquad (3)
```

Then $`H=\lfloor C_n/(n!D)\rfloor`$, since for positive $H$ the excess over $H$ is strictly below $`H2^{-j}\le1`$. The zero case follows directly. The single coefficient and factorial have $`O(n\log(n+2))`$ bits by the degree bound. Our lower sum is an integer of $`O(w^2)`$ bits since $`A_w\le192^{w^2}`$. All size construction and postprocessing, including factorial and exact division with remainder, are polynomial in $w$. Computing $D$ and supplying the one coefficient are separate charges.

## What can be discarded by changing words?

For $`w\ge5`$ define an event at a doubling step with starting carry $b$ and total output deficit $R$ from all sixes. Discard when $`\lfloor(b+R)/2\rfloor-\lfloor b/2\rfloor\le1`$. This includes every doubling whose input average is at least three. The [word comparison](switch.md) fixes both adjacent exterior digit rows when present. It reverses $DN$ through a high intermediate row to $ND$ through ones, or changes a last $D$ to $N$. It enlarges independent prefix choices of the input row. For a fixed position $t$ the new word $s'$ is determined injectively on the event's possible words. With the first and last positions included,

```math
 W_t^*(s)\le E_w W(s'),\qquad
 E_w=16\binom{w+3}{3}(2/3)^{\lfloor(w-1)/2\rfloor},\qquad
 \sum_{s,t}W_t^*(s)\le(w-1)E_w A_w ,
 \qquad (4)
```

where $`W_t^*(s)`$ counts only fillings triggering at $t$. In particular every word forced into the event **at a common position within that word** has weight at most $`E_w\max_s W(s)`$. Words forced to trigger somewhere, possibly at different positions in different fillings, together carry at most the last bound. This beats $`2^{-j-2} A_w`$ eventually under (2). Using (4) on the unrestricted weight of a word that merely admits such a filling would be invalid.

The [shifted rotation construction](survivors.md) realizes $`2^{\Omega(\sqrt w)}`$ distinct words avoiding all these events on infinitely many actual clock sides. The optional irrationality premise there gives $`2^{\Omega(w^{1/9})}`$ on all sufficiently large sides. For each surviving word at least $`2^{\lfloor w/3\rfloor\lfloor(w-1)/15\rfloor}`$ fillings survive before terminal choices. This rules out enumerating everything left by that deletion. These cardinalities alone give no comparison with the largest weight.

Small exact cases illustrate the competing possibility of concentration. The fractions below are rounded **after** summing all realized words.

| Side | Realized words | Heaviest two, in order | Their share | Full count |
|---:|---:|---|---:|---:|
| 5 | 7 | `DNDD`, `NDND` | 77.59% | 8256419248537600 |
| 6 | 10 | `NDDND`, `NDNDD` | 92.79% | 1638318106922146201600 |
| 7 | 15 | `DNDDND`, `DNDNDD` | 78.50% | 305772409579560243325304832 |
| 8 | 21 | `NDNDDND`, `NDDNDND` | 92.11% | 289398019785263520259040488718336 |

## Which weight computations fail?

Let $`m=\lfloor(w-1)/28\rfloor`$ and $`\rho=318276/318277`$. Use $`w\ge1024`$. Three local finite tests force a unit change at every seam, sometimes after first changing a neighboring seam. [The cut proof](cuts.md) bounds the number of preimages of this operation and then uses independent anchored blocks of 28 steps. It yields the following uniform comparison with the **total true weight** $M$ of any chosen schedules.

* Even a freely chosen list of at most $L$ carry vectors per word at any one cut retains at most $`ML\rho^m`$. This includes parity vectors. The same bound holds for row-total trajectories over any nonempty column interval. For exact free-edge vectors or full row totals one can replace $`\rho^m`$ by $`2^{-\lfloor(w-1)/15\rfloor}`$.
* At $k$ cuts at least five columns apart, at most $L$ full tuples per word retain at most $`ML\rho^{mk}`$. For [logarithmic strip widths](joining.md#cutting-into-strips-with-polynomial-cost-per-term), **each given term** is computable in polynomial bit time, but a polynomial list gets only $`2^{-\Omega(w^2/\log w)}`$ of $M$.
* [Matching only coarse labels](joining.md#weakening-equality-can-overcount-exponentially) with at most $L$ per cut, preserving every valid pair and taking the full product within labels, gives at least $`M(L\rho^m)^{-k}`$. The [optimal signed rank error](joining.md#a-joint-table-on-the-two-sides) is the tail of the matching probabilities for the specified observation table under entrywise absolute loss. A scalar need not approximate this table.
* [Even the exact bulk entropy](joining.md#a-linear-boundary-correction-after-restoring-terminal-choices), exponentiated over the area and multiplied by $F_w$, supplies at most $`2^{-\lfloor(w-1)/15\rfloor}A_w`$. This strengthens the restored constant-factor gap of [PRIOR](https://github.com/amcnamara/research-complexity/blob/39d1bb7aa32cff1dfa6103c6bd784c39555a03a2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-digits/accuracy.md#a-strict-loss-on-the-actual-boundary).

These obstructions address different operations. They impose no lower bound on a direct sum over many states at once, a correction for mismatches or a representation that never separates strips.

## One rounded sum with a rigorous relative tail

For $`w\ge1024`$ take $`r=\lfloor\sqrt m\rfloor`$. Group consecutive 28-step blocks $r$ at a time and consider the sum of the full row totals on the destination rows in each group. Condition on the exterior of the first column, its right carry vector and its digits at the block endpoints. Within a group the variable part is the sum of $r$ independent bounded contributions. [The rounding proof](rounding.md) gives a single box centered at conditional means rounded locally down to multiples of $1/w$. Take coordinate radius

```math
 560\min\{r,\lceil\sqrt{r(j+\lceil\log_2 w\rceil+4)}\rceil\}+r/w .
 \qquad (5)
```

The incomplete tail is unrestricted. For each conditioning the excluded fraction is less than $`2^{-j-2}`$. Averaging with the true weights gives the same strict bound for $`(A_w-D)/A_w`$, sufficient for (3). At smaller widths use the exact sum. The bound can include the whole range for some parameters. For the specified first column the known exterior contributions cancel from the centered tests. An integer counter implements all the tests while summing over anchor digits. The counter costs polynomial time per given right vector. All schedules enter this calculation. It does not require the event deletion in (4).

There is a matching obstruction to smaller radii even if one can choose a polynomial list of boxes for each such conditioning. For $`j/\log w\to\infty`$ and at least $`w^\eta`$ full groups for fixed $`\eta\gt0`$, the threshold up to constants is $`\min(r,\sqrt{rj})`$. The [lower bound](rounding.md#why-a-polynomial-list-needs-this-radius) uses separated events of individually significant probability. It remains valid for interval sums using the prescribed strip of at most four columns. Access to the exact conditioning data is an explicit premise of the upper bound.

An optional variant first omits any whole word admitting no integer total path without a doubling at input total at least $3w$. Apply this omission only when $`(w-1)E_w\lt2^{-j-2}`$, testable by integer multiplication. Use $`w\ge1024`$ here too. Equations (4) and (5) together then give loss less than $`2^{-j-1}A_w`$, still within (3). The surviving-word examples also pass this test.

## Paying for all locations and counts

[weights.py](weights.py) implements the following deterministic calculation. Use `sum_weights(w)` for the exact count and `clock_lower_sum(j,d)` for the lower sum. The latter applies (5) without optional omissions. All decisions use integers.

**Locating words.** From all integer totals in $[w,6w]$ propagate sets along letters by $`|pt-qt'|\le3`$. Keep each nonempty prefix once in a depth-first traversal. This is necessary by telescoping. No sufficiency is used. The [prefix bound](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/schedules.md#why-few-schedules-pass-the-test) gives $`2^{O(w/\log w)}`$ total nodes including failed attempts, with polynomial bit time per extension. In brief, in a block of $`L=\lfloor(\log_2 w)/2\rfloor`$ steps the log to base six of the average follows addition of $`\log_6 2`$ minus the number of divisions, up to $`O(L/w)`$. The residues are separated by $`\Omega(2^{-L})`$ by comparing distinct powers of two and six. From a starting interval of length $L/w$ only constantly many steps can be at a wrap ambiguity. Only constantly many words and next intervals result. The initial interval choice costs a polynomial factor. This argument bounds a search that itself never computes logarithms.

**Locating inner vectors.** For each word require a candidate vector at an inner seam to support a digit column on each side separately. For a new shifted carry $b$ on that seam and step $`(p,q)`$, propagate the two reachable digit sets starting with all six digits in each. From current digit $u$ admit $v$ by the respective tests

```math
 0\le b-pu+qv\le3\quad\text{on the left},\qquad
 0\le b+pu-qv\le3\quad\text{on the right}.
```

Drop the prefix if either set empties. No actual filling is dropped. For a length-28 factor the total filter at $`w\ge1024`$ leaves at most the 29 words in [the cut computation](cuts.md#reproducing-the-finite-facts). This holds also for all candidate words, since their integer total paths meet the real interval filter after scaling. Propagate a count of strings for each pair of reachable subsets, merging equal pairs after each letter. The largest total over the 29 words occurs at `DNDDNDNDDNDNDDNDDNDNDDNDNDDN` and equals

```math
 U=71585574711500800,\qquad \lambda=U^{1/28}\lt 3.9991 .
 \qquad (6)
```

The replay checks $`10000^{28} U\lt39991^{28}`$. Every contiguous factor of a passing vector passes when restarted from all digits on both sides, by restriction of witnessing columns. Splitting into disjoint blocks shows that for any length $t$ the number of passing vectors is at most $`U^{\lfloor t/28\rfloor}4^{t\bmod 28}=O(\lambda^t)`$. This includes **dead prefixes**, so depth-first location of every vector at the first inner seam is paid for.

**Sweeping the square.** At each such vector count compatible first columns. Try all starting digits and propagate vertically through the left test above. The outer carry at each step is forced by the digits and the inner carry. Sum all last digits. For the lower sum use [the scaled counter](rounding.md#locating-and-adding-the-box) in this transfer. Each operation within one first column, including locating the weighted means, costs polynomial bit time in $w$.

For each middle column start with all six top digits. At a step with left carry $a$, try each new right carry $b$. The lower digit must be $`v=(pu+a-b)/q`$, integral and in range. Replace the old entry by $b$ and propagate the reachable subset pair for the new seam prefix as above. Merge weights having the same mixed vector, current digit and subset pair. At the end sum over bottom digits and remove the subset pair. It is determined by the new vector. For the last column count from the given left vector by reflecting a first column and complementing shifted carries via $`a\mapsto3-a`$. The last exterior is free. For side one simply take six digits. Multiply the sum by $F_w$ once. Each full filling gives a unique path, with a rejection only for the prescribed box test in the lower sum.

At an interior step the old suffix passes the two-sided test on restriction, and the new prefix passes by construction. They have total length $w-1$. Applying (6) separately leaves at most two short remainder pieces. Hence at most $`O(\lambda^w)`$ records occur at that level, including the constant number of digits and subset pairs. All weights count partial assignments to bounded fields in the square and have $`O(w^2)`$ bits. The auxiliary sum counter has polynomially many values, and all means use exact integer quotients. Sort and add successive records for deterministic sequential cost in place of the replay's dictionaries. The search stacks for words and first vectors take polynomial extra space. The resulting bit bounds, with all polynomial factors in time absorbed, are

```math
 \mathrm{time}\le\lambda^w 2^{O(w/\log w)}=O(3.9991^w),\qquad
 \mathrm{space}\le\lambda^w w^{O(1)} .
 \qquad (7)
```

This improves the exponential base of the earlier full four-symbol sweep. For **this algorithm** even the first inner vector loop has at least $`\rho^{-m}`$ iterations on each realized word, since it includes every truly extendible vector. Thus the cost is exponential even when only one such word is requested.

## Padded instances and the first missing bound

The same loss calculation works with a different positive precision exponent $q$ in place of $j$. The [complete padded family](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/normalization.md#a-one-query-consequence-with-padding) suffices for extracting every unary path count at $`q=\lceil w^\epsilon\rceil`$ for any fixed rational $`0\lt\epsilon\lt1`$. To recall the costs, for source length $a$ take $`v=\mathrm{bin}(a+1)`$, $`\ell=|v|`$. A fixed table $e$ reads $`1^\ell0v`$, ignores a suffix and simulates the source with binary choices within $`2^{K\ell}`$ steps. Use

```math
 x=1^\ell0v0^{L\ell},\qquad f(z)=1^{|z|}0z,\qquad
 \mathrm{bin}(j)=1 f(e) f(x)1^{K\ell},\qquad 2Ld\epsilon\gt K+1 .
```

Then $`H\le2^{2^{K\ell}}`$ and $`w^\epsilon\ge2^{2Ld\epsilon\ell}\ge 2^{K\ell}`$. Thus (3) with $q$ in place of $j$ suffices. Since $`|\mathrm{bin}(j)|=O_{e,K,L}(\ell)`$, writing $j,w,n$ in unary and doing the arithmetic are polynomial in $a+2$. This is a sufficient slice for recovery. It neither supplies a polynomial estimate nor relaxes (3) on the original task. Equations (1)–(7) above use the full clock precision. The cut obstructions hold at every sufficiently large width.

Let $`W_{(i)}`$ be the weights of the realized words in decreasing order. A necessary and sufficient **mass** test for the best $L$ whole words, at the original precision, is

```math
 A_w-\sum_{i\le L} W_{(i)}\lt A_w/(2^j+1).
```

For polynomial $L$ this remains unresolved. The comparison (4) does not bound the complementary part of a word. Even a positive answer needs polynomial-time location of an adequate set and sufficiently accurate joint weights, accounting for any further loss in (3). Reopen on such a bound with a paid summation, or on a scalar calculation that avoids the restricted forms above. There is no inference here to unrestricted deterministic time, existence at a size, or a class separation.
