# Natural prefix order for the published CLOCK and the reviewed variant

DECIDE · [Main criterion](prefix.md) · direct variant, pending independent review

Put $`P(z)=1^{|z|}0z`$. The [published CLOCK](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) uses $`P(e)P(w)1^a`$ and specifies a unary table syntax. The [independent review](https://github.com/amcnamara/research-complexity/blob/094b6e5328474ac2c8a4dad5bc922814bd8c9f4c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-review/review.md#one-test-for-every-source-language) of the historical universal step uses $`P(e)P(w)P(1^a)`$ and leaves the table syntax more open. It confirms completeness under the compiler premise. It does not review the prefix criterion. Here each layout uses its own fixed sentence, test and constants. Write $`p=2d`$ for the degree of (2), even where CLOCK uses the letter $p$ for a different simulation parameter.

**Claim.** The three equivalent conditions in the [prefix theorem](prefix.md) hold here with

```math
\rho=\frac1{2p}=\frac1{4d}.
```

The [common core](core.md) and upper density conclusion also hold at this power, with arithmetic progressions in place of consecutive clock indices and two nearby intervals for measuring prefix errors. In particular a hypothetical polynomial unary decision procedure in **any** internal representation would supply the estimates. Each sentence is fixed independently of the exponent being tested.

## Why the power changes

Write $`U_1`$ for CLOCK and $`U_0`$ for the reviewed test. In CLOCK a code of length $`\ell`$ with deadline exponent $a$ satisfies $`|e|+|w|=(\ell-2-a)/2`$. Summing over the possible splits and then summing the geometric tail over $a$ gives $`O((\ell+1)2^{\ell/2})`$ codes. For the review layout $`\ell=2t+3`$ and $`|e|+|w|+a=t`$. There are at most

```math
\sum_{a=0}^t (t-a+1)2^{t-a}\le 2(t+1)2^t
```

such codes. Sum over shorter lengths and invert the clock $S$ in (2). The zero table already gives error $`O(X^{1/(2p)}\log(X+2))`$. In particular the exponent $`1/p`$ from the other coding would give a vacuous test on this natural order.

Putting the seed into a fixed machine's input and varying only the remaining payload would concentrate the valid numerals in a short region after a long unary length header. Instead put the seed into the **description field** as data to the universal test. This makes a much wider region of raw prefix arguments available for differencing, even when actual acceptances are clustered.

## A linear table in CLOCK's unary syntax

**Table lemma for CLOCK.** For a binary seed $x$ of length $m$, construct in polynomial time an explicit table $`e_x`$ of $`O(m+1)`$ bits. It ignores its external word $w$, has an accepting path precisely if $`U_1(x)=1`$ and finishes on every branch within $`2^{K(m+1)}`$ transitions for a fixed positive integer $K$. Its code contains a zero. This constant length factor matters. A logarithmic overhead per input bit would lose the single exponential bound.

Take the least $`b\ge1`$ with $`b2^b\ge 2m+1`$, and put $`k_0=2^b`$. Append zeros to $`P(x)`$ to length $`bk_0`$ and split into $`k_0`$ words of $b$ bits. Index these words in ordinary binary order by addresses of length $b$. Use one dedicated one-sided tape per address, blank forever. Its head starts at zero. Only the head position changes. Additional tapes include the stationary external input tape, an ordinary delimited $b$-bit address counter, a tape for the output and fixed work tapes.

Start the counter at the all-zero address. At each address $z$ do the following.

1. Scan the counter in $b$ states, one per bit position. On reading a bit, advance exactly those dedicated heads whose address at that position disagrees. Each such subset is fixed by the position and the scanned bit. Thus the head at address $i$ has position the Hamming distance between $i$ and $z$. Exactly the head at $z$ has position zero.
2. For each of the $b$ positions of the payload word offer two joint instructions, one per proposed bit $g$. Move left on precisely those dedicated tapes whose stored **table** bit at this position disagrees with $g$, staying put on the others. The row is legal exactly when $g$ is the bit at $z$. A wrong bit would move the unique zero head left. Remember the position and bit in the state, restore every moved head by one right step and append $g$ to the output. All the moves are literal entries of rows. No head test or wildcard read is required.
3. Scan the counter back in reverse order, undoing the mismatch increments by left moves. Each is legal since the increment it undoes is still present. All dedicated heads return to zero. Increment the counter and repeat until overflow.

The counter can use low bit first with an end delimiter and a carry flag. Initialize its width with $b$ states, reuse the same scans at every address and stop on overflow instead of wrapping. After output, rewind to a delimiter and decode just the initial $`P(x)`$. Run the **fixed** interpreter for $`U_1`$ on this exact copy of $x$, handling malformed inputs too. It can use an initially blank tape with $x$ copied starting at zero. All interpreter rows leave dedicated heads stationary. In every phase cover each possible letter at the stationary external head by identical behavior preserving that letter. Branch time is polynomial for preparation and single exponential in $m+1$ for interpretation. There is no dependence on $`|w|`$.

For the row count, ordinary tapes and the alphabet have fixed size, and every dedicated read and write is blank. Only a constant number of scanned ordinary tuples occur per state. Use state zero initially and one final accepting halt with no outgoing row. The unrolled scans, paired bit states, initialization and fixed interpreter require $`O(b)`$ states and $`O(b)`$ joint rows. The header with unary counts costs $`O(b+k_0)`$ bits and includes zeros. Each row lists two unary states and $`k_0+O(1)`$ constant-size triples. The total length is

```math
O(b^2+bk_0)=O(m+1)
```

by minimality of $b$ and $`b\le 2^b`$. Listing all the specified entries costs polynomial time. The varying number of tapes belongs solely to the **described** machine inside the numeral. The external universal test has fixed tapes and a known branch bound. Its interpreter for an input $x$ simulates only finitely many steps of a table, independent of this construction.

## A binary table for the review layout

Use an explicit binary listing of states, alphabets, tapes and joint rows. Use a fixed initial zero format bit and self-delimiting binary indices, for example $P$ applied to their binary numerals. List all states and use dense state numbering. For a fixed tape count and alphabet, a table of $s$ states and $`O(s)`$ rows costs $`O(s\log(s+2))`$ bits, including the list of states. The leading zero ensures that the code is not all ones. Invalid formats reject. This specifies choices left open by the review. Arbitrary inefficient table formats are outside this assertion.

**Table lemma.** From any binary seed $x$ of length $m$, in polynomial time produce a table $`e_x`$ of $`O(m+1)`$ bits ignoring its external input $w$. For every $w$ it has an accepting path precisely if $`U_0(x)=1`$, and every path finishes within $`2^{K(m+1)}`$ steps for one fixed positive integer $K$.

Here are details to avoid a logarithmic length loss. Choose

```math
b=\max\{1,\lfloor(\log_2(m+2))/2\rfloor\}.
```

Divide $`P(x)`$ into $b$-bit pieces, filling the last on the right by zeros. Use one chain state per piece and one final state. Maintain the number of pieces printed as a unary counter on a separate tape with a left delimiter. From its start scan the marks along the state chain. At the first blank the chain state gives the next piece, or signals completion. For a piece, append a mark and enter a state named by its $b$ bits, via a single destination index in the row. Emit the first bit, moving the output head right, and transition to the state named by the remaining suffix. Provide all suffix states including the empty string, shared by all pieces. On empty suffix rewind the counter to the delimiter and restart the scan. No return addresses are needed. This uses

```math
O\big(1+(m+1)/b+2^b\big)
```

states and linear in that many rows because tapes and alphabets are fixed. Rewinding and scanning take polynomial total time. Decode the initial $`P(x)`$ from the printed tape, discard the filler, and run the fixed interpreter for $`U_0`$ on the copy. Use separate work tapes throughout, with the external input head stationary and every possible scanned letter handled identically. The interpreter operates on the finite input string even if it is malformed. The state estimate gives the claimed bit length. Printing indices and listing the finite suffix states cost polynomial time. This proves the lemma including the empty seed by the same convention. The varying table is inside a numeral. Neither the outer blank machine nor the graph sentence changes.

## Two long intervals of prefix arguments

Choose $`\ell\ge L(m+1)`$ for sufficiently large fixed $L$. Let $`J=2^\ell`$, $`k=|e_x|`$ for the applicable table. The $`W=2^r`$ words with this table, deadline and arbitrary $r$-bit data give clock indices in arithmetic progression.

* For CLOCK choose $`a=K(m+1)`$ or one greater so $`r=(\ell-2-a)/2-k`$ is integral. We have $`r\ge2`$, step $`2^a`$ and common label $`U_1(x)`$.
* For the review layout take odd $`\ell=2t+3`$, $`a=K(m+1)`$ and $`r=t-k-a\ge2`$. The step is $`2^{2a+1}`$ since the last $`P(1^a)`$ is fixed. The common label is $`U_0(x)`$.

Let $`[A,A+D)`$ be the bin of indices in $`[J,2J)`$ whose numeral begins with $`1P(e_x)`$. Then $`D=2^{\ell-2k-1}`$. The next bin of the same width begins with $`1P(e')`$ where the $k$-bit integer $`e'`$ is one greater, retaining leading zeros. Both bins fit since the first description contains a zero. No other table can parse from the first bin. If the seed is negative, the first bin contains no yes regardless of the data length or deadline.

**The first quarter of either bin is empty of yes answers.** The next two bits after the table field are zero. The first forces $w$ empty. For CLOCK the second zero violates the all-ones suffix. For the review layout the second forces $a=0$, contradicting $`t\gt k`$. This rules out every possible deadline. All $W$ designated words lie in the second half of the first bin since $r$ is positive.

Retain $`G=J^{p-1}`$ and the gap bound from the [prefix proof](prefix.md#recovering-a-block-label-from-distorted-prefix-counts). For $`0\le i\lt Q=DG/4`$, compare the disjoint pairs of raw entries

```math
u_i=S(A)+i,\qquad v_i=S(A+D)+i .
```

The gap bound puts each in the first quarter's size range of its respective bin. Strictly, $`u_i\lt S(A+D/4)`$ and $`v_i\lt S(A+D+D/4)`$. Thus all endpoints are below $`S(2J)`$. The difference of true cumulative counts is zero on a negative seed and at least $W$ on a positive one. The entire second half of the first bin is between the endpoints. Other accepting words in that bin can only help, and the next table cannot interfere.

Vote one if the estimated difference is at least $`W/2`$. A wrong majority forces at least $`Q/2`$ distinct entries with error at least $`W/4`$. This is [BalancePairs.windows](Pairs.lean) with local parameter $`d=W/4`$ and with ties going to one. In the file `large B H (2*d)` means absolute error at least $d$, since that predicate compares twice the error to its third argument.

## Costs and common core

Given a sufficiently large horizon exponent $h$, use $`\ell=\lfloor(h-h_0)/p\rfloor`$, rounding down again to odd only for the review layout. This loses less than two in the real-valued quotient, so $`S(2J)\le X=2^h=\Theta(J^p)`$. We have

```math
\log_2 W=\ell/2-O(m+1),\qquad
\log_2 Q=p\ell-O(m+1).
```

Choose $`\ell`$ within two of a sufficiently large fixed multiple of $m+1$. For any fixed required positive loss $`\eta`$ in the exponents, this makes $`W/4\ge X^{\rho-\eta}`$ and $`Q/2\ge X^{1-\eta}`$ eventually. A wrong majority would give mean absolute error at least $`X^{\rho-2\eta}`$. This proves the same exact decision criterion, since the entire table, the pairs and the clocked calls still cost only $`2^{O(m+1)}`$ for fixed multiplier. The exact-to-estimate direction is unchanged.

For the common core use the same exponent intervals with $L$ enlarged by two. Check freedom on the $W$ specified progression points and take this new vote. At a fixed stage all the work still fits the same single exponential bound. The progression points have a common answer, whether positive or negative. They form the points placed in the core, while the large errors are measured across the two raw intervals. The word length losses relative to $`\ell`$ again vanish uniformly. The zero and identity tables vote zero and one respectively, since the distance between the intervals' starts exceeds $`W/2`$. The stabilization and recognition proof is unchanged.

[CLOCK head and layout tests](addresses.py) · [Review layout tests](fields.py) · [Verification limits](checks.md)
