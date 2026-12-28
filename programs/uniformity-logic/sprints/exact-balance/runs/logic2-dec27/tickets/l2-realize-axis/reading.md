# Reading the first cell using short ordered counts

Work on one tape in one row, with [the conditional order and unit head mass](order.md). For each side of the head take the physical cells on that side, ordered **away** from the head. Call this a stack. Its top, when present, is the uncut neighbour of the head on that side. Use a fixed alphabet with one background letter. Call the other letters markers. These are ordinary tape contents, with no new observations. One can also apply this convention after mapping several letters into one background letter.

The difficulty is revisiting a distant site. Comparing the orders of two short tuples does not assign integer column numbers to the cells. Traversing all previous positions or keeping the last writer of each cell can cost too many names. We will force the top by comparing a few nonnegative sums with their values on a particular deterministic stack.

## The sums

On that deterministic stack let $N$ be the number of markers, indexed from $0$ in order from the top. Use the following features $`f_i`$ of marker $i$.

* The constant one.
* The indicator of each possible marker letter.
* Its position, meaning the number of **all** physical cells strictly nearer on this stack, including the background cells.

Use a separate set of moments for each feature,
```math
 M_\ell(f)=\sum_{i=0}^{N-1} f_i\binom{N-1-i}{\ell},\qquad 0\le\ell\le m .
```
Here $m$ is a positive integer moment cutoff. Use zero for a binomial coefficient above the upper index. Throughout this note $m$ is unrelated to the root count in [the accounting](order.md). Track the stack length separately.

In the laws, take a sum of conditional joint probabilities **over names**. Include the first and head representatives and their strips as in the order proof. For length, count one cell in the stack. For $`M_\ell`$, count a pivot marker and an ordered tuple of $`\ell`$ distinct markers strictly farther on that stack, dividing by $`\ell!`$. Test the desired letter at the pivot for a letter indicator. For position, include one extra cell strictly nearer than the pivot in the stack, with no letter restriction. These tests only use comparisons and contents. The count $`M_0(1)`$ is the marker mass. On genuine stacks the expressions agree with the displayed formula.

Fix a persistent positive transcript of at most $`j+1`$ names and put, using the strip length $L$,
```math
 a=j+10+10000(m+10)(L+1),\qquad A=3a .
```
Suppose the level is at least $`10a`$. Assume the following equalities with the deterministic stack under **every** positive conditioning containing the persistent transcript, up to the indicated **total** number of names.

1. Through $A$, length and marker mass agree.
2. Through $a$, all the displayed moments agree.

Assume also $`N\le s`$ and length at most $s$. The deterministic stack can depend on the persistent transcript. It is the same one for all the additional conditionings.

**Reading lemma.** The top exists exactly when the deterministic length is positive and, when present, has its deterministic letter in every supported reading together with the persistent transcript. This holds for $`N\le m`$. For $`N\gt m`$ it suffices that
```math
 \delta=\frac{m}{8N},\quad D=\left\lceil\frac{\log(2s^2)}{\delta}\right\rceil,\qquad
 \delta m \gt \log(6D)+(D-1)\log(D/\delta) . \qquad (1)
```
Here and in the estimates below $`\log`$ is natural unless a base is shown.

## Expose only a short prefix

If the head is at the endpoint on that side, a supported length calculation with this head fixed gives zero by the order. Otherwise the neighbour in that direction gives at least one after fixing its name and reading. Thus the presence test is forced. When $`N=0`$, one marker would already violate the mass after conditioning on it.

Suppose $`N\gt0`$ and there is a wrong top. Retain one positive such reading with its head, first and last representatives and strips. This includes the actual neighbour with its key. Keep this same reference throughout. Choose and retain the first $`p=\min(m,N)`$ markers successively as follows.

At step $i$, with $i$ markers retained, the remaining mass is $`N-i\gt0`$. Among supported extensions by one further marker in this stack with its strip, choose a nearest possible key, using the order on that side. Retain the actual positive branch, including its name. Any subsequently observed different remaining marker in a joint reading must be farther. Indeed it could have been used at that step by restriction, and distinct keys cannot tie. This argument uses a minimum over finite supports. It assigns no simultaneous positions to the unobserved markers.

Under the resulting conditioning define $`u_i`$ for each retained marker, for the chosen feature, by its known indicator or one, or by the conditional sum counting all nearer cells. Then $`0\le u_i\le s`$. For some feature,
```math
 |u_0-f_0|\ge1 .
```
If both tops are markers of different letters, use a letter test. If exactly one is background, use position. The observed first marker has position zero when it is the neighbour, and conditional position at least one when that neighbour is background. Immediacy in the physical order is essential here.

Each retained pivot contributes exactly $`u_i\binom{N-1-i}{\ell}`$ to the conditional sum. With the prefix fixed, the $`i+1`$ markers up to and including it exhaust the nonfarther markers. Successively sum over the $`\ell`$ further choices, removing the already chosen names. Each mass is $`N-1-i`$ minus the number already chosen, until exhausted, by hypothesis 1 under the further conditioning. For the position feature do this **after** fixing the one nearer cell. It may coincide with an earlier marker. The multiplier is unchanged, so summing over that cell gives the stated contribution.

If $`p=N`$ there is no other pivot mass. The moment with $`\ell=N-1`$ now gives $`u_0=f_0`$, a contradiction. Otherwise $`p=m`$. The contribution of all other pivots is bounded above by
```math
 s^2\binom{N-m-1}{\ell} .
```
Indeed the pivot mass is at most $s$, each position costs at most a further factor $s$, and all prefix markers, the pivot and each previous choice are excluded from each new farther choice. This time more markers may be excluded. Nonnegativity suffices. The same bound applies to the deterministic tail. With $`c_i=u_i-f_i`$ for $`i\lt m`$, hypothesis 2 at the retained prefix therefore gives
```math
 |S_\ell|\le 2s^2\binom{N-1-m}{\ell},\qquad
 S_\ell=\sum_{i=0}^{m-1}c_i\binom{N-1-i}{\ell},
 \qquad 0\le\ell\le m . \qquad (2)
```

All auxiliary readings in the retained prefix fit through $a$. In addition to the persistent part, at most $`m+10`$ strips suffice for the actual prefix and references, including immediate neighbours. Additional choices in an individual summand and their strips fit through $A$. At any one time the comparisons of [the order proof](order.md#accounting-for-virtual-comparisons) with at most $`3m+30`$ selected roots fit in the remaining level beyond $A$. In particular the conditional count hypotheses have slack even when the moment includes a nearer cell. A purported wrong reading from a much larger tuple first restricts to the head, neighbour and persistent part. References can then be included by unit mass.

## Separating the first coefficient

Write $`k=N-1`$ just in this calculation, and $`P(z)=\sum_{i\lt m}c_i z^i`$. We have $`|P(0)|\ge1`$ and $`\sum_{i\lt m}|c_i|\le ms\le s^2`$. For $`0\le q\le1`$, the binomial theorem gives
```math
 \sum_{\ell=0}^k (1-q)^\ell q^{k-\ell}\binom{k-i}{\ell}=q^i,\qquad 0\le i\le k .
```
Mix the $`S_\ell`$ with these same weights $`(1-q)^\ell q^{k-\ell}`$ to get $`P(q)`$. For $`\ell\gt m`$, use only $`|S_\ell|\le s^2\binom{k}{\ell}`$, which follows from the coefficient bound without any new observation. Applying (2) and majorizing the latter tail by inserting $`2^{\ell-m}`$ gives
```math
 |P(q)|\le 2s^2 q^m + s^2 2^{-m}(2-q)^k . \qquad (3)
```
On $`[1-2\delta,1-\delta]`$, the second factor $`2^{-m}(2-q)^k`$ is at most $`\exp(-m\log 2+2\delta k)\le e^{-m/3}`$. Thus
```math
 |P(q)|\le 3s^2 e^{-\delta m}
```
throughout that interval.

For completeness consider the $D$ distinct points $`x_i=1-2\delta+(i-1)\delta/D`$, $`1\le i\le D`$. Use the rational function
```math
 B(z)=\prod_{i=1}^D\frac{z-x_i}{1-x_i z}.
```
On the unit circle $`|B|=1`$, while $`0\lt |B(0)|\le e^{-\delta D}\le1/(2s^2)`$. Also $`|B'(x_i)|\ge(\delta/D)^{D-1}`$ by the spacings and because every denominator there is at most one.

The integral of $`P(z)/(zB(z))`$ around the unit circle divided by $`2\pi\mathrm i`$ has modulus at most $`s^2`$. It equals
```math
 \frac{P(0)}{B(0)}+\sum_{i=1}^D\frac{P(x_i)}{x_i B'(x_i)} .
```
Indeed these are the coefficients of the simple fractions at its only finite poles, allowing zero coefficients. Subtract those fractions and a polynomial remains. Each fraction $`1/(z-x)`$ with $`|x|\lt1`$ integrates to one in this normalization by its geometric series. The first displayed term has modulus at least $`2s^2`$, so using $`x_i\ge1/2`$ gives
```math
 \max_i|P(x_i)|\ge\frac{s^2}{2D(D/\delta)^{D-1}} .
```
This contradicts (1) and proves the lemma.

## An effective cutoff

For fixed positive constants $K$ and nonnegative integer $b$, suppose
```math
 N\le K(j+1)(1+\log_2(j+2))^b,\qquad
 s=2j+4+(j+2)^d .
```
Take $`t=\lceil\log_2(j+2)\rceil`$ and $`m=\lceil(j+1)/t\rceil`$. This gives $`a=O_d(j+1)`$ since $`L=O_d(t)`$. Whenever $`N\gt m`$, we have
```math
 \delta^{-1}\le U=8Kt(1+t)^b,\qquad
 D\le W=1+U(5+2dt),\qquad
 \delta m\ge \frac{2^{t-1}}{Ut} .
```
Here $`s\le 3\cdot 2^{dt}`$ for $`d\ge1`$. It suffices that $`2^{t-1}\gt Ut(6W+W^2 U)`$, bounding logs by their arguments. This is effective. Round $K$ up to an integer at least one. For a polynomial of degree $r$ with nonnegative coefficients, its ratio at successive positive integers is at most $`(1+1/t)^r`$, eventually below two. Search beyond that point for the first strict inequality. All smaller schedules can be covered by raising the level to the total number of names through a single larger constant.

## Formal boundary and context

[Reading.lean](Reading.lean) checks the one-column identity, the prefix transform and the inequality (3) multiplied by $`2^m`$, with general nonnegative constants in place of $`2s^2,s^2`$. The low and high coefficient estimates are hypotheses of the inequality. The conditional prefix argument, these estimates, the complex-variable lower bound and the asymptotic choice are hand proofs.

Compare [Scott, proof of Theorem 2](https://people.maths.ox.ac.uk/scott/Papers/recseq.pdf#page=5), counting subsequences ending at a specified letter with binomial weights, and [Nazarov and Peres, Lemmas 2.1 and 2.2](https://arxiv.org/pdf/1612.03599#page=3), using a generating function for deletion traces and an arc estimate. The first calculation here reverses the order for the marker tests. The present errors can be real conditional counts. Only a short prefix has fixed names, and there is no given probability distribution on words for the unknown tail. This is why (2) is derived under the prefix conditioning and (3) uses an explicit bound for all untested degrees.
