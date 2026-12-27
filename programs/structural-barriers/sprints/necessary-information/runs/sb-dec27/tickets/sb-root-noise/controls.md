# When the table of replies is necessary

**Structural test for the [chain candidate](proof.md).** A growing number of replies can force a proportional cost for eliminating feedback, even after redesign. This holds at the same small reader budget. At balanced lengths the obstruction changes. The new proof still pays for every possible reply. It needs only constantly many of them.

## A family testing the number of replies

Use the [hard and easy square-root controls](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/controls.md) at $`m=2^a`$, $`a\ge1`$. Here is the relevant structure. There are $`4m`$ cyclic rows with $m$ columns each. The supplier knows an interval $B$ of $m$ consecutive rows, a column $`r_u`$ in every such row, and $`A\in[16]^3`$. Its legal positions are $`(u,r_u)`$ for $`u\in B`$. The observer has a set $G$ of positions, a bit table $V$ on it constant on any two positions that a supplier can hit together, a slot $`J\in[3]`$, a proposal $`v\in[16]`$ and a bit $b$. A question must be in $G$. On legal questions $z$ the two outputs are respectively

```math
[A_J=v]V_z,\qquad [A_J=v]b.
```

The pin proves $`w=4m^2`$, both separate optima two and one, and optimal balanced costs $`\Theta(m)`$ and $`\Theta(1)`$. In particular **every** mask is permitted. Co-occurrence is constrained only by the supplier relation. A simple check of the weight uses the uniform interval, independent uniform columns and a uniform question among the hits, with $A$ fixed. Each nonempty rectangle requiring $j$ positions has mass at most $`jm^{-j}/(4m)\le1/(4m^2)`$ since the rows are distinct in a common interval. The individual positions give the matching cover.

For this comparison alone allow a supplier header of $`p_0`$ bits, a return of $`\log_2 k`$ bits to the supplier, a reply of $`p_1`$ bits, and a last report of $q$ bits, with $`k\in\{1,2,4,\ldots,m\}`$. The reader still sees only the last report and its question. At $`q=1`$ the optimal total $`p_0+p_1`$ on the hard task is

```math
\Theta\big((m/k)\log m\big)
\qquad (m\to\infty),
```

uniformly in $k$ and with pointwise error at most $1/3$. This is an auxiliary schedule used to test the price of returning a request.

**Upper bound.** The supplier sends the interval start and the [two-bit proposal test](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/controls.md#both-first-bits-are-needed). Split the interval in cyclic order into $k$ successive equal blocks. If just one row has any active cells in the interval, the observer requests its block. Otherwise request the first block. The reply gives the $`m/k`$ columns of the requested block. The observer can now report zero on a rejected proposal. On acceptance it knows the actual hit if there is only one active row. With at least two active rows all their active cells have the same value by cross-row co-occurrence. Use arbitrary defaults for unused cases. The report is one bit, and

```math
p_0=\log_2(4m)+2,\qquad p_1=(m/k)\log_2 m.
```

For fixed interval, proposal word $A$ and tape, every request is realized by a full target row, even with all cells at cyclic row distance at least $m$ added. The vector of the $k$ replies recovers the entire column word, so there are $`m^m`$ distinct tables for this construction.

**Converse against redesign.** An arbitrary such protocol gives a chain with first length $`p_0+k p_1`$ by sending the header and every response, and with the same $q$. Fix the interval and a matching proposal. For every target row in it let $G$ consist of that whole row and the cells at cyclic row distance at least $m$ from it. Label the row by an arbitrary table and the far cells by zero. These labels are legal because no supplier can touch both parts. The actual hit is exactly the target column. This embeds the square table problem with $m$ independent column choices, row address at the observer and row and actual column at the reader.

By the [conditional-index converse](https://github.com/amcnamara/research-complexity/blob/eae10f8adb525e4a6c5db91cc6b6092ec32c4153/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/tradeoff.md#converse-with-the-actual-conditional-index) with one bit per table entry,

```math
q\ \ge\ \frac{m}{128\ln 2}\,2^{-3(p_0+kp_1)/m},
\qquad
k(p_0+p_1)\ \ge\ p_0+kp_1\space
\ge\ \frac m3\log_2\frac{m}{128q\ln 2}.
\qquad (1)
```

At one bit this gives the claim. It also forces $`\Omega(m\log m)`$ first bits without feedback, even allowing an entirely new chain, at any bounded report length. Thus an encoding of the vector by a very small number of effective replies cannot always work.

**Balanced control.** At $`q=m+1`$, send the original header only. For one active row the observer sends the row table with defaults outside the mask, addressed by the reader's column. Otherwise send a constant as above. Flag the format and pad. This gives the upper scale $`O(m)`$ without feedback. Conversely (1) with no feedback forces $`\Omega(m)`$ for the larger length, since either the first length reaches $m$ or the report is at least $`m/(1024\ln 2)`$. The easy task needs only the proposal test and one bit with the same masks and weights. Hence neither the number of masks nor the cost of eliminating feedback at fixed small $q$ gives the sought obstruction at balanced lengths.

## What changes in the proof

The [previous precision schedule](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/proof.md#choosing-the-exponent-before-the-walk) had to keep reverse errors below an end-to-end return probability. The proof budget for the number of branches grew as a power of the auxiliary parameter $h$. A growing upper bound alone proves no lower bound on branch count. The [new lemma](returns.md) uses a conditional reverse tail of $1/8$ and keeps every true pair available by deleting low-mass incidences on the other side. This directly bounds the number of branches independently of $w$.

There remains one logarithm in the upper bound for the larger length. In (3) of the [proof](proof.md#from-the-auxiliary-transcript-to-a-chain), the two lists use names from $n$ tiles. At $`t=\lceil\sqrt n\rceil`$ even describing an arbitrary unordered $t$-set takes at least $`\log_2\binom nt\ge t\log_2(n/t)`$ bits. No claim is made that all these lists are necessary. Sharpening the result would require a compression that uses their structure, a different chain, or a lower bound for balanced lengths.

## Consequence for a library of exact tests

For comparison with the [four-answer reduction](https://github.com/amcnamara/research-complexity/blob/d93b5f42df1c212eff9d0b6b8539db7fda37e091/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-answers/proof.md#scope-and-control), suppose the exact decoder has $s$ labels and its nonconstant question columns on those labels give $d$ distinct tests up to complement. Take $`1\le d\le w`$. Apply the binary theorem to a **single** auxiliary problem with the test index added to the observer input. A question is legal there only at its own index. The second sender can evaluate that test on the exact label and the reader knows the required complement. Constant questions can be assigned a fixed index and answered directly. The first code and $P$ are unchanged.

Use $`t=\lceil\sqrt{n/d}\rceil`$ in (3), with $`n=\lceil8w\rceil`$. The original supplier sends just the one auxiliary message. The observer sends all $d$ auxiliary reports with the same coins, and each legal input uses exactly its prescribed block. Thus both lengths are $`O(\sqrt{wd}\log(w+2))`$ at unchanged error, since $`n/t\le\sqrt{nd}`$ and $`dt\le\sqrt{nd}+d`$. In particular the exponent holds for any fixed exact budget, with $`d\le2^{s-1}-1`$. The dependence here concerns the number of distinct normalized tests. No uniform square-root claim for arbitrary $d$ follows.
