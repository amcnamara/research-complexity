# One sequence of estimates at all graph prefixes

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Input comparison](fractions.md) · [Finite inequalities](Prefix.lean) · [Window controls](prefix.py)

## Image and batch

Assume the [fixed image](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#transfer-to-one-graph-size) with [the layout review under its compiler premise](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). At a positive size $t$, $B(t)$ tests existence of one simple undirected graph of maximum degree three having exactly half its singleton markings successful for the fixed sentence. Set $B(0)=0$. For fixed positive integers $c,d$ put

```math
 S(i)=2c(2i+4+(i+2)^d)^2,\quad i\ge1,\qquad p=2d,\qquad \rho=1/(2p).
```

Only these sizes can succeed. For the canonical binary numeral $1y$ of $i$, success at $`S(i)`$ is exactly acceptance of $`y=P(e)P(x)1^a`$, $`P(x)=1^{|x|}0x`$, by the [CLOCK test](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). The $`k`$-bit table $e$ acts on word $x$ of length $r$ through inclusive tick $`2^a`$. Invalid frames reject. At band $`J=2^\ell\le i\lt2J`$ we have $`\ell=2k+2r+a+2`$. A successful word contributes once.

The input is $`1^X`$. In total deterministic polynomial time in $X$, output one binary integer $`\widehat C_X(t)`$ for every $`0\le t\lt X`$, estimating the true inclusive count $`C(t)=\sum_{j=1}^t B(j)`$. No other outputs are allowed. The construction below gives prefixes of **one sequence of bits** supported at syntactically valid sizes, the same bits for all horizons. It even uses the exact short contributions defined below. Let

```math
 D_X(t)=\widehat C_X(t)-C(t),\quad
 z_h^\infty=\sqrt h\,2^{-\rho h}\max_{t\lt2^h}|D_{2^h}(t)|,\quad
 z_h^1=\sqrt h\,2^{-\rho h-h}\sum_{t\lt2^h}|D_{2^h}(t)|.
 \qquad (13)
```

The two shell conditions $`P_\delta^\infty,P_\delta^1`$ use respectively the first and second losses, with $`\sum_{h\in I_M}z_h=O(M^{1-\delta})`$ for all large dyadic $M$. They give each exponent equal weight after normalization. Use $`I_M=[M,2M)\cap\mathbb Z`$.

## Two pairs of windows

Fix one integer $`h_0`$ with $`X=2^{p\ell+h_0}\gt S(3J)`$ at every band. For an address $`(e,r,a)`$ associate that band and that horizon. For offsets $`0\le s\lt Q`$ read two actual array positions $`x_0+s,x_1+s`$. Two choices will suffice.

**Mixed.** Use the bin $`[A,A+D)`$ of numerals beginning with $`1P(e)`$, where $`D=2^{\ell-2k-1}`$. Set

```math
 x_0=S(A),\quad x_1=S(A+D),\quad Q=DJ^{p-1}/4.
 \qquad (14)
```

All valid descriptions end in zero. The next bin is in the same strip and has invalid last bit. The first quarter of the valid bin has no success, since an empty word followed by a zero fails parsing. Consecutive sizes have gaps at least $`J^{p-1}`$ in this band by positivity and degree. The true difference at every offset is the full mixed count $`T_e(\ell)=\sum_{2k+2r'+a'+2=\ell}A_e(r',a')`$. This is [the reviewed geometry](https://github.com/amcnamara/research-complexity/blob/6ccfbedc43d44179fba6ece521f7cf8bd3cf1933/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-shell/charges.md#a-prefix-argument-belongs-to-at-most-one-selected-pair). We work at large lengths so the bin has at least four indices.

**Individual.** Within this bin take the subinterval whose numerals begin with $`1P(e)1^r0`$. If its first index is $U$, the candidate positions are exactly

```math
 U+(j+1)2^a-1,\quad 0\le j\lt2^r.
```

Indeed $j$ gives the word bits in order and the suffix consists entirely of ones. There is no other eligible frame inside that interval. With $`u=U+2^a-1`$, $`v=U+2^{r+a}-1`$, use

```math
 Q=\lfloor J^{p-1}/4\rfloor,\qquad
 x_0=S(u)-Q,\quad x_1=S(v).
 \qquad (15)
```

Now the difference is exactly $`A_e(r,a)`$. The left read is strictly before the first candidate and the right read includes the last. Even successful neighbors immediately outside would contribute equally or to neither read. This works at $`a=0`$ and on the final offset $`Q-1`$. Reads can be off the polynomial image. They are still estimates of genuine prefixes.

## Local conditions

For either choice define

```math
 L(e,r,a)=\frac{1}{Q\,2^r}
 \sum_{s=0}^{Q-1}\big(|D_X(x_0+s)|+|D_X(x_1+s)|\big).
 \qquad (16)
```

In particular an inherited error counts on **both** sides even if subtraction removes it. For $`\sigma\gt0`$ rational require

```math
 \max_{\substack{e\ \mathrm{valid}\\[0pt]|e|\le\sigma\log_2 N}}
 \frac{1}{N}\sum_{r\in I_N}\max_{0\le a\le a_\sigma(r)} L(e,r,a)
 \ \longrightarrow\ 0.
 \qquad (17)
```

Here $`a_\sigma(r)=\lfloor(1+\sigma)\log_2(r+1)\rfloor`$. The maximum over $e$ is taken **after** summation in $r$. Call the conditions $`L_\sigma^{\rm mix}`$ and $`L_\sigma^{\rm ind}`$. They require the same array at every reuse of a horizon. They may additionally require consistency across horizons as above. For the individual test just the term $`a=a_\sigma(r)`$ suffices in the reverse implication. The proof constructs both tests with a power bound, even taking the maximum over all the offsets and all eligible tables **inside** the sum.

**From (17) to gap replies.** Average the right minus left readings at a given address, dividing by $`2^r`$. Its absolute error in the corresponding normalized count is at most (16) by the triangle inequality. In (15) compare the result with $1/2$. A forced mistake costs at least $1/6$, so $`L_\sigma^{\rm ind}`$ gives $`G_\sigma`$ of [equation (7)](fractions.md#quantifiers) directly.

For (14), take the [two delayed tables](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/gate.md) as checked by [the shell review](https://github.com/amcnamara/research-complexity/blob/6ccfbedc43d44179fba6ece521f7cf8bd3cf1933/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-shell/review.md#from-the-batch-to-simultaneous-replies). For absolute constants $`C_g\ge1,b_0\ge0`$, at any $`a=a_\xi(r)`$ the tables $`v_\pm`$ depend only on $e,a$, with

```math
 k_\pm\le C_g(k+\sqrt{a+2}),\qquad
 T_{v_-}(2k_-+2r+a+b_0+2)-T_{v_+}(2k_++2r+a+b_0+2)=A_e(r,a).
```

Use $`0\lt\xi\lt\min(1,\sigma/C_g)`$ rational. Then uniformly for $`k\le\xi\log_2 N`$ the new tables fit the width in (17) and $`a+b_0\le a_\sigma(r)`$ eventually. For fixed $e$ throughout a shell there are **at most three** values of $a$ and thus at most six receiving tables. For each, bound its loss on the lengths that use it by its whole sum in (17). The difference of the two normalized estimates has total absolute error $`o(N)`$ per source table, giving $`G_\xi`$. No union over a polynomial menu has been taken. Both implications use time $`2^{O(r+1)}`$ including construction of the unary inputs, full output reads and rational operations, because $`\ell=2r+O(\log(r+1))`$. Guard scans of descriptions, calculated widths, the offset range and exponents, returning zero outside the intended domain or for a horizon exponent above $`8p(r+1)+h_0`$. No guard needs an error indicator.

## A consistent prefix construction

Assume $`C_\eta`$ from [the fraction comparison](fractions.md#quantifiers), with $`\tau`$ as in (8). We prove

```math
 C_\eta\ \Longrightarrow\ P^\infty_{\tau/60}.
 \qquad (18)
```

For a band $`\ell\ge1`$ use $`W_\ell=2^{\ell/2}/\sqrt\ell`$. Write $`M\le\ell\lt2M`$ with $M$ dyadic. First keep every jump at $`(k+1)2^a\le\ell`$ exactly. By [the short-history charge](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories) there are at most $`(k+1)^{2^a}\le2^\ell`$ padded row lists per word. Test joint legality and count the word once if any succeeds. All indices and checks together take $`2^{O(\ell+1)}`$. On the remaining terms in this band use cutoffs

```math
 K=\lfloor(\tau/2)\log_2 M\rfloor,\qquad
 A_*=\lfloor(1+\tau/2)\log_2 M\rfloor .
```

Put zero at widths $`k\gt K`$ or exponents $`a\gt A_*`$. The short rule takes precedence. For the remaining terms $`M/4\le r\lt M`$ eventually. In the dyadic shell $`I_N`$ of such an $r$, $`N=M/4`$ or $`M/2`$, so the width and exponent ranges fit (9) uniformly for large $M$. Compute with $`q=2^{\lceil\tau\log_2 N\rceil}`$ there. Use defaults if small values fail a range check.

**Accounting for a cut inside a word interval.** Set $`g=\lfloor b/2\rfloor`$ at the source shell, $`b=\log_2 q`$. Split the $`2^r`$ words into $`B_*=2^g`$ consecutive cells according to their first $g$ bits. For each cell use (9) for that fixed word prefix $w$. Multiply by $`2^r`$, round down and clip to $`[0,2^{r-g}]`$. Put that many jumps at the **first** candidate positions of this cell. All increments are binary. An estimate can be wrong at an individual word. We require accuracy of the prefixes, with no claim of deciding that word.

Let $`u_{e,r,a}`$ denote the maximum absolute discrepancy of any initial part of this term divided by $`2^r`$, considering only its own candidate indices. For fixed $`e,a,N`$ the rule on the estimated region gives

```math
 u_{e,r,a}\le \sum_{|w|=g}|\widehat p_{r,w}-p_{r,w}|
       +B_*2^{-r}+1/B_*,
 \qquad
 \sum_{r\in I_N}u_{e,r,a}=O(N/\sqrt q)
 \quad\text{on the selected terms}.
 \qquad (19)
```

In the sum set unselected costs to zero. Clipping cannot increase a full cell error. At a cut, all earlier cells cost at most the sum of full cell errors, and there is at most one partial cell with both counts between zero and its capacity. Sum (9) individually for each cell. Their exceptional sets may be disjoint. A joint guarantee on all $w$ at a fixed $r$ would be unjustified. We can also take any specified easily recognized subfamily of entire terms exactly if their word bits are computable in the same bound. This just removes their costs.

**All literals in one shell.** Let $`Y_\ell`$ be the supremum in the band of the absolute difference of local cumulative counts divided by $`W_\ell`$. Initialize both at zero at the start of the band. Include the completed total. Summing individual bounds over terms is valid even if a partial term is followed immediately by unrelated jumps.

Let $`n_k`$ count literal spellings. The [raw grammar calculation (5)](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/batch.md#charging-every-literal-spelling) gives $`\sum_k(k+1)n_k(64/125)^k\lt\infty`$ and $`(128/125)^{30}\gt2`$. One way to check convergence is to weight each unary symbol field by its bit length using variable $v$ slightly above $`64/125`$. The unrestricted mass of a tape triple $`v^3(1+v+v^2)/(1-v)^2`$ is below one, and the two state fields with one bit from the row count have mass $`v^3/(1-v)^2\lt1`$. Sum geometric series for the ordered rows and header fields and use the strict slack for the factor $`k+1`$.

For any nonempty subset of the residual terms in a fixed bin, the largest length has the least deadline $`H_*`$. Its word population bounds the sum by twice that population, since there is one exponent per length. As in [the earlier band estimate (3)](https://github.com/amcnamara/research-complexity/blob/f6126d63a72b1ac54edfea2bc8b57ad1cc112eb2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-repeats/windows.md#premise-and-coordinates),

```math
 \frac{\sum 2^r}{W_\ell}
 \le 2^{-k}\sqrt{\ell/H_*}\le2^{-k}\sqrt{k+1}.
 \qquad (20)
```

Thus the large widths contribute $`O(2^{-K/30})=O(M^{-\tau/60})`$ to each $`Y_\ell`$. The exponents above $`A_*`$ cost $`O(M^{-\tau/4})`$ by the middle bound summed over spellings. Capacity also bounds every exceptional prediction.

For each remaining literal and fixed $a$ a length $r$ goes to exactly one band. Multiply (19) by the last bound in (20), valid even on a singleton term. Summing over both source shells and at most $`A_*+1`$ exponents costs $`O(2^{-k}\sqrt{k+1}\,M^{1-\tau/2}\log M)`$ for this literal. The grammar sum converges. Consequently

```math
 \sum_{\ell\in I_M}Y_\ell=O(M^{1-\tau/60}).
 \qquad (21)
```

This step permits all errors in a cell or a table to occur together. The sum with actual capacities replaces a union bound over descriptions. Compare [the closed review's fixed-length estimate](https://github.com/amcnamara/research-complexity/blob/6ccfbedc43d44179fba6ece521f7cf8bd3cf1933/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-shell/charges.md#one-bad-data-length-across-all-receiving-bands).

**One sequence at all horizons.** Use these same bits wherever their sizes occur. Every construction parameter depends only on the address or its band. For horizon exponent $h$ only bands through $`\lfloor h/p\rfloor`$ can contribute, since $`S(i)\ge i^p`$. Ignore the invalid band zero. With $`m=h-p\ell\ge0`$ the multiplier of $`Y_\ell`$ in (13) is at most

```math
 \sqrt h\,2^{-\rho h}W_\ell
 =\sqrt{p+m/\ell}\,2^{-m/(2p)}
 \le(p+m)2^{-\lfloor m/(2p)\rfloor}.
```

The series in $m$ converges and each band pays each delay at most once. This is the [reviewed summation](https://github.com/amcnamara/research-complexity/blob/6ccfbedc43d44179fba6ece521f7cf8bd3cf1933/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-shell/review.md#from-separate-errors-back-to-the-batch) now applied to the worst cut. The triangle inequality and (21), summed over the dyadic shells through $`2M/p`$, give $`\sum_{h\in I_M} z_h^\infty=O(M^{1-\tau/60})`$. This includes earlier errors still present at every later position and the last partially visible band. The [previous common sequence](https://github.com/amcnamara/research-complexity/blob/f6126d63a72b1ac54edfea2bc8b57ad1cc112eb2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-repeats/bands.md#computing-the-record-without-the-true-counts) had to fit estimates and their incoming offsets. Here no band fits an independent additive constant. Local bits, including the entire earlier cumulative error, are shared outright.

For arbitrary $X$ use the same rule through the last relevant index. Band computation takes $`2^{O(\ell+1)}`$ time even with repeated full listings by (9) and the short bound. All calls, all internal minimizations, writing every increment and all $X$ cumulative outputs cost one polynomial in $X$. No graph, advice, random seed or convergence rate is given.

## Returning to the local tests

If $`P_\delta^\infty`$ holds with $`0\lt\delta\lt1`$, fix $`0\lt\sigma\lt2\delta/3`$ rational. Use (13) for each of the two endpoints in (16). Throughout the indicated range,

```math
 \frac{2^{\rho h-r}}{\sqrt h}
 =2^{k+1+\rho h_0}\sqrt{2^a/h}
 =O(N^{3\sigma/2}),\qquad
 h=2pr+O(\log N).
```

At a fixed $r$, even the largest error across all tables, addresses and offsets is bounded after normalization by $`O(N^{3\sigma/2})`$ times the sum of $`z_h^\infty`$ over the possible integer shifts of $`2pr`$. There are $`O(\log N)`$ shifts. For each shift the map from $r$ to $h$ is injective and lands in a fixed number of comparable dyadic shells. Hence both versions of (17) hold with bound $`O(N^{-\delta+3\sigma/2}\log N)`$ even for the enlarged maximum. This is a consequence of the constructed procedure. It was not an assumption on the given moving tables.

[Prefix.lean](Prefix.lean) checks clipping, partial cells, summation with separate costs, the two endpoint inequality and spreading one band's contribution over later horizons. [prefix.py](prefix.py) tests actual gaps of $S$, including hypothetical adjacent jumps, both final offsets and the [spare-tape control](control.md). It verified 2,736 individual pairs, 1,368 mixed shifts, 36 inclusive deadlines, 28,672 cell cuts, 163,808 horizon shifts and 15,360 delays. The proofs of the construction, uniformity, asymptotic summation and graph interpretation are for independent review.
