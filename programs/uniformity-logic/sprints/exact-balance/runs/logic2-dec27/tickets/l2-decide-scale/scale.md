# Mean prefix error and the original input length

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · candidate, dependent on the [published two intervals](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md) and [CLOCK](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md)

**Finding.** Saving $`h^\alpha`$ bits in log mean error at every sufficiently large dyadic horizon gives the time exponent $`1/\alpha`$ by the existing test, with the uniformity qualification below. A converse based only on the time bound runs into a long word field even at short deadlines. The [count by field](mass.md) measures how much it can contribute. This is a structural implication. There is no assumption that a qualifying estimator exists.

## Quantifiers

Use the one fixed two-name sentence from CLOCK under the exact square compiler premise. At positive size $n$ require one simple undirected graph of maximum degree three with exactly half the singleton marks satisfying the sentence. Reject zero. No graph, mark, advice or exponent is supplied. The ordered bit sequence is given by

```math
\begin{aligned}
 S(j)&=2c(2j+4+(j+2)^d)^2,\qquad p=2d,\qquad \rho=1/(2p),\\[0pt]
 B(S(j))&=U(y)\quad\text{when the canonical numeral of }j\text{ is }1y,\\[0pt]
 B(n)&=0\quad\text{off the image of positive }j .
\end{aligned}
```

Here $U$ is exactly the binary language with fields $`P(e)P(w)1^a`$, $`P(z)=1^{|z|}0z`$. All numeric entries of the table $e$ use unary runs terminated by zero. The deadline is inclusive at $`2^a`$ transitions. Malformed codes reject. No extra ignored suffix is added. The constants $c,d$ are fixed before any exponent or accuracy. Everything after this definition applies directly to the ordered bit sequence.

Fix $`0\lt\alpha\lt1`$. Assume one deterministic procedure on $`1^X`$ writes a table of binary integer estimates $`H_X(N)`$ for $`0\le N\lt X`$ in total time polynomial in $X$, charging input, shared work and output. Tables need not agree on overlaps. Require for **every sufficiently large integer** $h$, with $`X=2^h`$,

```math
 C(N)=\sum_{n=1}^N B(n),\qquad
 E_h=\frac1X\sum_{0\le N\lt X}|H_X(N)-C(N)|
 \le 2^{\rho h-h^\alpha}. \qquad (1)
```

For a fixed rational $`\alpha`$, or more generally with the scale selection condition below, the consequence on binary inputs of length $m$ is

```math
 U\in\mathrm{DTIME}\big(2^{O((m+1)^{1/\alpha})}\big).
 \qquad (2)
```

By the [linear output reduction](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language), (2) holds also for each language in $`\mathrm{NE}`$, with its own time constant. On the one unary spectrum, including inputs off the image, the corresponding bound is $`2^{O((1+\log_2(n+1))^{1/\alpha})}`$ by the fixed inverse clock. This does not assert polynomial unary time.

## Accounting for the known implication

We use the [CLOCK table lemma](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md#a-linear-table-in-clocks-unary-syntax) as a premise, pending review. For every $m$-bit seed $x$ it supplies in polynomial time a description $`e_x`$ of length $`k\le C_0(m+1)`$, containing a zero, ignoring the external word and with answer $`U(x)`$ within $`2^{K(m+1)}`$ steps. On a negative seed there is no acceptance at any time. Its linear bit length is essential here.

Fix a nonnegative integer $`h_0`$ such that $`S(2J)\le 2^{h_0}J^p`$ for every positive $J$. Consider $`h=p\ell+h_0`$, $`J=2^\ell`$. At sufficiently large $`\ell\ge L(m+1)`$ choose $`a=K(m+1)`$ or one greater for parity. The designated word length and the two interval lengths in the prior proof are

```math
 r=(\ell-2-a)/2-k\ge 2,\qquad
 W=2^r,\quad D=2^{\ell-2k-1},\quad
 Q=DJ^{p-1}/4=2^{p\ell-2k-3}.
```

For clarity, the index bin $`[A,A+D)`$ has leading bits $`1P(e_x)`$. The next bin uses the next $k$-bit field and fits because $`e_x`$ contains a zero. The first quarter of either bin cannot parse. After the table, two zeros would give an empty word and a zero in the unary budget. The $W$ designated words all occur in the second half of the first bin. The gap between successive sizes from $J$ through $`2J`$ is at least $`J^{p-1}`$ by differencing the two squares. Thus the $Q$ pairs

```math
 (S(A)+i,\ S(A+D)+i),\qquad 0\le i\lt Q,
 \qquad (3)
```

have disjoint endpoints below $X$ in the two empty quarters. Their true increases are zero on a negative seed and at least $W$ on a positive seed.

At threshold $`W/2`$, a wrong majority gives at least $`Q/2`$ different endpoints of error at least $`W/4`$ by the prior [finite loss lemma](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/Pairs.lean). Hence

```math
 E_h\ \ge\ \frac{QW}{8X}
 =2^{\rho h-3k-a/2-7-(1+\rho)h_0}. \qquad (4)
```

The two occurrences of $k$ in the interval width and the third in the word count all matter. In particular choose an integer $`B_0`$ strictly above $`3C_0+(K+1)/2+7+(1+\rho)h_0`$. As soon as $`h^\alpha\ge B_0(m+1)`$, (1) contradicts (4). The interval test therefore has the correct answer. All comparisons concern the one complete table for that horizon. There is no charge for building it separately for each endpoint.

## Uniform choice and cost

It suffices to select an integer $`\ell(m)`$ satisfying

```math
 L(m+1)\le\ell(m),\quad
 B_0(m+1)\le(p\ell(m)+h_0)^\alpha,\quad
 p\ell(m)+h_0=O((m+1)^{1/\alpha})
 \qquad (5)
```

uniformly in the time of (2). Equivalently for this purpose it suffices to have an integer scale within constant factors of $`(m+1)^{1/\alpha}`$ at that cost. A fixed large multiplier absorbs the constants. For rational $`\alpha=u/v`$, use the least integer $t$ with $`t^u\ge(B_0(m+1))^v`$, then take $`\ell=\max\{L(m+1),t\}`$. Fixed integer powers and binary search cost polynomial time in $`m+1`$. The procedure uses no externally supplied real number. A fixed computable approximation to $`1/\alpha`$ to within $`1/\lceil\log_2(m+2)\rceil`$ at the stated cost also suffices, since rounding the product with $`\lceil\log_2(m+2)\rceil`$ incurs bounded error in log scale.

For this choice **the horizon itself** costs $`2^h`$ to write in unary. The batch, every comparison, even repeated scans of the binary output, the size arithmetic and all votes together cost $`X^{O(1)}=2^{O(h)}`$. The finitely many shorter inputs before (1) applies can be included in the fixed machine. This gives (2). Nonconstant padding changes the cost on the original input.

For an unrestricted real $`\alpha`$ with no selection hypothesis, (1) implies the conclusion separately for every rational $`0\lt\beta\lt\alpha`$ with exponent $`1/\beta`$. In particular one obtains every fixed positive additive slack on the exponent $`1/\alpha`$. The endpoint by (5) cannot simply be assumed for an arbitrary real. A computable constant-factor scale, evaluated at $`m=2^j-1`$, has integer binary log within a fixed constant of $`j/\alpha`$. Hardwiring a valid constant and dividing by $j$ gives a computable real $`1/\alpha`$. This is a limitation of the selection argument. No failure of the logical implication for noncomputable exponents is claimed.

**Comparison.** With log saving $`\epsilon h`$, (4) instead permits a sufficiently large **linear** scale, recovering the prior power criterion. With log saving $`h^\alpha`$ no fixed linear scale makes $`h^\alpha\ge B_0(m+1)`$ eventually. In the other direction polynomial unary decision always gives exact prefix counts by accumulation. The weaker time in (2) only charges polynomial in $X$ on binary inputs of length $`O(h^\alpha)`$. The [field analysis](mass.md) identifies precisely which words remain long.
