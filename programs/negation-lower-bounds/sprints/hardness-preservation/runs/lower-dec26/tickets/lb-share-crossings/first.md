# The first graph contribution cannot stay at its original split

Use the [fixed K3 labels and parameters](https://github.com/amcnamara/research-complexity/blob/2c4469009bb0772185ea562d9e1609c88fa8e7eb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). Work in zeros and rejections. Thus an increasing function in this note grows with the input zero set. Write $`Q=\binom w2`$, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`r=2m(2^j-1)`$, $`j=\lfloor\log_2(Q/m)\rfloor`$. The $r$ tree bits come from two disjoint majority trees of seeds of size $m$. All logarithms below are natural unless indicated. The unused suffix is ignored. Its known binomial convolution cancels by triangular inversion.

Let $b$ be the smallest number of zeros defeating a seed and $`t=jb`$ the minimum number defeating one branch. Use $U$ for both branches failing. Write $B$ for the number of tree words with $t$ zeros on which the branches disagree and $`B_i`$ for the number including tree position $i$. We have $`1\le B\le r^t`$, with $m,j,t$ polylogarithmic in $w$. For the first HALF-CLIQUE loss let $u$ be its number of missing edges and $R$ its multiplicity. By [the extremal count (6)](https://github.com/amcnamara/research-complexity/blob/1ecfc70aa47636039f0c2403cbb6a1db28584135/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry/ends.md#two-counts-forced-by-the-global-pins),
```math
c=w-2(\lceil w/2\rceil-1),\quad a=\lceil w/2\rceil-1-c,\quad
u=a+3c,\quad R=\frac{w!}{2^a6^c a!c!}.
```
Thus $`u=w/2+O(1)`$ and $`\ln R=(w/2)(\ln w-1)+o(w)`$. Set $`J=u+t`$ and $`M=BR`$. The additional K3 rejections at total $J$ beyond the tree-only rule $U$ are precisely these $M$ words of split $`(t,u)`$.

## What the integer data require

Call a crossing a graph bit whose addition changes the answer to rejection. Index by the rejecting endpoint. For any increasing match the pins specify each crossing count by subtraction, so there are no earlier crossings. At total $J$ there are $`uM/Q`$ crossings per graph position by edge transitivity. Let $V$ be the candidate on the tree with **no** missing edges. All additional rejections at $J$ beyond $V$ are minimal in every occupied coordinate. Indeed all the graph zeros are necessary by the absence of earlier crossings. Deleting a tree zero would also give an earlier crossing if rejection survived, since the tree subset still loses the rejection test at the empty missing set.

Group these additional rejections by tree word $X$ and pair of class counts $`s_1,s_2`$ from the fixed halves of sizes $`N_1=\lfloor Q/2\rfloor`$, $`N_2=Q-N_1`$. Write $`s=s_1+s_2`$, $`W=\binom{N_1}{s_1}\binom{N_2}{s_2}`$ per group and $`D=\sum W`$ over all such groups. For $`A_h(f)`$ the tree count at weight $h$, and $`A_{h,i}(f)`$ its incidence at $i$, the following are necessary.
```math
\begin{aligned}
\sum s_l W&=N_l uM/Q\qquad (l=1,2),\\[0pt]
A_J(U)-A_J(V)&=D-M,\\[0pt]
A_{J,i}(U)-A_{J,i}(V)&=\sum_{X\ni i}W-R B_i .
\end{aligned}\qquad (1)
```
At all smaller tree weights both differences vanish. Indeed up to the first crossing the constant-in-graph contributions have generating factor $`(1+z)^Q`$ with constant coefficient one. Subtract successively in increasing weight using both tree pins. At $J$ the constant contributions from smaller tree weights cancel too, giving (1). The class equations follow by counting the additions at the endpoints. The argument needs the counts and incidences only through this diagonal.

## A forced change on the tree

Each group satisfies $`W\le uM`$ since $`s\ge1`$. For $`s\le J`$ we have
```math
W\ge\binom{N_1}s .
```
Indeed a set in the smaller class can be split at its $`s_1`$-st position, sending its last $`s_2`$ entries into the other class by an injection. Stirling's estimate gives for fixed positive $d$
```math
\ln\binom{N_1}{u-\lfloor dw/\ln w\rfloor}
=\frac w2(\ln w+1-\ln 2)-dw+o(w).
```
The binomial is increasing throughout this range. Hence **every** first additional rejection has
```math
s\le u-(1-\tfrac12\ln2-o(1))w/\ln w,\qquad
D-M\ge (2-\ln 2-o(1))M/\ln w .\qquad (2)
```
The second bound uses $`\sum sW=uM`$. In particular every prospective match has **zero** rejections at the requested split. There are no tree-only rejections there either since $`A_t(V)=A_t(U)=0`$. Proving that this split has to carry even one rejection would exclude the entire model. Equations (1) allow a large change at the tree-only endpoint instead.

## A restriction on the endpoint polynomial

Let $`P_V(q)`$ be the rejection probability of $V$ at independent tree zero probability $q$. By (1),
```math
[q^J](P_V-P_U)=-(D-M).
```
In the original disjoint tree $`|[q^h]P_U|\le(Cm)^h`$ for an absolute constant $C$. To see this, expand each majority as $`xy+xz+yz-2xyz`$ and use disjointness. Each pruned expression with $v$ seed leaves has at most $`v-1`$ internal nodes of arity two or three, and a depth-first encoding of the choices uses $`O(v)`$ bits. Its multiplier is at most $`2^v`$ in absolute value. Each seed has zero constant term and its coefficient at degree $l$ has magnitude at most $`2^l\binom ml`$ by expanding its word probabilities. Sum over compositions of $h$ among the $v$ leaves, $`v\le h`$, including the initial product of the branches. This proves the bound.

Consequently every exact match must satisfy
```math
[q^J]P_V\le -(2-\ln 2-o(1))M/\ln w .\qquad (3)
```
The coefficient is the sum of coefficients at degree $J$ in the multilinear polynomial on tree zeros. Even the number of **negative** coefficients there is at least $`\exp((w/2)\ln w-O(w))`$, since each has magnitude at most $`2^J`$ by inclusion-exclusion. This excludes any endpoint with a bound $`(w^{1-\epsilon})^J`$ on that negative mass for fixed $`\epsilon\gt0`$, including arbitrary rewiring of disjoint ternary majorities on independent polylogarithmic blocks with zero constant term. For a circuit with shared gates the polynomial expansion can be much larger than its size. Equation (3) gives no corresponding count of physical gates.

## Decision on the concentration transfer

I accept [the contributing-count secant criterion](https://github.com/amcnamara/research-complexity/blob/18d8c05fefafedb20c7ec08f7974f14c60ccd76f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-shift/secant.md#the-two-costs) for the earlier [slope condition (27)](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/curve.md). For an interior bias each contributing count gives a quadratic upper support for the squared limiting rate. Tangency at a differentiability point equates its displacement divided by the rate to the derivative. An excess of conditional rejection cost over count cost then violates the required slope. The right secant argument also handles a tied contribution at a corner. A comparison starting at zero alone can miss such a violation.

I do not use that criterion as an exclusion here. The actual first layer has conditional cost $`-\ln(R/\binom Qu)=w+o(w)`$, whereas the tested scale $`t\ln w`$ is polylogarithmic. This layer cannot be a contributing count when the overall rejection cost is of order $`t\ln w`$. The [reported concentration comparisons](https://github.com/amcnamara/research-complexity/blob/18d8c05fefafedb20c7ec08f7974f14c60ccd76f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-shift/result.md) gave no strict violation on other counts. Thus the earlier expectation that these estimates leave one quarter unresolved stands. The present test uses exact integers at the far end instead.
