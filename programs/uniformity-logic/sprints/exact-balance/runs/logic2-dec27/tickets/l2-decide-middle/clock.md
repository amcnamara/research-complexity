# One round on a shell with arbitrary middle fractions

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Finite proof](grades.md) · [Population checks](Population.lean) · candidate for independent review

**Conditional yes.** In the parameter range of [the previous one-round transfer, (23)](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/clock.md#quantifiers), the gain survives arbitrary intermediate fractions. We need sparsity only on the set of fractions **strictly above one third**. Each positive alternative still uses at most two distinct source lengths. All replies to calls in the gap can be adversarial.

## Machine quantifiers

Use the [literal CLOCK tables](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) with unary fields for the header and each joint transition. All heads start at zero on one-sided tapes. The input word starts there on the first tape and all other cells are blank. A move past the left edge is illegal. Write $`p_e^\zeta(i)`$ for the fraction of binary words of length $i$ admitting a legal accepting history of table $e$ from time zero through the inclusive deadline

```math
 D_\zeta(i)=2^{\lfloor(1+\zeta)\log_2(i+1)\rfloor}. \qquad (7)
```

Each word counts once. Set $`I_N=[N,2N)\cap\mathbb Z`$. Fix

```math
 \eta=1/2,\quad \xi=\sigma=1/8,\quad \beta=1/32,\quad
 12/25\lt\gamma\lt1/2,\qquad 9/16\lt\kappa\lt3519/6250. \qquad (8)
```

Take $\kappa$ rational. Any real exponent inside the interval is covered by taking a slightly larger rational one there.

Assume [the simultaneous premise](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers) $`G^{\rm all}_{\eta,\gamma}`$. One deterministic procedure on separated $`1^\ell,v`$ takes time $`2^{O(\ell+1)}`$ with a common bound on all inputs. For every sufficiently large dyadic $W$ there is one exceptional set of at most $`E\le C_0 W^{1-\gamma}`$ lengths in $`I_W`$, with fixed finite $`C_0`$. At every other length, for every valid $v$ with $`|v|\le\eta\log_2 W`$, it must return zero for $`p_v^\eta(\ell)\le1/3`$ and one for $`p_v^\eta(\ell)\ge2/3`$. All other replies are free.

Then one deterministic procedure works on **every** sufficiently large $`N=2^n`$ and **every** valid source $e$ of length $`k\le\beta n`$. Take the sets of [(1)](grades.md#finite-hypotheses) with $`p_i=p_e^\xi(N+i)`$ for $`0\le i\lt N`$. Under the sole population restriction $`|S|\le N^\kappa`$, the procedure returns all the required answers,

```math
 \{i:p_i\ge2/3\}\subseteq O\subseteq\{i:p_i\gt1/3\}. \qquad (9)
```

It uses at most $`m=2^{\lceil n/8\rceil}`$ distinct table descriptions per source and block, $`W=8N`$, and at most $`mW`$ calls in one round. Its total time is $`2^{O(N)}`$, including preparation, calls and readout. It uses no value of $`C_0`$. In particular a fixed source fits the description cap eventually, and sources may change between blocks. Within a block **one** source supplies all fractions.

## Amplifying three comparisons on the same word

Use the first $`\lceil an\rceil`$ bits of a word of length $`\ell\in I_W`$ for a uniform map index, with $`a=3/125`$. Reserve the next $`4N`$ bits for one seed. Ignore the remaining bits. Every combination of these fields occurs equally often.

Use the [two-increment walk](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/walk.md#the-seed-and-the-increments) with $`T_0=5184n`$ observations and compare the number of successful observation indices at each label to three thresholds. Each set of amplified labels consists of the labels meeting its indicated minimum.

| Test | Low through | High from | Minimum count | Required subset | Permitted superset |
|---|---|---|---|---|---|
| Name side | $`5/9`$ | $`2/3`$ | $`11T_0/18`$ | $H$ | $A$ |
| Collision flag | $`4/9`$ | $`5/9`$ | $`T_0/2`$ | $A$ | $B$ |
| Residual pair | $`1/3`$ | $`4/9`$ | $`7T_0/18`$ | $B$ | $S$ |

The counts are integers. The strict lower sets for the last two rows only weaken what the high endpoints force. A seed determines a length-$`2N`$ word at each observation. An index succeeds for label $i$ if its prefix of length $`N+i`$ has a legal accepting history through (7) with exponent $\xi$. Different indices bearing the same prefix count separately.

In detail, let $`B_0=2^{\lceil\log_2(8T_0)\rceil}`$, $`M_0=2N/B_0`$, $`H_0=M_0/B_0`$. The initial word is uniform. An increment concatenates $`B_0`$ windows of length $`M_0`$ in a fresh uniform $`2M_0`$-bit string, at offsets $`jz`$ for $`0\le j\lt B_0`$ and fresh uniform stride $`0\le z\lt H_0`$. Between observations add two independent increments bitwise modulo two. These powers of two are integral eventually and the seed bill is $`2N+2(T_0-1)(2M_0+\log_2 H_0)\le4N`$.

The previous [comparison with the binomial count, (3)–(6)](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/walk.md#a-count-bound-under-dependence) holds for an arbitrary accepted set and any event of its count. For independent observations the error at either required endpoint has deviation at least $`T_0/18`$. Applying the centered Bernoulli exponential estimate there with $`\Delta=1/18`$ gives an upper bound $`\exp(-T_0\Delta^2/4)=e^{-4n}`$. Thus for each label at each level the chance of violating the corresponding subset or superset requirement is bounded by

```math
 e^{-4n}+2T_0(T_0+1)((B_0-1)/H_0)^2
 =e^{-4n}+O(n^8/N^2)\le 1/(36N) \qquad (10)
```

eventually. A label in the open interval at a level has no requirement there. By a union bound, outside a **single** set of seeds of fraction at most $`1/12`$,

```math
 H\subseteq X_{\rm name}\subseteq A,\qquad
 A\subseteq X_{\rm flag}\subseteq B,\qquad
 B\subseteq X_{\rm pair}\subseteq S . \qquad (11)
```

Here the three $X$ sets are defined for analysis only. No branch has to construct them. There is no independence assumption across labels and no sum of errors over pairs.

For each name or flag, test respectively a side intersection on $`X_{\rm name}`$ or the existence of two distinct members of the bucket in $`X_{\rm flag}`$. Each event is monotone. If forced positive by its required set, its fraction is at least $`11/12`$. If impossible on its permitted set, the fraction is at most $`1/12`$. For a residual pool $P$ use the map $g$ selected by the word and ask if $`P\cap Y_g(X_{\rm pair})`$ is nonempty. With the realization through (7) below, the fraction satisfies

```math
 \frac{V_B(P)}h-\frac1{12}
 \le p_v^\eta(\ell)
 \le\frac{V_S(P)}h+\frac1{12}. \qquad (12)
```

Indeed, on every good seed the event is between its evaluations on $B$ and $S$ for the same map. This accounts for all alternatives on a word at once. In particular the two forcing conditions in [the finite proof](grades.md#finite-hypotheses) hold at every clean position, including the boundary $`1/4+1/12=1/3`$. [Population.lean](Population.lean) checks the union bound, the rectangle count for both forced outcomes, and monotonicity of the one- and two-label tests.

## Packing and collision charge

Use the [same polynomial maps and sum estimate, (17)–(21)](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/maps.md#maps-and-proof-of-the-expansion-estimate). The construction and expansion are those of [Guruswami, Umans and Vadhan, Theorem 3.3 and Remark 3.4](https://salil.seas.harvard.edu/sites/g/files/omnuum4266/files/salil/files/acm2009.pdf#page=10). In the following, $p$ without a subscript is a prime. Take

```math
 \begin{aligned}
 &a=3/125,\quad h=2^{\lceil an\rceil},\quad
 r=42,\quad L=24,\quad J=2^{\lceil \kappa n/L\rceil},\\[0pt]
 &h\lt p\le2h,\quad b=p^L,\quad
 (25/24)\kappa-a\lt v_0\lt 9/16,\quad
 2^{\lceil v_0 n\rceil}\lt q\le 2^{1+\lceil v_0 n\rceil}.
 \end{aligned}\qquad (13)
```

Choose fixed rational $`v_0`$ in this nonempty interval and the first primes above the respective lower endpoints. Use the lexicographically first monic irreducible of degree $r$ over the field of order $p$, comparing coefficients units first. For label $i$ take its base-$p$ digits as coefficients of $`f_i`$ in increasing order. For each $`0\le y\lt h`$ the bucket digits are the values at $y$ of $`f_i^{J^j}`$ reduced modulo that irreducible for $`0\le j\lt L`$. Thus for $`d=\lfloor N^\kappa\rfloor`$, $`D=2`$, by the cited estimate,

```math
 \sum_g|Y_g(S)|\le 2d(r-1)(J-1)L,\qquad
 \frac{32D\sum_g|Y_g(S)|}{hq}
 =O(N^{(25/24)\kappa-a-v_0})=o(1). \qquad (14)
```

Use $`M=m/2`$ tables for the names and flags. Order by map and bucket, with the two sides of every bit followed by the flag. Each question occupies $`T=2^{\lfloor13n/25\rfloor}`$ consecutive positions in a single table. Use blocks of size $T$ across each table, then advance to the next. A question with zero-based ordinal $j$ uses table $`\lfloor j/(W/T)\rfloor`$ and block $`j\bmod(W/T)`$. We have $`T\mid W`$ and

```math
 (2n+1)hbT=O(nN^{28/25})=o(MW),\qquad T\gt2E \qquad (15)
```

eventually, since $`28/25\lt9/8`$ and $`13/25\gt1-\gamma`$. This pays for every copy of the extra bit.

Use the remaining $M$ tables for residual pools. Give label $i$ the affine polynomial $`P_i(x)=(i\bmod q)+\lfloor i/q\rfloor x`$ over the field of order $q$. Distinct labels have different polynomials since $`q^2\gt N`$. Write $`s=\lceil q/M\rceil`$, $`R=\lfloor W/(qs)\rfloor`$. For sweep $`0\le j\lt R`$, argument $`0\le x\lt q`$ and value $`0\le y\lt q`$, assign the pool of labels with $`P_i(x)=y`$ to

```math
 z=(jq+x)s+\lfloor y/M\rfloor,\qquad c=M+(y\bmod M). \qquad (16)
```

Here $z$ is the position offset from $W$ and $c$ the table index. Since $`\lfloor z/s\rfloor=jq+x`$, each label visits $`w=qR`$ different positions. Any other label shares at most one evaluation per sweep, within the allowance $`DR`$. Moreover $`2q^2=o(MW)`$, $`q\ge M`$ eventually, so $`qs\le W`$ and

```math
 w\ge MW/(4q)=\Omega(N^{9/8-v_0}),\qquad 9/8-v_0\gt9/16\gt1-\gamma . \qquad (17)
```

Thus $`w\ge8E`$ eventually. Equations (14) and (17) give (3). The common exception set is essential since a label changes tables.

## Paying for descriptions, paths and readout

**Descriptions.** Store the raw source of length $k$ and the $`\lceil n/8\rceil`$ bits of the table index including leading zeros. Frame both widths using binary numerals with their lengths in unary. This is enough because the machine computes $W$ as the largest power of two at most the actual input length $\ell$, then $`N=W/8`$, $n$ and $`z=\ell-W`$. Use [the blank auxiliary tape loader, (8)–(9)](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md). Its fixed interpreter can include all the new comparisons. Its literal charge, including every joint row, is

```math
 P\le(5/32)n+O(\log(n+2)),\qquad
 K\le P/\nu+O(\sqrt P\log(P+2))\le\eta\log_2 W . \qquad (18)
```

Here $`2^{-3\nu}+2^{-4\nu}+2^{-5\nu}=1`$, with $`\nu\gt2/5`$, and $`5/32\lt1/5`$. The loader restores the input. Every successful dispatch supplies exactly the specified data and some legal dispatch succeeds. It costs polynomial time in $`n+1`$ to list and load. This uses the uncompressed sufficient case of (23). No writable bank rate, map address or threshold index is needed in the payload.

**Address and path.** In the first half of the tables the ordinal is $`c(W/T)+\lfloor z/T\rfloor`$. Division by $`2n+1`$ distinguishes names and flags and gives the map and bucket. Ignore the word's map field on these calls. For (16) recover $`jq+x=\lfloor z/s\rfloor`$ and $`y=M(z\bmod s)+c-M`$ and use the map field as read. Reject padding cells, invalid data, and early inputs without room for the fields. For a side guess one label and check its bucket and bit. For a flag guess **two different** labels and check their membership in the indicated bucket. For a residual pool guess an ordered pair of different labels and check that the first belongs to the pool and both agree under the selected map. Use exactly $n$ bits for each guess.

On the chosen one or two labels, generate the same walk from the seed, restarting it for the second pass. For each label guess a list of exactly the required number of distinct observation indices in order, and at each selected index certify a legal accepting history of $e$ on that prefix. The two lists need not agree. Use [the sequential joint-history projection](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#the-event-at-one-length). Keep one joint list per selected observation and label, check its states starting from zero, and replay that very list separately on every tape, testing all reads, writes and movements. Initialize with the indicated prefix and otherwise blanks. For length $i'$ the exponent of the source clock is exactly the integer quotient by eight of the bit length of $`(i'+1)^9`$ minus one, with the subtraction **before** division. Check initial acceptance, the final transition and its legality. Do not permit an extra transition. These checks suffice for one path to exist exactly when the tested predicate holds. The existential choices never add weights to the counted word.

**Ticks.** Use [the deterministic tape construction](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/maps.md#deterministic-tape-construction) with trial divisions for the primes and lexicographic enumeration with finite field irreducibility tests. The per-candidate polynomial arithmetic uses polynomial time in $n$. One branch needs only constantly many evaluations after setup. The number of source tapes and the fields of the simulated blocks are bounded by $`O(k+1)`$. With sequential histories a projected step costs polynomial time in $`k+n`$, including local head movement. The walk can rescan an entire increment string per window. Altogether including initialization, resets and failed guesses the cost is

```math
 O\!\left((N+h^2+p^r+N^{2v_0}+T_0(N+(2N)^{9/8}))(\log N)^{O(1)}\right)
 =o(N^{3/2}). \qquad (19)
```

Indeed $`ar=126/125`$ and $`2v_0\lt9/8`$. Even the shortest pooled length has deadline at least $`(\ell+1)^{3/2}/2`$. This proves that the counted populations used in (11)–(12) are realized on time, without extending any source clock.

**Readout.** List all $m$ tables for $e$ and use each at every length in $`I_W`$. The complete list of calls is fixed before a reply. Storing the results, counting repeated signs and flags, computing each label's bucket addresses and majority by direct scans take polynomial time in $N$. The $`mW`$ calls are at lengths below $`16N`$. The common time bound including copying unary inputs is $`2^{O(N)}`$. Apply (4) to obtain (9). For separated $`1^i,e`$ return the component at $i$ in its block, scanning the source field only through $`\lfloor\beta n\rfloor+1`$ bits to detect excess. Use dummy replies at zero, on invalid data or failed setup checks. This gives common time $`2^{O(i+1)}`$ on all inputs.

This result concerns word-dependent pair experiments, with a threshold applied to their population. It does not need the [separate fixed-map schedule](https://github.com/amcnamara/research-complexity/blob/6e22c5f99800c802e0df374bbd2d5931fa0f60c0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/pair_schedule.md) or the two-round choice of the earlier proof. Both use a different address budget. No assumption about a clear interval between the actual middle fractions enters (11).
