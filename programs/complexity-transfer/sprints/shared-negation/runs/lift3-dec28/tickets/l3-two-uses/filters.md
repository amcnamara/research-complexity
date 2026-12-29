# A cheap observation with expensive bounded-read implementations

This control prices the extra information that can defeat **one fixed placement**. It also tests whether arbitrary removal of redundant gates can bring a positive-sound check into the bounded-read class.

Fix $r$ constant, for example $r=2$. Use [the partitions](pieces.md#choosing-the-partitions-in-advance) and [one placement](placement.md), with $n$ parity positions and $N=Tn/d$ information bits. Fix the actual routes. Take one slope pattern for every singleton parity position and one for every pair belonging to a common block, from the negative certificate of the placement. Duplicate tests can be dropped. For a pattern, visit the rows incident with its nonzero slopes. Ask whether one enabled tuple can be chosen per visited row so their local slope sums have even total. AND these tests to form $F$.

Every positive in the full closure passes, since both ends of every selected edge contribute the same bit on a coherent choice. This check rejects every contradiction used in [the splice](pieces.md#a-collision-gives-one-forbidden-mask) on that placement. Its wires can all be positive.

## Exact cost of access up to constants

For each visited row use the OR of the enabled ports with local sum zero and the corresponding OR for one. Maintain two flags for the possible total parities along the visited rows. Each next flag is the OR of the two compatible predecessor and row conjunctions. Start with total zero and require final zero. This costs a bounded number of binary gates per visit. In any proof the test uses just one port per visited row. The two possible predecessor choices are alternatives. No NOTs, table or span oracles are used.

Each parity position occurs in at most $1+T(d-1)$ tests. A row on an output tree or its incoming wire is visited only when that position is selected. A row on an information tree or its stem is visited only if one of its $d$ destinations is selected. Subdivision paths have the same bounds and disjoint interiors. Thus each raw port has at most

```math
 R=d(1+T(d-1))
```

occurrences in any accepting proof. Even formal expansion by products at AND and alternatives at OR satisfies this bound, taking absent initial branches out. All tests together cost $`O_r(P)`$ including the conjunction. The construction allows unrestricted fan-out.

**A smaller view of the same observation.** Fix the exterior and internal rows to the menus of the placement, and keep both possible raw port bits at each terminal as independent variables, setting all others there to zero. Each visited nonterminal now contributes just zero to its test and is nonempty. On the $D=2(n+N)$ live variables, each test simply checks whether its selected parity terminals and odd-multiplicity information terminals can contribute an even sum. It visits at most $2+2T$ terminals. It suffices to apply the same recurrence on those terminals. This restricted predicate has $`O_r(D)`$ gates with the same read bound. It is a total monotone Boolean function, including when a terminal is empty or doubled.

## What elimination cannot accomplish

Any positive AND/OR implementation of either predicate with a proof reading each input at most $r$ times on each minimal true set has size $`2^{\Omega_r(n)}`$. In fact preserving just the indicated coherent and contradictory answers suffices.

Use the coherent singleton tests, then the same pattern count and block flips as in [the proof](pieces.md). Every parity position must be read by the single-position tests. A tag collision forces acceptance with two incompatible output pins. Their pair belongs to one block, so its particular parity test rejects. No exterior padding to a second weight is necessary because this observation is tested as a total function. There is no surplus cap. With $s$ physical gates, $I=P$ or $I=D$ input bits as applicable and $`k=\lfloor m/2\rfloor`$, we therefore have

```math
 \frac{2^m}{m+1}\le\binom mk\le T B\big(B(s+I+2)\big)^{B-1}.
```

Here $`m=\Theta_r(n)`$, $T,B$ are fixed and both choices of $I$ are polynomial in $n$. This gives the stated lower bound, exponential in $D$ for the restricted function. The proof works for any resynthesis preserving the tested answers. In particular one cannot always recover even semantic read two by deleting redundant tests in a linear-size positive observation. This is an existence statement with nonuniform partitions for every sufficiently large admissible order.

## Why this does not decide the full promise

After the routes are known, some large prescribed slope supports of $F$ lie **entirely** on them. The guarantee about making a whole group full outside the routes no longer applies to that placement. If the list of these checks is fixed **before** routing, the placement lemma supplies another common test on which all of them pass. Even directly, choose a host edge with both endpoints outside the old routes. Such an edge exists since the subdivision occupies $o(v)$ rows and the graph is regular. Take zero on the old test, pin the two exterior ends to opposite values on this edge alone and pad on other exterior rows to any central weight. Every test of $F$ passes, yet slope one on this edge certifies a negative. The check can be discarded by a redesign asked only to separate the full promise using other gates.

## Dualizing the observation

There is a large asymmetry even at fixed gate basis. Write $A$ for the terminal restriction and $`A^*(z)=\neg A(\neg z)`$ for its Boolean dual. The dual ORs the duals of the individual tests. For a test on rows $J$, each with two ports $`z_{i,0},z_{i,1}`$, its dual accepts exactly when

```math
 \bigvee_{i\in J}(z_{i,0}\land z_{i,1})
 \quad\lor\quad
 \bigvee_{\substack{b\in\{0,1\}^J\\[0pt]\bigoplus_i b_i=1}}
       \ \bigwedge_{i\in J} z_{i,1-b_i}.
```

Indeed a full row of $z$ leaves the complemented menu empty. Otherwise every complemented menu is nonempty. If any offers both values one can attain even total. Failure then requires that all are singletons of odd total, exactly the second alternative in this case. Compute the odd alternative by the same two-flag recurrence, with port $`1-b_i`$ used for choice $`b_i`$. Each OR chooses one alternative and each product uses any given input at most once. Thus $`A^*`$ has linear syntactically read-once size for fixed $r$. The same construction for $F$ uses all sixteen ports for the first alternative and all ports of the opposite local parity for each factor in the second.

**One sequence works for every fixed read bound.** For this terminal comparison alone let $I$ be any sufficiently large target number of inputs. Take $`r=\lfloor\log_2 I\rfloor`$ with the general parameters of [the pattern count](pieces.md#statement). Choose the largest multiple $n$ of $8d$ with $`D=2(1+T/d)n\le I`$. Ignore the remaining variables. Here $`n=\Theta(I/r^2)`$, $`R=O(r^5\log^3(2r))`$ and $`m=\Theta(n/d)`$. The combinatorial argument only needs $n$ this large. It can also be read as a restriction at host order $`v=n^4`$ with $`\alpha=1/4`$.

Both positive circuits above cost $O(RI)$ by counting row visits, with the dual still syntactically read once. The same middle binomial estimate gives

```math
 \log_2(s+I+2)
 \ge \frac{m-\log_2(m+1)-\log_2(TB)}{B-1}-\log_2 B
 =\Omega\!\left(\frac{I}{r^5\log(2r)}\right)
```

for a semantically read-$`r`$ implementation of the original observation. Thus even on this one sequence the dual has polynomial read-once size while the original exceeds every polynomial for every fixed read bound. Partitions are supplied nonuniformly by existence. One may define them as the first successful tuple in lexicographic order without claiming an efficient search.

## Comparison to the degree questions

Use the terminology of [Jukna, Definition 2](https://arxiv.org/pdf/2207.08701#page=8). Products in the formal expansion are exactly the proof occurrences, choosing one summand at OR and both factors at AND. At a minimal true input, any surviving monomial must use every enabled variable since its support alone implies truth. Conversely such a monomial gives a proof. Constant branches can be simplified first. This identifies the semantic condition. [Lemma 8](https://arxiv.org/pdf/2207.08701#page=24) gives the earlier separation from one to two uses with row and column tests.

In the terms of that preprint the argument gives a direct counting example for [Problem 1](https://arxiv.org/pdf/2207.08701#page=25) and a superpolynomial dual gap for [Problem 3](https://arxiv.org/pdf/2207.08701#page=27), including two uses. For [Problem 2](https://arxiv.org/pdf/2207.08701#page=27), write $`B_j`$ for minimum semantic read-$`j`$ size. At fixed $r$ the ratio $`B_r(A)/B_R(A)`$ is exponential in $D$. Telescoping over the finitely many adjacent ratios shows that for some fixed $`r\le j\lt R`$ the ratio $`B_j(A)/B_{j+1}(A)`$ is exponential along an infinite subsequence. This holds with arbitrarily large starting $r$. It does not identify a gap at any **prescribed** adjacent pair of higher degrees. These are candidate implications. Priority and independent review are open.
