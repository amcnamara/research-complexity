# Comparing a forced intersection to a disjoint background

Consider $k$ disjoint pairs of distinct physical bits. Fix a deterministic scan outputting a bit $F$, and orient the pairs according to its order of first visits, early then late. Under the background law $P$ the pairs are independent, each uniform on

```math
00,\quad 10,\quad 01.
```

This law is the same in either orientation. Other inputs can be fixed or drawn independently of these pairs. Write $`f=E_P F`$, and let $`f_i^{ab}`$ denote the expectation when pair $i$ is forced to the ordered value $ab$ with the other inputs unchanged. The planted law sets a uniformly chosen pair to 11. It too is invariant under all reversals within pairs.

We will bound the difference of the two expectations. The two terms of the identity below serve different purposes.

```math
\sum_i(f_i^{11}-f)=
\sum_i(f_i^{11}-f_i^{01})+\sum_i(f_i^{01}-f).
\qquad (1)
```

Only the intermediate comparison to 01 uses the order. No error guarantee is applied to an input distribution chosen for the realized schedule.

## Cost of orienting the comparison

Let $`Z_i=3[{\rm pair}\ i=01]-1`$. These variables are independent with mean zero and variance two. Conditioning on 01 in any one pair leaves the others unchanged. Thus

```math
\left|\sum_i(f_i^{01}-f)\right|
=\left|E_P\left[F\sum_i Z_i\right]\right|
\le \sqrt{2k}
\qquad (2)
```

by Cauchy–Schwarz and $`F^2\le1`$. Merely comparing 11 to 01 could otherwise leave a different baseline for each random order. The bound is on the sum, with no absolute value claim for its individual terms.

## Cost of detecting an early bit from the suffix

Take any group $J$ of pairs straddling **one** cut of the scan, each of whose two positions occurs only once. Other names may repeat. If the cut state has at most $w$ possibilities, then for every $`t\gt0`$,

```math
\sum_{i\in J}(f_i^{11}-f_i^{01})
\le \frac{3\ln w}{2t}+\frac{|J|t}{2}.
\qquad (3)
```

First fix every input outside these pairs. Sample all their late bits as in $P$. They are independent with probability $`1/3`$ of being one. Let $A$ consist of pairs in $J$ whose sampled late bit is zero. The corresponding early bits $u$ are independent fair bits. Other early bits of the group are zero.

For fixed late bits and outside input the cut state is a message $`q(u)`$. To query $`i\in A`$ run the suffix after setting just its late bit to one. This yields a prediction $`g(q,i)`$. The state is unchanged by this query because the edited position is strictly later. Fixed outside names can occur on both sides. For each query compare the probabilities of output one with the early bit forced to one and zero respectively. Their difference equals

```math
E_u\big[2[g(q(u),i)=u_i]-1\big].
```

Indeed, conditioning a fair bit on each of its two values gives exactly the two forced experiments. For a fixed vector of guesses $y$ let $`s(u,y)=\sum_{i\in A}(2[y_i=u_i]-1)`$. If $`a=|A|`$, then

```math
E_u\exp(t s(u,y))=(\cosh t)^a\le\exp(a t^2/2).
```

This follows by independence and $`(2j)!\ge2^j j!`$ in the power series. For the actual predictions $`y_{q(u)}`$ bound each exponential by the sum over all messages. Jensen's inequality, or the tangent to the exponential at $`\ln w+a t^2/2`$, gives

```math
E_u s(u,y_{q(u)})\le(\ln w)/t+a t/2 .
\qquad (4)
```

Average over the late bits and the outside input. For each $i$ the event $`i\in A`$ has probability $`2/3`$. Given this event, the remaining pairs have their unchanged independent law when averaged over the other late bits and fair early data. Thus the left side of (4) averages to $`(2/3)\sum_{i\in J}(f_i^{11}-f_i^{01})`$. Since $`E a=2|J|/3`$, this proves (3). In particular we did not reveal the earlier data to the suffix or ask that one order work well conditionally on its coins.

## Why a single queried vertex can be too easy

As a control, on an arbitrary known bipartite graph suppose one shore is guaranteed to have exactly one selected vertex. A mixture of two orders reads a random shore first. Track whether it has zero, one or multiple selected vertices, retaining the vertex name in the middle case. If it is a singleton, check its neighbours during the remaining scan. Otherwise guess with an independent fair coin. There is at least one good order on every such input, so success is at least $`3/4`$ using $`O(n)`$ states for $n$ vertices, two random bits and a full read-once pass. The restriction with one queried vertex on one shore and all data on the opposite shore can therefore lose an exponential bound under mixtures. The iid background in (1) allows many selected vertices on **both** shores.

## Coverage

[Bias.lean](Bias.lean) proves the exponential moment, (4) and the conditional forced-bit identity on a finite cube, for arbitrary message and prediction maps. Conditioning the scan, the trit probabilities and (2) are hand arguments. [bias.py](bias.py) compares the signed-score sum with all three forced experiments over every Boolean response table on one and two pairs. It also checks the singleton control on a small cycle. These are local tests of the averaging argument.
