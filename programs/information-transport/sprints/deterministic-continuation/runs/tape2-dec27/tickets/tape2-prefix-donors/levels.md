# A single negative needs many distinct positive prefixes

Here is the **pointwise** obstruction for unrestricted nearby edits. It does not require any assumption on the location, size or existence of a short certificate. Even one common negative requires an unbounded supply of different genuine YES prefixes to continue the observed agreement for an unbounded factor longer. This holds on one exact decider, with constants independent of that factor. Conversely the number of prefixes required by this test is sharp, even for some growing factors.

## A single machine for all budgets

Use the [domain](screen.md#domain-and-observations). Fix the parameters and any prescribed $`A_0\gt0`$ for the linear earlier **move** cap. There is one fixed blank-start deterministic MCSP decider on the full domain in the [sprint model](../../../../SPRINT.md). On every guarded row, any fixed $`a\gt0`$ and every $v'$ within $aRB$ bit changes of the original $v$, it uses $O(N)$ earlier steps and at most $`A_0 N`$ earlier moves for large enough $n$. At each level

```math
J=2,4,8,\ldots,K,\qquad r=K/J
```

it has, on each of the original $K$ matching suffixes, made its observations through that level within

```math
C J DB/K \quad\text{post-cut steps}
\qquad (12)
```

for one constant $C$. Use the same $v'$ throughout. On any given index allow a YES reference of length $N$ on the **same suffix**, with unlimited preparation, no proximity restriction and an arbitrary endpoint. Ask that it supply the same level messages, including the header, or the stronger agreement on crossing lists of [the packet test](packets.md#what-the-machine-exposes). On each run those messages are produced by the actual computation. The machine gives one final verdict.

**Pointwise bound.** If $`v's_T`$ is a genuine NO on all $K$ suffixes, a fixed YES **prefix** can supply the observations on at most $r$ indices, even allowing it a different suffix from this list on each of its own runs as prescribed by the index. Hence $m'$ distinct reference prefixes can cover at most $`m'K/J`$ indices. Covering all requires at least $J$ distinct prefixes. This holds with no exceptional seeds and uniformly over all $`u,A,\beta`$. A last pass of singleton tests removes every different reference on every column within $O(DB)$ post-cut steps. The decider still has to decide MCSP.

In particular suppose the compared portion of each changed run includes at least $`F(n)DB/K`$ actual post-cut work moves, with $F(n)$ tending to infinity, and a reference must match through that portion on each column. Since steps dominate moves, take the largest allowed power of two below $`\min(K,F(n)/C)`$ when this is at least two. The portion includes that level, even if the endpoints and edge sets vary by column. At least $`\Omega(\min(K,F(n)))`$ distinct prefixes are necessary. This also applies to stopping by clipped old-edge motion, which never exceeds total moves. No lower bound on the number of negative alternatives is used.

## Nested tests

Use the [packet machine](packets.md) with four changes.

1. Emit the chosen prediction size $Q$ explicitly in addition to the width, seed list and $A$. The candidate list includes its seed. Infer all these from the prefix. Run the original initial comparison once, continuing even on failure. Keep all previous data and disregard the comparison verdict when deciding.
2. In every level use the same low block size $`h=K\ell`$ in the second coordinate, so $`M_0=QK\ell`$ letters per aligned block. Undo the low XOR as before. At fixed low argument $x$ the result has $K$ field coefficients. In their zero-based half-open interval $[0,K)$ insert the boundaries $`sr+1`$ for $`1\le s\lt J`$. If the last boundary is $K$ allow an empty last interval. The first interval has length $r+1$, the middle intervals length $r$, the last length $r-1$. These partitions successively refine one another. Evaluate the polynomial within each interval separately, starting at degree zero there, at the current column's point $`\alpha_i`$.
3. Use **one traversal per interval**. Run the structural check in each traversal, comparing just that evaluation per block and argument. Flag the frame and send the same literal packet and neighborhood on failure. Identify each packet uniquely by level, interval, type and ordinal. Clear messages are also identified. On correct structure, all representatives and address choices are independent of the column. Empty intervals, if skipped, supply no needed information. An incorrect frame must be seen on at least $K-r$ columns by the end of that level, since some difference polynomial is nonzero of degree at most $r$. Here detection on a column means **at least one** flag there.
4. After the last level repeat with every coefficient in a singleton interval. Now even one differing coefficient is seen on every column. Finish by exact verification on the permanent record. Malformed inputs may go to the exact fallback if header inference is impossible. A trial must emit its complete, uniquely labelled evidence to qualify for matching.

One traversal uses an array of $`Q^2/K`$ bits and $`O(DB/K)`$ steps with constants independent of $J$. The proof of [the local bound (4)](packets.md#charging-an-actual-frame) applies literally to this block length and just one evaluation. Counters take polynomial in $n$ space and the interval never exceeds $K$ coefficients. Even $O(W)$ flagged frames with neighborhoods in each traversal fit that budget. All passes through level $J$ number fewer than $2J$, besides preparation, one indexed comparison and common packets. This proves (12), charging the work each time. No constant depending on an increasing alphabet or control is hidden. The one-time read and its packing are unchanged.

One can run every nonempty pass to completion and use the actual array shuttles of the packet proof. The second-half field contains $`\Theta(D/B)`$ intact frames even after $O(W)$ edits. Each new dictionary strip occupies $`\Omega(B)`$ sites by allocation, and the array of $`\Theta(B/K)`$ bits is moved by marked round trips between consecutive frame starts. There are $`\Theta(D/B)`$ such intact adjacencies, with unchanged order and no need for a single long intact interval. These transitions alone give $`\Omega(DB/K)`$ actual work moves per nonempty pass. Use this schedule even for a zero seed. Thus the stated implementation spends $`\Theta(JDB/K)`$ post-cut moves through level $J$. The lower estimate uses this particular implementation.

## Why reusing the same positive prefix fails

Fix one other prefix $w'$ occurring on at least one matching column. It differs from $v'$ since exact labels on a common suffix are opposite. If the trial on $w'$ fails to supply the same header or the same explicitly exposed data, discard that column. On every surviving column the nominal representation before the final raw reserve is a function of the prefix only, and the prediction data, candidate size, address fields and mask used in the test agree. The final reserve gives its literals. The nonfield templates are literal determinations with these parameters. A difference in any fully exposed part already prevents matching.

Otherwise take one remaining field frame in which $v'$ and $w'$ differ. Both words cannot equal its common prediction. Fix the erroneous word in this frame once and for all. It could be the donor's word. **The error bound for this one frame requires no proximity assumption.** Structural failure sends its contents in full. Otherwise a representative and a nonzero interval polynomial are fixed by that word and the common prediction. If the frame flags at all on a column, the other run must flag there in exactly the same traversal and emit that same literal frame. This is impossible. Thus every surviving index must be a root, of which there are at most $r$. The proof works even if the donor has many other errors, or takes arbitrarily long to get to some of these packets. A partial run cannot supply a nonexistent matching packet. A union over the distinct prefixes gives the pointwise bound.

The same proof works at a single fixed level on the original two-polynomial machine upon including $Q$ in its header. The [family count](cover.md) works on the nested machine too. For each nondefault frame value use the indices which flag it at least once in the level. The data on **one column** are supplied by one genuine YES, so all these flag indicators still cost only that column's log catalogue size.

## Sharpness at a level

For fixed $J$ the [root construction](roots.md) works through **all the levels up to and including** $J$. Use $`h=K\ell`$ and the first $r+1$ coefficients of every block for the scalar multiple of $`P_C`$. Set all remaining differences to zero. The first interval at every earlier level contains those coefficients in the same order with any additional high coefficients unchanged. All other intervals have difference zero. On $`i\in C`$ all differences therefore evaluate to zero in **every** required traversal. No flag on the restored rows is triggered. The $J$ references agree with all required comparisons, headers and packets.

For clarity the independent bits per selected $Z$ are now $`b_1=P_0(1-1/Q)/K`$. Choose $b$ by (11) with this $`b_1`$. Again $`Jb=\Theta(K)`$, the total edit bound is unchanged, and the per-lane low address count for scalar lookups is $`P_0/(K\ell)`$. The same gate proof applies. The count (9), the ordinary [grid strengthening](grid.md) and its seed and payload qualifications persist. The grid exclusions cost $`O_\rho(K M_0/K)=o(B)`$ free bits outside the protected starts. At a fixed level, $J$ different prefixes are thus **necessary and sufficient** on those examples.

### A growing number of levels

One can even let $`J=2^{\lfloor(\log_2 L)/2\rfloor}`$. Write $`\gamma=\xi=\epsilon/(16J)`$, take $`\theta=\gamma/32`$ for the protected starts, and use the same definitions in (9)–(11). Here are the uniform error estimates.

* The number of selected rows is $`\Theta(K)`$ and $`b=\Theta(K/J)`$. Rounding in $b$ loses $`O(J B/K)=o(B/J)`$ bits. The grid exclusions beyond the protected starts and all block boundary roundings lose $`O_\rho(M_0)=o(B/J)`$. The protected starts lose at most $`\theta H_*+o(B/J)`$ with $`H_*\le 2B`$. Their nonzero condition fails on at most $`2^{-\Omega(B/J)}`$ seed mass by the same initial distinct-letter test.
* The packed gate constructions cost total stored bits divided by $L$ plus $`O(S\log L/L)`$ gates. In detail the group denominator is $`L-4\lceil\log_2 L\rceil`$, the block width is between $L^2$ and $2L^2$, the dictionary costs $`O(S/L^3)`$, and row overhead is $`O(B/L^2)`$. Padding at $`x_*`$ adds $`O(S/Q)`$ gates. All $J$ polynomial coefficient selectors together cost $`O(J(r+1)\mathrm{poly}(n))`$, and routing the $O(K)$ rows costs $`O(K\,\mathrm{poly}(n))`$. These errors are $`o(S/J)`$. The margin $`\lambda\gamma S/2`$ in the reference cost therefore suffices.
* The difference $`d_*/\lambda-d_*=d_*/(J-1)`$ dominates $`(\gamma+\xi)B+O(S)`$ by $`\Omega(B/J)`$. In the literal catalogue deletion the exceptional pair mass is $`2^{-\xi B}`$. Deleting assignments with a zero class still costs an exponentially small fraction on the $B/J$ scale.

Consequently off joint mass $`2^{-\Omega(B/J)}`$ the common negatives in (9) really match the ordinary grid observations through $`\Theta(JDB/K)=\omega(DB/K)`$ later moves of **this one machine**, with exactly $J$ distinct YES prefixes sufficient and necessary. This example uses a weaker exceptional-set assertion and a uniform payload draw. The obstruction in (12) needs neither. A machine that chooses to perform the checks incurs those moves. These matches do not force every exact decider to do so.
