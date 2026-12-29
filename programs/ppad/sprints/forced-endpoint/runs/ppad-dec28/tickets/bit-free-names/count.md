# Counting the witnesses with overlaps and planted steps

**Conclusion.** In [the model and width convention](face.md), take $r$ growing through multiples of 24, $`r\le m/100`$. For $`r=\Theta(m)`$ the union of the robust faces still occupies $`2^{-\Theta(m\log m)}`$ of the promised prints. This holds within each colour too. In fact **the whole density transition survives** allowing arbitrary free name bits.

Use the [row measure and promise count](../bit-dense-control/density.md) at `c0a9c8eb85f81d324927fd94c2f9cb32b14ff05e`. At locality three,

```math
\begin{aligned}
w&=\lceil\log_2(m+1)\rceil,\qquad N=m+1+2m(10+3w),\\[0pt]
W_m&=\sum_{j=0}^3 (m)_j\,2^{2^j},\qquad A_m=W_m^{2m},\\[0pt]
B_m^c/A_m&=2^{(-2+\gamma)m+o(m)},\\[0pt]
\gamma&=\max_{0\le z\le1}
 [h_2(z)+\log_2(1+(1-z)^3)-1]\gt 3/10 .
\end{aligned}
```

Here $N$ is the full print length, which determines $m$. Arity $j$ uses $j$ ordered distinct one-based names, with $`(m)_j`$ choices, and all its truth values. Right-pad unused names and entries by zeros. Count every string once, including redundant names. $`A_m`$ counts valid syntax, $`B_m^c`$ promised prints of colour $c$ and $`h_2`$ is binary entropy. The lower estimate for $`B_m^c`$ uses guards on a source-valid base to remove **all** stray mutual tails, at a cost $o(m)$ in the exponent. For just the linear case a weaker elementary denominator suffices. Fix $S$ constant at a nonzero word of the specified colour and $P$ constant zero, with all ordered triples of names in every row. The only edge is the first step. This gives $`B_m^c\ge ((m)_3)^{2m}=A_m2^{-O(m)}`$.

Let $U$ be the relative size of the union and $T$ the minimum fraction of promised prints hitting every such face. The rates below hold for both quantities. For $U$ one can also restrict numerator and denominator to either colour.

| Range | Rate |
|---|---|
| $`r=o(m/\log m)`$ | $`2^{-\gamma m+o(m)}`$ |
| $`r=\Omega(m/\log m)`$ | $`2^{-\gamma m-\Theta(r\log m)+o(m)}`$ |

The constants are asymptotic. The refinement using $`\gamma`$ uses the cited denominator. The upper bound is proved below. For the lower bounds the [earlier product](../bit-dense-control/robust.md#a-matching-order-of-loss-from-a-product) already suffices, since truth-only faces remain allowed. [The construction with names](names.md) gives the same rates using only free name bits and one uniform small circuit family on the packing.

## A universal set of exceptional prints

Call a print continuing if the path from zero has at least two mutual edges. Write $s=0^m$. On a promised print without continuation the sink is $S(s)$, so one fixed printed truth entry gives the answer. If a robust face had no continuing print, that projection would have rank at most one at every cut. Indeed more than $1/9$ of a robust face must disagree with it, since otherwise the projection would work at the specified error. We use only existence of a continuation here.

For $J$ a set of $r$ vertex coordinates, and $p,q$ distinct nonzero words, let $C(J,p,q)$ impose the following equations **only outside** $J$.

```math
S(s)=p,\qquad S(p)=q,\qquad P(s)=P(p)=s,\qquad P(q)=p .
```

Every print on a robust face satisfies some such condition. It agrees with a continuing member outside at most $r$ changed rows, each affecting just one output coordinate. Use the continuing member's words and enlarge the set of affected coordinates to size $r$. The witnesses need not be proposals in the edited print.

For $`r=\Omega(m/\log m)`$ define $E$ to consist of promised prints satisfying some $C(J,p,q)$ and passing at least one of [the two tests](face.md) with the given $m,r$. At least $`\lambda 2^r`$ points of every robust face belong to $E$. This gives

```math
T\le\frac{|E|}{B_m^0+B_m^1},\qquad
|\text{union}|\le \lambda^{-1}{N\choose r}|E|. \qquad (1)
```

For the second inequality count incidences with $E$ and multiply the resulting face count by $`2^r`$. A print and free mask specify at most one face, regardless of the number of possible witnesses. The second bound on absolute size also bounds the numerator in either colour.

## Paying for the two steps

All probabilities in the next estimates are under the independent uniform row law **before** imposing the promise. For fixed $J$ of size $k$, the following also holds for sizes other than $r$.

```math
\sum_{p,q}\Pr[C(J,p,q)]\le (m+1)^3 4^{-m}16^k. \qquad (2)
```

Group pairs by their four counts of coordinate pairs $`(p_i,q_i)`$. These have at most $`(m+1)^3`$ choices. Outside $J$, each row pair pays at most $1/4$ for the prescribed $S(s)$ and two predecessor zeros. Conditional on those initial tests, the vector of differences between $S(p)$ and $p$ has a product law, the same as a law throughout the group. Each row's difference is zero on a repeated address and a fair bit otherwise. The conditional law of $P(q)$ is likewise a common product law since the two required zeros leave a distribution invariant under input permutations preserving $p$. The relative position of $q$ is specified by the group. The two lists remain independent.

Thus the remaining probability is the product of two normalized laws evaluated at $`(p\oplus q,p)`$ restricted outside $J$. Each such pair has at most $`4^k`$ preimages in the group. Multiplying by $`4^{-(m-k)}`$ and summing proves (2).

## Many actual returns

Let $`l=\lceil ar\rceil`$. Choose a set $L$ of $l$ indices counted in $F$. Relax the planting to $`C(J\cup L,p,q)`$, dropping both row equations at those indices. Given the entire successor list and the retained tests, the predecessor rows in $L$ are fresh. If $`d_i`$ successor rows name $i$, the predecessor at $i$ must hit one of at most $`1+d_i`$ names. Every used slot has uniform marginal over $m$ choices. The union bound in one row, independence across rows, and $`\sum_i d_i\le 3m`$ give the conditional bound

```math
\prod_{i\in L}\frac{3(1+d_i)}m\le (12/l)^l .
```

This holds even for orders with redundant inputs and for every conditioned successor list. Set $`M={m\choose r}(m+1)^3 4^{-m}16^r`$. By (2) the first test contributes at most

```math
M{m\choose l}(192/l)^l \qquad (3)
```

to $`|E|/A_m`$. It is the realized return count in this print that is charged, even if returns change under other assignments.

## Many possible edges after dropping equations

Fix $C=C(J,p,q)$ of positive probability and a set $H$ of $h$ individual rows. Keep the conditioning even for rows whose new equation is omitted. Write $`Z_H`$ for [the second test's count](face.md). For every positive integer $t$,

```math
\mathbb E[Z_H^t\mid C]\le (m+1)^{8\cdot4^t}\,2^{th}. \qquad (4)
```

Expand the power as a sum over ordered lists of $t$ possible pairs $`(u^j,v^j)`$, with repetitions. Record the histogram of the following symbols at the $m$ coordinates.

```math
\left([i\in J], p_i,q_i,
 (u^1_i,\ldots,u^t_i),(v^1_i,\ldots,v^t_i)\right).
```

There are at most $`8\cdot4^t`$ symbols. Fix one histogram. Each retained successor row has a **law on a whole column of $t$ output bits** when fed the $u$ words, conditional on its planted evaluations. This law is the same across lists with that histogram, for this particular output row. Indeed a permutation of input positions preserving $J,p,q$ takes one list to the other. The row distribution is invariant under this renaming. Its output label stays put and can occur as an input name. Likewise each predecessor row has a fixed column law on the $v$ words. We do not assert independence between the $t$ entries of a column.

Rows remain independent since $C$ imposes separate conditions on them. The product of the column laws is therefore a probability law on the full collection of retained target columns. The targets are the $v$ columns on retained successor rows and the $u$ columns on retained predecessor rows. Recording these targets and the $h$ omitted columns reconstructs the list exactly. Thus each retained target vector has at most $`2^{th}`$ preimages. Sum the normalized law over these targets, then over histograms, proving (4). The result is uniform in the initial words and in the choice of omitted equations.

Choose $`t=\lfloor(\log_2 m)/4\rfloor`$. For $`h\le r/4096`$ Markov's inequality at $`Z_H\ge2^{r/2048}`$ leaves a factor $`2^{-tr/4096}`$ beyond the histogram count. Sum over omissions and use (2). The second contribution to $`|E|/A_m`$ is at most

```math
M\left(\sum_{h=0}^{\lfloor r/4096\rfloor}{2m\choose h}\right)
(m+1)^{8\cdot4^t}\,2^{-tr/4096}. \qquad (5)
```

[Moment.lean](Moment.lean) checks the power expansion and bound by the number of types times the number of omitted targets for a supplied injection and type laws. It also proves normalization of the product law. The conditional symmetries and the definition of the injection above are hand arguments.

## Exponents

When $`r=\Omega(m/\log m)`$, $`\log_2 l=\log_2 m-O(\log\log m)`$ and $`4^t\le\sqrt m`$. The logarithms of all the binomials and the omission sum in (1), (3) and (5) are $`O(r\log\log m)`$, using $`N=\Theta(m\log m)`$. The histogram overhead is $`O(\sqrt m\log m)`$ bits. All these costs are $`o(r\log m)`$. Hence (3) and (5) retain a loss of $`\Omega(r\log m)`$ bits on top of $`4^{-m}`$, even after the overlap charge. Dividing by the promised fraction gives the second upper rate. In the smaller regime use just (2) and the union over $J$. Every member of a robust face already meets one of those relaxed plantings, and $`\log_2{m\choose r}+4r=o(m)`$.

The union is small in the uniform print measure. Correctness on all surviving prints has a separate [worst-case comparison](padding.md).

## Which arities are fixed?

The measure above is the one on all promised prints. A face pins all arity fields. The proofs also yield the same **linear-dimension** conclusion if the entire measure is first restricted to prints of arity exactly three in every row. In the upper bound use the original numerator and the elementary denominator from constant tables with arbitrary triples. In [the name packing](names.md) append distinct dummy names to every short core row and expand its table to ignore them, keeping each free name in the same slot. Choose these dummies outside both possible names of a variable input as well as outside the fixed names of that row. The path and the count of disjoint layouts are unchanged. There is no lower claim for every possible arity pattern, for instance when all rows are nullary.
