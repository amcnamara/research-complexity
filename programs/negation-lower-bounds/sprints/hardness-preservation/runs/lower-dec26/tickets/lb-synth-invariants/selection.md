# Selecting a stable rank by testing short lists

This comparison addresses **choice** in [NATIVE's (31)](https://github.com/amcnamara/research-complexity/blob/893853d0de62dc2b4362f1def547c0143717b939/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md). It requires neither invariant cuts nor symmetric wiring. It uses a list of **directed game-equivalent pairs**, unrelated to a list of alternating forward components. The adversary can mix different game classes and weights. A single adverse cut or rank gives no lower bound against this selection test.

Keep the [common ranks](https://github.com/amcnamara/research-complexity/blob/893853d0de62dc2b4362f1def547c0143717b939/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md) with $L$ available values starting at zero, polynomial in $N$. Let $`\mathcal R_s`$ be the ranks at one price $s$ for each positive binary cut and each separate positive projected level test. There is no joint size bound over projections. Use integer $`s\ge0`$. Let $`\mathcal E`$ contain the ordered pairs of labelled graphs equivalent for $`k=\lfloor V/16384000\rfloor`$ pebble pairs. It includes both orders and the diagonal. Define
```math
D_0=2(N+s+2)^2,\qquad
M=\left\lceil64L^2(1+L(s+1)\ln D_0)\right\rceil .
```

**Test.** Fix a nonnegative integer $b$. For every list of $M$ pairs from $`\mathcal E`$ with repetitions, ask for **one** $`r\in\mathcal R_s`$ depending on the list with
```math
\frac1M\sum_{i=1}^M \big(r(X_i)-r(Y_i)\big)\le b. \qquad (13)
```
These are signed, labelled differences. One can equally test orbit means on each list.

* If one rank at price $s$ has absolute orbit-mean difference at most $b$ on every pair, (13) holds. For each list take a common relabelling of that rank with score no larger than its expectation. The rank class is closed under relabelling, since each allowed projection stays allowed, and its associated test can be rewired back.
* If (13) holds, **one rank** with the same $L$ available values and price polynomial in $`N,L,s`$ has
```math
|r_*(X)-r_*(Y)|\le b+1\quad\text{on every labelled pair in }\mathcal E. \qquad (14)
```
The rank in (14) can simultaneously have **range at most one on each relabelling orbit**. The orbit-mean version of the list test implies (13) by the same relabelling argument. Conversely (14) gives the orbit-list version with the indicated additive and price losses.

Thus (13) at some polynomial price and $`L=O(N/\log N)`$, $`b=O(V^{1-\delta})`$ for some $`0\lt\delta\le1`$, is equivalent to the stable-rank assertion in (31). One even gets a pointwise labelled bound after redesign. Failure at a specified polynomial price can be tested against lists of a **specified polynomial length depending on that price**. Allowing the responding price to grow arbitrarily with the list length would change the test.

## Why rounding preserves the projected tests

Take any $h$ ranks $`r_j\in\mathcal R_s`$. Repetitions and different relabellings are allowed. Write
```math
U(x)=\sum_{j=1}^h r_j(x),\qquad r_*(x)=\lfloor U(x)/h\rfloor .
```
Its cuts are ordinary positive counts on the $`h(L-1)`$ input cuts. Fix an arbitrary permitted $`\pi`$ and denote the true answer on its image by $F$. For each $j$ and $`1\le t\le L`$, [formula (25)](https://github.com/amcnamara/research-complexity/blob/893853d0de62dc2b4362f1def547c0143717b939/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#ranks-exclude-lists-at-the-same-length) gives
```math
[r_j+F\ge t]=[r_j\ge t]\lor\left([r_j\ge t-1]\land C_{j,\pi,t-1}\right)
```
on the entire image. The test on the right needs to be correct only at $`r_j=t-1`$. Counting all $`hL`$ such bits gives $`U+hF`$ on that same image. At $`r_*=a`$ the positive threshold at $`(a+1)h`$ returns exactly $F$. The increment is a whole rounding interval, including the case of equality at its left endpoint. Thus one common rank works with a separate circuit per projection and level.

A bound per cut or test is $`hL(3s+2)+2(hL)^2`$ by binary prefix counts. The test circuits for this projection use no information about another projection. [Rounding.lean](Rounding.lean) checks the numerical threshold identity with the true bit, its use after division and the integer loss bound. No exact orbit average or exact division gate is assumed.

## Pay for both finite approximations

Any rank is determined by its cut truth tables. A circuit of $s$ gates, padding with unused gates if needed, has at most $`D_0^{s+1}`$ descriptions by gate types, ordered inputs and choice of output. Thus
```math
|\mathcal R_s|\le D_0^{L(s+1)}.
```
The unbounded number of separately specified projection tests does not enter this count. If the class is empty, (13) fails even on a constant list.

Take any law on $`\mathcal E`$. Draw $M$ pairs independently. For each rank the score lies in $`[-L,L]`$. By one-sided Hoeffding and a union bound, the probability that **any** rank's empirical mean is more than $`1/4`$ below its true mean is at most
```math
D_0^{L(s+1)}\exp(-M/(32L^2))\lt1 .
```
Use a good draw and the response guaranteed by (13). For every law there is a rank of expected score at most $`b+1/4`$. Finite minimax gives a single mixture of ranks with expected score at most $`b+1/4`$ against **every** ordered pair.

Mix in a uniform relabelling of each chosen rank. The bound persists since $`\mathcal E`$ is closed under simultaneous relabelling. For a pair in the same orbit the expected score is now zero. Sample $`h=\lceil64L^2(1+N)\rceil`$ ranks from this mixture independently. The upper-tail probability of any empirical score exceeding its expectation by more than $`1/4`$ is bounded by
```math
4^N\exp(-h/(32L^2))\lt1 .
```
Fix a good draw. Now $`U(X)-U(Y)\le h(b+1/2)\le h(b+1)`$ on every ordered pair. Dividing and rounding down costs at most the integer bound $`b+1`$. Both orders are present, proving (14). Within each orbit the empirical drop before rounding is at most $`1/4`$, giving the simultaneous one-step range. Starting from any one valid rank and applying just this sampling of relabellings also gives the one-step range and changes each orbit mean by at most $`5/4`$ if the draw approximates every individual input mean within $`1/4`$. For this variant take both tails on the $`2^N`$ inputs, still covered by the same bound on $h$. In particular, for a fixed $`\delta\gt1`$ in an original existence assertion one may use $`\delta=1`$ here, since the target asks for some power saving.

The two concentration bounds are the usual [Hoeffding inequality for bounded independent summands](https://doi.org/10.1080/01621459.1963.10500830). This is an application of finite minimax followed by a positive implementation, as in [the earlier game calculation](https://github.com/amcnamara/research-complexity/blob/d68c9ac7a5ce0ba8d709dccd7eebb2311368992a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-redesign/games.md). Here the mixing objects are valid ranks with projection-dependent tests. The first approximation counts just their common cuts.

## How an adverse list must spread

There is a direct check against using a single-layer example as a hard law for **all** ranks. Assume a starting rank of price $p$ with $`L_0`$ levels. Choose $d$ disjoint intervals of native weights containing $T$ integer weights altogether. Give each such weight a private single level, and use separate ordered copies of the starting rank on each remaining interval. This costs at most
```math
T+(d+1)L_0 \qquad (15)
```
levels. On a remaining interval, a cut is an old cut AND the weight lower guard, OR the strict upper escape. At a private weight use a weight cut. The [single-layer substitution](layer.md#substitution-into-any-valid-rank) supplies all projected tests at polynomial price, with the same positive circuit on the projection for a given private weight. The choices of intervals are nonuniform. No price grows with the length of an adverse list.

Equivalent graphs have equal weight for $`k\ge2`$. Hence the signed mean for this responding rank is at most $`(L_0-1)`$ times the fraction of the list outside the chosen weights. At capacities covering (15) and prices covering the construction, a list defeating every response at $b$ must therefore leave mass strictly greater than $`b/(L_0-1)`$ outside **every** such union, if $`L_0\gt1`$. A one-level starting rank already answers all lists. Using (15) with a smaller starting capacity carries the same [asymptotic scaling premise](layer.md#substitution-into-any-valid-rank) as before.

This explains how a single projected layer can have the maximum jump for a valid rank and yet be easy to flatten for another. It leaves open the simultaneous response to the signed lists in (13).
