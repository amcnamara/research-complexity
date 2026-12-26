# From an external law to a circuit with random input wires

The [main result](internal.md) takes an exact two-NOT source. This note changes the source. An **external law** chooses a deterministic circuit independently of its data. An **internal** circuit receives independent fair bits on extra input wires, with no complemented versions supplied. All NOTs and all gates in the internal circuit are counted.

**Theorem.** Suppose an increasing function $F$ of $n$ inputs has an external law of size at most $s$ and at most $q$ NOTs per draw with probability of correctness at least $`2/3`$ on every input. The law is finite with arbitrary real masses. Then there exists **one internal circuit** with the same NOT cap and the same success guarantee, size at most $`(n+1)^{O(1)}(s+1)`$ up to an absolute constant, and at most $`2\max(n,4)+2`$ fair input bits. The exponent is independent of $q$. Conversely every internal circuit gives an external law by freezing its coins.

This conversion is nonuniform. It preserves the guarantee, with no requirement to reproduce the output probabilities. No hypothesis on the monotonicity of the individual draws is used.

## Any small explicit dyadic list

There is a separate exact conversion for **any** single-output target, including a nonmonotone one. Suppose there are $t$ circuits with masses $`m_i/2^h`$, $`\sum_i m_i=2^h`$, size at most $s$ and NOT cap $q$. An internal circuit can reproduce the output law separately at each data input using $h$ fair bits, at most $q$ NOTs and size

```math
O\left(2^q\left(t(s+1)+(h+1)t\log^2(2t)\right)+4^q\right). \qquad (8)
```

Use the score $`S_i=2v_i+y_i`$ of each circuit as in [the frozen comparison](internal.md#seven-data-cuts), with $`v_i`$ the number represented by the $q$ NOT inputs and $`y_i`$ its output. A threshold costs $`O(s+1)`$, omitting constant padding comparisons when $q$ is larger than the number of gates. Imagine the multiset of scores sorted in increasing order **for this data input**, with $`m_i`$ copies of score $`S_i`$. Let $Z$ be the binary number on the $h$ fresh coin wires, starting at zero. The score at position $Z$ is at least $j$ exactly when

```math
Z+\sum_i m_i[S_i\ge j]\ \ge\ 2^h . \qquad (9)
```

This test is jointly positive. Add the bits by columns, with incoming carries represented in unary. In column $l$ supply the $l$th coin bit when present, one copy of each comparison whose coefficient has that bit set, and the previous carries. Sort by AND and OR, retaining every second output as the new carries. There are $`O(t)`$ wires per column, so [binary sorting](https://doi.org/10.1145/1468075.1468121) gives the charge in (8). Count any coefficient equal to $`2^h`$ at the final column together with the carry into it.

To read a score in $`[0,2^{q+1}-1]`$, bisect the $`2^q`$ possible ranks using its even cuts. At each depth OR all split tests gated by the corresponding interval flags. Just one flag is active. One NOT on the resulting signal suffices to route every pair of children at that depth. At the selected rank use its odd cut. Thus the only NOTs in (8) are the $q$ used by bisection, and the output is parity of the selected score. Sorting has preserved the multiset of answers. The same $Z$ need not identify the same original circuit at two different data inputs. This change of coupling is essential to the argument. No claim of simultaneous output recovery is made.

In particular, the four-fair-bit conversion for exact $`q+1`$ to $q$ NOTs at fixed $`q\ge2`$ in [the finite count](../neg-share-dyadic/capacity.md) at `beb89e357aac099794c7f572a173fb3024c848a6` works internally for all functions at linear size. Three fair bits can still fail on parity. For $`q=1`$ three equally likely choices have no such exact sampler on a finite fair tape. The main construction addresses that case by using a different law.

## Obtaining cheap cuts from an arbitrary law

Put $`b=2^q-1`$. First consider $`b\lt n`$. The [fixed-success score argument](../../reports/2026-12-26-053558-budgets.md#from-trials-to-ordered-scores) at `39a749fa557adc6a4dbce8d6ce664a6619f52f52` gives a score $`T=2v+F`$ of width $`3b`$, meaning $`0\le v\le3b`$. We spell out the dependence on $b$.

Draw a fixed list of $`m=O((n+1)(3b+1)^2)`$ samples good on all inputs. Specifically the mean of the correctness signs in the list must exceed $`b/(3b+1)`$ on each input. The expectation is at least $`1/3`$, leaving a gap $`1/(3(3b+1))`$. Hoeffding's inequality and a union bound give a list for a sufficiently large absolute constant. For this list define

```math
R=\sum_i v_i,\quad Y=\sum_i y_i,\quad
w=\lfloor mb/(3b+1)\rfloor+1,\quad e=\lfloor(m-w)/2\rfloor.
```

A yes point has $`Y\ge e+w`$, and a no point has $`Y\le e`$. The rank $`v=\lfloor R/w\rfloor`$ is at most $`3b`$. Even cuts count $`R\ge jw`$. The odd cut at $`2j+1`$ is

```math
[R\ge(j+1)w]\lor([R\ge jw]\land[R+Y\ge(j+1)w+e]).
```

Inside the cell $`jw\le R\lt(j+1)w`$ the vote bounds decide it. Count $R$ and $`R+Y`$ by the even and odd cuts of all sampled transcripts respectively. All cuts of $T$ together take $`O(m(b+1)(s+1)+m^2(b+1)^2+b+1)`$ gates, using simple threshold tables. For $`b=0`$ this already gives a positive circuit.

An ordinary circuit for $F$ is also cheap. Fix a majority of $`O(n+1)`$ draws correct on every input, by the same concentration argument. Its size is $`O((n+1)(s+n+1))`$. In the correction predicate use **both signs** of this ordinary circuit on encoded coin pairs. All negations of the ordinary circuit disappear by exchanging wires.

When $`b\ge n`$, the ordinary circuit alone gives deterministic simulation at the required budget. Use $`v=|x|`$ and odd cuts equal to $F$ on the single layer of weight $j$, zero below and one above. On that layer replace negative literals by testing that the other bits contain at least $j$ ones, and compute both signs of the ordinary circuit by positive gates. All cuts cost $`(n+1)^{O(1)}(s+1)`$. Bisect at most $`n+1`$ ranks, paying $`\lceil\log_2(n+1)\rceil\le q`$ NOTs. This avoids charging $`2^q`$ at large budgets.

## Turning width three times the rank cap into one DAG

Suppose $`1\le b\lt n`$. We have positive threshold signals $`D_i=[T\ge i]`$ for $`0\le T\le6b+1`$, with constants outside the range. Use $`U,B,W`$ from (1)–(4), once for the entire circuit. Let $`V=B\lor W`$. The following odd and even cuts define a new score $J$ in $`[0,2b+1]`$.

```math
\begin{aligned}
O_j &=
 D_{6j+5}\lor(D_{6j+1}\land V)\lor(D_{6j-3}\land U)
 &&(0\le j\le b),\\[0pt]
E_{j+1} &=
 D_{6j+6}\lor(D_{6j+4}\land B)\lor(D_{6j+2}\land U)
 &&(0\le j\lt b).
\end{aligned} \qquad (10)
```

At the endpoints omit the last term of $`O_0`$ and set the first term of $`O_b`$ to $`D_{6b+1}`$. Thus when $`b=1`$ these are precisely $`A,G,C`$ of (2). They satisfy $`O_j\ge E_{j+1}\ge O_{j+1}`$ since $`U\subseteq B\subseteq V`$. The score is the count of true cuts in the interleaved order starting at $`O_0`$.

For $`T=6j+r`$ with $`0\le j\lt b`$ and $`0\le r\le5`$, all cuts through index $`2j`$ are true and all from $`2j+4`$ on are false. The only possible extra true cuts are $`O_j,E_{j+1},O_{j+1}`$. In order these give the following events for odd $J$.

| $r$ | Event | Number of correct coin words |
|---|---|---|
| 0 | $U$ if $`j\gt0`$, empty otherwise | $`2L+1`$ or $H$ |
| 1 | $V$ | $`2L+p(x)`$ |
| 2 | $`B\setminus U`$ | $`2L+1`$ |
| 3 | $V$ | $`2L+p(x)`$ |
| 4 | $U$ | $`2L+1`$ |
| 5 | $`U\cup B^c`$ | $`2L+1`$ |

Here $`p(x)`$ is from (1). In the remaining columns $`6b,6b+1`$ the odd event is $U$ and then the whole cube. So there are at least $`2L+1`$ correct words everywhere. The $q$ bisection NOTs reading $J$ account for the entire budget. Building the new cuts from the old ones and from the three shared tests costs $`O(b+1)`$ positive gates. This proves the theorem.

Consequently even the [trial-to-trial size obstructions](../../reports/2026-12-26-053558-budgets.md#three-comparisons) in that report persist with **internal** fair inputs at both ends on increasing functions. On unpadded input lengths $`n=s^{o(1)}`$ the source overhead is $`s^{o(1)}`$ and an internal receiver freezes to an external law. The lower exponents are three for fixed $`k\ge1`$ target NOTs and four for zero target NOTs, under the report's sparse premise. To calibrate polynomial size in a larger length, apply the internal conversion before padding. These lower bounds use randomized sources. For an exact two-NOT source the [direct linear construction](internal.md) applies.
