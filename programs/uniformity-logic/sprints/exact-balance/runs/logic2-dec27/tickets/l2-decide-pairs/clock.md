# A fixed family of CLOCK tests with two source lengths per alternative

DECIDE · [Finite protocols](protocol.md) · [Explicit maps](maps.md) · [Decision obligation](../../../../../../OBLIGATIONS.md) · candidate for independent review

**Yes for the actual simultaneous procedure under a strict source promise.** A branch need only use one or two source lengths. The tables and all calls can be fixed before any reply arrives. The improvement uses a uniform map index in the **counted word**. Each fixed choice gives exactly the earlier positive pair experiment on amplified label bits. The clean reply is a gap bit about the resulting population, with intermediate replies free. For a separate two-round result we can also keep the same map on every word in each residual cell.

## Quantifiers

Use [the literal CLOCK convention](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). A valid table $e$ has a unary header with state, tape, alphabet and row counts, explicit joint transitions, and one-sided tapes with all heads initially at zero. The input word occupies tape one, with all remaining cells blank. A left exit is illegal. Let $`p_e^\zeta(i)`$ count the fraction of words of length $i$ with some legal path accepting from time zero through the last tick of

```math
 D_\zeta(i)=2^{\lfloor(1+\zeta)\log_2(i+1)\rfloor}. \qquad (22)
```

A word contributes once. Assume [the simultaneous premise](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers) $`G^{\rm all}_{\eta,\gamma}`$. One deterministic procedure on separated $`1^\ell,v`$ takes time $`2^{O(\ell+1)}`$ with a common bound on all inputs. On every sufficiently large dyadic $W$ there are at most $`A W^{1-\gamma}`$ bad lengths in $`I_W=[W,2W)\cap\mathbb Z`$, with fixed finite $A$. Outside this **one common set** and for every valid table $v$ of length at most $`\eta\log_2 W`$, the answer is zero at $`p_v^\eta(\ell)\le1/3`$ and one at $`p_v^\eta(\ell)\ge2/3`$. Either answer is allowed in between.

Use the rational parameters of [(1)](protocol.md#fixed-positions-and-exact-labels) and [(15)–(16)](maps.md#choice-of-exponents). In addition take fixed positive rational $`\beta,\xi,\eta`$ with

```math
 0\lt\xi\lt\eta,\qquad
 \sigma+\lambda\beta\lt\nu\eta,\qquad
 \lambda\simeq0.965760,\quad \nu\simeq0.405685. \qquad (23)
```

The exact constants are [the syntax rate (14)](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/width.md#counting-the-header-together-with-the-rows) and [the movement rate (8)](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md). The simpler $`\sigma+\beta\lt2\eta/5`$ suffices. These are sufficient width tests for this construction.

For $`N=2^n`$, identify label $j$ with source length $`i=N+j`$. For **every** sufficiently large dyadic block and **every** valid $e$ with $`k=|e|\le\beta n`$, suppose

```math
 S=\{j:0\le j\lt N,\ p_e^\xi(N+j)\ge2/3\},\qquad
 |S|\le N^\kappa,\qquad
 p_e^\xi(N+j)\le1/3\ \text{for every other label}. \qquad (24)
```

Then one deterministic procedure recovers $S$ exactly in time $`2^{O(N)}`$, including all construction, calls and decoding. This also gives a procedure on separated $`1^i,e`$ with common bound $`2^{O(i+1)}`$. It works simultaneously over all such sources on every qualifying block, including changing sources. Each fixed source fits eventually. The same proof actually tolerates low fractions through $`1/2`$, still requiring every source length to be low or high.

In [(18)](maps.md#choice-of-exponents) take $`\beta=1/32`$, $`\xi=1/8`$, $`\eta=1/2`$. Then $`\sigma+\beta+a\lt 1/5`$ and $`\eta+\gamma\lt1`$. The whole interval $`9/16\lt\kappa\lt3519/6250`$ beats $`\chi=9/16`$ for fixed disjunctions under the common-position budget. This compares observation models and gives no lower bound for arbitrary decision procedures.

## One word for all alternatives

Take $`W=8N`$. The first $`\lceil an\rceil`$ bits of a word of length $`\ell\in I_W`$ select $`y\in[0,h)`$ uniformly, where $`h=2^{\lceil an\rceil}`$. Use the next $`4N`$ bits as one seed. The fields are disjoint and always fit eventually. Ignore all further bits. The first field is used only for the residual tests in (12). Uniformity refers to counting words, with no random choice available to the outer procedure.

Use the [shared walk](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/walk.md#the-seed-and-the-increments) with low endpoint $`1/2`$, high endpoint $`2/3`$, margin $`1/12`$, threshold $`7/12`$ and $`T_0=2304n`$ observations. Start with a uniform $`2N`$-bit string. Put $`B_0=2^{\lceil\log_2(8T_0)\rceil}`$, $`M_0=2N/B_0`$, $`H_0=M_0/B_0`$. Each increment concatenates $`B_0`$ windows of length $`M_0`$ starting at multiples from zero through $`B_0-1`$ of a fresh uniform stride in $`[0,H_0)`$, on a fresh $`2M_0`$-bit string. Add two independent increments bitwise modulo two between observations. The integers are powers of two eventually and the seed cost is at most $`4N`$ by equation (2) of that proof.

For a seed $\omega$, define $`\widehat S(\omega)`$ by putting label $j$ in the set when at least $`\lceil7T_0/12\rceil`$ indices have prefixes of length $`N+j`$ accepted through $`D_\xi(N+j)`$. This set is only for the proof. The [dependent-count comparison](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/walk.md#a-count-bound-under-dependence) and threshold tail bound give misclassification at either endpoint at most

```math
 e^{-4n}+2T_0(T_0+1)\left((B_0-1)/H_0\right)^2
 \le 1/(12N)
```

eventually, even for unrelated word sets. The union bound over **labels** gives

```math
 \Pr_\omega[\widehat S(\omega)\ne S]\le1/12 . \qquad (25)
```

Consequently on one common good seed **all** choices of lengths, pairs, pools and maps agree with their ideal truth values. There is no union bound over all pair alternatives. The two source predicates need no independent seeds and need not accept on the same observation indices.

For a singleton-signature cell at a specified map and bit, the event is that some label in the indicated side lies in $`\widehat S`$. On a good seed this equals its clean Boolean value. Thus the corresponding fraction is either at most $`1/12`$ or at least $`11/12`$ as required. For a residual pool $P$ the event is (3) for $`g_y`$ and $`\widehat S`$. Its ideal value uses $S$ at that **same** $y$. Hence

```math
 \left|p_v^\eta(\ell)-V(P)/h\right|\le 1/12 . \qquad (26)
```

This statement uses exact realization through (22), checked next. When $`V(P)/h\le1/4`$ the fraction is at most $`1/3`$, including equality. When $`V(P)=h`$ it is at least $`11/12`$. Thus outside the common errors (12) holds. Equations (13)–(14) now recover every label, regardless of replies between the thresholds.

## Paying for the tables and histories

**Descriptions.** There are $`m=2^{\lceil\sigma n\rceil}`$ literal tables per source and one call at each length in $`I_W`$ per table. Use the [lossless loader](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/width.md#what-fits) to supply the source and the $`\lceil\sigma n\rceil`$-bit table number, including its leading zeros. Briefly, encode $k$ and the index width by framed binary numerals. Rank the source lexicographically within the earlier relaxed list in header and field order. Counting completions by remaining bit length takes polynomial time in $`k+1`$. The rank costs at most $`\lambda k+O(1)`$ bits. The combined payload length $`P_0`$ and table length $K$ satisfy

```math
 P_0\le(\lambda\beta+\sigma)n+O(\log(n+2)),\qquad
 K\le P_0/\nu+O(\sqrt{P_0}\log(P_0+2))\le\eta\log_2 W . \qquad (27)
```

The last inequality holds eventually by strict slack. The [unary joint rows](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md#description-charge) use auxiliary blank movements with fixed displacement sum and fixed area to ensure that every successful load delivers the same data. There is a legal successful load, and no failed guess enters the interpreter. Listing, recovery and validation take polynomial time in $`n+1`$. The interpreter is fixed across all inputs. All rational parameters are fixed. No field, candidate list or map description is an additional input. For a proof without source ranking one may instead store its raw bits and use $`\beta`$ in place of $`\lambda\beta`$.

**Addressing.** Count the actual input length to the first blank. Take $W$ as its largest dyadic lower bound, compute $`N=W/8`$, then $n$ and $`z=\ell-W`$. Use integer operations for the ceilings, floors, powers and the primes and polynomials in [the map procedure](maps.md#deterministic-tape-construction). Reject invalid data, inadequate seed sizes and padding cells. In the first half of the tables, the table number and $`\lfloor z/T\rfloor`$ give the ordinal in (4). Recover the map, bucket, bit index and value by divisions, ignoring the word's map field. In the other half subtract $`m/2`$ from the table number to obtain the group-relative $c$. Use $`\lfloor z/b\rfloor`$ in (6) to recover sweep and point, and $`(z\bmod b)M+c`$ for the value. Here the word's map field is read, never guessed.

**Paths.** For a singleton event guess one label of $n$ bits and check all required fields. For a residual event guess two ordered labels of $n$ bits each. Check that they differ, the first belongs to $P$ and (19) agrees at the selected map. No membership in $P$ is required of the second label. These checks enumerate all alternatives by branching. For each of the one or two labels in that alternative, generate exactly the same walk from the recorded seed, rewinding it before the second pass. For that label choose precisely the required number of distinct observation indices in order, allowing equal prefix words at different indices. For each chosen index certify a successful history on the prefix of that label's length.

Use the [previous sequential replay](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#the-event-at-one-length). For $`\xi=f/g`$ in positive integers, the exponent in (22) is the integer quotient of the bit length of $`(i+1)^{f+g}`$ minus one by $g$. This is exact at powers of two. Build **one list of joint source rows per included index and tested label**, checking the state sequence from zero. Acceptance at time zero uses an empty list. Stop at first acceptance, reject if still nonaccepting at the deadline, and allow no step beyond it. Replay the same list on every source tape, checking every read and movement including the last. Initialize with the chosen prefix on the first tape and blanks on the rest. These checks enforce one joint legal history. The two labels may use different histories. Conversely a successful alternative has exactly such choices of indices and histories on both passes. The number of choices never multiplies a word's weight.

With $`i+1+D_\xi(i)`$ blocks of $`k+O(1)`$ symbols, one simulated tape is scanned at a time. Keep its simulated head at its current block between steps, scan the list sequentially and reset once per projection. The number of tapes and rows of $e$ is at most $k$. Each step uses polynomial work in $`k+\log N`$. A walk increment can rescan $`2M_0`$ letters for each window. Including resets, partial failures and the two passes, all branch costs on sufficiently large listed instances are bounded by

```math
 O\left((N+h^2+p^r+N^{2v}
       +T_0(N+(2N)^{1+\xi}))(\log N)^{O(1)}\right)
 =o(N^{1+\eta}). \qquad (28)
```

Indeed (23) implies $`\eta\gt\sigma`$ and the setup costs satisfy the estimates following (21). The actual pooled deadline is at least $`(\ell+1)^{1+\eta}/2`$. Thus the exact event asserted in (26) fits even at the shortest length, with no assumed increase in the source deadline.

**Outer time.** The number of calls is $`mW=O(N^{1+\sigma})`$, all at lengths below $`16N`$. Counting and copying unary inputs, listing the tables and decoding all singleton signatures and majorities take polynomial time in $N$ in addition to calls. This gives the stated common exponential bound. For a single requested length, compute its shell, scan the source field only through $`\lfloor\beta n\rfloor+1`$ bits to detect excess length, and return the appropriate component. Use dummy answers on zero, invalid sources or failed size checks off the eventual range.

## Alternative and boundaries

If the index of the most isolating map is fixed **after** the singleton replies as [described here](protocol.md#boolean-alternative-with-a-second-round), the second group stores its extra $`\lceil an\rceil`$ bits with short framing, ignores the word's map field and uses that same map throughout. Now require

```math
 \sigma+\lambda\beta+a\lt\nu\eta . \qquad (29)
```

The number of actual calls is unchanged. The common premise covers **all** candidate second-round tables, including the one selected by the first replies. Each clean cell then gives an exact Boolean singleton or pair answer, by (25). This proves the adaptive variant. The one-round result (23) needs no extra index, and its clean residual gap bit may combine many map choices. Neither argument supplies the uniform family required for a separate fixed Boolean residual layout per map in (10).

If the source is allowed intermediate fractions, (25) with one exact support is no longer justified. In particular a row witnessing absence of a partner need not stay absent on all good positions. If the bad lengths depend on the table, a label visiting different tables can lose more than $E$ trials. If $`\xi=\eta`$, the growing replay factors in (28) are unpaid. These are scope limits.

As a control, the easy graph support consisting of all $`2c(t+1)^2`$ with fixed positive integer $c$ and nonnegative integer $t$ is decidable by divisibility by $`2c`$ and a positive-square test. Counting a unary input and doing this arithmetic costs polynomial unary time. Likewise a source accepting exactly at powers of two independent of its word can use length arithmetic alone. Neither control requires these observations. The conditional procedure does not discharge the unrestricted decision obligation.
