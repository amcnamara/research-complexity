# Interaction before the last probe leaves a three-quarter threshold

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate hand proof. An observer may speak before the reader, ask different questions as it inspects a table, and adapt which bit to leave until last. If the reader has to finish speaking before that last bit is read, the observer still needs square-root communication for any fixed pointwise success above $`3/4`$.

## Contract and bound

Let $`h=2^n`$ for integer $`n\ge2`$ and $`[h]=\{0,\ldots,h-1\}`$. The supplier is silent. The observer has a binary table $V$ of length $h$, accessible only through private adaptive probes of individual bits, with free local work, storage and rereads. The reader alone has $`z=(i_0,i_1)\in[h]^2`$. All combinations are legal, including repeats. The reader must output $`V_{i_c}`$, where $`c=\bigoplus_{j\in[h]}V_j`$.

Inputs are fixed before independent public coins. For each seed use a public binary protocol tree. The next speaker or termination is determined by the public path. Charge every visible choice including control. Allow arbitrary turns. On every path the reader sends at most $n$ bits and sends none after the observer has inspected all $h$ distinct entries. If some entry remains unread the deadline never intervenes. The observer sends at most $q$ bits total on every path, including requests. The reader outputs locally.

Let $p$ be a lower bound on success probability for **each** input. For $`q\ge1`$ every such protocol satisfies

```math
p\le \frac34+\frac{(q+1)\ln 2}{2\sqrt h}.
\qquad (1)
```

For $`p\le1/2`$ fair guessing costs zero. For $`1/2\lt p\le3/4`$ exactly one observer bit suffices. Uniformly for $`3/4\lt p\le1`$ the minimum satisfies

```math
q_*=\Theta\!\left(\max\{1,(4p-3)\sqrt h\}\right).
\qquad (2)
```

Thus the largest limiting pointwise success at bounded cost is $`3/4`$. Even a vanishing excess requires growing cost if its product with $`\sqrt h`$ diverges. A bounded multiple of $`1/\sqrt h`$ above the threshold is attainable at bounded cost.

## Group transcripts by the reader inputs they admit

Use independent uniform $V$ and $z$ for the converse. We bound average success $P$ for **every** fixed public seed. Averaging over the coins gives (1) because the original guarantee is pointwise. No correctness condition is imposed on a fixed seed.

For each reached leaf $w$ take the set of pairs passing its reader decisions and the set of tables passing its observer decisions. Precisely their product reaches that leaf. Given the public transcript, each party can replay its own choices from its own input. In particular hidden probe histories create no extra constraints on the other party.

Group leaves with **identical reader set** $Y$. The group is again a rectangle $`X_Y\times Y`$ because the table sides of these leaves are disjoint. Within it a table determines its leaf simultaneously for all pairs in $Y$. Distinct groups can have overlapping reader sets. Put

```math
x_Y=|X_Y|/2^h,\qquad A_Y=|Y|,\qquad
N_Y=\#\{\text{reached leaves in the group}\},\qquad B=2^q .
```

Below write $`x,A,N`$ within a group. Its probability is $`xA/h^2`$.

**Parity balance survives grouping.** Fix one pair in $Y$. At each table in $`X_Y`$, flip the last bit inspected for the first time. If the protocol stops short of full inspection, instead flip the first never-inspected bit in the natural order. In that case the entire run stays the same. Otherwise the two runs agree up to the final new probe, whose location is therefore identical. After it neither run can contain any reader decision. The two leaves can differ, but their constraints on reader inputs are identical. The flip is an involution of $`X_Y`$ reversing parity. Each group thus has exactly $`x2^{h-1}`$ tables of each parity. No fixed unread position is assumed, even across pairs in the same group.

**Count all messages.** The following four sums run over distinct groups.

```math
\sum_Y xA=h^2,\qquad \sum_Y x\le h,\qquad
\sum_Y NA\le Bh^2,\qquad \sum_Y N\le Bh.
\qquad (3)
```

The first is normalization. At fixed table the padded reader string determines the path by replay, hence at most $`2^n=h`$ groups occur. Average to get the second. At fixed pair the padded observer string determines the path, so at most $B$ leaves occur. Each leaf counts for exactly $A$ pairs, proving the third. Finally the tree has depth at most $`n+q`$, giving the fourth. Padding is for counting only. Termination and the order of speakers are recovered by the tree. No private probe times are communicated.

## How much bias can a group carry?

Fix $Y$ and condition on parity $c$. The table is uniform on the corresponding part of $`X_Y`$, independently of the uniform pair in $Y$. For each address $i$, let $`g_c(i)\in[0,1]`$ be the best prediction bias for $`V_i`$ from the leaf under this law. Bias means twice the success probability minus one. Granting the decoder the parity only helps. Even a rule tailored to a specific pair asking for $i$ has bias at most $`g_c(i)`$, since every such pair induces the same table and leaf law.

We claim

```math
\sum_i g_c(i)^2 \le 2\ln(2N/x).
\qquad (4)
```

Here the cost of selecting a possibly rare table set is essential. To see (4), choose optimal sign predictions $`b_i(w)\in\{-1,1\}`$ for $`S_i=(-1)^{V_i}`$. Write $`D=\sum_i g_c(i)^2`$. The conditional expectation of $`\sum_i g_c(i)b_i(w)S_i`$ equals $D$. By convexity of the exponential, bounding the chosen exponential by a sum over the $N$ possible leaves and then removing the conditioning on a set of probability $`x/2`$ gives

```math
\exp(D)
\le \frac{2}{x}\sum_{w}\mathbb E_{\mathrm{cube}}
  \exp\!\left(\sum_i g_c(i)b_i(w)S_i\right)
=\frac{2N}{x}\prod_i\cosh(g_c(i))
\le\frac{2N}{x}\exp(D/2).
```

For each fixed leaf the signs are independent under the unconditioned cube. The last inequality follows by comparing the series for $`\cosh u`$ and $`\exp(u^2/2)`$. This proves (4) without assuming independent bits inside a group.

## Charge both projections and all early messages

For $`u,v\in[0,1]`$ we have $`u+v-1\le uv`$. Balance gives each parity weight one half, hence for the conditional success $`P_Y`$,

```math
\begin{aligned}
A(4P_Y-3)
&\le\sum_{(i,j)\in Y}(g_0(i)+g_1(j)-1)\\[0pt]
&\le\sum_{(i,j)\in Y} g_0(i)g_1(j)\\[0pt]
&\le \sqrt{A}\left(\sum_i g_0(i)^2\sum_j g_1(j)^2\right)^{1/2}
\le 2\sqrt A\ln(2N/x).
\end{aligned}
\qquad (5)
```

The third line uses Cauchy–Schwarz on $Y$, then extends the sum of **squares** to the full address square. The two coordinates need not be independent within $Y$. Averaging (5) leaves the sum $`\sum_Y x\sqrt A\ln(2N/x)`$. Merely bounding $N$ by $B$ would leave a penalty for rare groups.

Apply Cauchy–Schwarz separately to the two pairs of sums in (3). This gives

```math
\sum_Y x\sqrt A\le h\sqrt h,\qquad
\sum_Y N\sqrt A\le Bh\sqrt h .
\qquad (6)
```

Use the tangent $`\ln(2N/x)\le \ln(2B)-1+N/(Bx)`$. Since $`q\ge1`$, the coefficient $`\ln(2B)-1`$ is nonnegative. Thus

```math
\begin{aligned}
h^2(4P-3)
&\le 2\sum_Y x\sqrt A\ln(2N/x)\\[0pt]
&\le 2(\ln(2B)-1)\sum_Y x\sqrt A
   +\frac2B\sum_Y N\sqrt A\\[0pt]
&\le 2h\sqrt h\ln(2B).
\end{aligned}
\qquad (7)
```

This proves (1). In particular a table-dependent choice among many reader partitions has already been charged through the leaf counts. The bound is numerically the same as for the [two-address fixed hint](../sb-accuracy/accuracy.md#converse-for-every-joint-hint).

## Matching protocols

With zero observer bits the same pair on the constant zero and constant one tables cannot both have success above one half. With one bit choose a public uniform position from the pair. The reader sends that address before any probes. The observer sends its bit if the position is selected by parity and an independent fair bit otherwise. The reader copies the reply. Success is exactly $`3/4`$ on every input, including diagonal pairs.

For $`p\gt3/4`$ put $`\delta=4p-3`$, and take $A$ here to be the smallest power of two at least

```math
M=\max\{1,\min\{\sqrt h,\sqrt{3h}\,\delta\}\}.
```

Call a random uniform position primary and the other secondary. Let $`a=\log_2 A`$. The reader sends the high $`n-a`$ bits of the primary address and the high $a$ bits of the secondary address before any probes. These identify blocks of lengths $A$ and $`h/A`$, respectively. The observer sends the parity and one payload of $A$ bits.

* If parity selects the primary position, send its entire block.
* Otherwise, if $`h/A\le A`$, send the entire secondary block with zero padding. If $`h/A\gt A`$, split it into $A$ equal groups of length $`L=h/A^2`$. Multiply each table sign by an independent fair public sign. Send one majority sign per group, breaking ties toward positive. The reader uses its offset and multiplies that group's sign by the mask at the selected address.

For every fixed table the masked signs are independent fair signs. By symmetry each recovered sign has correlation $`\mathbb E|S|/L`$ with its true sign, for $S$ the sum of the $L$ masked signs. Indeed the sum of the $L$ individual correlations equals $`\mathbb E|S|`$. We have $`\mathbb E S^2=L`$ and $`\mathbb E S^4=3L^2-2L`$. Hölder gives $`(\mathbb E S^2)^3\le(\mathbb E|S|)^2\mathbb E S^4`$. Thus the correlation is at least $`1/\sqrt{3L}=A/\sqrt{3h}\ge\delta`$ in the compressed case, where $`A\lt\sqrt h`$. In the other cases the chosen block is exact.

A fixed input selects the primary position with probability one half. The success is at least $`3/4+\delta/4=p`$. The observer always uses $`1+A\le1+2M`$ bits. Together with $`q\ge1`$ and (1) this proves (2). The construction specializes [the earlier fixed-hint code](../sb-accuracy/accuracy.md#protocol-with-no-accuracy-loss-from-rounding).

**Removing the deadline.** Send parity, receive the full selected address, and send the answer. This uses two observer bits at success one. The reader set now fixes the selected coordinate and leaves the other free, so flipping parity changes the set. The first lost step is the balance of $`X_Y`$. The result concerns the specified access model and makes no unrestricted lower-bound claim.
