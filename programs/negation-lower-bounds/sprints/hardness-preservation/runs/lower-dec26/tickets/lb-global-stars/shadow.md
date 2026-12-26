# A cost for the outer disjunction

**GLOBAL · candidate.** A conjunction accepting all labellings containing a prescribed small set of edges has a large common witness pool. The issue with an unrestricted top OR is that a term may accept a sparse family without any such description. The argument below still gives a common witness for families of density down to $`(1+1/4608)^{-(z-1)}`$. This forces a power of the order in the number of terms. The exponent is fixed, so by itself this bound permits a polynomial upper bound.

## Statement

Use [the pair (39)](https://github.com/amcnamara/research-complexity/blob/93172083582ec39e036140112832a2e16ed3f341/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-adjacent/result.md#one-auxiliary-pair-at-each-scale). Write $`P_j`$ for the path on $j$ vertices. Take fixed integral $`h\ge1`$, integer $`z\ge2`$, $`M=2^{hz}`$ and $`n=6M+3z+3`$. The two graphs are

```math
\begin{aligned}
 A&=(M+z-1)P_1\sqcup(M+z+2)P_2\sqcup M P_3,\\[0pt]
 B&=M P_1\sqcup M P_2\sqcup(M+z+1)P_3 .
\end{aligned}
```

A test receives one real number at each vertex, nondecreasing under inclusion of that vertex's neighbour set. It applies any coordinatewise nondecreasing Boolean decision to this vector. Scores can depend on the test and vertex. All these computations are free. Let $S$ count distinct tests even if reused, and $T$ count terms in an OR of ANDs of the tests. There is no symmetry requirement. For an exact separator accepting all labellings of $A$ and rejecting all labellings of $B$, put $`m=\lfloor M/2\rfloor`$ and $`D=(1+1/4608)^{z-1}`$. Then

```math
T\gt D \quad\text{or}\quad S\ge \frac{3}{4D}\exp(m/80). \qquad (1)
```

Indeed, for **any** set $F$ of lower labellings of density $`\alpha\ge1/D`$, and fewer than $`3\alpha\exp(m/80)/4`$ tests, there is a single labelling of $B$ whose scores in each test dominate those of some member of **that same** $F$. The member may vary by test. To see (1), take the entire family accepted by one term of density at least $`1/T`$.

## Raising the lower family by ordinary edge additions

Keep a fixed set of $n$ positions. Starting at $`A_0=A`$, at step $r$ join an isolate to one end of a single-edge component, giving

```math
 A_r=(M+z-1-r)P_1\sqcup (M+z+2-r)P_2\sqcup (M+r)P_3
 \qquad(0\le r\le z-1).
```

Here the transition is from $`A_r`$ to $`A_{r+1}`$. A permutation $`\pi`$ assigns physical labels to positions. Let $`E_r`$ consist of the permutations for which $`\pi A_r`$ contains a member of $F$ as an edge subgraph. Thus $`E_0`$ has probability $`\alpha`$ under uniform permutations. The events are nested and each is right invariant under the automorphisms of its own template. The ratios of successive probabilities multiply to at most $`1/\alpha`$. At some $`0\le r\le z-2`$,

```math
 \Pr(E_{r+1})\le (1+\epsilon)\Pr(E_r),
 \qquad \epsilon=\alpha^{-1/(z-1)}-1\le1/4608 . \qquad (2)
```

Write $`H=\mathrm{Aut}(A_r)`$ and $`K=\mathrm{Aut}(A_{r+1})`$. For any fixed product $w$ of elements of these groups using at most $L$ factors from $K$,

```math
 \Pr(\pi w\notin E_r\mid\pi\in E_r)\le L\epsilon . \qquad (3)
```

For one factor from $K$, an exit can only land in $`E_{r+1}\setminus E_r`$. Right multiplication preserves uniform measure, so the unconditional mass of exits is at most the difference in (2). There is no exit under $H$. In a product, at each successive step the unconditioned permutation is still uniform. Take a union bound on exits before conditioning once. This avoids treating the intermediate conditioned permutations as uniform.

### Exchanging six positions for six others

Write $`ca`$ for the single edge and $b$ for the isolate used in the step in (2), with $`cb`$ added. Use another isolate $s$ as temporary storage. It is available even at the last step.

* Swapping $s$ with $b$ belongs to $H$. Swapping $a$ and $b$ belongs to $K$. Conjugating the former by the latter exchanges $s$ and $a$ with two factors from $K$.
* Conjugating by $H$ fixing $s$ gives the same cost for any endpoint of an old single. Conjugating the swap of $s$ and $b$ by a member of $K$ fixing $s$ works for any leaf of an old triple.
* For a centre of an old triple, first use the swap with $c$ costing two, then conjugate by $K$ to move $c$ there. This costs at most four.

Hence interchanging an old single endpoint $x$ and an old triple position $y$ costs at most eight by using the swaps with $s$ in the order $`x,y,x`$. Six such transpositions cost at most 48.

## One labelling for the entire conjunction

On six positions forming three singles of $`A_r`$, replace edges $`uv,ca,db`$ by $`uc,ca,vd,db`$. Letters here are local to the switch. This makes two triples. Call the new template $Y$. Complete to a template of $B$ by making the remaining $`z-1-r`$ ordinary joins on disjoint singles and isolates. The extra joins only increase all scores. For the trials below use $m$ disjoint groups of two **old** triples in $Y$. In each group choose positions in the same order as in the new triples, once for all tests.

Reversing the switch at trial $i$ yields a copy of $`A_r`$, with the new triples retained and the old group now three singles. In physical labels it is precisely $`\pi w_i A_r`$, where $`w_i`$ exchanges corresponding positions in the two six-sets. By (3), conditional on $`E_r`$, the expected number of trials for which $`\pi w_i\notin E_r`$ is at most $`48\epsilon m\le m/96`$. With probability at least $`3/4`$, **fewer** than $`m/24`$ trials fail membership. No independence of membership tests is being assumed.

For each score system separately, the [supervisor's four-label lemma](https://github.com/amcnamara/research-complexity/blob/f374eeadae46c348d9cc71cbed17e65760d3cdf1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-232217-alignment.md#four-labels) gives chance at least $`1/12`$ that the two singleton scores at $u,v$ in the reversed switch are at most the corresponding forward scores. All other star changes are inclusions. Work first **without conditioning** on $`E_r`$. Exposing trial groups successively, the same bound applies given earlier groups because each new four-set still has uniform internal order. If $Z$ counts successes,

```math
 \Pr(Z\le m/24)\le 2^{m/24}\mathbb E[2^{-Z}]
 \le 2^{m/24}(1-1/24)^m\le \exp(-m/80). \qquad (4)
```

The final bound uses $`\log 2\lt 0.7`$ with natural logarithms. A union bound over the tests and conditioning on $`E_r`$ costs at most $`S\exp(-m/80)/\alpha\lt3/4`$. Thus some one permutation has fewer than $`m/24`$ membership failures and more than $`m/24`$ successes for each test. For each test choose a successful trial still in the family. The corresponding reversed graph contains a member of $F$. Inclusion and the singleton comparison give the required inequalities all the way to the same labelled $B$. This proves (1).

## Fixed requirements and the quantifiers

Suppose instead the term is known to accept all lower labellings containing a specified edge set, with at least one such labelling. Freeze all its components touching those edges in that example. The remaining labels support **every** permutation of the remaining components inside the term. If the residual counts include at least $`z+2`$ singles, $`z-1`$ isolates and $`2q`$ triples, the same construction on those positions uses $q$ disjoint trials with no membership failures at all. Thus at least $`(1-1/12)^{-q}`$ tests in that term are necessary to reject every upper labelling. This covers any $`o(M)`$ required edges with $`q=\Omega(M)`$, even when their common lower density is much smaller than $`1/D`$. It also applies to one compatible partial labelling with a free complement of the indicated sizes.

An unrestricted term can impose global relations. The proof of (2) uses only density. A first obstruction to a direct rectangle estimate is obtained by requiring a fixed edge $e$ below and asking that its ends be leaves of different triples above, with $e$ absent. A random forward switch from a uniform lower labelling, followed by ordinary joins, puts the designated sacrificed pair at precisely $e$ with probability $`1/\binom n2`$. Yet giving each endpoint its top singleton score on the other endpoint forbids domination throughout this rectangle. One must choose the common upper labelling, as in the argument above. An inverse polynomial mass of incidences alone does not suffice for a good comparison in every rectangle.

The test count is a price in a relaxation. A large term count alone need not be a large count of distinct shared tests. Conversely, small test count would still leave the binary positive gate costs of the local scores, decision and aggregation to be proved. The argument does not raise a negation lower bound on K3 or HC.

## Checks

[Shadow.lean](Shadow.lean) verifies the finite counting statement behind (3), including the one-step injection, composition inequality and bound charging only factors preserving the larger event. All three declarations pass at trust zero in Lean 4.19 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [shadow.py](shadow.py) verifies 13 temporary swaps, all 720 six-position correspondences and all eight compatible reverse switches in a template on 14 positions. The general factorization, probability argument and circuit interpretation are hand proofs. The four-label bound is the supervisor's separate input cited above.
