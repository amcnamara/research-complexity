# One order per star suffices for simultaneous replacement

Write $`n=\binom v2`$, $`h=\lceil v/2\rceil`$ and $`u=v-h`$. A graph has all $n$ labelled edge bits. A test $D$ has one increasing real value $`f_{D,a}(N_a)`$ per vertex $a$, where $`N_a`$ is its full set of neighbors. The answer is any coordinatewise increasing Boolean function of those $v$ values. Increasing always allows ties. Finite ordered ranges embed in the reals. No consistency of the local functions at different vertices or across tests is required. An edge occurs at both endpoints.

Fix a pool of $`N\ge1`$ tests and an allowance of $`b\ge1`$ simultaneous tests. For all sufficiently large $v$ assume

```math
\ln(Nv^3)\le \frac{h}{32768b}.
\qquad (1)
```

This includes every polynomial pool at fixed $b$, even $`N\le\exp(c v/b)`$ for a sufficiently small absolute $c$ when $`b=o(v/\log v)`$. We prove a common graph construction before any of the simultaneous tests have been chosen.

## The replacement lemma

Set

```math
m=8192b,\quad d=\left\lceil\frac{h}{256b}\right\rceil,\quad
s_0=\lfloor u/4\rfloor,\quad
J=\left\lfloor\frac{\lfloor u/2\rfloor-s_0}{m}\right\rfloor,\quad
s_r=s_0+rm\quad (0\le r\le J).
```

By (1), $`h/b\to\infty`$ and $`J=\Theta(v/b)`$. There is a core $C$ of $h$ vertices and a permutation of the $u$ outsiders for each $`a\in C`$. Make $C$ complete, make the outsiders independent and join $a$ to the first $`s_r`$ outsiders in its own permutation when it is at level $r$. Levels may differ across vertices.

1. Even at the maximum level on every vertex, $C$ is the unique $h$-clique.
2. For every $`r\lt J`$ and every test $D$, fewer than $`2hd`$ **ordered** pairs of distinct vertices $`a,e\in C`$ have

```math
f_{D,a}(S_{a,r+1}\setminus\{e\})\lt f_{D,a}(S_{a,r}),\qquad
S_{a,r}=(C\setminus\{a\})\cup\{\text{first }s_r\text{ outsiders at }a\}.
\qquad (2)
```

Thus the local value at $a$ usually survives deleting the edge to $e$ and advancing $a$ by one level. The entire batch is fixed. In particular there is no freedom to select a different batch for each comparison. Only the two endpoints can lose a neighbor, and the row of a core vertex is unaffected by advancing any other core vertex.

## Read the batch backwards

Choose $C$ uniformly. Given $C$, choose the permutations independently and uniformly. For a fixed outsider to join an $h$-clique it must be adjacent to at least $`h-1`$ core vertices. At the top level the edges to it are conditionally independent, each present with probability at most one half. The chance of any competing clique is at most $`u(h+1)2^{-h}`$.

Fix a center $`a\in C`$, test $D$ and transition $`r\to r+1`$. Write $`S=S_{a,r+1}`$, $`s=s_{r+1}`$ and $`Z=S\setminus S_{a,r}`$. Order **all** neighbors $`x\in S`$ by increasing

```math
f_{D,a}(S\setminus\{x\}),
```

breaking ties by label. This order is determined by the final row alone. Write $X$ for the number of places strictly before the first member of $Z$. For each $`z\in Z`$ monotonicity gives

```math
f_{D,a}(S_{a,r})\le f_{D,a}(S\setminus\{z\}).
```

Every loss in (2) therefore lies strictly before every member of $Z$, so this row has at most $X$ such losses. This compares deletion values at a single **enlarged** set. It uses neither additivity of the local value nor agreement on the individually true terms of that value.

## Two separate conditionings

**First, expose only one final row.** Given $`a\in C`$ and its final set $S$, the $s$ outsiders form a uniform $s$-subset of $S$. Indeed every candidate $`C\setminus\{a\}\subseteq S`$ of size $`h-1`$ had the same prior probability and gives the same probability $`1/\binom us`$ to this row. No other rows have been exposed in this calculation. The outsider fraction $`s/(h-1+s)`$ is at least $`1/8`$ for large $v$.

Consider a prefix of length $`k=jd\le |S|`$ for any positive integer $j$. Let $Y$ count its core members. For any $`\ell`$ specified places, the chance all are core is at most $`(7/8)^\ell`$ by sampling without replacement. Expanding $`2^Y`$ as a product of one plus the core indicators yields $`\mathbb E[2^Y]\le(15/8)^k`$. The probability of fewer than $`k/16`$ outsiders is at most

```math
(15/8)^k 2^{-15k/16}
\le \exp(-k/64),
```

using $`\ln(15/16)\le-1/16`$ and $`\ln 2\le3/4`$. This is an elementary special case of the [sampling comparison of Hoeffding, as restated in Bardenet and Maillard, Lemma 1.1](https://arxiv.org/pdf/1309.4029#page=2). By a union bound over tests, centers, transitions and prefix sizes, the chance **any** required prefix is deficient is at most

```math
Nv^3\exp(-d/64)\le\exp(-h/(32768b)).
\qquad (3)
```

**Second, work at just one transition.** Fix $D,r$. Condition on $C$ and *all* the sets $`S_{a,r+1}`$ for this one transition. Use realizations where this test's prefixes at this transition satisfy the counts above. Given these data the last batches $`Z_a`$ are independent across $`a\in C`$, each a uniform $m$-subset of its $s$ outsiders. The prefix counts in question are already determined. We have imposed no constraints at any other transition, or on the top graph.

For $`X_a`$ defined as above, put $`T_a=\lfloor X_a/d\rfloor`$. The event $`T_a\ge j`$ requires the last batch to miss all outsiders among the first $`jd`$ places. For $`j\ge1`$ with that prefix available, the conditional probability is at most

```math
\left(1-\frac{jd}{16s}\right)^m
\le\exp\left(-\frac{mjd}{8h}\right)\le\exp(-4j),
```

since $`s\le h/2`$. Longer prefixes give probability zero. The conditional moment $`\mathbb E[\exp(2T_a)]`$ is at most $`\sum_{j\ge0}\exp(-2j)\lt2`$. Independence and Markov's inequality bound the probability that $`\sum_{a\in C}T_a\ge h`$ by $`(2/\mathrm e^2)^h`$. Off this event,

```math
\sum_{a\in C}X_a\lt d\sum_{a\in C}(1+T_a)\lt2hd.
```

For this $D,r$ the probability of having good prefixes there **and** failing the loss bound is at most the same conditional bound after averaging. Sum over $`NJ`$ choices, then add (3) and the competing-clique probability. The total tends to zero by (1). This proves the lemma. Independence between transitions would be false and is never used.

## Choosing endpoints online

Put $`t=\lfloor h/8\rfloor`$. Whenever at least $`2t+2`$ core vertices are offered at one level $`r\lt J`$, choose any set of at most $b$ tests. The available undirected edges number at least $`\binom{2t+2}2\gt2t^2`$. Excluding the edges with a loss in **either** direction for one or more of these tests costs at most

```math
2bhd\le h^2/64\lt2t^2,
\qquad (4)
```

as $`d\le h/(128b)`$ and $`t\ge h/9`$ eventually. Choose a remaining edge. Deleting it and advancing its two endpoints preserves every selected test that was true. Advancing further rows can only help. The choice may depend on the whole current graph, including every other level. The lemma covers even an adversarial set of offered vertices, so no independence after previous choices is needed.
