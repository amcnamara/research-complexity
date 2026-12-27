# A sparse recursive oracle for the wider window

Keep the [model and notation](slack.md#conventions). Put

```math
s(n)=\left\lceil n\,2^{-\lfloor\sqrt{\log_2(n+2)}\rfloor}\right\rceil .
```

**Claim.** At one recursive oracle with at most one word per length, a single exact inspector has time $`c(n+1)+g(M)`$ on empty sources and whenever $`|t_M-n|\gt s(n)`$, with $c$ constant and $g$ total computable. Every exact inspector at that oracle, against any total computable exponent $f$, takes more than $`b(M,n)^{f(M)}`$ throughout intervals $`[t_M-w,t_M+w]`$ for infinitely many distinct sources with finite first times tending to infinity and $`w=t_M^{1-o(1)}`$. In particular the two neighboring inputs at $`t_M-1`$ and $`t_M`$ are expensive together.

## Subdivide the horizon blocks

Enumerate binary strings in length-lexicographic order, starting with $`M_0`$. For $`k\ge16`$ let

```math
a_k=\lfloor\sqrt{k+1}\rfloor,\quad
J_k=2^{a_k},\quad
p_k=2^{k-a_k},\quad
z_{k,j}=2^k+jp_k\quad(0\le j\lt J_k).
```

Store the right endpoint $`2^{k+1}`$ as the first point of the next block. Source $`M_i`$ is eligible at level $k$ when $`2^i\le k`$. Its bit at point $`z_{k,j}`$ has the all-ones address of length

```math
q(k,i,j)=4(2^k+iJ_k+j)+1 .
```

Indeed $`a_k\le\lfloor k/2\rfloor`$ and $`k\le2^{\lceil k/2\rceil}`$ for $`k\ge16`$, the latter by induction in steps of two. Thus $`i\lt k\le p_k`$ and $`iJ_k+j\lt2^k`$. The leading bit of $`(q-1)/4`$ gives $k$. Divide the remaining offset by $`J_k`$ to get $i,j$ and check eligibility. Each valid address has length strictly between $`4\cdot2^k`$ and $`8\cdot2^k`$.

A raw set $R$ has only words beginning in zero of lengths divisible by four. Complete it to the common oracle $`A_R`$ by adding precisely the words

```math
1^{q(k,i,j)}\quad\text{such that}\quad
t_{M_i}^{A_R}\le z_{k,j}.
```

Computations through the indicated bound have all queries shorter than the address. Induction on length defines a unique completion by finite tree search, even with nested adaptive queries. Agreement of raw sets through any length implies agreement of their completions through that length. The address residue is one modulo four, preserving the one-word limit whenever $R$ meets it.

## Charge every bound

Reject malformed codes. Below $`2^{\max(16,2^i)}`$ do finite search through $n$, including time zero. The cost on this entire prefix is bounded by a computable function of the description alone, by maximizing over the finite prefix and both possible answers at every probe. This also covers computation of the threshold.

Otherwise let $`2^k\le n\lt 2^{k+1}`$, and let $z$ be the largest grid point at most $n$. Ask through $z$. A yes gives yes. At $n=z$ a no gives no. If needed, ask through the next point $`z'=z+p_k`$, using the next block at the boundary. A no gives no. The only remaining case is $`z\lt t_M\le z'`$. Search through $n$ to answer exactly. This last case is confined to one grid interval per source, and there

```math
|t_M-n|\le p_k\le s(n).
```

In fact $`n+2\lt 2^{k+2}`$ implies $`\lfloor\sqrt{\log_2(n+2)}\rfloor\le\lfloor\sqrt{k+1}\rfloor`$, because the square of the left integer is strictly below $k+2$. Use $`n\ge2^k`$. This handles the last input before the next dyadic block.

Both addresses together have length less than $`24\cdot2^k`$. Unary counting and unary printing by binary countdown take linear total time by summing the carry and borrow lengths, including head returns. The index conversion costs computable setup. Once eligible, the remaining binary arithmetic on $`O(\log(n+2))`$ bits costs polynomial time in that bit length, absorbed in $`O(n+1)`$. Empty sources never need the last search. This proves the upper bound, which fits a computable polynomial exponent since $`b(M,n)\ge\max(2,n+1)`$.

## Count entire visible rows

Fix a positive integer $d$ and use a trial with $`m=2^r`$, $`T=m^{2d}=2^K`$, $K=2dr$. Every query of a $T$-step inspector has length at most $T$. Even granting all levels through $K$ leaves at most $`1+\lfloor\log_2 K\rfloor`$ eligible descriptions. Each has at most

```math
U=(K+1)2^{\lfloor\sqrt{K+1}\rfloor}
```

grid points in those levels. Each row in a given completion is a string of zeros followed by ones in horizon order. This holds even when computing that row uses other summaries, because every bit compares the same first time to a different threshold. Thus there are at most

```math
D=(U+1)^{1+\lfloor\log_2 K\rfloor}
```

tables. In particular $`\log_2 D=O(\sqrt K\log K+(\log K)^2)=o(r)`$ at fixed $d$. This counts all accessible descriptions including those encoding part of a trial bound. The count of arbitrary bit strings would be too large.

## Diagonal construction

Enumerate pairs $`(I_e,f_e)`$ of partial deterministic oracle programs and ordinary partial computable functions from descriptions to natural numbers. Repeat each pair infinitely often at distinct indices. Source $`C_e`$ writes $`0\,1^e0`$, guesses a nonempty binary payload one bit per transition, choosing whether to finish at each write, then queries and accepts exactly on a positive reply. The columns are disjoint. A single marker of length $l$ in this column gives first time $l+1$. Use distinct explicit source codes.

At integer stage $`v\ge1`$, in index order process each unprocessed $`e\le v`$ for which $`f_e(C_e)`$ finishes in at most $v$ ordinary simulation steps. Each index receives one trial. Put $`d=1+f_e(C_e)`$. Choose the first $`r\ge16`$ giving the above parameters and satisfying

```math
\begin{aligned}
m&\gt\max\{v,T_{\mathrm{old}},|C_e|+4,e+3\},\\[0pt]
2^{m-e-2}&\gt mDT,\qquad D^{e+2}\le m,\qquad
w=\lfloor m/(16D)\rfloor\ge e+d ,
\end{aligned}
```

where the previous cap $`T_{\mathrm{old}}`$ starts at zero. Existence follows from $`D=m^{o(1)}`$ and polynomial $T$ at fixed $e,d$. All tests are effective.

**Reserve probes.** For each monotone table through level $K$ and every $`m\le n\lt2m`$, run $`I_e(C_e,1^n)`$ for up to $T$ steps. Supply the table on its summary addresses, retain all prior raw words and answer no elsewhere. We allow inconsistent tables for these simulations. Collect every queried word, at most $mDT$ in total.

For each multiple of four $`l\in[m,2m)`$, take the first column word of length $l$ outside the collection. There are $`2^{l-e-2}`$ choices before exclusions. Consider separately the $m/4$ possible completions obtained by adding exactly **one** such marker. Compute their actual tables through $K$ by length recursion. These include some addresses above $T$ only for counting. Some table occurs at least $`m/(4D)\ge4w`$ times.

At a fixed $n$ in the trial block, the capped computation in any of these matching completions follows the simulation for their table. The next query depends on replies already seen. On that path the marker was avoided, all reachable summary replies already agree, and all other replies are fixed. Induction on the steps proves the assertion for deterministic adaptive probes. The actual tables may have changed arbitrarily between the candidate completions before the common table was chosen.

**Choose a permanent outcome.** Take $2w+1$ matching candidates with strictly increasing first times $`t_0,\ldots,t_{2w}`$. Every $`t_0\le n\lt t_{2w}`$ has opposite correct answers at the two extremes. If any common transcript there terminates by $T$, choose an extreme making its answer wrong, treating malformed output as an error. Otherwise choose the middle time $`t=t_w`$. All the bounds in

```math
[t-w,t+w]\subseteq[t_0,t_{2w})
```

then give timeouts. Distinct first times differ by at least four, which gives the strict upper inclusion even at $w=1$. Use the first choices in all finite searches. Retain just the chosen marker and leave the raw set fixed through $T$ thereafter.

Every stage is finite, including bounded simulation of functions that try to predict this very construction. To answer membership at length $q$, perform the first $q$ stages and use the resulting completion. Any later marker has length exceeding $q$, so induction on length guarantees the final answer. At most one marker is retained at any length. This proves recursiveness and sparsity.

Finally take any program correct on every pair at this oracle and any total computable exponent. Every occurrence of their pair is processed. An erroneous extreme would remain erroneous since all its probes through the cap are frozen. Thus the middle case holds every time. Throughout its interval $`b(C_e,n)\le m^2`$, so the clock is strictly exceeded by $`T=m^{2d}`$ itself. The sources vary and the times grow. Since $`D^{e+2}\le m`$ and $`m\lt t\lt2m`$, these radii satisfy $`w=t^{1-o(1)}`$ along the repetitions. No single fixed source needs infinitely many slow inputs.
