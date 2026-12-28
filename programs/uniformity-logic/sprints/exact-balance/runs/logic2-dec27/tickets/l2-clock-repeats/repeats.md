# What repeated presentations can recover

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Paired observations](windows.md) · [All positions](bands.md) · [Joint reading](shared.md) · [Evidence and comparisons](audit.md)

**The proposed repetition route stops at order $`m^\alpha`$ under the tests below.** I did not obtain an unrestricted gap procedure at larger widths and deadlines. There is a uniform transformation of any qualifying batch for the **actual complete sentence** that hides every sufficiently wide residual window and can omit all sufficiently late positions. A separate sharp count covers arbitrary joint reading when the labels must be free to vary independently.

## Scope and rates

Assume [the exact image and the pointwise premise at cd05a4807](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/batch.md#conventions) with fixed positive rational $b$ and rational $`0\lt\alpha\lt1`$. At each successful size there must exist one simple graph of maximum degree three for which exactly half its singleton markings succeed. The deterministic polynomial batch receives only $`1^X`$ and writes **every** prefix estimate for arguments below $X$. At every sufficiently large $`X=2^h`$ its mean absolute error $`E(h)`$ obeys

```math
 z_h=\sqrt h\,2^{-\rho h}E(h)=O\left(2^{-b(\log_2 h)^\alpha}\right).
```

Here $`\rho=1/(2p)`$ for the degree $p$ of the size polynomial. For word length $r$ put $`m=\lceil\log_2(r+1)\rceil`$. The desired bit must be zero when at most one third of the words have a legal accepting history by the inclusive deadline, and one when at least two thirds do. The [earlier positive direction](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/residue.md) gives one machine in time $`2^{O(r+1)}`$ with both width and extra deadline bits $`u=\lfloor (b/5)m^\alpha\rfloor`$, at deadline $`2^{m+u}`$. The question is about **both** budgets growing faster than $`m^\alpha`$.

For an index band with $`\ell`$ bits after the sentinel let $`q=q_\ell=\lfloor b\lfloor\log_2\ell\rfloor^\alpha\rfloor`$. Let $`\mu=-\log_2 z\simeq0.96576`$ be the rate for counting literal strings, where $`z^3(1+z+z^2)=(1-z)^2`$ and $`0\lt z\lt1`$. The results are candidate hand proofs.

| What the extraction uses | Result |
|---|---|
| [Paired measurements](windows.md#sharp-cost-and-horizons) on the complete instance | After subtracting computable short histories, all differences at widths $`k\ge q/(3-\mu)+O(1)`$ can be made zero, simultaneously across all offsets, shifts and repetitions. The transition for suppressing **all** these means is $`q/(3-\mu)-\Theta(\sqrt q)`$. Even easy waiters witness the lower cost. |
| [Every prefix position](bands.md) on the complete instance | At unchanged $b$ a batch can use one consistent binary sequence, retaining exact short histories and avoiding all residual positions with $`(1-\mu)k+(a-\lfloor\log_2\ell\rfloor)_+/2\ge q`$, where $`2^a`$ is the physical deadline. It needs only $`2^{\gamma q-\Omega(\sqrt q)}`$ computed bits beyond the short part per band, with $`\gamma=\mu/(3-\mu)`$. |
| [Direct votes](shared.md#direct-votes-on-the-complete-instance) on actual high labels | Even adaptive votes that return zero on all-zero residual observations and send each nonzero slot to at most $`2^{O(m^\alpha)}`$ recipients miss most labels in easy high families of supercritical width for one admissible batch. An individual slow waiter defeats repeated reads of its own residual bins even with unlimited copies. |
| [Independent labels](shared.md#a-test-with-independent-labels) with any joint decoder | For $`N\le r\lt2N`$ the sharp number of independent bits through **all** affordable horizons is $`N2^{\gamma q_N-\Theta(\sqrt{q_N})}`$. This is a finite test with freely chosen subpopulations. Reordered repetitions of individual bits reach this order. Constant relative separation on their cumulative readings needs logarithmically many repetitions in the worst case. |

For the first row, starting from the given batch, copy the residual estimate at each lower endpoint to its partner. The final unary terminator in every literal ensures the partner falls in an invalid bin and no partner is charged twice. Reading new positions could bypass this particular edit. The second row therefore fits a common sequence using empty margins on both sides of each whole band. Its input to the fit is just the supplied procedure, with no true answers for the unknown terms. A version that places some jumps in invalid bins achieves both rows' window and record properties together. The version on valid positions suffices for the independent-label upper bound.

In the last row even arbitrary correlations among presentations cannot pay for $`2^{\omega(m^\alpha)}`$ independent bits per length on the whole shell. The lower example permutes copies of labels so that disagreements force many cumulative discrepancies even under unknown incoming counts. Its encoder receives the labels. The complete spectrum has fixed answers, and a compiler does not receive them. The cost of representing independent data gives no lower bound against using those fixed answers' mathematical relations.

## What would give a stronger prefix guarantee

There is a conditional converse worth making precise. Suppose a single procedure as above **did** give widths $`w(m)`$ and extra deadline bits $`u(m)`$, both $`\omega(m^\alpha)`$, with common time and onset. Assume these integer budgets, or common lower bounds of the same growth, can be evaluated in polynomial time in $`m+1`$. For instance both may be fixed rational powers with floors. Only the original bit tester needs to implement its own implicit deadline. Then one unary polynomial batch would achieve

```math
 z_h=2^{-\omega((\log_2 h)^\alpha)}
```

in the sense of an upper bound, allowing zero error. The following proof also explains why merely making more queries is insufficient to establish the premise of that converse.

In a large band write $`j=\lfloor\log_2\ell\rfloor`$, $`\beta=(1+\alpha)/2`$ and

```math
 t_j=\left\lfloor \frac14 \min\left(\lfloor j^\beta\rfloor,\space
     \min_{j\le i\le j+4}\{w(i),u(i)\}\right)\right\rfloor .
```

Then $`t_j=\omega(j^\alpha)`$ and $`t_j=o(j)`$. Take $`k\le t_j`$ and $`a\le j+t_j`$ in the band. Since $`2k+2r+a+2=\ell`$, eventually $`r\ge\ell/4`$. The [earlier grid reduction](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/residue.md#from-a-single-gap-bit-back-to-the-fractions) at length $`l=4(r+1)`$ uses $`m'=\lceil\log_2(l+1)\rceil`$ between $j$ and $`j+4`$. Set its precision parameter to $`t_j`$ and grid denominator to $`2^{t_j+2}`$. The population uses twice the square of that denominator in sample indices, so its seed fits for all large $j$. The same two-bit split and one joint history per chosen index give the promised thresholds. Its literal width at a known first symbol is at most $`2t_j/\lambda+o(t_j)\lt4t_j`$ by [the address charge](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/capacity.md#charging-the-controller-and-the-continuation), with $`\lambda\gt8/9`$. All branches use at most $`2^{j+3t_j+o(t_j)}`$ ticks. Thus the actual deadline at least $`2^{m'+4t_j}`$ suffices. Reading all thresholds costs $`2^{O(r+1)}`$ total, returning additive error at most $`2^{-t_j}`$ in the source fraction.

Use the [short-history and literal summation](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/batch.md#charging-every-literal-spelling). For larger widths, equation (3) of [the window proof](windows.md#premise-and-coordinates) and the literal tail bound give a cost of $`O(W_\ell 2^{-t_j/30})`$ in total. For $`a\gt j+t_j`$ the middle bound in (3) summed over spellings costs $`O(W_\ell 2^{-t_j/2})`$. On the estimated region clipping and rounding cost $`O(W_\ell 2^{-t_j})`$. Postponing all jumps to the [right edges of their bins](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/batch.md#placement-and-the-cost-of-the-whole-batch) costs $`O(h+1)`$ in the mean even with a partial last band. For every fixed $`D\gt0`$ all sufficiently large $j$ have $`t_j/30\ge D j^\alpha`$. Sum geometrically by [equation (7)](windows.md#sharp-cost-and-horizons) or the corresponding sum of totals. The same single output rule hence meets every fixed coefficient $D$. All listings, short tests, calls, reads and $X$ outputs together use one polynomial in unary $X$. No regular variation of the budget functions is needed. Without effective growth information this proof can still be run separately for each fixed coefficient by hardwiring a sufficiently large multiple of $`j^\alpha`$ for $`t_j`$.

## Remaining decision

A polynomial unary size decider would yield zero prefix error by evaluation through every argument. None of the restrictions above excludes that possibility. On the [waiting and square controls](bands.md#a-late-answer-at-a-fixed-small-table), explicit arithmetic answers survive the failed measurements. The unresolved step is to exploit relations among the actual word predicates while changing their physical time or the information needed from the batch. Merely treating all positive words as freely selectable cannot do this at the requested larger scale. The decision obligation stays open.
