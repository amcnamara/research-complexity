# Address capacity and recovery at every length

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Loader](capacity.md) · [Converse](upper.md) · [Source code](source.md) · [Sources and checks](audit.md)

**Pointwise recovery follows if $`\lambda\eta+\gamma\gt1`$, where $`\lambda\approx0.9238561`$.** The premise is one deterministic procedure with the per-table shell guarantee of [DECIDE at fe49b77c9](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers). The conclusion permits a smaller positive exponent and requires a common onset for **all** eligible shorter sources. This is a conditional implication. It uses no algorithm for finding accepting paths.

The [literal unary table](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) admits two relevant optimal rates. Let $x$ solve $`x^3(1+x)=(1-x)^2`$ in the open unit interval, and put $`\lambda=-\log_2 x`$.

| Contract during loading | Arbitrary address bits per table bit, asymptotically |
|---|---:|
| Input entirely unchanged, all words including empty | $`\lambda/3`$ |
| Input entirely unchanged, all nonempty words | $`\lambda/2`$ |
| Input entirely unchanged, one specified first symbol | $`\lambda`$ |

These rates include the fixed continuation, explicit unary names, all triples and header fields. They give exactly one successful load of the address with no other continuation, in polynomial time in its bit length on every branch. The all-word version gives a direct substitution in [equations (14)–(15)](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/lengths.md#moving-the-test-within-the-allowed-unary-length) whenever $`(\lambda/3)\eta+\gamma\gt1`$. The larger parameter range at the top uses a fixed split of the seed population **before** the load. The loader is invoked only with one first symbol in that version. It also preserves the input. Neither version changes an input cell during loading.

## Quantifiers and exponents

For a word of length $r$ on the first tape of a valid $k$-bit table $e$, use all other tapes initially blank and all heads at zero. Require a legal joint path accepting initially or through tick $`H=2^a`$, inclusive. An illegal left exit fails even on the last step. Let $`p_e(r,a)`$ be the fraction of words with such a path. A word counts once regardless of how many histories accept it.

Assume $`G_{\eta,\gamma}`$ for fixed positive rationals $`\eta,\gamma`$. One deterministic procedure on $`(1^L,V)`$ runs in time $`2^{O(L+1)}`$. For every sufficiently large dyadic base $B$ and every valid table $V$ of length at most $`\eta\log_2 B`$, consider all lengths $`L\in I_B=[B,2B)\cap\mathbb Z`$. The deadline at $L$ is

```math
 D_\eta(L)=2^{\lfloor(1+\eta)\log_2(L+1)\rfloor}.
```

If the fraction through this deadline is at most one third the required reply is zero. If it is at least two thirds the required reply is one. There are at most $`O(B^{1-\gamma})`$ wrong promised replies **per table** in the shell. Either answer is allowed in between. The onset, error constant and time exponent are common.

The conclusion is [the pointwise fraction guarantee](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#quantifiers) $`F_\epsilon`$. One deterministic procedure on $`(1^r,1^a,e)`$ in time $`2^{O(R)}`$, $R=r+1$, gives a dyadic within $`R^{-\epsilon}`$ of $`p_e(r,a)`$ for every sufficiently large $r$, simultaneously for

```math
 k\le\epsilon\log_2 R,\qquad 1\le2^a\le R^{1+\epsilon}.
```

Here are explicit choices. Use $g=3$ for the direct all-word loader and $g=1$ for the split test. Take rationals $`\epsilon,\beta`$ satisfying

```math
 \max(0,1-\gamma)\lt\beta\lt1,\qquad
 0\lt2\epsilon\lt1,\qquad 3\epsilon\lt\eta,\qquad
 \beta+(1+\lambda)\epsilon\lt(\lambda/g)\eta .
 \qquad (14)
```

With the shorter source **verbatim** one may instead require $`\beta+2\epsilon\lt(\lambda/g)\eta`$. The last inequality of (14) uses [a code preserving all word predicates through all deadlines](source.md). Existence of some such positive exponents is equivalent to $`(\lambda/g)\eta+\gamma\gt1`$ for either price. Indeed choose $`\beta`$ strictly in the available open interval, then choose $`\epsilon`$ small enough. Strict inequalities absorb all sublinear terms. The constants can be fixed before seeing any source.

For example $`\eta=1/2`$, $`\gamma=3/5`$, $`\beta=401/1000`$, $`\epsilon=1/32`$ work with $g=1$. Already $`0.923\lt\lambda\lt0.924`$ suffices to verify this. Even taking $`\beta`$ down to its infimum, the verbatim sufficient estimate fails for this **same** $`\epsilon`$. The comparison is between sufficient inequalities.

## A paid address at every threshold

Fix $`r\in I_N`$ and let $`n=\log_2 N`$. Define $`s=\lfloor\beta n\rfloor`$, $`Q=2^s`$, $`u=r\bmod Q`$ and $`r_0=r-u`$. Use

```math
 L=4r_0+t,\qquad 0\le t\lt Q,\qquad
 r=Q\left\lfloor L/(4Q)\right\rfloor+u .
 \qquad (15)
```

For all large $N$, $Q$ divides $N$, $`N\le r_0`$ and $`r_0+Q\le2N`$, so these are $Q$ distinct lengths of $`I_{4N}`$. Take

```math
 h=\lceil\epsilon\log_2 R\rceil+2,\qquad
 q=2^h,\qquad 4R^\epsilon\le q\lt8R^\epsilon,\qquad M=2q^2.
```

For each threshold $`1\le i\lt q`$ construct **one** test table used unchanged at all lengths in (15). Store the following bits in the load.

* Integer metadata for $k,a,s,h$ and the source-code length. Include the five metadata integers of the [source ranking](source.md#why-the-label-bits-fit) when using that code. A nonnegative integer is represented by the frame $`1^{|z|}0z`$ of its ordinary binary numeral $z$, with a one-bit numeral for zero.
* The source code or the full $k$ source bits. Then exactly $s$ bits for $u$ and exactly $h$ bits for $i$. Both widths include leading zeros. Take the empty residue field if $s=0$.

There is no frame doubling of a long data field. All framed integers are $`O(n+1)`$, including $a$, since the source budget is bounded. Neither the full length $r$ nor separate copies of $q$ and $M$ are stored. The bit count $b$ in the coded case satisfies

```math
 \begin{aligned}
 b &\le s+h+\lambda k+O(\log(n+2))\\[0pt]
   &\le \big(\beta+(1+\lambda)\epsilon\big)n+O(\log(n+2)).
 \end{aligned}
 \qquad (16)
```

The decoder of the short code is fixed. It runs in time polynomial in $k+1$, restoring a valid table of at most $k$ bits. Verbatim input replaces $`\lambda k`$ by $k$ and needs no source decoder. By [the full bit charge](capacity.md#charging-the-controller-and-the-continuation), the literal test table length is at most $`gb/\lambda+o(b)\le\eta\log_2(4N)`$ eventually. This is uniform since the loader parameters depend only on $b$, $`s\le b=O(n)`$ and $s$ grows. All listing including the frames and the fixed continuation is polynomial in $n+1$.

## Keeping the promises when only half the words load

Use the same [sliding-window sample](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#from-a-seed-population-to-forced-replies) in both versions. Set aside two prefix bits. The remaining length suffices since $`2Q\le N`$ and $`M\le N`$ eventually by (14), and

```math
 2r+M+1=2(r_0+u)+M+1\le4r_0\le L .
```

The **active test** takes the next $r$ bits as a mask $X$, then $`r+M-1`$ bits as $Y$. Ignore the rest. For $`0\le j\lt M`$ the word at index $j$ is $`X[v]\mathbin{\oplus}Y[j+v]`$ over $`0\le v\lt r`$. The event is that at least $`iM/q=2iq`$ indices have a successful source history through the internal deadline $H$. Count equal words at different indices separately.

Under uniform suffixes every word is uniform and each pair is independent. Indeed for $`j\lt l`$ and prescribed words $U,V$, choose the first $l$ bits of $Y$ freely and successively set $`Y[l+v]=Y[j+v]\mathbin{\oplus}U[v]\mathbin{\oplus}V[v]`$, $`X[v]=Y[j+v]\mathbin{\oplus}U[v]`$. This leaves exactly the unused suffix free after those assignments. The success fraction over indices has mean $`p=p_e(r,a)`$ and variance at most $`1/(4M)`$. A deviation of at least $1/q$ therefore occurs on at most $`q^2/(4M)=1/8`$ of suffixes. Let $f$ denote the fraction of suffixes passing the event. Thus

```math
 p\le(i-1)/q\ \Longrightarrow\ f\le1/8,\qquad
 p\ge(i+1)/q\ \Longrightarrow\ f\ge7/8 .
 \qquad (17)
```

In the direct version always load and ignore both prefix bits, obtaining fraction $f$. In the split version begin with a fixed deterministic test.

* On prefix `10` accept and on `11` reject.
* On first bit zero invoke the known-symbol loader with the head at zero. After the unique successful load, perform the active test ignoring the first two bits. The second bit has no effect.

Take a rejecting convention on insufficient input. The extra states and rows have only the fixed control and passive bank triples. On queried lengths the resulting fraction is exactly $`1/4+f/2`$. The low and high implications in (17) give at most $5/16$ and at least $11/16$ respectively, strictly within the required regions. This uses actual input populations, without a random choice or advice for the deterministic procedure. The other half of the words never starts a load. This improvement is a statement about the sample test, with the all-input rate proved separately.

## Physical time and common onset

At every active call the interpreter counts the external length by a scan, uses (15) to recover $r$ and computes the sample parameters with binary counters. All such counters and all short fields have $`O(\log(R+1))`$ bits. Recovering $r$ works even at $t=Q-1$. The table can reject invalid parameters or insufficient length. It needs no enumeration of the $Q$ repetitions. The latter is paid by the **outside** procedure.

Use the [one shared row list and sequential projection](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence) on the shorter source for each included sample. This is a description of the test predicate and its finite control.

1. Visit the $M$ indices in sequence and select exactly $2iq$ of them. For each selected index form the sample on a work tape by one pass over the mask and the indicated window. Require a legal accepting list for **every** selected index. A successful branch exists exactly for the event.
2. At one selected index, generate one sequence of entire rows following the current state, stopping at the first accepting state. Check for acceptance before rejecting at the bound $H$. For each source tape replay that **same** sequence in order on a physical tape of $R+H$ fixed-width blocks of $`k+O(1)`$ symbols. Initialize the first projection from the sample and the others blank. Validate each read and move at the current block, including the last move. Moving left from zero fails. No simulated step checks its tapes using independently chosen lists.
3. A full sweep initializes or resets the work area between projections. During a projection the head stays at the current block, moving locally. The row list advances sequentially. There are at most $k$ source tapes by the original unary header. Access to a short field, a block or a row costs polynomial time in $`k+\log(R+1)`$. The [sweep accounting](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#charging-the-sweeps) includes rewinds and failed choices. The initially accepting case needs no rows. A transition at $H$ must still pass every check. Later transitions are forbidden irrespective of the remaining outer budget.

Including all work for the load and decoding, every test branch on the intended calls has cost at most

```math
 \begin{aligned}
 &(\log(R+1))^{O(1)}+
 O\left((M+1)(R+H)(\log(R+1))^{O(1)}\right)\\[0pt]
 &\qquad= O\left(R^{1+3\epsilon}(\log(R+1))^{O(1)}\right)
 =o(R^{1+\eta}).
 \end{aligned}
```

Each joint row of the described test costs one tick even with many bank tapes. Listing all those entries is separately included in (16) and the constructor cost. With $`L=\Theta(R)`$ the physical time is below $`D_\eta(L)\ge(L+1)^{1+\eta}/2`$ eventually at every copy. All exponents and constants are independent of $e,a,i,t$.

For either extreme in (17) there are $`O((4N)^{1-\gamma})=o(Q)`$ wrong promised replies for that one table over its whole shell. Use majority for that threshold. No union over thresholds or sources is needed. The guarantee applies to every eligible table with one onset. Let $j$ be the last threshold voting one, or zero if none. Return $j/q$. When $`j\gt0`$ its vote implies $`p\gt(j-1)/q`$. If $`j+1\lt q`$, the following zero implies $`p\lt(j+2)/q`$. At the ends use $`0\le p\le1`$. The error is at most $`2/q\le R^{-\epsilon}`$, without assuming monotonicity of intermediate replies.

Powers, floors and ceilings for the fixed rational parameters use integer powers and binary lengths, with equality at powers of two tested exactly. For example $`\lceil(\log_2 R)/v\rceil=\lceil\lceil\log_2 R\rceil/v\rceil`$ for integral $`v\ge1`$. The outside deterministic procedure uses bounded scans after $`1^r`$, returns a default off range or when explicit fit checks fail, and need not know the common onset. Writing and reading $`Q(q-1)`$ calls, with each length below $8N$, takes $`2^{O(R)}`$ total time including every bit-procedure invocation and all arithmetic. This proves the pointwise claim.

## What the rates do and do not exclude

The [direct-copy test](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/lengths.md#limitation-of-direct-repetition) fixes $N$ labels and uses lengths at most $CN$, one label at most per slot. An assigned slot reports a copy of its bit. Require recovery from that label's own copies against arbitrary edits up to $`\lfloor B^{1-\gamma}\rfloor`$ per table in $I_B$. At least one table in one shell must have more than this many slots for the label. Otherwise all its copies could be set arbitrarily. Each table in $I_B$ supports at most $`B^\gamma`$ such labels.

* For **literal slots** the raw count in [the converse](upper.md#raw-descriptions) gives $`o(B^{\mu\eta})`$ tables, $`\mu\approx0.9657604`$. The sum over dyadic $`B\le CN`$ is $`o(N^{\gamma+\mu\eta})`$ after multiplying by $`B^\gamma`$. Thus direct protection fails even at $`\gamma+\mu\eta=1`$, as well as below.
* If a **predicate and length** carry at most one label, use [the deadline predicate count](upper.md#counting-deadline-predicates) instead. Count each length for that predicate once, even if several spellings are available. An adversary may apply the same edits to every spelling. This gives the stronger failure for $`\gamma+\lambda\eta\le1`$. This statement explicitly needs the additional slot rule. A bound on distinct behaviors alone cannot be substituted for a bound on raw queries.

In both sums, bound all sufficiently large bases by an arbitrarily small multiple of the indicated power, sum a geometric progression and absorb the fixed small bases. This proves only finite protection limits. In particular no claim of an efficient adversary, an impossibility of joint deductions, or a converse about arbitrary pointwise procedures is being made. The [separate collection result](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/attain.md) concerns pooled disjunctions and sparsity. The present calculation replicates individual thresholds without sparsity assumptions.

These transfers concern word fractions. They neither produce the premise procedure nor prove a general bound on deterministic balance decisions. For example recognizing the control set of sizes $`2c(t+1)^2`$ for all nonnegative $t$ needs only positivity, divisibility and an integer square test.
