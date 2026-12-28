# The width of a literal family

DECIDE · [Loader and rank convention](loader.md) · [Common positions](positions.md) · candidate for review

There are two charges in sending a source and a table index. How many bits represent all possible sources? How much literal CLOCK syntax does the chosen loader need to deliver those bits? The answers give a strict width threshold for this implementation.

## Counting the header together with the rows

In the notation of [equations (12) and (13)](loader.md#counting-and-ranking-source-descriptions), let $`z_*`$ be the solution of

```math
 U(z_*)^2 B(z_*)=1,\qquad
 \lambda=-\log_2 z_*\simeq 0.965760 . \qquad (14)
```

Strict increase and evaluation at $`1/2`$ and $`53/100`$ put it strictly between them. In particular $`z_*U(z_*)^2\lt1`$. Let $`C_k`$ count valid literal strings of lengths through $k$, and $`\bar C_k`$ count the relaxed strings of the loader lemma through the same length. Then

```math
 2^{\lambda k-O(\sqrt k)}
 \le C_k\le \bar C_k
 \le 2^{\lambda k-\Omega(\sqrt k)} . \qquad (15)
```

The lower bound already holds for tables with no accepting transitions and two states. In particular this counts **descriptions**. A single semantic behavior can account for the lower bound.

**Upper bound.** Write $`F(z)=U(z)^2B(z)`$. At any fixed count of tapes $`t\ge1`$ and rows $`s\ge0`$, the sum of the weights $`z^{\rm length}`$ of all relaxed strings is

```math
 U(z)^2 z^2 z^t\big(zU(z)^2\big)^s F(z)^{ts}. \qquad (16)
```

Indeed there are two free counts in the header, two fixed counts, two state fields in each row and $`ts`$ triples. Here we charge the row-count field even when $s$ grows. At $`z_*`$ the sum over $`t+s\ge a\sqrt k`$ is exponentially small in $`\sqrt k`$ for any fixed $`a\gt0`$, by two geometric tails. Multiplying by $`z_*^{-k}`$ bounds their total number through length $k$. For the other headers take $`z'=53/100`$, with $`z'U(z')^2\lt1`$. Now $`ts\le a^2 k/4`$. Again summing two geometric series gives a bound on the count of

```math
 O\!\left((z')^{-k} F(z')^{a^2 k/4}\right).
```

Choose $a$ small enough that $`F(z')^{a^2/4}\lt z'/z_*`$. This part is exponentially smaller than $`z_*^{-k}`$ even on the scale of $k$. This proves the upper bound in (15), improving (13). The same integer ranking algorithm now gives a width at most $`\lambda k+O(1)`$ without knowing this real constant.

**Lower bound.** Give a triple of field values $`(i,j,b)`$, with $`i,j\ge0`$ and $`0\le b\le2`$, probability $`z_*^{i+j+b+3}`$. This is normalized by (14). Its bit length has finite mean $\mu$ and finite variance $v$ by geometric tails, with $`\mu\ge3`$. For a fixed large constant $L$ set

```math
 t=s=\left\lfloor\sqrt{(k-L\sqrt k)/\mu}\right\rfloor .
```

For large $k$, declare these counts, two states and $`\lceil\sqrt k\rceil`$ symbols. Use source and target state zero in every row. All fields besides triples cost at most $`10\sqrt k`$ bits eventually, including all header counts and row endpoints. Fill the $`ts`$ slots independently from this distribution.

The mean total triple length $`\mu ts`$ lies between $`k-(L+2\sqrt\mu)\sqrt k`$ and $`k-L\sqrt k`$. The variance is at most $`vk`$. For fixed $`J\gt2\sqrt v`$, the total is within $`J\sqrt k`$ of its mean with probability at least $`3/4`$ by Chebyshev's inequality. The probability of **any** out-of-range symbol is at most $`2ts\,z_*^{\lceil\sqrt k\rceil}=o(1)`$. Choose $`L\gt J+10`$. With probability at least $`1/2`$ eventually, we get a valid table of length at most $k$ with at least $`k-(L+2\sqrt\mu+J)\sqrt k`$ bits in its triples. Each such string has probability at most $`z_*^{k-(L+2\sqrt\mu+J)\sqrt k}`$. Taking the ratio proves (15). The order of the slots is part of the string, and duplicate rows are legal.

## What fits

Fix $`N=2^n`$, $`W=c_0N`$ with constant dyadic multiplier, and $`m=2^s`$ where $`s=\lceil\sigma n\rceil`$. Consider **this** prescription for every valid source $e$ of length $`k\le\beta n`$ and every $`0\le c\lt m`$. Write self-delimiting binary numerals for $`k,s`$ using $`1^{|u|}0u`$ for each numeral $u$. Then write the relaxed rank of $e$ in exactly $`\lceil\log_2 a_k\rceil`$ bits and the $s$ bits of $c$, most significant first, preserving leading zeros. The rank field may be empty. Load these $P$ bits by [equation (9)](loader.md#description-charge) with the specified square-root choice of cost, row selectors and addresses. Use one fixed interpreter with all parameters hardwired.

The resulting tables all fit in $`\eta\log_2 W`$ bits for all sufficiently large $N$ **if and only if**

```math
 \sigma+\lambda\beta\lt\nu\eta . \qquad (17)
```

Here $`\sigma,\beta,\eta\gt0`$. For sufficiency, $`s\le P\le(\sigma+\lambda\beta)n+O(\log(n+2))`$. Formula (9) applies uniformly and gives literal length $`K\le(\sigma+\lambda\beta)n/\nu+o(n)`$. The two size fields can be parsed before unranking. Source validity is checked after recovering its exact bits.

For necessity, apply (15) to the rejecting family through length $`\lfloor\beta n\rfloor`$. At some eligible length $k$ the rank field has width at least $`\lambda\beta n-O(\sqrt n)`$, by distributing over at most $`1+\lfloor\beta n\rfloor`$ lengths. Thus $`P\ge(\sigma+\lambda\beta)n-O(\sqrt n)`$ for this source. For the loader take $`h=\lceil\sqrt P\rceil`$, $r$ actions, $J$ bits per chunk and $`T=\lceil P/J\rceil`$ storage tapes. The total count of words of cost $h$ gives $`J\le\nu h+O(1)`$ by (8). Hence the storage triples alone cost $`Th\ge P/\nu-O(\sqrt P)`$. The data rows additionally contain the selector triples on at least $`\lceil\log_2 r\rceil`$ flag tapes in **every** row, and $`r\ge h/5`$. These cost $`\Omega(\sqrt P\log P)`$ further bits. When $`\sigma+\lambda\beta=\nu\eta`$ this exceeds the available slack of order $`\sqrt n`$ plus the constant from $`c_0`$. Larger payload coefficients also fail. In particular syntax-preserving storage can fail even when every source fraction is zero.

## What counting alone excludes

Through $`\lfloor\eta\log_2 W\rfloor`$ there are $`o(N^{\lambda\eta})`$ valid descriptions. To obtain $`\Theta(N^\sigma)`$ **distinct** literal tables in this shell, one necessarily has $`\sigma\lt\lambda\eta`$. If $`\sigma\ge\lambda\eta`$, even querying every admissible table at every position leaves only $`V'=o(N^{1+\sigma})`$ distinct cells. Duplicating an identical deterministic call supplies the same report. In a fixed interval design on those distinct cells with arbitrary clean middle replies and arbitrary edits on the common positions, [equation (3)](positions.md#two-necessary-charges-together) then rules out order $`N^\kappa`$ recovery. Indeed $`V'/(2E+1)=o(N^{\gamma+\sigma})=o(N)`$ and $`\sqrt{V'}=o(N^{(1+\sigma)/2})`$. Counting for **all** sources also requires $`\sigma+\lambda\beta\le\lambda\eta`$ if the map from source and index pairs to descriptions at this shell is injective, by (15) on both sides.

The last two tests have different hypotheses. A table used for several sources may avoid the injectivity charge. A program exploiting the particular behavior of a source need not handle all abstract supports. The gap between feasible motion encoding and the description count remains open for other implementations. Neither counting test bounds arbitrary deterministic decision algorithms.
