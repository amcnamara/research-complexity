# Free selection by the weight

Keep [the panel parameters](panels.md) and [the reserve construction](intervals.md). We can drop both the consecutiveness of the weights and monotonicity of the test on the other weights. This is relevant to compiling a whole dense ballot by an arbitrary assignment of weight classes to cheap tests.

Let $W$ be any set of weights in $`[0,z^2]`$. Suppose a single circuit agrees with perfect matching on **every board** of each weight in $W$. It has at most $`n^{\gamma k}`$ gates and $q$ NOTs. We also allow one finite input-independent law under these caps per draw with success at least $`2/3`$ on each of those boards. Use an integer $`1\le t\le T`$ with $`2^q-1\le t/4`$. As before $`r=st`$, $`f=m-r`$, $`c_0=z-r+fr`$ and $`c_1=a+(z-a-r)z`$. Define a common range of weights and a separation by

```math
I_t=[c_0+rm,c_1+r]\cap\mathbb Z,\qquad g=2sn.
```

**Claim.** Inside $`I_t`$, the set $W$ cannot have $`2t`$ weights separated pairwise by at least $g$. In particular

```math
|W\cap I_t|\le (2t-1)g,\qquad |W|=O(tsz).                          \qquad (16)
```

For the first count choose the largest remaining element and remove it and the next $`g-1`$ integer positions below it, repeating until empty. Each choice removes at most $g$ elements. For the second count the low tail has at most $`z+2rn`$ positions and the high tail at most $`(a+r)z`$. Here $`a\le s`$ eventually. This bound applies to **all** weights a test gets right, even if the designer can select it for free on a scattered subset.

## A descending choice of filler counts

Suppose instead there are

```math
w_1\gt w_2\gt\cdots\gt w_{2t}\qquad
(w_j\in W\cap I_t,\quad w_j-w_{j+1}\ge g).
```

Reserve the same $r$ active rows as in (14). For each count between $`c_0`$ and $`c_1`$ fix nested sets of exterior edges, by adding in one fixed order. They contain the reserve bands at every count. The anchor rows never change.

After $i$ panels have received injections, the number of active edges in the current board is $`A_i`$. Before making the next assignment, a deficient test of panel $`i+1`$ leaves $`B_i`$ active edges, where

```math
A_i=is+(r-is)(m-is),\qquad
B_i=A_i-h_0(m-is-h_0+1).
```

These counts depend only on the stage, with $`A_0=rm`$ and $`A_t=r`$. For $`0\le i\lt t`$,

```math
A_i\ge B_i\ge A_{i+1},\qquad
A_i-A_{i+1}=s(m-is+r-is-s-1)\le g.                              \qquad (17)
```

Indeed the loss on the negative is at most $`s(m-is-1)`$ since $`2\le h_0\le s`$, and the next board also drops $`s(r-is-s)`$ later edges in newly occupied columns.

Start with $`d_0=c_1`$. At step $i$ use exterior count $`e_i`$ on the variable test, and $`d_{i+1}`$ on the next board, given by

```math
e_i=w_{2i+1}-B_i,\qquad d_{i+1}=w_{2i+2}-A_{i+1}.
```

All counts lie in $`[c_0,c_1]`$ by the range $`I_t`$. By (17) and the gaps, $`d_i\ge e_i\ge d_{i+1}`$. Thus just one nested list of exterior edges works for every history.

## A rank drop on each pair in expectation

Take the [odd comparison](panels.md#successive-assignments) at the current rank with exterior count $`d_i`$. This means the comparison word comes from the current board. The circuit **being compared** has fixed exterior count $`e_i`$ and only the new panel variable. A test negative is below the current board, has weight $`w_{2i+1}`$, and fails matching by deficiency. Its acceptance by the odd cut would require an erroneous answer there. On a test injection the actual next board is below the test board. It loses the indicated later edges and possibly some exterior edges. It has weight $`w_{2i+2}`$ and contains a matching by the reserve property. If the next answer is correct and the rank stayed fixed then the odd cut passes the injection, by positivity.

No correctness on the injection **test** or the initial board is needed. The boards at which correctness is used depend only on the independent history and fresh test data. The [panel estimate (2)](panels.md#one-panel) now gives probability greater than $`1/4`$ of a strict rank decrease at every stage, averaged over histories and the draw. Since ranks are nonincreasing along the actual boards, $`2^q-1\gt t/4`$, a contradiction. This proves (16).

## A menu cannot cover the board

A selector can assign each weight to any one test, free of charge and with knowledge of all test costs. Each test may be a separate law as above, with the choice of the law fixed by the weight before sampling. No independence between different tests is needed. For tests indexed by $j$ use $`t_j=4\cdot 2^{q_j}`$ whenever this is at most $T$. A necessary condition to cover all $`z^2+1`$ weights is

```math
\sum_j 2^{q_j}=\Omega(z/s).                                        \qquad (18)
```

This charges each test only for the gates and NOTs it can reach. Shared implementations are allowed. The estimate does not address a choice depending on the edge layout or a randomized selection rule correlated with the internal draws.

Take $`n=k^{16}`$, $`k=\lceil C L/\log_2 L\rceil`$ with $`C=1/\gamma`$ as in [the quadratic comparison](intervals.md#consequences-at-the-fixed-source-price). Even $`K`$ tests, each with the **whole** $`N^2`$ gate and $`2p`$ NOT budgets, cover only $`o(z^2)`$ weights for every $`z\ge n`$. Indeed $`4K^2\le T`$ eventually and

```math
K^3s/z\le O(L^3/k^{16/5})=o(1).
```

In particular $`K^2`$ positive tests of that size also fail. The same applies for $`k=L`$ eventually, where the reviewed Hall lower bound itself is superpolynomial in $N$. These exclusions use actual individual cost caps with no charge for selecting the test. They extend the [interval exclusion](intervals.md) to arbitrary sets of weights.

**Comparison.** [Fathi, Lemma 106 and Corollary 107, p. 96](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=96) use two separated weights and a full variable square for a monotone test at the given score budgets. Theorem 108 on p. 97 uses diagonal blocks to constrain rank variation for a circuit computing the entire predicate. Here each selected circuit can have ordinary NOTs, can err arbitrarily at all other weights, and sees the same column alphabet across the successive panels. At $`z=n`$, (16) can exclude a transfer even when a whole hard square of side $n$ would occupy the entire board. We use no score oracle or external matching hardness premise.
