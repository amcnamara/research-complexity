# Consecutive changes determine the accuracy threshold

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate hand proof. With one majority boundary the limiting success is $`7/8`$. Two consecutive changes give $`5/6`$. A growing run of changes gives $`3/4`$, even if it occupies a vanishing fraction of the weights.

## Statement

Let $`h=2^n-1`$ with $`n\ge1`$ and $`[h]=\{0,\ldots,h-1\}`$. The supplier is silent. The observer sees an arbitrary binary table $V$ of length $h$ through private adaptive probes of individual entries. Local work, storage and rereads are free. The reader knows any ordered pair $`z=(i_0,i_1)\in[h]^2`$, repeats allowed. It must output $`V_{i_{c(|V|)}}`$, where $`|V|`$ is the number of ones and $`c:\{0,\ldots,h\}\to\{0,1\}`$ is public.

Inputs precede independent public coins. With the coins fixed use a public binary tree with any number of turns. All observable choices including control are charged. The reader sends at most $n$ bits and none after the observer has inspected all $h$ distinct entries. It outputs locally. The observer sends at most $q$ bits including requests. Both caps hold on every path. Success $p$ means probability at least $p$ for every input.

A changing step $j$ joins weights $j$ and $`j+1`$ with different selectors. Let $L$ be the longest run of consecutive changing steps. Write $d$ for the maximum of $`|2w/h-1|`$ over all endpoints $w$ of changing steps. Both parameters are zero for a constant selector. Define

```math
T=1-\frac{L}{4(L+1)},\qquad
C_q=\frac{\sqrt{2(h+1)}}{h}\ln(4\cdot 2^q).
```

* Two observer bits achieve $`p\ge T-d/4`$ with finite public random choices.
* If $`d\le1/2`$, every protocol satisfies

```math
p\le T+\frac{3d}{4}+C_q .
\qquad (1)
```

Consequently for $`d=o(1)`$ the best bounded-cost guarantee is $`T+o(1)`$, uniformly in $L$. The upper bound on success even holds with vanishing slack for $`q=o(\sqrt h)`$. For every fixed $`\epsilon\gt0`$, achieving $`p\ge T+\epsilon`$ where feasible requires $`\Theta(\sqrt h)`$ observer bits. The lower estimate is

```math
q\ge \frac{h(\epsilon-3d/4)}{\sqrt{2(h+1)}\ln 2}-2.
```

For the matching upper bound, set $`g=\lfloor\sqrt{h+1}\rfloor`$ and partition the table into $g$ nearly equal consecutive blocks. Before any probes the reader names the block pair in $n$ bits since $`g^2\le 2^n`$. The observer reads the whole table, then sends the selector and the selected block padded to $`\lceil h/g\rceil`$ bits. This gives exact success. For a constant selector the reader can send the correct address directly and one observer bit suffices.

## Split the risk along each run

Leave one uniformly random location unread and inspect all others. If their weight is $j$, the only possible final weights are $j$ and $`j+1`$. When the selectors agree, request that position in the pair. Otherwise let step $j$ be step $i$ in its own maximal run of length $m$, numbering from zero. Request the position selected by the upper weight with probability

```math
r_i=\frac{m-i}{m+1},
\qquad 0\le i\lt m,
```

and the other position otherwise. The observer sends this request in one bit. The reader sends that address in $n$ bits. The observer completes inspection and responds with the requested table bit on a correct request and a fair bit on a mistaken request. The reader copies the reply.

At the vertex $w$ of offset $i$ in this run, the probabilities of omitting a zero or one are $`(h-w)/h`$ and $`w/h`$. Use $`r_{-1}=1`$ and $`r_m=0`$ for missing incident steps. For every input of this weight the error is

```math
\frac12\left(\frac{h-w}{h}r_i+\frac wh(1-r_{i-1})\right)
\le \frac{1+d}{4}\frac{m}{m+1}.
\qquad (2)
```

Indeed $`r_i+1-r_{i-1}=m/(m+1)`$ including the endpoints. Different maximal runs have disjoint vertex sets. Weights outside them incur no error. This proves the first claim. If only a fixed number of fair public bits is allowed, use an $n$-bit draw with the extra location code mapped to zero and round each request probability down to a multiple of $`2^{-n}`$. This changes success by at most $`2/(h+1)`$.

## Pair executions separately at each change

Fix a seed. For analysis append any uninspected locations in natural order after termination and list the values in order of first inspection. For each fixed pair this map permutes each weight layer. Given the resulting string, replay the tree with the pair, using the next value for every new probe, saved values for rereads and the rest for the appended locations. This reconstructs one table.

Fix a changing step $j$. Let $`E_j`$ mean that the first $`h-1`$ listed values have weight $j$. Write $s$ for the last value. For each pair the number of tables on each side $`E_j,s`$ is

```math
D=\binom{h-1}{j},\qquad
a_0=\frac{D}{\binom hj}=\frac{h-j}{h},\qquad
a_1=\frac{D}{\binom h{j+1}}=\frac{j+1}{h}.
\qquad (3)
```

Thus $`a_s`$ is the probability of the event at weight $`j+s`$, even with a pair-dependent adaptive probe order. Both are at least $`(1-d)/2`$ and their sum is $`1+1/h`$.

Each reached leaf has a product of tables and pairs as its input set. Group leaves with identical sets $Y$ of pairs passing their reader decisions, as in [the parity argument](../sb-deadline/deadline.md#group-transcripts-by-the-reader-inputs-they-admit). A group has the form $`X_Y\times Y`$ with disjoint table sides for its leaves. For a fixed table in the group, every pair in $Y$ gives the same leaf and the same private observer history. In particular restricting this group to $`E_j,s`$ still gives a product $`X_{Y,s}\times Y`$. This is a within-group statement. The event on the whole input space can depend jointly on the table and the pair.

Flip the last listed bit. If it was appended, nothing changes in the actual run. Otherwise the execution is identical until that probe, and **neither** suffix can contain a reader decision. The leaves may differ but have the same reader set $Y$. The flip is an involution between the two table sides of the restricted group, fixing any one pair in $Y$. This is where the deadline is needed.

In this step retain just the nonempty groups. Write

```math
A=|Y|,\qquad x=\frac{|X_{Y,0}|}{D}=\frac{|X_{Y,1}|}{D},
\qquad N=\#\{\text{leaves in the original group}\}.
```

Set $`B=2^q`$, $`R=2(h+1)`$. The four replay bounds are

```math
\sum_Y xA=h^2,\qquad \sum_Y x\le R,\qquad
\sum_Y NA\le Bh^2,\qquad \sum_Y N\le BR.
\qquad (4)
```

The first counts one side in (3) over all pairs. For the second choose the side with larger $`a_s\ge1/2`$. A table on layer $`j+s`$ reaches at most $`2^n=h+1`$ groups because its padded reader string determines the path on replay. Averaging on the layer gives $`a_s\sum_Y x\le h+1`$. At fixed pair, the padded observer string determines the path, so at most $B$ leaves occur. This proves the third bound. Tree depth gives at most $`B(h+1)`$ leaves, enough for the fourth. These counts include observer messages preceding the last reader bit.

## Center the bias on the actual layer

For a uniform table of weight $w$ let $`S_i=2V_i-1`$ and $`\mu=2w/h-1`$. For any real coefficients $`t_i`$,

```math
\mathbb E_w\exp\left(\sum_i t_i(S_i-\mu)\right)
\le \exp\left(\sum_i t_i^2\right).
\qquad (5)
```

First take nonnegative coefficients only. Expand the product of $`1+(\exp(2t_i)-1)V_i`$. Any $l$ prescribed locations are all ones with probability at most $`(w/h)^l`$ by sampling without replacement. All expansion coefficients are nonnegative, so centering and comparing with independent bits of mean $`w/h`$ bounds the moment by $`\exp(\sum_i t_i^2/2)`$. For one centered sign the log moment and derivative vanish at zero, and the second derivative is a variance under exponential tilting, at most one since the two values differ by two. This proves the independent estimate. For negative coefficients alone complement the table. For mixed signs use Cauchy–Schwarz on the positive and negative factors with doubled coefficients. This gives (5).

Within $`X_{Y,s}`$ give the decoder the side $s$ for free. Let $`g_s(i)`$ be the best bias (twice success minus one) in predicting $`V_i`$ from the leaf under the uniform law there. A rule tailored to any pair in $Y$ asking for that coordinate has at most this bias, since the table and leaf law is the same. Put $`u_s(i)=\max\{0,g_s(i)-d\}`$. We claim

```math
\sum_i u_s(i)^2\le4\ln\frac{N}{a_s x}\le4\ln\frac{4N}{x}.
\qquad (6)
```

Write $U$ for the sum on the left and $`b_i(\ell)`$ for optimal sign predictions at leaf $`\ell`$. At weight $`w=j+s`$, $`|\mu|\le d`$. Therefore the conditional mean of $`Z=\sum_i u_s(i)b_i(\ell)(S_i-\mu)`$ is at least $U$. By Jensen, summing over the $N$ possible leaves and removing the conditioning **inside this layer**, we obtain

```math
\exp(U/2)
\le\mathbb E[\exp(Z/2)\mid X_{Y,s}]
\le\frac{N}{a_s x}\exp(U/4).
```

Indeed $`X_{Y,s}`$ has density $`a_s x`$ on this layer, and for a fixed leaf (5) applies with $`t_i=u_s(i)b_i(\ell)/2`$. This proves (6) since $`d\le1/2`$. There is no cost depending on the probability of the layer in the entire cube.

## Average the two sides, then the disjoint steps

Write $`P_{j,s}`$ for success under uniform pairs and uniform tables of weight $`j+s`$ restricted to $`E_j`$. Each side weights the groups by $`xA/h^2`$. Let $`P_j=(P_{j,0}+P_{j,1})/2`$. Within each group name the two pair coordinates $`i,i'`$ in the order requested by sides zero and one. This merely swaps columns if $`c(j)=1`$. Since $`u+v-1\le uv`$ for scores in $`[0,1]`$, we have

```math
\begin{aligned}
h^2(4P_j-3-2d)
&\le\sum_Y x\sum_{(i,i')\in Y}\big(u_0(i)+u_1(i')-1\big)\\[0pt]
&\le\sum_Y x\sqrt A\left(\sum_i u_0(i)^2\sum_{i'}u_1(i')^2\right)^{1/2}\\[0pt]
&\le4\sum_Y x\sqrt A\ln(4N/x).
\end{aligned}
\qquad (7)
```

The middle step applies Cauchy–Schwarz on $Y$ and extends the sum of squares to the full address square. It uses no independence of the addresses within a group.

By (4) and Cauchy–Schwarz the sums of $`x\sqrt A`$ and $`N\sqrt A`$ are at most $`h\sqrt R`$ and $`Bh\sqrt R`$, respectively. Use $`\ln(4N/x)\le\ln(4B)-1+N/(Bx)`$ with $`\ln(4B)\ge1`$ in (7). It follows that

```math
P_j\le 3/4+d/2+C_q .
\qquad (8)
```

Finally take a longest run, with $`L\ge1`$. Choose one of its $`L+1`$ weights uniformly, a uniform table of that weight and an independent uniform pair. This law is fixed before the seed. The events $`E_j`$ for different steps are disjoint because the first $`h-1`$ listed bits have a unique weight. If $e$ denotes error under this law for the fixed seed, (3) and (8) give

```math
\begin{aligned}
(L+1)e
&\ge\sum_{j\ \mathrm{in\ run}}\sum_{s=0}^1 a_s(1-P_{j,s})\\[0pt]
&\ge (1-d)\sum_{j\ \mathrm{in\ run}}(1-P_j)\\[0pt]
&\ge L(1-d)(1/4-d/2-C_q).
\end{aligned}
\qquad (9)
```

Here $`a_s`$ is evaluated at the summand's step. No pointwise correctness was assumed of the fixed seed. Averaging (9) over the public coins gives the same lower bound with $`1-p`$ in place of $e$. Expanding and dropping nonnegative terms proves (1). The constant case is immediate. This comparison concerns the stated communication and probe model only.
