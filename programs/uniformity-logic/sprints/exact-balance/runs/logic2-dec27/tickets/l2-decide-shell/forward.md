# Averaging over exponents gives simultaneous good lengths

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Finite inequalities](Transfer.lean) · candidate for review

**The forward implication.** Assume the exact CLOCK graph image. A polynomial gain on the dyadic shell mean of the normalized prefix errors gives one gap procedure with a polynomially small fraction of wrong lengths. The exceptional lengths can be taken **common to all eligible tables**. The two calls for a given table can have different horizons. A length at which any table fails is charged to a short interval of exponents covering both calls for every such table.

## Objects and quantifiers

Use the [CLOCK table and word convention](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). A valid $k$-bit table $e$ has a unary header and explicit joint rows on one-sided tapes. Tape one starts with the binary word at zero, other cells are blank and each head starts at zero. A simultaneous read, write and move takes one tick. Moving left at zero is illegal. Write $`A_e(r,a)`$ for the number of words of length $r$ with at least one legal path accepting at time zero or through tick $`H=2^a`$ inclusive. Count each word once. All lengths and exponents in the encoding are nonnegative integers.

Assume the [exact image](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#transfer-to-one-graph-size) for one fixed two-name sentence. At size $n$ the bit $`B(n)`$ means existence of a single simple graph of maximum degree three with exactly half its singleton markings successful. Set $`B(0)=0`$. For fixed positive integers $c,d$ put

```math
 S(j)=2c(2j+4+(j+2)^d)^2,\quad j\ge1,\qquad p=2d,\qquad \rho=1/(2p).
```

All other sizes have bit zero. At $`S(j)`$ the bit is the CLOCK answer on $y$ where the canonical numeral of $j$ is $1y$. With $`P(x)=1^{|x|}0x`$ the frame is $`y=P(e)P(w)1^a`$. Invalid inputs reject.

Let $`I_N=[N,2N)\cap\mathbb Z`$ for a positive power of two $N$. Each procedure is deterministic, with no advice, graph, randomness, error indicators or free preprocessing. The stated running time applies to every input with one common exponent, including all calls, construction, reads and output. The asymptotic guarantees have common constants and onsets.

**Shell mean** $`P_\delta`$. Use the [same batch model](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#the-batch-premise). Given $`1^X`$, write binary integer estimates $`\widehat C_X(t)`$ for all $`0\le t\lt X`$ in total time polynomial in $X$. For $`X=2^h`$, $`h\ge1`$, define

```math
 E(h)=2^{-h}\sum_{0\le t\lt 2^h}
 \left|\widehat C_{2^h}(t)-\sum_{n=1}^t B(n)\right|,
 \qquad z_h=\sqrt h\,2^{-\rho h}E(h).
```

Require $`\sum_{h\in I_N}z_h=O(N^{1-\delta})`$ on every sufficiently large dyadic shell, for some $`\delta\gt0`$. The average is over exponents with equal weights after normalization. Outputs at different horizons need not agree.

**Gap with exceptions** $`G_{\eta,\gamma}`$. For positive rationals $`\eta,\gamma`$ use the [one-deadline gap test](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#quantifiers) on $`(1^r,e)`$ with a separator in time $`2^{O(R)}`$, $`R=r+1`$. Set

```math
 a_\eta(r)=\lfloor(1+\eta)\log_2 R\rfloor,\qquad
 f_e(r)=2^{-r}A_e(r,a_\eta(r)).
```

A promised error is a one at $`f_e(r)\le1/3`$ or a zero at $`f_e(r)\ge2/3`$. Either bit in the middle is permitted. For every sufficiently large dyadic $N$ and every valid table of length $`k\le\eta\log_2 N`$, require at most $`O(N^{1-\gamma})`$ promised errors in $`I_N`$ **per table**. In the simultaneous variant $`G^{\rm all}_{\eta,\gamma}`$ bound instead the size of the union over these tables at that shell. The eligible length uses $N$, while the deadline uses $R$.

## Two mixed counts from the batch

Use the [two-table identity and its unary length bound](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/gate.md). For a valid description $v$ write

```math
 T_v(\ell)=\sum_{2|v|+2j+a'+2=\ell} A_v(j,a').
```

For $`a=a_\eta(r)`$ that construction lists tables $`v_-,v_+`$ of lengths $`k_-,k_+`$ in polynomial time in $`k+a+1`$. With absolute constants $`C_g\ge1`$ and integer $`b\ge0`$ it gives

```math
 k_\pm\le C_g(k+\sqrt{a+2}),\qquad
 \ell_\pm=2k_\pm+2r+a+b+2,\qquad
 T_{v_-}(\ell_-)-T_{v_+}(\ell_+)=A_e(r,a). \qquad (1)
```

The identity uses different start delays with full timing credit. The count at the common scaled target deadline is the desired word count in the earlier version and zero in the later one. Shorter data lengths have deadlines larger by factors of four or more and agree in the two versions. Longer ones have deadlines at most a quarter of the target and neither version can have started its source then. Equation (1) preserves the final legal tick. It uses the actual new description lengths in the two calls even when they differ.

Take either sign and write $`k'=k_\pm`$, $`\ell=\ell_\pm`$. The [two empty intervals](https://github.com/amcnamara/research-complexity/blob/7a8ec2e40dd724bdea53082bfa275ed605f4f07a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/census.md#from-the-table-to-one-total) give a linear estimate of the mixed count. Put $`J=2^\ell`$, $`D=2^{\ell-2k'-1}`$. In $`[J,2J)`$ the prefix $`1P(v_\pm)`$ occupies a bin $`[A,A+D)`$. A valid description contains a zero, so incrementing it gives a following bin of the same width. That description may be invalid. For $`D\ge4`$ the first quarter of each bin is empty of successes. A tail starting with two zeros would encode an empty word, then violate the all-ones suffix. Adjacent sizes in the band have gaps between $`J^{p-1}`$ and $`C_0J^{p-1}`$ by the fixed polynomial for $S$.

Choose one fixed integer $`h_0\ge0`$ with $`2^{p\ell+h_0}\gt S(2J)`$ for every band. At $`h=p\ell+h_0`$ take the mean of the batch differences at the pairs

```math
 \big(S(A+D)+t,\ S(A)+t\big),\qquad
 0\le t\lt Q=DJ^{p-1}/4 .
```

Each true difference is $`T_{v_\pm}(\ell)`$. The $`2Q`$ positions are distinct and in range. Use the exact rational mean. Its error divided by $`2^r`$ is at most

```math
 \frac{2^h E(h)}{Q\,2^r}
 = 2^{h_0+2k'+3}\frac{2^{\rho h-r}}{\sqrt h}z_h
 \le C_1\,2^{3k'}\sqrt{2^a/h}\,z_h . \qquad (2)
```

Here $`\rho h-r=k'+(a+b+2)/2+\rho h_0`$. The factor from the width and the factor from the target population both depend on the **new** length.

## One bound for all wrong lengths

Use the difference of those means divided by $`2^r`$ as a fraction estimate and return one exactly when it is at least half. A promised error implies absolute error at least $`1/6`$, including at either endpoint. For $`r\in I_N`$ and all eligible $e$,

```math
 k_\pm\le C_g\eta\log_2 N+O(\sqrt{\log_2 N+1}),\qquad
 h_\pm=p\ell_\pm+h_0=2pr+u_\pm,\quad 0\le u_\pm\le C_2\log_2 N
```

for all sufficiently large $N$. In particular $`2^a\le(2N)^{1+\eta}`$ and $`h_\pm\ge2pN`$. Define $`s=(3C_g+1/2)\eta`$. By (2) the absolute fraction error is at most

```math
 N^{s+o(1)}\sum_{0\le u\le C_2\log_2 N} z_{2pr+u} . \qquad (3)
```

The uniform factor absorbs the possible coincidence of the two calls. All offsets here are integers. Some cannot occur due to parity or other congruences. Adding them only increases the bound.

For each fixed $u$ the map $`r\mapsto2pr+u`$ is injective. Its image lies in $`[2pN,5pN]`$ eventually, inside a fixed finite union of dyadic shells with base comparable to $N$. This handles every seam, including when $p$ is not a power of two. Hence each fixed shift contributes $`O(N^{1-\delta})`$ in the sum over $r$. Summing (3) over lengths with **any** failing table and using the lower bound $`1/6`$ shows

```math
 \#\{r\in I_N:\text{some eligible table has a promised error}\}
 \le N^{1-\delta+s+o(1)}. \qquad (4)
```

[Transfer.lean](Transfer.lean) proves the finite shifted sum inequality. Only the offset range contributes a logarithmic factor. There is no factor counting all descriptions. We obtain $`G^{\rm all}_{\eta,\gamma}`$ for any rational parameters satisfying

```math
 0\lt\eta\lt\frac{\delta}{3C_g+1/2},\qquad
 0\lt\gamma\lt\delta-(3C_g+1/2)\eta . \qquad (5)
```

## Uniform cost

For $`\eta=u/v`$ compute $a$ by taking the binary length of $`R^{u+v}`$ minus one and dividing by $v$ with downward rounding. This includes exact powers. The procedure can stop at a table scan exceeding $R$, a syntax error, $`D\lt4`$ in either call, or a query exponent exceeding $`8pR`$, returning zero. All these guards are eventually inactive in the required domain. The dyadic base $N$ can also be recovered from the binary length of $r$ for $`r\gt0`$. No good-length list is used. Listing the tables, preparing the unary horizons, running both batches, reading their entire outputs, summing the indicated differences and comparing the rational result with half take $`2^{O(R)}`$ total time. Even arithmetic polynomial in the length of an exponential-size answer fits. All constants are independent of the input table.
