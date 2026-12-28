# Which quantity has this loss?

CLOCK · [Counting proof](count.md) · [Loading proof](bank.md)

Use $`D(n)=(n\log_2 n)^{2/3}`$ for $`n\ge2`$. All counts below use at most $n$ bits of the [same syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Here $x$ and $`\lambda`$ are from [equation (1)](count.md), and $y$ is the unique root in the open unit interval of

```math
 F(y)=1,\qquad F(z)=\frac{z^3(1+z+z^2)}{(1-z)^2},
 \qquad \mu=-\log_2 y\gt\lambda .
```

| Objects distinguished | Log count in bits |
|---|---|
| Ordered valid descriptions | $`\mu n-\Theta(\sqrt n)`$ |
| Full word predicates at all inclusive deadlines | $`\lambda n-\Theta(D(n))`$ |
| Exactly loaded strings with one given first symbol | $`\lambda n-\Theta(D(n))`$ |
| Exact fractions at one sufficiently large common length and deadline | $`\lambda n-\Theta(D(n))`$ |
| A single promised reply bit | At most one bit |

Exact loaded strings use a common handoff convention, one successful path with no other handoff, and one designated output tape. The lower bound permits auxiliary tapes left idle on blank after loading. This convention also suffices for the [shell test](critical.md). The table for an individual label will use many lengths. The fraction line concerns the attainable population values across descriptions. Distinct exact values need not yield distinct promised bits.

## Raw spellings

The [raw sum at the earlier rate](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/upper.md#raw-descriptions) for fixed tape and row counts $d,m$ has header factor $`y^{q+d+r+4}`$ and row factor $`(y^3/(1-y)^2)^m`$. The latter base is strictly below one by $F(y)=1$. This already gains order $`\sqrt n`$ bits if $`d+m\ge c\sqrt n`$ for any fixed $c\gt0$. Otherwise tilt to a fixed $`y\lt z\lt1`$, as in [the projected argument](count.md#projected-weights-and-very-long-fields). The log count for fixed header and row count is at most

```math
 n\log_2(1/z)+md\log_2 F(z)+O(m+1).
```

For sufficiently small $c$ this gives a linear saving. Polynomially many parameter choices cost only $`O(\log n)`$ bits, with no bound on individual unary indices needed.

For the reverse estimate use two states and ordered rows all from zero to one. Draw each full triple independently with mass $`y^{3+u+v+a}`$, using move **index** $a$ here. Cost has constant mean $w$ and finite variance by the geometric tails. Take

```math
 d=m=\left\lfloor\sqrt{(n-C\sqrt n)/w}\right\rfloor
```

for fixed large $C$. The total triple cost is within $`C'\sqrt n`$ of $`wmd`$ with probability at least $3/4$ for suitable fixed $C'$ by the variance bound. The probability that any read or write exceeds $`C''\log_2 n`$ is below $1/4$ for fixed large $C''$ by a union bound. Use an alphabet fitting that cap and the required three symbols. The remaining costs, including both unary state fields in every row, total $`O(\sqrt n)`$ with a constant bounded independently of $C$. Choose $C$ last to fit under $n$. The surviving arrays have mass at least $1/2$, each array contributing at most $`y^{n-O(\sqrt n)}`$ after accounting for the floor. They are distinct valid descriptions, including those with unreachable instructions. This proves the first line.

## Exact address upper bound

For clarity, even an arbitrary fixed handoff followed by no comparison routine has the same upper bound. Here are the adjustments to [the predicate proof](count.md). Use one fixed input for the specified first-symbol contract. For an address choose the set of distinct rows on its successful path to entry. Keep the entry state, output tape index and the row used **last**, even if it was used earlier too. A final row may have no successor in the set. Pay for it in full. For each other row appoint one actual successor on this path, giving $m$ pointer choices. The retained set determines the address on this input because it still has a successful path and cannot add paths. No demands on rejected branches are needed in the count.

With $A=A(x)$ as in [the projected weights](count.md#projected-weights-and-very-long-fields), the bound corresponding to (2), up to polynomial factors for the distinguished conventions, is

```math
 x^{q+d+r+4}\frac{m\,m^{m-1}}{m!}
 \frac{x^3}{(1-x)^2}F(x)^d A^{m-1}.
```

This is also [the earlier marked-row estimate](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/upper.md#counting-loads) for one input case. Here $`xF(x)\lt1`$ by substitution, so both large parameters and the small-product tilt work unchanged. The empty path needs only the conventions. In the remaining range the marked row's reads have the same geometric law. In the many-row argument there are $m-1$ pointing rows and the marked row is just another possible successor. Removing one factor in that estimate costs at most logarithmically many bits. The marked-row factor including the tape header is bounded.

For the [first movement analysis](count.md#first-movements-after-a-row), use suffixes on the chosen path. Spare the marked row from tests on pointing rows and from further erasure. It can still be a helper or an actual successor. If there are $k$ sparse or repeated rows, test at least $k-1$ unmarked ones. The close-pair estimate uses only reads. Keep the marked row out of the independent set by discarding one more vertex, so a constant fraction remains. In the small-union encoding exclude the marked row and **retain every moved write on the designated output tape**, at a cost of at most one lost position per marked-for-erasure row in the estimate with $B_0$. For example choose $`\lfloor m/10\rfloor`$ unmarked nonsparse rows there. The movement restriction preserves the chosen path. Any path allowed by the decoder remains an original handoff with identical output. No claim is needed about other original paths. These changes keep the loss in (7) and the balancing step. Together with [the explicit loader](bank.md) this proves the third line, including a common polynomial preparation bound for achievability.

## Exact fractions

The second line is [equation (12)](bank.md#consequence-and-verification) and it upper bounds the fourth. For a matching count at **one** length $L$ use a leading zero for loading. Interpret the binary string formed by prepending one to the loaded $b$ bits as a positive integer $z$. Accept if the remaining $L-1$ bits form an integer strictly below $z$. Reject the other leading bit. This gives exactly $z$ accepted words when $L-1\ge b+1$. The load, comparison and scan take $`(L+1)(b+1)^{O(1)}`$ ticks. One can keep the last $b+1$ bits and a flag for any earlier one. Hence a common deadline $`2^{\lfloor(1+\eta)\log_2(L+1)\rfloor}`$ works for any fixed $`\eta\gt0`$ once $L$ exceeds a sufficiently large fixed power of $n$. Taking the same $b$ as in (12) proves the fourth line. This is an information count. The procedure asked to reply to a gap promise has no obligation to expose the small differences between these fractions.
