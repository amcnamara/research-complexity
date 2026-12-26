# Two budgets for reading comparisons

Keep the [order-and-range experiment](https://github.com/amcnamara/research-complexity/blob/eee7aa28dc27d37e6f90f2fbe83a5ec84920aa05/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-arity/transfers.md#recovery-using-the-order-and-range-only). Let $F$ be ceiling HALF-CLIQUE on $`M=N=\binom v2`$ bits or the prescribed K3 target on $`M=n=\Theta(N)`$ bits with $`v=\lfloor\sqrt{n/8}\rfloor`$. Use $`h\le\lfloor v/24\rfloor`$ and the exact $`F_h`$ cube. There are **two** integers.

* $Q$ bounds the supplied rank. An arbitrary increasing $R$ takes values in $`\{0,\ldots,2^Q-1\}`$.
* $q$ bounds genuine NOTs in the reader, including on inputs, in preprocessing and between nested calls. They can have any downstream uses.

Design the reader after seeing the rank. Each comparison $`[2R(X)+F(X)\ge a]`$ at a hardwired integer costs one. Its input positions can be any earlier Boolean signals, with repetitions. Count every gate once, including all comparisons, binary AND and OR gates and unary NOTs. Wires, constants and fan-out are free. Require a single correct matching output on all inputs. All lower bounds also permit the pointwise mixtures in [the signed theorem](signed.md).

## A rank interval sufficient for every reader design problem

The [selector](https://github.com/amcnamara/research-complexity/blob/db8c172b2c5edaf934468a652a146dfac86157b3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-tradeoff/selector.md#why-sharing-a-selector-works) makes $F$ the OR of $`B\ge N/(96h)`$ simultaneous independent copies of $`F_h`$. For K3 first apply [the fixed root projection](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#restricting-the-fixed-output). Here take exactly three bits per row, ignoring any extra trailing positions of the desired output.

Set $`L=\lceil 2^Q/B\rceil`$. Start at all zero blocks. If the next block has any losing input raising rank by at least $L$, fix such an input and continue. This is an existence test for nonuniform wiring. After $B$ such increases the rank would have risen by at least $`2^Q`$. Hence at some block with current rank $a$ all losing replacements have rank in $`[a,a+L-1]`$. Every winning replacement has rank at least $a$ and can exceed this interval. Keep the other blocks fixed. The target now agrees with the desired single seed.

The reader only needs the value

```math
u=\min\{R(X)-a,L-1\}.
```

For every $`1\le j\lt L`$, the comparison $`[u\ge j]`$ is one even call at $`2(a+j)`$. Once $u$ is determined use the odd call at $`2(a+u)+1`$. It gives the actual answer on the interval, including the top endpoint. On overflow it returns one, which is correct because no losing input overflows.

For precision about size, binary search on $L$ leaves takes $`p=\lceil\log_2 L\rceil`$ levels, padding on the right to a power of two with constant false splits at $`j\ge L`$. Use a root flag one. At each level AND every current flag with its split result, and OR all these products to get a single direction bit. Exactly one flag is active. Use **one NOT** on the direction bit and route the two results to all the child flags by AND with their respective parent flags. At the leaves take the OR of all flags conjoined with their odd answers. This uses $`O(L)`$ gates in total and $p$ NOTs, including every inactive branch and all comparison gates. For $`L=1`$ only the odd call is needed. Thus

```math
2^Q\le B\,2^q\quad\Longrightarrow\quad
\text{exact recovery for every rank in size }O(\lceil 2^Q/B\rceil).
\qquad (12)
```

This is polynomial in $N$ for $`q=O(\log N)`$. The rank interval search combines the earlier rising argument with digit selection. It permits rank growth at a losing input below the full width of the interval.

## When even signed recovery fails

Write $`H=h/(2^q(q+1)^{17/16})`$ as in (9). The adverse rank is

```math
D=\lfloor M/2^Q\rfloor,\qquad R(X)=\lfloor |X|/(D+1)\rfloor.
\qquad (13)
```

It fits since $`2^Q(D+1)\gt M`$. An even comparison is a threshold, and at an odd cutoff $`2a+1`$ the only flexible weights are from $`a(D+1)`$ through $`a(D+1)+D`$. The comparison is increasing in the formal $M$ inputs since both $R$ and $F$ are increasing. Its substitution on earlier signed signals is exactly a gate allowed in (9), including arbitrarily many calls, rewired or repeated inputs and nested negations. Thus when $H$ is sufficiently large and $`D\le\epsilon H`$, recovering this one seed needs size $`2^{\Omega(H)}`$. This also covers extra increasing weighted gates under [the effective span charge](signed.md#weighted-readers) at most $`\epsilon H`$.

Take $`H/\log_2 N\to\infty`$, so $`q=O(\log N)`$. The two conclusions, with suitable absolute constants $`c_1,c_2`$, are

```math
\begin{aligned}
Q &\le \log_2(N/h)+q-c_1
&&\Longrightarrow\quad \text{polynomial size for all ranks},\\[0pt]
Q &\ge \log_2(N/h)+q+\tfrac{17}{16}\log_2(q+1)+c_2
&&\Longrightarrow\quad \text{superpolynomial size for some rank}.
\end{aligned}
\qquad (14)
```

Indeed (12) uses $`B\ge N/(96h)`$ and the second inequality forces $`M/2^Q\le\epsilon H`$ by $`M=\Theta(N)`$. These are sufficient regions. They do not locate the last integer in the intervening window.

For $`z=h/\log_2 N\to\infty`$ and $`D=O(\log N)`$ the second conclusion holds whenever $`2^q(q+1)^{17/16}=o(z)`$. At the particular scale $`Q=\log_2(M/\log_2 N)+O(1)`$, (12) succeeds already at $`q=\log_2 z+O(1)`$ with a sufficient additive constant. For much larger $Q$, [a rank-independent upper bound](bands.md) still supplies an escape.

## Limits of the inference

The rank (13) can itself be the sequence of inputs to a NOT prefix by the same level flags with ordinary weight thresholds in place of comparisons. Use only the necessary digits and prepend constant zero digits if required. Its prefix has polynomial size in the relevant logarithmic range. A common small implementation that also computes $F$ is an additional requirement. Neither (13) nor the signed matching bound establishes the existence of such an implementation. Equation (14) concerns the strength of the order and range promise, with separate accounting for the reader. It gives no increase to the ordinary NOT lower budgets on the two ambient targets.
