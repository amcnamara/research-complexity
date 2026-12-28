# CHECK of inverse-polynomial census rates

**Confirmed for all four implications as stated.** This is an equivalence of existence claims with potentially different exponents. The [decision obligation](../../../../../../OBLIGATIONS.md) stays open.

| Implication | Verdict | Sufficient rate | Extra premise |
| --- | --- | --- | --- |
| (i) to (ii) | Confirmed | $`0\lt\beta\lt\delta/3`$ | Exact graph image |
| (ii) to (i) | Confirmed | $`0\lt\delta\lt\beta\log_2(101/100)`$ | Exact graph image |
| (ii) to (iii) | Confirmed | $`0\lt\epsilon\le1`$ and $`(C_0+3/2)\epsilon\lt\beta`$ | Unary table bound below with absolute constant $`C_0`$ |
| (iii) to (ii) | Confirmed | $`\beta=\epsilon/2`$ | Any fixed positive $`\epsilon`$ |

I reviewed the eight pinned files of `l2-decide-rate` at `ddd15b13c4e46fdd42beb96066d3bc0491b0c94a` using `git show`. The [rate comparisons](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md) and [short-table lemma](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/gate.md) carry the mathematical claims. I matched the recorded hashes. On 28 December 2026 I froze my test and prior exposure at 02:07:52 UTC and pinned at 02:08:16 UTC. This reused session had substantial related exposure, including CLOCK, graph and prefix work, the earlier [qualitative review](https://github.com/amcnamara/research-complexity/blob/f67b12d915052c72e02ae0dbf7533de7eb340e11/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-census/review.md), related literature and a brief index lead about varying descriptions. I recalled no previous review of this quantitative proof and could not exclude incidental exposure.

I concentrated signed error at two endpoints, checked incomplete final bands, and tested the logarithmic description limit together with the longest permitted deadline. My [independent controls](checks.md) include two exact finite error arguments in Lean. For the rate losses I used explicit splits by bit length as a check on the parent's interpolation.

## Common observations and costs

Use the [published unary table syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Let $k$ be the bit length of a valid table $e$. A word of length $r$ counts once in $`A_e(r,a)`$ if at least one legal accepting time is in $`[0,2^a]`$. The initial state and the last transition both count. Define

```math
T_e(\ell)=\sum_{2k+2r+a+2=\ell} A_e(r,a),\qquad
W(\ell)=2^{\ell/2}/\sqrt{\ell}\quad(\ell\ge1),\qquad R=r+1.
```

Each assertion uses one deterministic procedure with common time constants and a common accuracy onset over the full indicated input range. There is no advice. Numeric arguments are separated unary fields preceding the table. All input preparation, sharing, arithmetic and output are charged.

* **(i)** At every sufficiently large $`X=2^h`$, the mean absolute error of the binary integer array on $`0\le N\lt X`$ is at most $`2^{\rho h}h^{-1/2-\delta}`$ against $`C(N)=\sum_{n=1}^N B(n)`$. The sole input is $`1^X`$ and total time is polynomial in $X$. Arrays may disagree between horizons.
* **(ii)** The binary integer estimate of $`T_e(\ell)`$ has error $`O(W(\ell)\ell^{-\beta})`$ uniformly over valid $e$ in time $`2^{O(\ell+1)}`$. Infeasible totals are zero.
* **(iii)** In time $`2^{O(r+1)}`$ the dyadic estimate of $`A_e(r,a)/2^r`$ has error at most $`R^{-\epsilon}`$ simultaneously for $`k\le\epsilon\log_2 R`$ and $`2^a\le R^{1+\epsilon}`$.

For (i) alone assume the size bit for the stated fixed sentence, with one simple subcubic graph shared by all singleton marks and exactly half successful. Assume $`B(0)=0`$, the CLOCK answer at $`S(x)=2c(2x+4+(x+2)^d)^2`$ for positive $x$ with canonical numeral $1y$, and zero elsewhere. Here $c,d$ are fixed positive integers, $`p=2d`$ and $`\rho=1/(2p)`$. CLOCK parses $`y=P(e)P(w)1^a`$ with $`P(z)=1^{|z|}0z`$ and rejects malformed strings. The graph image is a premise throughout the two batch comparisons.

### Common bound on the unresolved part

Use the [short-history and grammar bounds](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md). For $`(k+1)2^a\le\ell`$, the exact contribution fits the mixed clock. There are at most $k$ rows, at most $`2^\ell`$ padded histories per word including a stop option and polynomial checking cost per history in this region. The number of words over the bin is at most exponential in $`\ell`$. Counting by word removes multiplicity. Denote the resulting exact part by $l$ and the remaining total capacity by $w$. Clipping to $`[l,l+w]`$ cannot increase error.

For any nonempty subset of the remaining pairs, let $m$ be its largest word length, $`H_*=2^{\ell-2k-2-2m}`$ its least deadline and $v$ its capacity. Each length occurs at most once. Hence

```math
\frac{v}{W(\ell)}\le\frac{2^{m+1}}{W(\ell)}
=2^{-k}\sqrt{\ell/H_*}
\le 2^{-k}\sqrt{k+1}.
```

An empty subset contributes zero. The middle bound handles long deadlines even when many lengths are present.

## (i) to (ii) under the image premise

Fix $`J=2^\ell`$ and $`G=J^{p-1}`$. On $`[J,2J]`$ the successive size gaps lie between $G$ and a fixed multiple of $G$, by the leading monomial and the upper bound in [the checks](checks.md). The degree remains $p$ for $`d=1`$. Take one fixed offset $`h_0`$ with $`X=2^{p\ell+h_0}\gt S(2J)`$.

The [frame intervals](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md#two-long-intervals-of-prefix-arguments) and [census argument](https://github.com/amcnamara/research-complexity/blob/7a8ec2e40dd724bdea53082bfa275ed605f4f07a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/census.md) give an index bin $`[A,A+D_0)`$ of width $`D_0=2^{\ell-2k-1}`$ for $`1P(e)`$. A zero in $e$ leaves room for the next bin without carrying through the separator. When $`D_0\ge4`$, the first quarter of each starts with two zero tail bits. These force an empty word and then violate the ones suffix, even if the next table would otherwise be valid. In the width-two case there is only the empty word with deadline one, already covered by the exact part.

Take $`Q=D_0G/4`$. At offsets from zero through $`Q-1`$ from $`S(A)`$ and $`S(A+D_0)`$ we stay strictly before the respective quarter boundaries. The windows are disjoint, below $X$, and the true prefix difference is precisely the bin count. [Window.lean](Window.lean) charges at most the full array error, even if it all falls in these windows. The amplification is $`X/Q=2^{h_0+2k+3}`$. After rounding and clipping the normalized error is bounded by

```math
\min\{O(4^k\ell^{-\delta}),\,2^{-k}\sqrt{k+1}\}.
```

Indeed $`2^{\rho h}/2^{\ell/2}`$ is constant, $`h=\Theta(\ell)`$, and a rounding unit divided by $`W(\ell)`$ decays exponentially. Below $`k=(\delta/3)\log_2\ell`$ the first bound gives $`O(\ell^{-\delta/3})`$. At or above it the decreasing second bound gives $`O(\ell^{-\delta/3}\sqrt{1+\log\ell})`$. This suffices for every stated $`\beta`$. The split is only for analysis. The same array serves both samples. Its unary input, computation and all binary sums and rounding fit $`2^{O(\ell+1)}`$ even for outputs as long as the batch time bound.

## (ii) to (i) under the image premise

Let $`n_k`$ count valid descriptions of size $k$ and $`\lambda=\log_2(101/100)`$. At $`z=101/200`$ an unrestricted unary field has mass $`u=z/(1-z)`$ and a move has mass $`v=z+z^2+z^3`$. A row on $`t\ge1`$ tapes has mass at most $`u^2(u^2v)^t\le u^4v\lt1`$. The four header fields fix both tape count and row count. Summing with the remaining restrictions relaxed gives $`\sum_k n_k z^k\le u^4`$ and $`n_k\le u^4 2^{(1-\lambda)k}`$.

For $`K=\lfloor\beta\log_2\ell\rfloor`$, the normalized error summed through $K$ is $`O(\ell^{-\beta}2^{(1-\lambda)K})`$. Above $K$ the clipping bound and the geometric tail give $`O(2^{-\lambda K}\sqrt{K+1})`$. Thus the total is $`O(\ell^{-\eta})`$ for any $`\delta\lt\eta\lt\lambda\beta`$. This summation needs the actual unary grammar.

Place each clipped total at the right edge $`S(A+D_0)`$ and discard positions at or above $X$. First move the true jumps. A length $j$ forces the first $j$ tail bits to one, so each of at most $`2^j`$ jumps moves at most $`O(GD_0/2^j)`$ output positions. Truncating the horizon only reduces its cost by the clipped displacement lemma. Prefix-free table frames give total width at most $J$ per band. Since $`S(x)\ge x^p`$, it suffices to include bands through $`L=\lfloor h/p\rfloor`$. The mean location cost is at most

```math
O\left(2^{-h}\sum_{\ell\le L}(\ell+1)2^{p\ell}\right)=O(h+1).
```

Changing the delayed weights costs at most the sum of the absolute bin errors in the mean. Split the band sum at $`L/2`$. The lower part is exponentially smaller and the upper part is a geometric sum times $`O(L^{-1/2-\eta})`$, giving $`O(2^{L/2}L^{-1/2-\eta})`$ overall. Early exceptional lengths cost a bounded amount. Both losses fit the coefficient-one target eventually. All frame checks, calls, clipping, accumulation and writing the whole array cost $`2^{O(h+1)}`$, polynomial in $X$. On nondyadic horizons a zero array suffices.

## (ii) to (iii) on tables alone

The [earlier subtraction](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/isolate.md) treats a fixed source and compact ratios. Here growing description lengths enter **exponentially** in the error. I checked the [new layout](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/gate.md) against all four header fields and every field of a joint row.

**Column and symbol costs.** Keep the input separately. Two initially blank tapes with identical triples down all rows stay equal in content and position after any common legal row sequence. At a proposed next row even the left-boundary checks coincide. Dropping duplicates and restoring them therefore preserve all legal times in both directions. This works for empty columns too.

Put $`L=1+\lfloor\log_2(a+1)\rfloor`$. For $u$ retained tapes, the distinct work columns together cost at most $k$. Long columns of length at least $`L/4`$ pay for $L$ occurrences at four times their bit cost. Counting all shorter binary strings and allowing for the separate input gives

```math
uL\le 4k+(2^{\lfloor L/4\rfloor+1}+1)L=O(k+\sqrt{a+2}).
```

Retain blank and both letters. With $v$ other used symbols the unary occurrence charge implies $`v^2\le 2k`$. Compacting their indices and inserting a constant work alphabet low increases the cost of an old name by at most a constant. The $L$ padded digits of $a$ are emitted by a chain indexed on a stationary instruction cell. Its high names occur only in these rows. Constant control states suffice with a marked first digit, a blank instruction cell for the first row and a cleared cell after the last, also when $`L=1`$. During preparation there are just three possible original read tuples, including blank on empty input. Thus all chain rows cost $`O(L(u+v+L+1))`$. Use $`2Lv\le L^2+2k`$, $`L^2=O(\sqrt{a+2})`$ and $`2^L\le2(a+1)`$.

**States and guards.** After fixed low preparation states use a constant block per nonfinal original state, in order, and one final halt. Any occurrence of index $i$ costs $`O(i+1)`$, even for references to the old final state. The one-state case enters the new halt on the last preparation tick. Otherwise preparation ends at a copy of state zero. For waits it suffices to keep the source state. Each guard copies a read tuple, writes it back and stays. At the execution tick the tuple is unchanged and a matching actual row must still be legal. A guard for a blocked row cannot produce a spurious accepting move. Conversely the guards of every legal source path are available. This avoids naming growing row indices or expanding over all possible tape tuples. Extra tape guards, residues and wait counts have constant multiplicity. Each original row pays a constant multiple of its original cost. Other preparation rows cost $`O(u+1)`$ each, in constant number. The four header counts are each $`O(k+L+1)`$. This gives actual lengths $`k_\pm\le C_0(k+\sqrt{a+2})`$ for one absolute constant and polynomial listing cost in $`k+a+1`$.

**Time and subtraction.** Write $`H=2^a`$. The binary decrement scans cost $`O((a+1)(L+1))`$ and doubling the mark string with returns to marked origins costs $`O(\sum_{i\lt a}(2^i+1))`$. Together these are $`O(H)`$, including the single initial mark for $`a=0`$. The marks occur at run time. Holding the input unchanged makes every setup duration independent of the word. The fixed scan overhead including the last blank is bounded before choosing the power of two $`D=2^b\ge4`$. Charging $`D/2`$ or $`3D/2`$ ticks per mark makes the durations $`P_-`$ and $`P_+`$ lie in $`[B/2,3B/4]`$ and $`[3B/2,7B/4]`$ respectively for $`B=DH`$, by taking $D$ at least four times the overhead constant.

By [the charge identity](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/Delay.lean), write the actual duration $`P=(D-1)n+m`$ with $`0\le m\lt D-1`$. Counting wraps by simultaneous right moves on a fresh tape leaves distance $n$ from its marked origin. Take the first $n$ original rows at unit charge while moving back, then one at $`D-m`$ and the rest at $D$. The executing tick is last, including an accepting transition. Source time $t$ maps exactly to $`\max(P+t,Dt)`$ because after the first $n$ rows the next completion is at $`D(n+1)`$. Initial success occurs at $P$.

Each call uses its own $`\ell_\pm=2k_\pm+2r+a+b+2`$. Both leave the same residual length. At active data length $j$ the budget is $`B4^{r-j}`$.

* For $`j\lt r`$ this is at least $`4B`$. Both starts use at most half the budget and every time with $Dt$ within budget fits both versions. They count the same words.
* At $`j=r`$ only the earlier version can count a word, exactly for a source time through $H$, including $H$ since $`P_-+H\le B`$.
* For $`j\gt r`$ the budget is at most $`B/4`$ and neither has started.

Taking existence before summing gives $`T_{e_-}(\ell_-)-T_{e_+}(\ell_+)=A_e(r,a)`$. Only the true earlier populations cancel. Clip the estimated difference to the population range and divide by $`2^r`$. The error unit in each call becomes

```math
\frac{W(\ell_\pm)}{2^r}=2^{k_\pm+1}\sqrt{DH/\ell_\pm}.
```

Uniformly in the promise, $`k_\pm\le C_0\epsilon\log_2 R+O(\sqrt{1+\log R})`$ and $`\ell_\pm=2r+O(1+\log R)`$. Adding absolute errors gives $`O(R^{-\beta+C_0\epsilon+\epsilon/2+o(1)})`$. The strict inequality in the verdict leaves enough margin for the required coefficient one.

## (iii) to (ii) on tables alone

Use the exact short part and round the remaining fraction estimates times $`2^j`$ to integer counts clipped to $`[0,2^j]`$. At any length outside the guarantee this still costs at most the capacity.

1. For $`k\ge\epsilon\log_2(\ell/4)`$, the whole normalized capacity of the unresolved part is at most $`2^{-k}\sqrt{k+1}\le2^{-k/2}=O(\ell^{-\epsilon/2})`$.
2. For smaller $k$, the subset with $`2^a\gt(\ell/4)^{1+\epsilon}`$ has normalized capacity at most $`2^{-k}\sqrt{\ell/(\ell/4)^{1+\epsilon}}=O(\ell^{-\epsilon/2})`$.
3. Else $`2k+a=O_\epsilon(\log\ell)`$. Thus $`j+1=(\ell-2k-a)/2\ge\ell/4`$ uniformly eventually. Both promises and the common onset hold. The fractional error with rounding is at most $`(j+1)^{-\epsilon}+2^{-j}=O(\ell^{-\epsilon})`$. Weighting by the **total** capacity costs a bounded factor after normalization.

These are analysis cases. No onset, real-valued rate parameter or advice enters the procedure. The mixed target permits a common multiplicative constant, so the exponent $`\epsilon/2`$ itself works.

### Uniform clock audit

The mixed procedure can stop as soon as $`2k+2\gt\ell`$ is certified. For fraction inputs cap each of $a,k$ at $R$ before listing, then each mixed length at $`4R`$ before calling. These caps are eventually inactive simultaneously. Binary outputs can be as long as the time allowance. Polynomial work in their bit lengths still fits the exponential clocks. For dyadics one can clip first and inspect the bits needed for rounding, comparing a separately encoded exponent with the available digit count before any large shift. In the other direction each of at most $`\ell+1`$ calls has fields of length $`O(\ell+1)`$. Even charging every input, call, rounding and sum gives $`2^{O(\ell+1)}`$. Both band parities are included through the exact integer length equation.

## Comparison and remaining gap

[Goldsmith, Ogihara and Rothe, Theorems 3.4 and 3.5](https://arxiv.org/pdf/cs/9809002v1#page=9) relate exact length censuses for language classes to unary counting conditions. I used the preprint for theorem numbers and matched the [journal DOI](https://doi.org/10.1006/inco.1999.2810). [Costa, Section 5.3, pages 144–146 and Figure 12](https://revistas.rcaap.pt/boletimspm/article/download/3873/2912#page=24) treats a three-tape exponential clock indexed by input length. The change here is simultaneous control of additive error for a growing range of unary descriptions. The clock parameter is inside the table and the timing must preserve all earlier populations as well as the last target tick. I found no direct implication from those primary passages.

I searched project history, program and paper records for censuses, description costs, delays and time constructibility. Local history vectors were stale, with lexical fallback. I also checked references and citations under both census identifiers, Costa's corpus record and [Kobayashi's DOI](https://doi.org/10.1016/0304-3975%2885%2990015-5). The snapshots were S2AG CS v2 from 10 November 2026 with citing years from 2020, arXiv 316 through 25 December, July 2026 Crossref links and selected updates. No outgoing references were returned for those records, and none of Costa's citations appeared. I did not verify the full Kobayashi text or compare the census editions line by line. Priority remains open.

**Decision.** Retain the four implications for this syntax. No unconditional estimator follows. In particular, the allowed additive error can still exceed one word, so this gives no unary decision procedure or lower bound. The image premise, other layouts and optimal exponents are outside the verdict. The [replay and limits](checks.md) separate finite tests and Lean coverage from the hand proofs. A distinct next check would ask whether a weaker aggregate guarantee over descriptions controls the two specific transformed descriptions. Those calls require accuracy at their actual lengths, which an average could miss.
