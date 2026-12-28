# CHECK of the pointwise CLOCK comparison

**Confirmed under the stated hypotheses.** The [pinned claim](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/point.md) concerns the error of a full prefix array separately at each large horizon. The three implications have different inputs. None establishes the existence of a procedure satisfying its input guarantee.

| Input under the exact image | Verdict | Output and total cost |
| --- | --- | --- |
| [Critical per-table bound (14)](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/critical.md#one-hypothesis-and-one-estimator), $`2/3\lt\alpha\lt1`$, $`0\lt\lambda\eta\lt1`$ | Confirmed | $`\mathcal P_{1/32}`$ at **every** large exponent, polynomial in unary $X$ |
| $`\mathcal P_b`$, $`0\lt\alpha\lt1`$ | Confirmed | $`\mathcal F_{b/5}`$ from one horizon for the whole length, hence $`\mathcal G_{b/5}`$, in $`2^{O(r+1)}`$ |
| $`\mathcal G_v`$, $`0\lt\alpha\lt1`$ | Confirmed | $`\mathcal F_{v/4}`$ in $`2^{O(r+1)}`$, hence $`\mathcal P_{v/120}`$ in unary polynomial time |

Here the parameters are fixed rationals as in the pin, with $`b,v\gt0`$. Taking $`v=b/5`$ in the last row gives coefficient $`b/600`$. The costs cover all calls, reads and outputs with common constants and onset. A [parameter clarification](#when-the-rate-is-only-a-bound) below distinguishes a numerical guarantee from generating an exact list of labels.

## Scope and evidence

I froze the first test and prior exposure before disclosure. This was a reused CHECK session with substantial exposure to the layout, compiler, prefix, rate and shell comparisons and earlier searches. I knew the main techniques and cannot exclude fragments of the claim. I had no recollection of verifying these three quantitative implications. I tested concentration on one unchanged table and one array position, seams between dyadic shells, clipping, physical and logical deadlines, literal costs and arbitrary in-gap votes. The [independent arithmetic and replays](checks.md) include a direct bound for the first moment and a sharp test of endpoint errors. The pin covers the [eight source files and result](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/results/l2-clock-point.json) at cd05a48079fd381b8d155aea9722578d464a61a5. I checked all nine digests and read the committed bytes. The references below identify dependencies. This verdict applies only to the addressed implications.

Assume the [exact layout](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) under its [compiler premise](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). At a successful size there must be **one** simple subcubic graph on which exactly half the singleton markings work. The size bit $`B(n)`$ vanishes at zero and outside the following image. With fixed positive integers $`c,d`$,

```math
 S(i)=2c(2i+4+(i+2)^d)^2,\quad p=2d,\quad
 i=(1P(e)P(w)1^a)_2,\quad P(y)=1^{|y|}0y .
```

At each valid index $`B(S(i))=1`$ exactly when $e$ accepts $w$ within the encoded deadline. Count each accepted word once. Invalid codes reject. For a valid literal table $e$ of length $k$, write $`A_e(r,a)`$ for the number of words of length $r$ with any joint legal accepting history through tick $`H=2^a`$, and $`\pi=2^{-r}A_e(r,a)`$. The initial and last states count. A left exit is illegal even on the final transition. The precise locations and exclusion of every additional size matter to both directions.

With $`C(t)=\sum_{1\le n\le t}B(n)`$ and $`X=2^h`$, use

```math
 L(h)=(\log_2 h)^\alpha,\qquad
 E(h)=X^{-1}\sum_{0\le t\lt X}|\widehat C_X(t)-C(t)|,\qquad
 z_h=\sqrt h\,2^{-h/(2p)}E(h).
```

Write $`\mathcal P_b`$ for $`z_h=O(2^{-bL(h)})`$ for all large integers $h$. Write $`R=r+1`$, $`m=\lceil\log_2 R\rceil`$, $`u_v(m)=\lfloor v m^\alpha\rfloor`$. For every large $r$ and every $`k\le u_v(m)`$, $`\mathcal F_v`$ requires additive error at most $`2^{-u_v(m)}`$ on all $`0\le a\le m+u_v(m)`$. At just $`a=m+u_v(m)`$, $`\mathcal G_v`$ requires the bit zero for $`\pi\le1/3`$ and one for $`\pi\ge2/3`$. Either bit is allowed in between. Each premise specifies one deterministic machine. There is no free preprocessing, advice, graph or random sample.

## Common cost and promise checks

**Literal width.** I checked the [simpler loading bound](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/point.md#a-simpler-loading-bound-suffices) using only the [individual probes](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/capacity.md#a-single-joint-row-per-block-and-initial-symbol). With a known first bit, a payload of $B$ bits costs at most

```math
 B/\lambda+O\big(B^{2/3}(\log B)^{O(1)}\big),
 \qquad \lambda=-\log_2 x,\quad x^3(1+x)=(1-x)^2,\quad 0\lt x\lt1 .
```

Here the restriction to zero write on a stay concerns the loader alone. The stay index is one. With read and write unbounded the mass of one data triple at $x$ is $`x^3((1+x^2)/(1-x)^2+x/(1-x))=1`$. With indices capped at $`J_0=1+\lfloor\log_2 B\rfloor`$ and $`K_0=\lfloor B^{1/3}\rfloor`$ data tapes the loss is at most $`2K_0 x^{J_0+1}=o(1)`$. Substitution at $`53/100`$ and monotonicity give $`x\lt53/100`$ and $`2^8(53/100)^9\lt1`$, hence $`\lambda\gt8/9`$.

Group rows by payload cost $w$ and let $`N_w`$ be the count. Among the $`O(K_0\log B)`$ costs some $`N_w x^w`$ is at least the reciprocal of twice that count. Since $`w\ge3K_0`$, maximizing $`\lfloor\log_2 N_w\rfloor/w`$ gives at least $`\lambda-O(\log B/K_0)`$. Exact counts by appending a triple and lexicographic block ranks take polynomial time in $B$. The final partial block wastes at most $`O(K_0\log B)`$ bits.

Each of $`O(1+B/K_0)`$ data rows uses low state numbers and $`O(\log B)`$ extra fields of bounded cost, including its contribution to the row count. At cell two the indexed joint row requires the full proposal. A wrong proposal stops. After the move every data head is on blank, and the distance to the guard at four identifies the motion. Returning to cell two reads and erases the write. Thus a single tape can be probed while the others remain parked, and successive blocks recover exactly the address. Unrolling one tape and bounded symbol at a time costs $`O((K_0+\log B)(\log B)^{O(1)})`$ auxiliary rows and states. Charging both unary state numbers, all tape triples in each row, header and fixed continuation gives $`O(K_0^2(\log B)^{O(1)})`$ extra bits. Initialization and listing cost polynomial time in $B$ on every branch. This suffices without the sharper counting or optimality claims.

**What one threshold means.** For grid size $q$ a power of two, use $`M=2q^2`$ sample positions and the [two-bit split](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/shell.md#keeping-the-promises-when-only-half-the-words-load). Accept prefix 10, reject 11, and on first bit zero load and skip both bits. The remaining mask and sequence use $r$ and $`r+M-1`$ bits. The words are the mask added modulo two to successive windows. For offsets $`i\lt j`$ and prescribed words $`U,V`$, the first $j$ sequence bits are free. Then

```math
 Y_{j+s}=Y_{i+s}\mathbin{\oplus} U_s\mathbin{\oplus} V_s,\qquad
 X_s=Y_{i+s}\mathbin{\oplus} U_s
 \quad(0\le s\lt r)
```

determines the remaining constrained bits in order. Each pair has probability $`2^{-2r}`$. Repeated words count by sample index. Pairwise independence bounds the variance of the sample mean by $`1/(4M)`$. Thus deviation at least $`1/q`$ occurs on at most $`1/8`$ of active seeds. Requiring at least $`2iq`$ successful indices at threshold $`1\le i\lt q`$ gives total fraction at most $`5/16`$ if $`\pi\le(i-1)/q`$ and at least $`11/16`$ if $`\pi\ge(i+1)/q`$. Ignored padding bits cancel in these fractions.

The existential event needs distinct indices, each with one [common list of joint rows](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence) replayed on **all** its source tapes. The common control path and each projected tape configuration agree by induction. Independent choices of a row per tape would invalidate the test. Initial acceptance uses the empty list. The last row must pass all reads and boundary tests before accepting. A physical trace cannot create an extra successful word by duplicating a history. The list is appended once and rewound per tape. A simulated head stays at its current block between successive rows. With description and counters of length polynomial in $`\log R`$ and external length $`O(R)`$, the full [sweep cost](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#charging-the-sweeps) per index is $`(R+H)(\log R)^{O(1)}`$, including resets and failed guesses.

Let $w$ be the last positive threshold or zero. If positive, $`w-1\lt q\pi`$. If $`w+1\lt q`$, the missing next vote implies $`q\pi\lt w+2`$. At the top, $`q\pi\le q`$. These bounds, including the empty set, give $`|w/q-\pi|\le2/q`$ regardless of nonmonotone replies. Only forced votes need protection.

## From per-table exceptions to every large horizon

The input to the [forward proof](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/batch.md) is one deterministic procedure taking time $`2^{O(l+1)}`$ on a unary length $l$ and literal table. In each sufficiently large shell $`2^j\le l\lt2^{j+1}`$, for each valid table of at most $`\eta j`$ bits, it gives at most $`O(2^{\lambda\eta j-j^\alpha})`$ wrong promised bits at the inclusive deadline $`2^{\lfloor(1+\eta)\log_2(l+1)\rfloor}`$. The thresholds are the same thirds as above. The constants and onset are common.

**Protect a fixed threshold.** For dyadic $`N\le r\lt2N`$ take $`j=\log_2(4N)`$, $`n=\lfloor j^\alpha\rfloor`$, $`T_j=\lfloor15n/16\rfloor`$, $`U_j=\lfloor31n/32\rfloor`$. The [integer comparison](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/critical.md#buying-repetitions-without-an-exact-real-constant) with an upper root bracket of width $`j^{-2}`$ gives $`t_j\le\lambda\eta j`$ within $`O(1)`$, since the logarithm has bounded derivative on the bracket. Take $`s=t_j-U_j`$, $`Q=2^s`$, $`g=T_j-k+2`$, $`q=2^g`$ for $`k\le T_j`$.

Eventually $`0\le s\le j-2`$, $Q$ divides $N$, and $`Q=o(N)`$. The block base $`r_0=r-(r\bmod Q)`$ lies between $N$ and $`2N-Q`$ inclusive. All lengths $`l=4r_0+i`$ for $`0\le i\lt Q`$ belong to $`[4N,8N)`$, including the last block. The quotient $`\lfloor l/(4Q)\rfloor`$ and the stored residue recover $r$. The [length construction](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/lengths.md#moving-the-test-within-the-allowed-unary-length) therefore keeps the **same literal table** throughout a vote. At each threshold the payload and error fraction satisfy

```math
 \begin{aligned}
 s+k+g+O(\log j)&\le\lambda\eta j-j^\alpha/32+O(\log j),\\[0pt]
 O(2^{\lambda\eta j-j^\alpha})/Q&=O(2^{-j^\alpha/32}).
 \end{aligned}
```

The first line includes frames for $`k,a,s,g`$, the exact source, the residue and threshold. With $`2^a\le R^{1+\eta/2}`$ the frames fit. The loading overhead is $`o(j^\alpha)`$ because $`\alpha\gt2/3`$. Thus the full table fits $`\eta j`$. The second line is eventually below half even if **all** permitted errors for the table concentrate on this block. It holds for each forced threshold with the same onset. Multiplication by the number of thresholds would charge other tables' errors to this one.

Here $`M=2^{O(j^\alpha)}=R^{o(1)}`$. The required $`2r+M+1`$ bits fit even at $`4r_0`$ since $`r-r_0\lt Q=o(N)`$. Including initialization, the tick count is $`j^{O(1)}+(M+1)(R+H)j^{O(1)}=o(R^{1+\eta})`$. The actual deadline is at least $`(l+1)^{1+\eta}/2`$. Thus every active test finishes by its own inclusive deadline. The $`Q(q-1)=2^{O(j)}`$ charged calls of length below $`8N`$ cost $`2^{O(R)}`$ in total. Majority followed by the last positive threshold gives error $`2/q\le2^{k-T_j}`$.

**Sum and place.** In band $`\ell=2k+2r+a+2`$ put $`W=2^{\ell/2}/\sqrt\ell`$. First remove the [exact short part](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories) where $`(k+1)H\le\ell`$. Even with a stop option, at most $`2^\ell`$ padded lists per word suffice. Verification uses polynomial work in $`\ell`$ per list and an existential indicator per word. This includes zero rows and initial acceptance. Clip the rest to $`[0,2^r]`$ per term. For any subset of the remaining terms for one table, with largest word length $`r_*`$ and corresponding least deadline $`H_*`$,

```math
 W^{-1}\sum 2^r\le 2^{r_*+1}/W
 =2^{-k}\sqrt{\ell/H_*}\le 2^{-k}\sqrt{k+1}.
```

Each length occurs at most once. This removes a possible factor of $`\ell`$ from summing over deadlines. Let $`T=T_{\lfloor\log_2\ell\rfloor}=(15/16)L(\ell)+O(1)`$. For $`k\gt T`$ use the full clipped price. For $`k\le T`$ and $`H\gt(\ell/4)^{1+\eta/2}`$ the middle bound totals $`O(\ell^{-\eta/4})`$ over spellings because $`\sum_k n(k)2^{-k}`$ converges. Otherwise $`2k+a=O(\log\ell)`$, so $`r\ge\ell/4`$ and $`j\ge\lfloor\log_2\ell\rfloor`$ eventually. The protected estimate applies with fractional error $`O(2^{k-T})`$ including rounding to denominator $`2^r`$.

Consequently the wide tables and the estimated terms together cost $`O((k+1)2^{-\max(k,T)})`$ per spelling in units of $W$. The [direct moment estimate](checks.md#an-explicit-upper-bound-for-the-first-moment) makes the sum $`O((128/125)^{-T})`$. Since $`(128/125)^{30}\gt2`$ and $`(15/16)/30=1/32`$, the sum of absolute bin errors is $`O(W2^{-L(\ell)/32})`$. This counts every **literal** bin, even for identical behaviour.

In $`[J,2J)`$ with $`J=2^\ell`$, the frame $`1P(e)`$ gives an interval $`[A,A+D)`$ of width $`D=2^{\ell-2k-1}`$. Delay to $`S(A+D)`$. The $r$ initial ones of the word frame put each of at most $`2^r`$ jumps within $`D/2^r`$ indices of the edge. The [clipped travel identity](checks.md#two-adverse-tests-on-the-same-prefix-array) and successive gaps $`O(J^{p-1})`$ give $`O(J^{p-1}D)`$ area per length. Prefix-free frames give $`\sum D\le J`$. Since $`S(i)\ge i^p`$, through $`m_0=\lfloor h/p\rfloor`$ the mean travel is bounded by

```math
 O\left(2^{-h}\sum_{\ell\le m_0}(\ell+1)2^{p\ell}\right)=O(h+1).
```

Even in the last incomplete band the signed error on a delayed total persists for at most $`2^h`$ positions. The lower half of the bands costs $`O((m_0+1)2^{m_0/4})`$ in the mean by clipping. In the upper half $`L(\ell)=L(h)+O(1)`$ uniformly and $`\ell=\Theta(h)`$. Geometric summation gives $`O(2^{h/(2p)}2^{-L(h)/32}/\sqrt h)`$ including the lower bands and travel. This establishes the claimed pointwise quantifier. No shift to a neighbouring horizon or assumption of cancellation was needed.

The number of frames and terms is $`2^{O(h+1)}`$, and every charged operation per term, including a call at $`r=O(h)`$, fits the same bound. Arithmetic polynomial in actual output bit lengths fits as well. The clipped cumulative counts have $`O(h+1)`$ bits. Writing all $X$ entries, or zeros for other horizons, is polynomial in unary $X$.

**Reusable fraction implication.** For $`\mathcal F_v`$ instead, use $`m_*=\lfloor\log_2\ell\rfloor-2`$ and $`T=u_v(m_*)`$ for large bands. For $`k\le T`$ and $`H\gt2^{m_*+T}`$ the least-deadline bound totals $`O(2^{-T/2})`$. On the other deadlines with $`k\le T`$ one has $`r\ge\ell/4`$, $`m\ge m_*`$ eventually, and fractional error $`O(2^{-T})`$. The same calculation with $`T=vL(\ell)+O(1)`$ gives $`\mathcal P_{v/30}`$ for $`0\lt\alpha\lt1`$.

## From one array to all eligible fractions

For the [reverse calculation](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/residue.md) put

```math
 u=u_{b/5}(m),\quad D_0=\lceil m^{\alpha/2}\rceil,\quad f=m+u+D_0,\quad
 M=f+1,\quad K=\lceil9u/8\rceil,\quad \ell=2K+2R+f+2 .
```

**Actual width and mixed lengths.** The first bit must be zero. The empty word rejects. The payload consists of the literal source padded to $u$ and short binary frames for $`k,a,M,R\bmod M`$. Its length $`u+O(\log m)`$ gives total cost $`u/\lambda+o(u)\lt K`$ uniformly. Each extra unary alphabet slot costs one bit and creates no reachable symbol or row. Padding every table to exactly $K$ therefore keeps all paths and times, and fixes one band for every label. A one-bit change without updating the band would lose two physical exponent bits.

For external length $n$ the congruence requires $`n\equiv R\bmod M`$ and the physical exponent is $`f+2(R-n)`$. No qualifying length above $R$ has nonnegative exponent. For $`1\le n\le R`$ all tests take $`(R+H)m^{O(1)}=o(2^f)`$ ticks since $`a\le m+u`$ and $`D_0/\log_2 m`$ tends to infinity. The suffix is tested at the **same logical deadline** at every length. No unsuccessful or interrupted check can accept early. Thus the true count $T$ of the padded table in this band satisfies

```math
 T=\sum_{iM\le r,\ i\ge0} A_e(r-iM,a),\qquad
 0\le 2^{-r}T-\pi\lt 2^{-f}.
```

The initial zero gives a bijection with successful suffixes. The smaller population is zero for $`r\lt M`$ and at most $`2^{r-M+1}-1`$ otherwise. This argument needs no subtraction or exact physical wait.

**Worst concentration.** The padded table contains a zero. Its successor at the same binary width stays under the same length prefix. The first quarter of both bins has tail starting 00, forcing an empty word followed by an invalid trailer. For $`J=2^\ell`$ and $`D=2^{\ell-2K-1}`$ consecutive size gaps are at least $`J^{p-1}`$ throughout the band, by the nonnegative polynomial coefficients. Let

```math
 h=p\ell+h_0,\quad 2^h\gt S(2J),\quad Q=DJ^{p-1}/4,\quad w=\log_2 Q .
```

A fixed nonnegative integer $`h_0`$ suffices. The two windows of width $Q$ starting at $`S(A)`$ and $`S(A+D)`$ are disjoint and entirely visible. The inclusive prefix difference at every equal offset is $T$. This uses the invalid quarters even when the next table is invalid. The [signed sum check](checks.md#two-adverse-tests-on-the-same-prefix-array) charges the entire error to this label. Write $`\Delta`$ for the error in the averaged difference divided by $`2^r`$, relative to $`2^{-r}T`$. Then

```math
 |\Delta|\le\frac{2^h E(h)}{Q2^r}
 =2^{h_0+5+h_0/(2p)+3K}\sqrt{2^f/h}\ z_h .
```

The factor is sharp for an arbitrary signed spike in a window. It uses $`h-w=h_0+2K+3`$. In particular the square root and all three copies of the table cost survive.

I squared the loss **after** asking for $u$ bits. Since $`h\ge2^m`$, $`bL(h)\ge5u`$. Dropping only fixed multiplicative constants, the exponent bounding $`(2^u|\Delta|)^2`$ is at most

```math
 \begin{aligned}
 2(h-w-r)+\ell+2u-m-10u
 &=2h_0+10+6K+f-m-8u\\[0pt]
 &\le 2h_0+16-u/8 .
 \end{aligned}
```

Indeed $`8K\lt9u+8`$ and eventually $`8D_0\le u`$. [Margins.lean](Margins.lean) checks this even if the construction uses a smaller budget $`U\le u`$ for padding and physical time. The remaining $`2^{h_0/p}`$ from squaring is constant. Thus the array error, the shorter population and rounding to denominator $`2^r`$ are each $`o(2^{-u})`$. Clipping to the unit interval cannot increase the error. Thresholding at one half gives the promised bit since eventually $`2^{-u}\lt1/6`$.

The same upper bound applies to every label in that array separately. No union over labels is needed. The common $`h=O(R)`$ pays for the unary input, one batch, every integer read, and even a full rescan per label. There are at most $`(m+u+1)2^{u+1}`$ labels. Integer lengths are bounded by the total batch time, so exact sums, division, rounding and all output together fit $`2^{O(R)}`$.

## From the single promised bit back to a batch

Take $`t=u_{v/4}(m)`$, $`k\le t`$, $`a\le m+t`$. At $`l=4R`$ write $`m'=\lceil\log_2(l+1)\rceil`$. Even at powers of two $`m+2\le m'\le m+3`$ and $`u_v(m')\ge4t`$. Use the common threshold calculation with $`q=2^{t+2}`$. Here $r$ is known from $l$, and the source, threshold and frames cost at most $`2t+O(\log m)`$ bits. After loading the literal width is at most $`2t/\lambda+o(t)\lt4t`$. The $`2r+2q^2+1`$ bits fit since $`t=o(m)`$. Including the inner deadline and all sweeps, the cost in ticks is at most

```math
 (2q^2+1)(R+2^a)m^{O(1)}
 \le 2^{m+3t+o(t)}=o\left(2^{m'+u_v(m')}\right).
```

Thus the **one prescribed exponent** suffices. No exceptional lengths are permitted here. The $`q-1`$ answers give error at most $`2/q=2^{-t-1}`$ without repetitions. All calls, listings and outputs cost $`2^{O(R)}`$, even over all eligible labels. This proves $`\mathcal F_{v/4}`$, and the fraction calculation above gives $`\mathcal P_{v/120}`$.

For these rational parameters the powers, floors and ceilings use integer comparisons. Tests for valid syntax, range, seed length and table fit can use bounded scans with defaults outside range or at small exceptional inputs. The machine need not know the first good length. Each implication uses a single exponent and common onset for the prescribed parameters, including all eligible tables and deadlines.

## When the rate is only a bound

The question phrases the last two numerical implications for fixed $`0\lt\alpha\lt1`$ without repeating the rational convention. Here is my uniformity check for that reading. It concerns label-wise guarantees with a common onset, allowing a list to include extra labels. It does not change the pin's exact list or single horizon claims for rationals.

* For $`\mathcal P_b`$ to fractions, let $`D_0=(1+\lceil\log_2(m+1)\rceil)^2`$ and $`U=\max(k,a-m,D_0)`$. Use $U$ in place of $u$ in the construction, keeping the required precision $`2^{-u}`$ only in the analysis. Eventually $`D_0=o(u)`$, $`U\le u`$ for every eligible query, the frames cost $`o(U)`$ uniformly and the factor $`2^{D_0}`$ dominates every fixed polynomial in $m$. The squared bound above holds with $`K=\lceil9U/8\rceil`$ and $`f=m+U+D_0`$. The shorter population and rounding still suffice since $`u=o(m)`$. Even listing $`k\le m`$, $`a\le2m`$ and charging the different horizons costs $`2^{O(R)}`$ in total.
* For the given bit at its implicit deadline, the bit machine receives the table and length. At every integer precision $s$ from $`\max(1,k,a-m)`$ through $m$, consider the interval of radius $`2^{-s-1}`$ about the corresponding last-vote estimate at $`l=4R`$. Through $`t=\lfloor(v/4)m^\alpha\rfloor`$ all intervals contain the truth for an eligible label. Indeed the largest width and time charges through this point are bounded uniformly by the estimates at $t$, including the frame costs. Intersect in increasing order with $`[0,1]`$, stopping before an empty intersection. Even arbitrary later answers leave the retained intersection inside the interval at $t$. Its dyadic endpoints are within $`2^{-t}`$ of the truth. The number of thresholds over all trials is $`2^{O(m)}`$. Out-of-range replies need no accuracy, and the premise charges total time. In the subsequent sum, attempt these estimates on $`k\le m`$, $`a\le2m`$ and clip, using zero when there is no interval. The smaller cutoff used for the proof of the tail is purely analytical.

Thus those two bounds do not require using an unspecified real as machine advice. An exact list ending at an uncomputable cutoff, or supplying an unknown exponent as an explicit input to a bit test, would need a separate assumption. The first implication uses rational $`\eta,\alpha`$ as in (14).

## Comparison and limits

The [earlier power-rate argument](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#from-uniform-mixed-totals-to-the-batch) allows losses that this coefficient cannot absorb. The [shell comparison](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers) averages over exponents. A sparse set of bad exponents can invalidate a pointwise guarantee for that same procedure, as the [waiting example](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/point.md#a-waiting-control-for-the-horizon-quantifier) illustrates. Neither comparison alone gives the first row. I used the previous probes, sweeps and literal layout directly. The new charges are adaptive precision per spelling and exact padding with length separation for a single observation.

I checked the following primary comparisons independently.

* [Goldsmith, Ogihara and Rothe, Theorem 3.5(1), p. 39](https://www.cs.uky.edu/~goldsmit/papers/tallysets.pdf#page=11) concerns exact length censuses for all NP sets and $`\mathrm{spanP}_1\subseteq\mathrm{FP}`$. The observable here is an approximate ordered prefix of one fixed spectrum.
* [Cover, Enumerative Source Encoding, Propositions 1 and 2 and inversion, pp. 73–74](https://isl.stanford.edu/~cover/papers/transIT/0073cove.pdf#page=1) supplies the lexicographic counting method. The joint row cost and auxiliary tape overhead require the separate loading analysis.
* [Dixon, Pavan and Vinodchandran, Theorem 3.1, March 2021](https://arxiv.org/pdf/2103.08589v1#page=5) relates probabilistic promise problems to pseudodeterministic circuit probability approximation. The present deterministic bit transfer charges the whole population test with an existential history predicate and literal width restrictions.

I searched the program, history, paper and library indexes for prefix and census error, sparse exceptions, adaptive precision, sampling, coding and promises. I checked academic title matches and samples of references and citations under the census preprint and journal identifiers, the promise preprint and its DOI, and the coding and two-point sampling DOIs. The snapshot used S2AG CS v2 of 10 November 2026, Crossref links of July 2026 and arXiv 316 through 25 December 2026. Historical vectors were stale, citation coverage starts in 2020 in the CS slice and some lists were empty. I did not verify a separate journal version of the promise preprint or rely on a sampling theorem for the pair law. These comparisons leave priority open.

[The checks](checks.md) cover finite identities, integer margins and examples. The decoding, literal and branch costs, asymptotic sums and uniform reductions are hand arguments. The graph image is assumed. The positive-coefficient equivalence for fixed rational $`\alpha`$ concerns the smaller budgets. No path here restores the linear width and deadline slack of (14), covers its endpoint $`\alpha=2/3`$ by the same loading estimate, or yields an unconditional unary decision result. The decision obligation stays open.
