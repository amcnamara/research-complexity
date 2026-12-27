# How often must a batch of prefix counts be accurate?

SYNTH · [Decision](../../../../../../OBLIGATIONS.md) · Candidate conditional on [CLOCK](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) and the [two intervals for its unary table syntax](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md)

**Finding.** At lower density $`\alpha\in(0,1]`$ of good dyadic exponents the precise resource is a choice among $`k=\lfloor1/\alpha\rfloor`$ possibilities **per input length** for every NE language. One choice covers the entire length. A single uniform computation can list all possibilities even for all lengths up to a given bound. The converse already gives exact counts on at least one horizon per block of $k$. Strict majority recovers uniform decision. At and below half, identifying the right possibility has a separate cost.

## Model and equivalence

Fix the published sentence $`\theta(E,F)`$ with equality and two variable names. At positive size $n$, $B(n)$ tests for one simple undirected graph of maximum degree three on which precisely half the singleton markings satisfy the sentence. Set $B(0)=0$. No graph is given. Use [DECIDE's batch convention](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/prefix.md) with the **published** CLOCK power. In this note $p=2d$ and $`\rho=1/(2p)`$. The premise about the fixed clock is

```math
S(j)=2c\big(2j+4+(j+2)^d\big)^2,\qquad
B(S(j))=U(y)\quad\text{if }\mathrm{bin}(j)=1y,\quad j\ge 1,
```

with no other yes sizes. Here $c,d$ are fixed positive integers. With $`P(z)=1^{|z|}0z`$, $U$ tests $`P(e)P(w)1^a`$ for acceptance of $w$ by the explicitly listed unary table $e$ within $`2^a`$ transitions, rejecting malformed words. The [linear reduction](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#uniform-simulation-cost) makes $U$ NE-complete. E and NE use time $`2^{O(m+1)}`$ on $m$ bits.

The following three statements are equivalent for each fixed $`\alpha`$.

1. A deterministic machine, given $`1^X`$, always writes binary integer estimates $`H_X(N)`$ for all $`0\le N\lt X`$ in total polynomial time in $X$, without advice. For some constants $`\epsilon,C_0\gt0`$, at $`X=2^h`$ for every $h$ in some set $G$ of positive integers with $`\liminf_{v\to\infty}|G\cap[1,v]|/v\ge\alpha`$, it satisfies

```math
\frac{1}{X}\sum_{N=0}^{X-1}\left|H_X(N)-\sum_{n=1}^N B(n)\right|
\le C_0 X^{\rho-\epsilon}.
\qquad (1)
```

2. A deterministic procedure on a bound $m$ produces at most $k$ bit vectors in time $`2^{O(m+1)}`$. At least one is exactly $`(U(x))_{|x|\le m}`$ in length-lexicographic order.
3. Every NE language has a deterministic machine with $k$ possible advice values. At each length $m$ one value makes it correct on **every** string of that length. Require a time bound $`2^{O(m+1)}`$ for all values, enforced by a clock if needed.

A value can be sent in $`\lceil\log_2 k\rceil`$ bits with unused patterns ignored. The distinction between three and four possibilities matters. No computational bound on the function choosing values is built into statement 3. The bound $m$ in statement 2 is paid at scale $m$, even for shorter queries. There is no single infinite advice tape whose constant prefix works forever.

## From one horizon to a whole vector

For each seed $x$ of length $s$ use the [description construction](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md#a-linear-table-in-clocks-unary-syntax). Its machine ignores the external word, accepts precisely for $U(x)=1$ and all branches finish within $`2^{K(s+1)}`$ steps. Its code has a zero and length $`b\le C_1(s+1)`$. These are substantive dependencies. In particular ordinary unary state names in a naive chain need not give that length bound.

Take $`\ell=\lfloor(h-h_0)/p\rfloor`$ and $`J=2^\ell`$. A fixed sufficiently large $`h_0`$ ensures $`S(2J)\le X`$ since $S$ has degree $p$. Choose $a$ equal to $K(s+1)$ or one larger so that $`r=(\ell-2-a)/2-b`$ is integral. For $`h\ge A(m+1)`$, one sufficiently large integer $A$ guarantees $`r\ge2`$ for every $`s\le m`$. In the numerals from $J$ through $2J-1$, the bin beginning with the leading one and the framed description has width $`D=2^{\ell-2b-1}`$. Write $u$ for its start. The successor description of the same length fits. Each of the two bins has a first quarter empty of yes indices, since the next two zeros force empty data and an invalid suffix. The $`W=2^r`$ designated data words lie in the second half of the first bin.

On this range $`S(j+1)-S(j)\ge J^{p-1}`$ by the leading monomial and nonnegative coefficients. Compare

```math
S(u)+i,\quad S(u+D)+i,\qquad
0\le i\lt Q=\frac{D J^{p-1}}4 .
```

All pairs are disjoint for this seed and below $X$. The gap bound keeps the offsets inside the respective empty quarters. The true cumulative difference vanishes on a negative seed and is at least $W$ on a positive seed. Vote one for estimated difference at least $W/2$, breaking a tied majority toward one. An incorrect label requires at least $Q/2$ pairs with endpoint error at least $W/4$ on one side. Thus the mean in (1) is at least $QW/(8X)$. The exact power loss satisfies

```math
\begin{aligned}
\log_2\frac{QW}{8X}
&=p\ell-2b-3+\ell/2-1-a/2-b-3-h\\[0pt]
&\ge \rho h-C_2(s+1).
\end{aligned}
```

The constant $`C_2`$ absorbs the rounding and $`h_0`$. Increase $A$ until $`\epsilon A\gt C_2`$. Eventually in $m$, this lower bound on the logarithm exceeds $`(\rho-\epsilon)h+\log_2 C_0`$ for **every** $`s\le m`$. Even one wrong coordinate contradicts (1). Overlapping endpoints between seeds cause no difficulty because we never add their losses. A good horizon gives the whole vector simultaneously.

## From density to a short list

Set $`\gamma=1/(k+1)\lt\alpha`$. Fix a rational $`\gamma\lt\beta\lt\alpha`$ and an integer $R$ with $`(\beta-\gamma)R\gt (1-\gamma)A`$ and $R\gt A$. Use all positive exponents

```math
A(m+1)\lt h\le R(m+1).
```

For all sufficiently large $m$ there are at least $`(\beta R-A)(m+1)`$ good ones by lower density, strictly more than $`\gamma(R-A)(m+1)`$. This subtracts the entire omitted initial segment. A limsup alone does not give this guarantee. Keep the distinct vectors occurring **strictly more** than a $`1/(k+1)`$ fraction of the time. By [finite counting](Tables.lean) the true vector survives and at most $k$ survive. At $`\alpha=1/k`$ the same strict inequality applies. Finite exceptional bounds have finite tables which can be hardwired. Only fixed integers and the uniform batch program need to appear in the resulting machine. Neither $G$ nor a rate of convergence is needed as input.

At each horizon generate $`1^X`$, run the batch once and pay for all its output. Each of fewer than $`2^{m+1}`$ seeds needs at most $X$ comparisons. Even rescanning the entire output for each endpoint, preparing descriptions, computing binary indices and doing arithmetic on polynomial-length integers costs polynomial time in $X$ per seed. This includes bad horizons. There are $O(m+1)$ horizons and $`X\le 2^{R(m+1)}`$. Grouping and comparing the whole vectors by full scans still takes $`2^{O(m+1)}`$ time. This proves statement 2.

## Advice, padding and cycling

From statement 2, for any NE language fix its linear-output reduction into $U$. For all $m$-bit inputs run the list procedure at the same integer bound $`C(m+1)`$ on output length. Pad the list by repetition to length $k$. One advice index works simultaneously. All steps, including looking up the coordinate, fit the stated bound. This proves statement 3.

Conversely apply statement 3 to the NE language $`\{0^t1x:t\ge0,\ U(x)=1\}`$. Its first one delimits the padding. At length $m+1$ test $`0^{m-|x|}1x`$ for every $`|x|\le m`$, using each possible value throughout its own vector. This proves statement 2 with the same $k$. Using separate advice for all shorter lengths would lose this guarantee.

Finally partition the positive exponents into blocks $`qk+1,\ldots,qk+k`$, $`q\ge0`$. For a dyadic horizon in a block, compute the list in statement 2 at the **common** bound $`m=qk+k`$, in deterministic order, again padding by repetition. Choose the vector indexed by $`h-qk`$. The correct index can change arbitrarily between blocks. Within a block it is tried at least once. To output the table, generate the increasing sizes $S(j)$ below $X$, using the selected coordinate for each $`\mathrm{bin}(j)=1y`$ and zero elsewhere. Since $`j\le S(j)\lt X`$, every $y$ is covered. Output all the running sums, including zero. For other horizons output zeros. Generation, scanning and writing take polynomial time in $X$ since $`m\le h+k-1`$. The lower density of **exact** horizons is at least $`1/k\ge\alpha`$. This proves (1) for any fixed positive saving. Simply cycling unrelated lists computed at different bounds could miss the right choice forever.

Thus for this model a lower density promise in the indicated range can be replaced by one exact batch per aligned block of $k$ exponents, with a possibly different uniform machine. If $`\alpha\gt1/2`$, $k=1$ and we recover [the majority consequence](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/core.md). For $`k\ge2`$ the next issue is uniform selection.
