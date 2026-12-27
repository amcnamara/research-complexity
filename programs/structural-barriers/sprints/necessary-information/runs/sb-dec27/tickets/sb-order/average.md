# Cheap requests need late replies on typical inputs

REDESIGN · Candidate hand consequence of [the access model](probes.md). The lower bound also controls how often replies must wait. The comparison uses one input law independent of the codes. All logarithms and entropies are in bits.

## Statement

Take $`h=2^n`$, integers $`t\ge1`$, $`2\le s\le n`$, $`0\le d\le n-s`$, $`p=2td`$. Draw the supplier's $t$ pairs independently and uniformly, the row $U$ uniformly and independently, and $V$ uniformly and independently. Give the reader $U$ and the selected address pair $`Z=(Z_0,Z_1)`$. This is uniform on the legal triples. Keep correctness exact on **every** legal triple, and the worst-case budgets $`p,s,q`$. There is no limit on turns or late traffic beyond $s$. Let $R$ count reader bits sent after the observer has inspected every distinct entry of $V$, zero if that never happens. Then

```math
\mathbb E R\ \ge\ s-\log_2(q+1)-\log_2(q+1+\log_2(q+1)).
\qquad (7)
```

Thus at $`q=2`$ the expected deficit from $s$ is less than four bits since $`3(3+\log_2 3)\lt16`$. Markov's inequality on $`s-R`$ gives a tail bound by dividing the sum of the two logarithms by any positive deficit threshold. For $`n=d+s`$ and $`q=1+2^j`$ with integer $j$ satisfying $`0\le2j\le s`$, the [block construction](order.md#contract-and-exact-optimum) sends exactly $`s-2j`$ late bits, using $`2j`$ early. The slack in (7) from this attainable expectation tends to zero as $j$ grows. The construction works for odd $s$ as well. For larger observer budgets the right side may be uninformative.

## Proof

Write $M$ for the supplier message and $`W=(M,U)`$. For the supplier input $X$, subadditivity and the independence of $U$ give

```math
H(Z\mid W)=\frac1t\sum_u H(X_u\mid M)
\ge H(X\mid M)/t\ge 2n-p/t\ge 2s .
\qquad (8)
```

This leaves the conditional law of the pair arbitrary. It need not factor or be uniform on its support.

**Cut before full inspection.** As in [the private cut](probes.md#some-reader-bits-can-arrive-late), defer probes to just before observer sends. This can only reduce $R$. Use the resulting protocol for the proof. Let $T$ be the public transcript immediately before the last new probe, or the terminal transcript if inspection never completes. This cut is for analysis and need not be visible during play. Let $a,b$ count reader and observer bits at the cut. The next node is either an observer node or a leaf.

Conditional on $W$ the inputs $Z,V$ start independent. A value of $T$ restricts them to a rectangle $`Y\times F`$. The reader imposes only its past messages, while the observer imposes its past messages and its private probe decisions up to the cut. The table set $F$ is balanced in parity by the free-coordinate argument in [the common count](probes.md#some-reader-bits-can-arrive-late). Thus $Z,V$ are still conditionally independent given $`W,T`$ and $V$ is uniform on $F$. Put $`\delta=h-\log_2|F|`$.

For fixed $`W,V`$, reader prefixes ending at this cut are prefix-free. A fixed table determines whether to stop before the next observer send. Thus $`H(T\mid W,V)\le\mathbb E a`$ by the binary prefix bound. For fixed $`W,Z`$, the cut can be private. Describing $b$ first, then the $b$ observer bits, determines $T$ by running through the ensuing reader turns to the next observer node or leaf. Hence

```math
\mathbb E\delta=H(T\mid W,Z)
\le \log_2(q+1)+\mathbb E b .
\qquad (9)
```

The equality follows because the conditional probability of each possible cut given that pair is $`|F|/2^h`$.

**Early traffic.** Let $m$ be the larger projection size of $Y$. Tabulation on the remaining reader scripts and (4) give

```math
m\le 1+\delta+(q-b)2^{s-a}
\le 2^{s-a}(q+1+\delta-b).
```

The added one covers a full projection. Using $`|Y|\le m^2`$, concavity of the log and (9) yields

```math
\begin{aligned}
2s-\mathbb E a
&\le H(Z\mid W,V,T)
\le 2\mathbb E\log_2 m \\[0pt]
&\le 2(s-\mathbb E a)+2\log_2(q+1+\log_2(q+1)).
\end{aligned}
```

The first inequality uses (8) and the prefix bound. Therefore $`\mathbb E a\le2\log_2(q+1+\log_2(q+1))`$.

**What still has to move.** Write $c$ for parity. Conditional independence and balance at the cut give

```math
\begin{aligned}
H(Z_c\mid W,V,T)
&=\tfrac12\big(H(Z_0\mid W,T)+H(Z_1\mid W,T)\big)\\[0pt]
&\ge\tfrac12 H(Z\mid W,V,T)\ge s-\tfrac12\mathbb E a .
\end{aligned}
```

Let $J$ be the complete transcript. Given $W$ and a leaf, restrict its table side to parity $c$. If the corresponding projection of its reader side has size $k$, then those tables all agree on $k$ positions. Indeed at any fixed pair the reader has the same transcript and output. Hence $`\Pr[J,c\mid W,Z]\le 2^{-k}`$ for the realized leaf and parity. At fixed $`W,Z`$, the padded $q$ observer bits determine $J$. Consequently

```math
\mathbb E k\le H(J,c\mid W,Z)\le q+1,\qquad
H(Z_c\mid W,V,T,J)\le\mathbb E\log_2 k\le\log_2(q+1).
```

For fixed $`W,V,T`$ the remaining reader strings form a prefix code for the continuation, with expected length averaging to $`\mathbb E R`$. They must supply the drop in conditional entropy of $`Z_c`$ from the cut to the leaf. Subtract the last bound and insert the bound on early traffic to obtain (7).

The input law is used only to count where replies occur. Allowing mistakes on rare inputs, giving free parity or charging expected observer length changes the hypotheses.
