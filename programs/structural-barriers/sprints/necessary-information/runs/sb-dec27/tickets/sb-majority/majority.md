# Majority preserves the square-root cost under a last-probe deadline

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate hand proof for the nonlinear test in [sb-order](../sb-order/README.md). A majority can often be certified early. For any reader pair and any adaptive order, two adjacent weight layers still supply many executions where the final probe decides the majority. On these executions one can switch the required address without changing the set of possible reader inputs.

## Model and result

Let $`h=2^n-1=2k+1`$ with $`n\ge3`$. There is one row and a silent supplier. The observer has only private probes of individual bits of $`V\in\{0,1\}^h`$. It may adapt the order, retain arbitrary state and reread for free. The reader alone knows $`z=(i_0,i_1)\in[h]^2`$, where $`[h]=\{1,\ldots,h\}`$. Every combination is legal, including equal addresses. The reader must output $`V_{i_c}`$ exactly, where $`c=\mathbf 1\{|V|\ge k+1\}`$ and $`|V|`$ counts ones.

Use a public deterministic binary protocol tree with any number of turns. Each node specifies the speaker or termination. All observable choices, including control, cost bits. The reader sends at most $n$ bits in total and none after the observer has inspected all $h$ distinct entries. The observer pays for every bit it sends, including any request. Let $`q_*`$ minimize the maximum observer cost. Then

```math
\sqrt{h/2}-2\ \lt\ q_*
\ \le\ 1+\left\lceil\frac{h}{\lfloor\sqrt{h+1}\rfloor}\right\rceil
\ \le\ \sqrt{h+1}+3 .
\qquad (1)
```

**Upper bound.** Split the addresses into $`g=\lfloor\sqrt{h+1}\rfloor`$ blocks differing in size by at most one. Before any probes the reader names the ordered pair of blocks with one $n$-bit code since $`g^2\le 2^n`$. After reading the table the observer sends the majority and the block for the selected address, padded to $`\lceil h/g\rceil`$ bits. The reader knows the offset. This also works for odd $n$. The last inequality uses $`h\lt g^2+2g`$.

**Without the deadline the optimum is two.** The observer sends the majority, the reader names that address with $n$ bits, and the observer sends its value. With only one observer bit, the reader bits preceding it depend on the pair alone. No pair can terminate before it since the zero and one tables force different answers. For a fixed preceding transcript the one bit is a common function of the table. Each pair in that class must decode it by a nonconstant Boolean map, even if further reader bits are sent. The zero table forces the same orientation for every pair. But distinct pairs have distinct answer functions, by testing a single one for the first address and a single zero for the second. This would need $`h^2\gt 2^n`$ classes.

## What a transcript fixes

Fix any protocol costing at most $q$. For a full public transcript $`\tau`$ let $`Y(\tau)`$ be all pairs whose reader decisions agree with it. Put

```math
A=|Y|,\qquad m=\max\{|\pi_0Y|,|\pi_1Y|\},\qquad a=\min\{m,k\}.
```

Here $`\pi_j`$ projects onto address $j$ of the pair. Use only realized transcripts. Write $`d(Y)`$ for the side attaining $m$, breaking ties toward zero. Two facts hold without disclosing probe order or any private stopping time.

1. At fixed table, the sets $Y$ for the reached transcripts partition all pairs. Every pair passing the reader decisions reaches that same transcript by induction on the public path, since the observer has the same table and incoming bits. There are at most $`2^n`$ transcripts, by padding the reader bits to length $n$ and replaying the observer.
2. At fixed pair, there are at most $`2^q`$ transcripts, by padding the observer bits to length $q$ and replaying the reader. For any transcript, the output for each pair in $Y$ is fixed by that pair and the transcript. Thus on tables reaching it with $`c=d(Y)`$, the **same decoder** fixes the pattern on $`\pi_{d(Y)}Y`$. For each address there choose one witnessing pair from $Y$ and read its output. This uses correctness for every such pair, even ones outside a later counting restriction.

## Pair the executions still undecided at the last probe

Count uniformly over the Cartesian product of all pairs and the middle layers

```math
\mathcal M=\{V: |V|\in\{k,k+1\}\},
\qquad |\mathcal M|=2\binom{h}{k}.
```

This changes no correctness requirement. For analysis only, append any uninspected entries in increasing order after termination. Ignore rereads when listing the $h$ first occurrences. **For a fixed pair** the resulting string of bit values in inspection order is a weight-preserving permutation of the cube. Given the string, replay the protocol with that pair, assigning each new location the next value. Repeated probes are already determined. The appended locations use the rest of the string. This uniquely reconstructs the table, also for protocols terminating early.

Let $T$ be the event that the first $`h-1`$ values have $k$ ones. For each pair,

```math
\Pr(T\mid z)=\frac{2\binom{h-1}{k}}{2\binom{h}{k}}
=\frac{k+1}{h}=\frac{h+1}{2h}=:\alpha .
\qquad (2)
```

On $T$ flip the last value in that order. The reconstruction agrees up to that value, so this involution flips just one physical bit and switches $c$. If the last occurrence was appended, the actual transcript is unchanged. Otherwise the transcripts agree through the instant before full inspection. **Neither execution can have a reader bit from there on.** Subsequent observer bits and even the leaf may differ, but the constraints on the reader are identical. In particular $Y$, $A$, $m$ and $`d(Y)`$ agree on the two executions.

Keep the event $`G=T\cap\{c=d(Y)\}`$. It contains exactly one execution of each matched pair in $T$. Hence $`\Pr(G)=\alpha/2`$ and $`\mathbb E[1/A\mid G]=\mathbb E[1/A\mid T]`$. We never assume that $T$ or $G$ is a rectangle or that a table has the same final probe for different reader inputs.

## Count from each side

At a fixed table, summing $`1/A`$ over all pairs counts one per reached transcript. By the first transcript fact, positivity and (2),

```math
\mathbb E[1/A\mid G]
=\mathbb E[1/A\mid T]
\le \frac{2^n}{\alpha h^2}=\frac{2}{h}.
\qquad (3)
```

Put $`R=\sqrt{h/2}`$. Since $`A\le m^2`$ and $`k\ge 3R/2`$ for $`h\ge7`$, we have

```math
a\ge \frac R2\left(3-\frac{R^2}{A}\right),
\qquad \mathbb E[a\mid G]\ge R.
\qquad (4)
```

Indeed $`2x+x^{-2}-3=(x-1)^2(2x+1)/x^2\ge0`$ at $`x=m/R`$, and clipping at $k$ preserves the inequality. Take expectations and use (3).

Now fix a reader pair and one transcript. On $G$ the second transcript fact specifies $a$ table positions and their values, and $`c=d(Y)`$ specifies **one** of the two middle layers. The number of possible tables is at most $`\binom{h-a}{\lfloor(h-a)/2\rfloor}`$. To bound its fraction in $`\mathcal M`$, write $`b_j=2^{-j}\binom{j}{\lfloor j/2\rfloor}`$. Consecutive binomial coefficients give $`b_j/b_{j+1}=1`$ for odd $j$ and $`(j+2)/(j+1)`$ for even $j$. Thus

```math
\frac{b_{h-a}}{b_h}\le\frac{h+1}{h-a+1}\le2,\qquad
\frac{\binom{h-a}{\lfloor(h-a)/2\rfloor}}{|\mathcal M|}
=2^{-a-1}\frac{b_{h-a}}{b_h}\le 2^{-a}.
\qquad (5)
```

The last estimate uses $`a\le k`$. Each of at most $`2^q`$ transcripts therefore contributes at most one to $`\mathbb E[2^a\mathbf 1_G\mid z]`$. Average over pairs. By convexity and (4),

```math
2^R\le 2^{\mathbb E[a\mid G]}\le\mathbb E[2^a\mid G]
\le\frac{2^q}{\Pr(G)}=\frac{2^{q+1}}{\alpha}\lt 2^{q+2}.
\qquad (6)
```

This proves (1). Both costs count actual bits in the same tree. The counting argument sends no index, probe order, layer label or membership flag for free.

## Scope of the test

The observer may exploit every early majority certificate. The converse only needs a sizeable set of executions admitting a switch with the same reader constraints, and sufficiently many possible patterns on each selected projection. The [parity proof](../sb-order/probes.md) has perfect balance before full inspection. Majority lacks it, yet has the same asymptotic cost. Worst-case depth alone supplies neither (2) nor (5). This proof does not give the exact leading constant, a randomized bound or a consequence for presentations with free aggregate queries.
