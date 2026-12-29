# What a remaining four-exception path would have to do

Use the notation of [tracks.md](tracks.md). With $`L\ge N^{16}`$, [interlace.md](interlace.md) and [positive.md](positive.md) exclude two nonaffine active rows of $G$. By [phase.md](phase.md) the only surviving split in $G$ is one nonaffine row $A$ and one affine binary row $B$. The latter depends on both inputs and fixes zero on the active face, so is XOR. This case matters because the budget charges names, irrespective of whether an active binary table is affine.

Here is a necessary form for this case. It also restricts choices for the two rows of $F$. These restrictions do not prove existence of any long path.

## Aligning the first ones

A positive self literal in $A$ is impossible by the monotone lag argument. Two inputs from $B$ in its own XOR row are impossible too. Equal leads make it constant. With unequal leads the earliest one of $B$ would make the XOR one at a strictly earlier time. For the use of earliest times, note that a first one of at least one signal is by time $M$. An initial segment of $`N^8`$ zeros of either signal is already excluded by the periodic signal test. Thus the first ones and all comparisons here are within the depth identities, extended to negative times as in [tracks.md](tracks.md).

Write $`\alpha,\beta`$ for the times of the first ones of $A,B$. Set $`U_t=A_{\alpha-1+t}`$ and $`V_t=B_{\beta-1+t}`$. Both signals are zero for $`t\le0`$ and one at $t=1$. Exactly one of the following two descriptions of the XOR equation applies.

| Backward XOR row | Alignment and delay | Normalized equation |
|---|---|---|
| $`B_t=A_{t+r}\oplus A_{t+s}`$, $r\lt s$ | $`\beta=\alpha-s`$, $h=s-r$ | $`V_t=U_t\oplus U_{t-h}`$ |
| $`B_t=A_{t+r}\oplus B_{t+s}`$ | $`\alpha=\beta+r-s`$, $h=s$ | $`U_t=V_t\oplus V_{t-h}`$ |

In the second row write $`A_{t+r}=B_t\oplus B_{t+s}`$ before comparing first ones. In either case $`1\le h\le M`$ and $`|\alpha-\beta|\le M`$. Write $Y$ for the signal on the right appearing twice, $Z$ for the left side. Then $`Z_t=Y_t\oplus Y_{t-h}`$.

**Consequence of the linear tests.** Any additional affine equation in finitely many shifts of $U,V$ with offsets of magnitude at most $5M$ must be an identity after substituting the XOR equation, if it holds on $`N^8`$ consecutive interior times. Otherwise it gives a nonzero affine recurrence in the translates of $Y$ or an outright contradiction. Normalize at the lowest power of translation and solve for the highest. The span of offsets is at most $12M$. Keeping a $`20M+1`$ bit window around the word, starting $4M$ steps before its time, gives an affine shift by that recurrence. Indeed the normalized first times are both at most $2M$ because one occurs at its group length, and all word coordinates decode by copies or two-bit parities of entries in the window. The [linear tests](phase.md) apply after trimming $`40M`$ positions at either end. A single-term recurrence simply makes $Y$ constant.

## Backward nonlinear possibilities

In normalized coordinates the remaining three forms are

```math
\begin{aligned}
 U_t&=V_{t+p}\land V_{t+q},\\[0pt]
 U_t&=V_{t+p}\land\neg V_{t+q},\\[0pt]
 U_t&=V_{t+p}\land\neg U_{t+q},
 \qquad 1\le p\lt q\le 2M .
\end{aligned}
```

Here $p,q$ denote the normalized leads, which may differ from the printed leads. The displayed equations are required into the zero past. In the first XOR arrangement a lead to $V$ increases by $s$ and thus exceeds $h$. In the second it changes by $r-s$.

To see the signs and ranges, an OR must have two positive inputs from $V$. Its largest normalized lead would need to be zero by the first ones. This is impossible in the first arrangement. In the second it would give $`U_t=V_t\lor V_{t-g}`$ with $`0\lt g\lt h`$, or a copy. The XOR relation would imply $`V_{t-h}=V_{t-g}\land\neg V_t`$, a forbidden shifted inequality. Hence an AND with a positive $V$ input is required.

Every positive lead to $V$ is nonnegative by the first one of $U$. In the second arrangement a zero lead would give $`V_t\oplus V_{t-h}\le V_t`$, hence $`V_{t-h}\le V_t`$. In the first arrangement the lead was already positive. With two positive inputs, equal leads would give a shifted equality. If the other literal is negative, compare at $t=1-p$. The positive bit is one and the output zero, forcing $`q\ge p`$. Equality with a negative $V$ makes the row constant. With a negative $U$ and $q=p$, the first XOR arrangement gives $`U_t\le U_{t+p-h}`$, impossible. The second gives $`U_t=V_{t+p}\land V_{t+p-h}`$, already covered by the positive pair after the zero and negative lead tests. In that rewriting the restriction is on signals only. The original printed names still count.

## The forward row that starts the path

The first ones appear at the two largest depths at word times $`c_U=\alpha-a+1`$ and $`c_V=\beta-b+1`$. Both times are positive, and at least one is one. Choose either group $W$ with $`c_W=1`$. Its forward row, in normalized time $`t\ge1`$, has two strictly past inputs. An input from group $X$ of length $k$ at depth $m$ has delay $`k-m+c_X-c_W`$. All such delays are at most $3M$. The other forward row need not be causal in this normalization, though both printed rows always use only the previous word.

The starting row must give one on zeros. It cannot be affine. Substituting $`Z_t=Y_t\oplus Y_{t-h}`$ into an affine equation with only strictly past inputs would leave the current $Y$ bit uncancelled. More generally, if **either** forward binary row is affine it must repeat exactly the backward XOR relation, possibly solved for another variable and translated in time. Indeed it fixes the parity of three shifted terms. Cancellation after replacing every $Z$ by two terms requires exactly one $Z$ and two $Y$ terms. Three $Z$ terms cannot cancel, since multiplication by $`1+z^{-h}`$ in the Laurent polynomial ring over $`\mathbb F_2`$ is injective and a sum of three monomials is nonzero. With one $Z$, the two $Y$ terms must be precisely its defining pair, and the parity constant must be zero.

## A finite list of signs

For clarity the letters in this table denote signals at possibly different arguments. The column headings name the starting output. The two inputs in each table entry are delayed independently, and overbars are logical negations.

| $G$ rule for $U$ | Starting output $U$ in $F$ | Starting output $V$ in $F$ |
|---|---|---|
| $`V\land V`$ | $`\bar V\land\bar V`$, $`\bar U\land\bar V`$, $`\bar V\lor\bar V`$, $`\bar U\lor\bar V`$ | $`\bar U\land\bar U`$, $`\bar U\land\bar V`$, $`\bar U\lor\bar U`$, $`\bar U\lor\bar V`$, $`U\lor\bar V`$, $`U\lor\bar U`$ |
| $`V\land\bar V`$ | $`\bar V\land\bar V`$, $`\bar U\land\bar V`$ | $`\bar U\land\bar U`$, $`\bar U\land\bar V`$, $`U\lor\bar V`$ |
| $`V\land\bar U`$ | $`\bar V\land\bar V`$, $`\bar U\land\bar V`$, $`\bar V\lor\bar V`$ | $`\bar U\land\bar U`$, $`\bar U\land\bar V`$, $`\bar U\lor\bar U`$, $`\bar U\lor\bar V`$, $`U\lor\bar V`$, $`U\lor\bar U`$ |

Here is the filter. For an AND draw implications from output to each input literal. For an OR reverse the direction. Include contrapositives and take transitive closure on the four signed signal names, remembering that each edge may shift time. A directed cycle with a nonzero net shift gives a monotone lag. A cycle with zero shift between distinct literals forces signed equality of translates, excluded by the linear tests. An immediate self edge also has nonzero shift here. A simple cycle uses at most four edges of magnitude at most $3M$, so the interval margins in [tracks.md](tracks.md) suffice. Discard a starting row using only its own signal, since the scalar two-feedback argument of [phase.md](phase.md) makes it periodic. The table lists the surviving choices after these filters, up to input order.

These conditions allow tests using just two delays in each rule and the single XOR delay. A candidate family would still have to obey both original forward rows at their actual times, the depth multiplicities, all charged names and both source equations, and exhibit a terminal failure. Neither the sign table nor the scalar form by itself constructs a promised graph.

[signs.py](signs.py) independently generates the 24 entries from the literal choices and implications. It checks only the sign filter. There are two possible XOR arrangements. A starting rule must satisfy the delay constraints and any other applicable tests in addition to appearing in the table.

## A bound from the delay scale

Let $m,n$ be the positive delays in the chosen starting row and put $`g=\gcd(h,m,n)`$. Define $`K=(h+\max(m,n))/g`$. Then on this remaining branch

```math
 L\le 10M+g\,2^K .
```

Indeed, at each positive normalized time the starting output is either $`Y_t`$ or $`Y_t\oplus Y_{t-h}`$. In either case the row prescribes $`Y_t`$ from past $Y$ values with delays in $`\{h,m,n,m+h,n+h\}`$. The needed equations hold through at least $L-4M$ by the depth identities. Extend just this scalar recurrence from its all-zero history. The residues modulo $g$ use exactly the same rule and initial history. Thus $Y$ is constant on each block of $g$ consecutive times starting at $`1+kg`$ for integer $k$. So is $Z$. On the block sequence the previous $K$ bits determine the next bit. Two histories coincide within $`2^K+1`$ consecutive histories starting with the all-zero history.

Compare the graph words at times $`2M+gk_1`$ and $`2M+gk_2`$ for the indices of those histories, with $`0\le k_1\lt k_2\le 2^K`$. The two infinite continuations of the block sequence agree from the respective next blocks onward, including the common $K$ bits before them. These words therefore agree whenever $`2M+gk_2+M\le L-4M`$. All decoded indices for $Y,Z$ are at least the corresponding $`gk_i+1`$ since both first times are at most $2M$. This contradicts simplicity and gives the stated bound. In particular a family with $`K=O(\log M)`$ cannot witness superpolynomial length, regardless of the other two backward leads.

## Further necessary delay equalities

In three of the entries for starting output $V$, composition already forces exact arithmetic constraints. Write the starting row using $`U_{t-m},U_{t-n}`$ in the indicated order. All equations below only need a long common interior interval. We may use negative offsets in these simultaneous identities.

* When $`U_t=V_{t+p}\land V_{t+q}`$ and $`V_t=\neg U_{t-m}\land\neg U_{t-n}`$, one needs $p+q=m+n$. In fact $`U_t`$ is NOR of four translates with offsets $p-m,p-n,q-m,q-n$. They occur in pairs summing to $S=p+q-m-n$. With $`x_i=U_{t+i}`$, the integer product $`(x_0-x_S)(1-2\sum_i x_i)`$ over those offsets is nonnegative, and positive for every change. Its sum over the interval is bounded by a constant times $M$ by translating single and paired terms as in [positive.md](positive.md). If $`S\ne0`$ a long periodic block follows.
* When $`U_t=V_{t+p}\land\neg V_{t+q}`$ and $`V_t=\neg U_{t-m}\land\neg U_{t-n}`$, at least one of $q=m$, $q=n$, $2p=m+n$ holds.
* When $`U_t=V_{t+p}\land V_{t+q}`$ and $`V_t=U_{t-m}\lor\neg U_{t-n}`$, at least one of $p=m$, $q=m$, $p+q=2n$ holds.

For the last two assertions, compose to get equation (1) of [interlace.md](interlace.md). In the second entry use the signal $U$ and offsets $`i=q-m`$, $`j=q-n`$, $`h'=p-q`$. In the third use $`\neg V`$ and $`i=p-m`$, $`j=q-m`$, $`h'=m-n`$. Here $`h'`$ takes the place of the shift $h$ in that calculation. The two counting arguments work unchanged for signed shifts, with absolute shift magnitudes in all boundary estimates. For example the reversed triangle test loses at most $`|i|+|j|+|i+j|`$ positions. Each start and end test loses at most $`|k|+|h'+l|`$ positions in the notation there. These losses together are below $N$. Over the binary field the eliminated polynomial factors in the Laurent ring as

```math
 C(z)=(1+z^i)(1+z^j)(1+z^{i+j+2h'}).
```

This follows by expanding its three products. Unless one exponent vanishes this is a nonzero linear recurrence on a long segment. Its span is at most $`2(|i|+|j|+|h'|)\lt N`$, and the equations used in deriving it fit in the margins of [interlace.md](interlace.md). If the signal is $Z$ or its complement, substitute the defining XOR to obtain a nonzero affine recurrence for $Y$. The linear tests again give a contradiction.

## A short prefix test

The equality conditions above are not used in this test. [startup.py](startup.py) takes the sign table, the two XOR arrangements and every ordered choice $`1\le h,m,n\le10`$ for the XOR and starting delays. When the two starting arguments use the same signal at the same delay, the row reduces to a constant or a single literal on the interval, already impossible. For each other choice, the row and the XOR identity determine both normalized histories from time one through time 50. The script checks the backward row on times $-10$ through $40$ for every $`1\le p\lt q\le10`$, imposing $p\gt h$ when $U=Y$.

The 45,600 starts give 1,299,600 lead comparisons, including repetitions from symmetric inputs. No prefix passed. To lift the test, divide all five delays by any common positive divisor. Words in a fixed residue beginning with the first positive position must follow the same equations after this rescaling. Thus a path in the long regime needs some reduced delay greater than ten even after division by the greatest common divisor of all five. This is a finite computation on the templates. Arbitrarily large reduced delays are still possible.
