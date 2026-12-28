# Every large horizon and one common gap test

CLOCK · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Forward proof](batch.md) · [Converse](residue.md) · [Comparisons and replays](audit.md)

**Conditional yes.** Under the exact [reviewed layout](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) for the fixed complete sentence and [equation (14)](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/critical.md#one-hypothesis-and-one-estimator), a single deterministic algorithm on unary $X$ writes all $X$ prefix estimates in total polynomial time. At $X=2^h$ its mean absolute error $E(h)$ over arguments $`0\le t\lt X`$ satisfies

```math
 z_h=\sqrt h\,2^{-\rho h} E(h)
   =O\left(2^{-(\log_2 h)^\alpha/32}\right)
 \quad\text{for every sufficiently large } h.
```

Here the size polynomial has degree $p$ and $`\rho=1/(2p)`$. The prefix counts successful **sizes**. Each success requires a single simple graph of maximum degree three with exactly half its singleton markings successful. The batch receives no graph. The hypothesis, with fixed rational $`2/3\lt\alpha\lt1`$ and $`0\lt\eta`$ satisfying $`\lambda\eta\lt1`$, permits $`O(2^{\lambda\eta j-j^\alpha})`$ wrong promised bits per valid table of at most $`\eta j`$ bits in the length shell $`[2^j,2^{j+1})`$. The exponent of the deadline at length $l$ is $`\lfloor(1+\eta)\log_2(l+1)\rfloor`$. The constants and onset are common. See [the normalization and promises](batch.md#conventions).

**What comes back.** For the reverse, assume just the image and a batch at positive rational coefficient $b$ in place of $1/32$. Put

```math
 R=r+1,\qquad m=\lceil\log_2 R\rceil,\qquad u=\lfloor (b/5)m^\alpha\rfloor .
```

For every sufficiently large $r$, one deterministic procedure in total time $`2^{O(R)}`$ gives additive error at most $`2^{-u}`$ in the fraction of accepted $r$-bit words for **every** valid table of at most $u$ bits and every inclusive deadline $`2^a`$ with $`0\le a\le m+u`$. It can give all these answers together. Threshold at half to get one gap test at the single exponent $m+u$ with zero required below or at $1/3$ and one above or at $2/3$. Taking $b=1/32$ gives the common coefficient $1/160$.

[Equation (10)](residue.md#one-horizon-for-all-the-small-tables) also proves a converse from this smaller bit test, losing constant factors in the coefficients. For each fixed rational $`0\lt\alpha\lt1`$ the three existence questions at some positive coefficient coincide. The restriction $`\alpha\gt2/3`$ enters in using (14). That premise allows exceptional lengths but tests tables of width proportional to $m$ and has order $m$ extra deadline bits. The recovered guarantees have **sublinear** width and extra bits in $m$. They give no implication back to (14) here.

An exact unary size decider would give the batch with zero error by evaluating all positions, and hence the stated necessary condition. The reductions assume one of the proposed procedures. They supply no such decider or exclusion of one. Even the fraction guarantee allows many more than one word of error. The decision obligation remains open. These deductions await independent review.

## Where the costs enter

| Step | Expense that matters |
|---|---|
| [Critical promise to fractions](batch.md#a-joint-budget-for-source-bits-and-precision) | Shorter sources buy more precision. Each unchanged threshold table uses enough distinct lengths to outvote that table's errors even if they lie in one block. |
| [Fractions to totals](batch.md#charging-every-literal-spelling) | Each literal spelling has price proportional to at most $`(k+1)2^{-\max(k,T)}`$ after normalizing and clipping, for source length $k$ and budget $T$. The convergent weighted count at $64/125$ covers every ordering and duplication. |
| [Totals to prefixes](batch.md#placement-and-the-cost-of-the-whole-batch) | Postponing jumps to bin ends costs $O(h+1)$ in the mean, even through a partially visible last band. All outputs are charged. |
| [Prefixes to fractions](residue.md#separating-lengths-before-taking-a-difference) | One residue test excludes all longer words. Shorter ones have total relative mass less than $`2^{-f}`$ with $`f\gt m+u`$. Padding the literal tables to a common width permits a single horizon. |
| [Bit to fractions](residue.md#from-a-single-gap-bit-back-to-the-fractions) | At length $4R$ the sample size costs twice the target precision in the time exponent. The inner deadline uses one further share. |

## A simpler loading bound suffices

The proof in [the forward calculation](batch.md#a-joint-budget-for-source-bits-and-precision) invokes [the sharp address construction](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/bank.md#full-charge). The following check removes any dependence on the sharp second term, its counting converse, or the selector schedule. It is another derivation of the loading estimate **needed here** using the [earlier individual probes](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/capacity.md#packing-the-payload). It loses extra logarithms, harmless for every fixed $`\alpha\gt2/3`$.

For an address of $B$ bits use $`K_0=\lfloor B^{1/3}\rfloor`$ data tapes in place of the earlier fourth root, and keep $`J=\lfloor\log_2 B\rfloor+1`$. Use the address construction at a known first input symbol. For completeness, one row packs $K_0$ triples with read and write indices at most $J$. A stay requires write index zero. With the unlimited alphabet the weights $`x^{3+i+j+a'}`$ sum to one, with read $i$, write $j$ and move index $a'$ in $`\{0,1,2\}`$. This is exactly $`x^3(1+x)/(1-x)^2=1`$ for the root defining $`\lambda=-\log_2 x`$. The read tail above $J$ costs $`x^{J+1}`$. The write tail costs at most that by conditioning on motion. Thus the weight of all allowed blocks is at least

```math
 1-2K_0 x^{J+1}=1-o(1),
```

using $`\lambda\gt8/9`$ from [the rational check](Filter.lean). Among at most $`1+(5+2J)K_0`$ possible costs, some cost $w$ has multiplicity $N_w$ satisfying $`N_w x^w\ge 1/(2+2(5+2J)K_0)`$ eventually. As $`w\ge3K_0`$, maximizing $`\lfloor\log_2 N_w\rfloor/w`$ by exact integer comparisons gives a rate at least $`\lambda-O(\log B/K_0)`$. The counts use the recurrence adding one allowed triple at a time, with polynomial array size and polynomial bit lengths. For the winning cost use the first $`2^{\lfloor\log_2 N_w\rfloor}`$ entries in lexicographic order and rank or unrank by completion counts, using equal bit blocks with padding on the last. The constructor needs no real arithmetic.

There are $`O(1+B/K_0)`$ data rows. Their payload costs at most $`B/\lambda+O(B\log B/K_0+K_0\log B)`$, including the last incomplete block. Each also pays $`O(\log B)`$ for its index, fixed input and work fields, low state numbers and row-count contribution. The [guard operations](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/capacity.md#a-single-joint-row-per-block-and-initial-symbol) propose and check each read at cell two. They recover a displacement from distance to the guard at four and then read and erase the write at two. An incorrect proposal fails to select the data row. The only successful sequence hands off the exact address. All other data tapes are parked on blanks during the individual probes. The [controller charge](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/capacity.md#charging-the-controller-and-the-continuation) uses $`(K_0+O(\log B))(\log B)^{O(1)}`$ auxiliary rows and states by unrolling one tape position and one bounded symbol or phase at a time. Paying **both** unary state fields and every auxiliary triple, the header and the fixed continuation costs $`O(K_0^2(\log B)^{O(1)})`$ for large $B$. Listing and all branch costs of initialization remain polynomial in $B$.

The total charge beyond $`B/\lambda`$ is therefore $`O(B^{2/3}(\log B)^{O(1)})`$. With $`B=\Theta(j)`$ this is $`o(j^\alpha)`$. It fits inside the margin in [equation (4)](batch.md#a-joint-budget-for-source-bits-and-precision) without a change to $1/32$. Both uses in [the converse](residue.md) only need a vanishing relative overhead. This argument makes no endpoint assertion at $`\alpha=2/3`$.


## A waiting control for the horizon quantifier

Restrict the image to the single 40-bit table `WAIT` in [residue.py](residue.py), rejecting every other table frame. It advances right on either input letter and accepts on reading the first blank. Its two states, one tape, alphabet of size three and three rows cost $13+9+11+7=40$ bits in the unary format. At length $r$ the whole population succeeds if and only if $`2^a\ge r+1`$, including equality. Decision and an exact batch are easy by parsing the indices and applying this inequality. For instance enumerate $`i\le X`$, using the monotonicity and arithmetic of $S$, and accumulate the successful sizes through each position. No computation history needs to be reconstructed.

On this restricted spectrum, outputting zeros at horizon $2^h$ gives $`z_h=\Theta(1)`$ for all large $h$. For the upper bound each successful term has $`\ell=2k+2r+a+2\le(2k+5)2^a`$ with fixed $k=40$. The geometric population bound in [equation (6)](batch.md#charging-every-literal-spelling) gives $`O(W(\ell))`$ per band. Sum to $`\lfloor h/p\rfloor`$ as in the placement proof. For the lower bound take the full band $`\ell=\lfloor(h-h_0-1)/p\rfloor`$ with [the fixed offset](residue.md#spending-the-full-error-of-one-array), so every size there is below $`2^{h-1}`$. Choose $`a=\lceil\log_2 h\rceil`$ or one more to match parity. Then the resulting $`r=(\ell-2k-2-a)/2`$ is nonnegative and $`r+1\le2^a`$ eventually. These $`2^r=\Theta(2^{\rho h}/\sqrt h)`$ successes are counted throughout the upper half of the horizon.

Now give the exact batch except at powers $`X=2^h`$ where $h$ itself is a power of two. Give zeros there. This deterministic polynomial procedure meets [the shell sum](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers) with exponent one. Both adjacent exponents are clean for every large spike, yet the procedure fails every pointwise stretched bound. Alternatively, corrupt the first $`\lfloor\sqrt N\rfloor`$ exponents of each dyadic shell $`[N,2N)`$. The shell sum still has exponent $1/2$ and even bounded shifts can all be bad together. These are failures of an inference about a given array algorithm. The exact algorithm on this control meets both requirements, so this is no separation of existence statements.

The same caveat applies to easy square spectra. For sizes $`2c(t+1)^2`$ with all nonnegative $t$ allowed, the exact prefix through argument $n$ is $`\lfloor\sqrt{n/(2c)}\rfloor`$. Displacement or reconstruction costs alone cannot exclude arithmetic decision.
