# The logarithmic problem has certificates polynomial in the bit length

Let $`k=\lceil\log_2(n+1)\rceil`$. At positive size $n$ the degree cap and each sign requirement are now **the same integer** $k$. Write $`A_\theta(n)`$ for existence on a single simple undirected labelled graph of that size, using ordinary two-variable first-order equality, adjacency and a first-point singleton with labels invisible. Write $`q=\max(3,\mathrm{qr}(\theta))`$.

## A uniform certificate test

Even if $n$ is supplied in **binary**, $`A_\theta(n)`$ has an effective nondeterministic test polynomial in $k$ per fixed $\theta$.

1. Compute the seed bound $C$ from [the separated-edge argument](control.md). For $`k\lt C`$ or $`n\lt k(C+1)+2`$ use direct enumeration. These exceptions are bounded by a computable constant per description. For example $`n\ge2^{k-1}\ge k^2`$ when $`k\ge7`$, enough if also $`k\ge C+2`$.
2. Otherwise a seed gives a positive answer immediately. Existence of a seed is checked at fixed cost, including the finite search. Its copies and additional points produce the one required graph.
3. If there is no seed, every witness has a live part of size $`k\le M\le V_{q-1}(k)\le(q+1)k^{q-1}`$ by the necessity proof. Guess such a size no greater than $n$ and the adjacency lists of the live vertices. Check degree at most $k$, nonisolation, simplicity and symmetry. All remaining $`I=n-M`$ vertices are isolates. Use only $`\min(3,I)`$ representative isolates for evaluating $\theta$. Test every live start. When $`I\gt0`$ test one isolate and **weight its answer by $I$**. All live starts have weight one. Compare both sign totals to $k$ using binary arithmetic.

The isolate truncation preserves each answer by matching all live vertices exactly, the distinguished isolate when present, and maintaining equality between at most two other isolated choices. It applies separately to every designated singleton on the very same graph. Conversely each guessed part can be extended by exactly $I$ isolates, with any labelling. At $`n=128`$ eight positive starts and 120 isolated negative starts meet both bounds. Counting three representative negative starts without the weight would reject.

With $`O(Mk\log(M+1))`$ bits of guesses, the running time of verification including all scans and fixed setup has an effective polynomial bound. Exhausting these guesses gives a deterministic exact and inclusive upper bound

```math
 2^{O_\theta(k^q\log(k+1))}
```

at input bit length $k$, absorbing the loop over at most $`2^k`$ sizes. This is quasipolynomial in the unary horizon. A general table of arbitrary edges on that many vertices is unnecessary. We do not know a deterministic $`2^{O_\theta(k)}`$ bound from this procedure.

## A precise sufficient time bound

Define $H$ to be the following existence assertion. On a description consisting of a finite nondeterministic one-sided tape machine $P$ starting blank and a positive integer $a$, and unary $`1^m`$ with $`m\ge1`$, decide whether some branch accepts by step $`m^a-1`$, counting initial acceptance at time zero. Require one deterministic algorithm taking time $`2^{O_{P,a}(m+1)}`$, without an effective choice of the constant. Reject horizon zero.

Assume $H$. Compile the binary test above into one blank machine for $\theta$. It guesses a positive length $j$ in unary, guesses a size of exactly $j$ bits including its leading one, and runs the test. It accepts exactly on a successful certificate. Infinite guessing never accepts. Compute a polynomial bound on the work of every branch completing a length guess at $j$. Even the initial degree exceptions are bounded explicitly. Iteration over a candidate graph and over all starts and evaluation by subformula tables, and one-sided simulation by sweeps, have polynomial costs at this scale. Choose an integer $a$ large enough that the bound is strictly below $`(j+1)^a`$ for every $`j\ge1`$. Both the description and $a$ are fixed before reading any horizon.

Given $`1^U`$ for $`U\gt0`$ use $`m=\lceil\log_2(U+1)\rceil+1`$. A witness by $U$ ensures a positive $H$ query. A positive query ensures some finite witness for the same $\theta$, possibly beyond $U$. On a negative reply reject. Otherwise scan exact sizes from one through $U$ in increasing order, testing by direct finite enumeration and stopping at the first success. Such an exact scan can be arbitrarily expensive as a function of the size being tested. But if it starts, there is a least successful size $`n_*`$ for this fixed description and the scan cannot pass it. Thus the sum of the finite testing costs through $`n_*`$ is a fixed constant in the running time analysis. There is no advice or precomputed bound for $`n_*`$. If no witness exists the scan never starts. This is the [first-failure argument](../logic-path-cap/transfer.md) with a different input scale.

All integer work, query construction, reading and writing are charged. The query takes $`2^{O_\theta(m)}`$ time, polynomial in $U$ for the fixed description. Hence $H$ suffices for the requested **inclusive** inspector. The scan does not prove the same implication for exact sizes.

## Why previous padding falls short

In [the square-root construction](../logic-path-cap/bands.md) at `14d127f69bd5f817337595aed91909a56c2f8d0e` a parse with $`t\ge3`$ has at most $2t$ true starts and a hub with degree $`w\ge2^t-1`$. The new rules would require

```math
 2^t-1\le w\le k\le2t ,
```

which is impossible. Adding isolates cannot repair this. Even ignoring the vote shortage, any hub of degree $w$ would require at least $`2^{w-1}`$ vertices. A hub growing as a positive power of an original unary horizon therefore costs more than any polynomial in that horizon to present to this inspector.

[upper.py](upper.py) checked 16,352 volume and binary boundary rows, the old hub contradiction through $`t=256`$, and 255,970 weighted sign cases. On 278,528 synthetic queries a positive-answer scan corrected 1,957 overshoots, with 9,860 negative or zero cases skipping the scan. The tests model delays and arithmetic, without deciding $H$.

```sh
python3 -B programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/upper.py
```
