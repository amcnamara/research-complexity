# Arbitrary exact sums on labelled components

**GLOBAL · candidate.** On [the prescribed pair (39) and score model](shadow.md#statement), take weights $`w(C)`$ in **any abelian group**, on individual labelled components $C$. Write $`W(X)=\sum_C w(C)`$. A fibre is the set of all lower labellings with $`W(X)=v`$. This includes exact real totals, modular totals and arbitrarily many simultaneous equalities. No alphabet, dimension or group size bound is needed.

For fixed $h$, all sufficiently large orders, and at most $`\exp(n^{1/4})`$ distinct tests, the following holds. If a fibre has probability at least $`n^{-\lambda k/2}`$ under a uniform lower labelling, where

```math
 k=\lfloor(z-1)/144\rfloor,\qquad \lambda=10^{-12}, \qquad (11)
```

then **one** upper labelling dominates a member of this fibre for each test. Different members of the same fibre may be used. Consequently covering the lower orbit by fibres each wholly accepted by some term of a separator requires more than $`n^{\lambda k/2}=n^{\Omega_h(\log n)}`$ fibres. The groups and weights may vary even between fibres. In particular, polynomially many terms cannot work if each term covers its part by polynomially many such fibres. There is no assumption on the computations inside a test beyond the score model.

This removes the projection condition in [the earlier count argument](signatures.md) at a smaller test budget. The new proof uses representations of short sums. The final section explains a concrete obstacle to applying this conclusion to all terms.

## Promotion increments

Use $b$ and $g$ from [equation (6)](signatures.md#the-general-form). Thus $`b(x,y)`$ is the cost in the group of creating an edge from two isolates and $`g(u,c,a)`$ is the cost of changing an isolate $u$ and an edge $ca$ into the path $uca$. All labels in an ordered triple are distinct. Reversing the triple preserves its weight, giving

```math
 b(x,y)-b(x,t)=g(y,x,t)-g(t,x,y). \qquad (12)
```

Write $`\nu`$ for the law of $g$ on a uniform ordered triple. All the distributions used have finite support, even for an infinite group. The proof uses

```math
 N=\lfloor n^{1/8}\rfloor,\quad J=\lfloor n^{1/4}\rfloor,\quad
 \delta=1/1000,\quad \xi=1/10000 .
```

The letter $N$ here counts positions for triples. Fix the fibre in (11). Asymptotics are uniform in the weights and tests.

## Concentration in a random list

Let $`V_1,\ldots,V_N`$ be independent draws from $`\nu`$, and take a uniform independent $j$-subset $I$ of indices, for either $`j=k`$ or $`j=k+1`$. Denote its sum by $`V(I)`$. With probability $`1-o(1)`$ the class of sets giving the same sum satisfies

```math
 \left|\left\{I': |I'|=j,\ V(I')=V(I)\right\}\right|
 \ge n^{-\lambda k}\binom Nj. \qquad (13)
```

To prove it, form $J$ independent lists by sampling ordered triples independently. A slot can hold either the indicated path or its shortened form consisting of the first label isolated and the other two joined. In each list independently fill a uniform $j$-subset as paths, leaving all other slots shortened. This fits inside a lower template since $`JN=o(n)`$. Condition the sampled labels to be distinct across slots. This costs a factor at most two in probabilities since $`(3JN)^2/n=o(1)`$. Fill the remaining lower components on the unused labels uniformly, independently of the choices of subsets. The resulting labelled graph is uniform by permutation invariance. Given the triples and this remaining graph, the total equals a constant plus the sum of the $J$ independent subset sums.

For a list let $L$ be its conditional fraction of subsets violating (13). For each list index, expose all choices outside that list. The probability that the unexposed list violates (13) and supplies the required value is at most $`n^{-\lambda k}`$. Sum this bound over indices. With $`\alpha`$ the fibre probability, this gives

```math
 \alpha\le 2(1-\mathbb E L)^J + J n^{-\lambda k}.
```

The factor two removes the conditioning on label collisions for the probability of no violation, where the unconditioned lists are independent. By (11), $`\mathbb E L=O((1+k\log n)/J)=o(1)`$. This proves (13). No estimate of the total number of possible values was necessary.

## Correcting a sum by one increment

A pool has $`N-1`$ independent ordered triples. The first $k$ slots are initially shortened. The others are paths. Promote the first $k$ slots so that all are paths. Call the sum of those $k$ increments $s$. A choice of any slots to shorten now subtracts the sum on those slots, including the option of undoing promotions.

For a specified group element $x$ consider two requests, each on its own pool.

| Request | Number to shorten | Sum to subtract |
|---|---|---|
| Plus | $`k+1`$ | $`s+x`$ |
| Minus | $`k-1`$ | $`s-x`$ |

For each sign, except on a set of $x$ of $`\nu`$-mass less than $`\delta`$, the chance a random pool can meet that request is at least $`n^{-\xi}`$.

**Plus.** Introduce an extra slot of value $x$ drawn independently from $`\nu`$, then randomly permute all $N$ slots. The first $k$ original slots together with the extra one form a uniform $`(k+1)`$-subset. Given it and the list, the extra index is uniform inside the subset. When (13) holds, the intersection of the class of equal sums has size at most $`16\lambda k`$. Indeed if $d$ indices are required the class fraction is at most $`(j/N)^d\le n^{-d/16}`$ for large $n$. Except with probability at most $`16\lambda+o(1)`$, there is thus a representation omitting the extra slot. This is a plus correction. Its average failure probability is less than $`\delta(1-n^{-\xi})`$ for large $n$, proving the assertion.

**Minus.** Suppose the exceptional set $H$ of values with success probability below $`n^{-\xi}`$ has mass at least $`\delta`$. Again add one independent slot and uniformly permute. The first $k$ original slots are a uniform set $I$, with the extra index uniform **outside** it given the list and $I$. Mark all indices with value in $H$. With probability $`1-o(1)`$, the set $I$ has at least $`\delta k/2`$ marks by the binomial bound, since $`k\to\infty`$. Hence with probability $`1-o(1)`$ the class of $I$ satisfies (13) and at least half its members have that many marks. For the latter conclusion, condition on the list and the sum, under which the selected set is uniform in its class, and apply Markov's inequality to the fraction of exceptions.

For every such class the union of its sets contains at least $`Nn^{-\xi/2}`$ marked indices. Otherwise, the fraction of **all** $k$-sets using at least $`\delta k/2`$ of the marks in that union would be at most

```math
 2^k(n^{-\xi/2})^{\delta k/2}
 \lt \tfrac12 n^{-\lambda k}.
```

This follows by sampling without replacement and choosing the marked draws. It contradicts (13) and the fraction of marked members. Excluding $I$ loses at most $k$ indices. Thus with probability at least $`n^{-\xi/2}/3`$ for large $n$, the extra index is marked and some member of the class contains it. Removing it from that representation realizes the minus request. Yet the chance of a successful request with $`x\in H`$ is at most $`n^{-\xi}`$ by independence before permuting. This contradiction proves the assertion.

In both arguments a representation may use any of the original pool slots. Requiring it to avoid the first $k$ would waste a resource. The upper labelling will have a path on every slot.

## All orders on the four labels

Use three lower singles $`u_0v_0,c_0a_0,d_0e_0`$ for the switch creating the two paths $`u_0c_0a_0,v_0d_0e_0`$. In addition use 144 independent pools, six for each permutation of four positions. Promote the $k$ shortened slots of each pool. Make the remaining $`z-1-144k`$ ordinary promotions elsewhere. This yields a copy of $B$.

A trial consists of two original triples on six further positions, with labels in the order $`uca,vde`$. For each trial draw a **separate uniform ordering** of the four labels in the positions $`u,v,c,d`$ keeping $a,e$ fixed. Index the 24 assignments by permutations of this separate order. The actual positions of the four labels in the graph remain uniformly ordered given this indexing, their set and the other two labels. For each indexed order ask its six pools to make the following total adjustment to their sums $s$, each pool receiving just one signed increment.

```math
\begin{aligned}
 b(u,v)-b(u_0,v_0)-g(u,c,a)-g(v,d,e)
  ={}&g(u,v,u_0)-g(u_0,v,u)\\[0pt]
     &+g(v,u_0,v_0)-g(v_0,u_0,v)\\[0pt]
     &-g(u,c,a)-g(v,d,e).
\end{aligned}\qquad (14)
```

The identity is (12) twice. The triples in these group expressions only specify **values**. They need not be physically present. All corrections use physical slots within the six pools. There are two plus and four minus requests.

Draw the initial three singles uniformly on six distinct labels and the trial uniformly on six more distinct labels. Independently draw the pools, initially ignoring label collisions with other slots. Each requested value separately has law $`\nu`$ by permutation symmetry of the labels. By a union bound, with probability at least $`1-144\delta`$ all values satisfy the probability bounds for their signs. Conditional on these labels, the pool draws are independent. Thus the probability of meeting the requests for **all** orders is at least

```math
 (1-144\delta)n^{-144\xi}. \qquad (15)
```

For fixed initial singles and pools let $q$ be the probability over a trial and its separate indexing order of working in all 24 assignments, where disjointness here means avoiding the six initial labels, with no condition on the pool labels yet. The mean of $q$ is at least (15). As $`0\le q\le1`$, the chance that $`q\ge n^{-1/40}`$ is itself at least $`n^{-1/40}`$ for large $n$. We used $`144\xi\lt1/40`$.

## Obtaining these supplies inside the specified fibre

Before conditioning on the fibre, sample $J$ independent copies of the initial singles and pools in their **lower** form. Also reserve $`\lfloor n^{1/3}\rfloor`$ disjoint pairs of triple positions as trials, independently sampling each six-tuple uniformly without internal repetition and giving it its own independent indexing order. At this stage distinct groups may reuse labels. The total number of sampled positions is $`O(n^{3/8})`$, so the chance of any such repetition is $`o(1)`$. We first get a much smaller bound on the probability of failure, then condition on no repetition at cost at most two.

With failure probability at most $`\exp(-J n^{-1/40})`$ some copy has $`q\ge n^{-1/40}`$. Fix the first such copy without looking at the trials. Each trial avoids its six initial labels with probability at least one half. Conditional on this avoidance its chance of working in all orders is $q$. This event leaves the four designated labels in uniform internal order given their set and the other two labels. Consequently by the [supervisor's four-label lemma](https://github.com/amcnamara/research-complexity/blob/f374eeadae46c348d9cc71cbed17e65760d3cdf1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-232217-alignment.md#four-labels), each test has chance at least $`q/24`$ per trial of getting both the corrections and its two singleton comparisons. The probability of any test lacking a successful trial is at most

```math
 \exp(n^{1/4})\exp\left(-\lfloor n^{1/3}\rfloor n^{-1/40}/24\right).
```

Both failure bounds, even doubled, sum to less than $`n^{-\lambda k/2}`$ for large $n$. Condition on no repeated labels and fill unused components uniformly. This gives a uniform lower labelling, since the template positions are fixed independently of all labels. All candidate copies other than the selected one are left untouched. There are enough unused positions for the remaining ordinary promotions. The bounds show some lower labelling **inside the fibre** supplies everything.

## Returning to that same fibre

Form the one upper labelling as above. For each test, use a successful trial in its **actual** order. Reverse the switch there, making $`uv,ca,de`$. Shorten the two paths on the initial singles, retaining $`c_0a_0,d_0e_0`$ and leaving $`u_0,v_0`$ isolated. Undo the extra ordinary promotions and all promotions in the unused pools of the selected copy. In the six pools for the actual order perform the certified shortenings. They number $`2(k+1)+4(k-1)=6k-2`$. Including the two initial shortenings there are precisely $`z-1`$ shortenings and one reverse switch. Thus the new graph has the lower counts.

Compared with the starting member of the fibre the changes outside the pools total

```math
 -b(u_0,v_0)+b(u,v)-g(u,c,a)-g(v,d,e).
```

Inside the six pools the change is the negative of (14), by subtracting the requested totals after adding the original sums. Thus the weight is unchanged. All edges of this lower graph other than $uv$ are in the chosen upper graph, and the two affected singleton scores compare correctly. This proves (11) with a common upper graph and test-dependent lower witnesses.

## Why one cannot take a fibre for granted

In fact the lower orbit admits a partition into two sets, each of density at least $`1/3`$, neither containing **any** whole additive fibre of size at least $`n^6`$, even allowing a group chosen after the partition. Size here counts distinct labelled graphs. Moreover, each part on the lower orbit can be specified by a single allowed test.

To count possible fibres, encode a labelled lower graph by its component incidence vector and a final 1. The dimension $`p=O(n^3)`$ includes every possible labelled component. A fibre consists of exactly the graph vectors in the kernel of a homomorphism from $`\mathbb Z^p`$ to the chosen group, using $`-v`$ on the final coordinate. It is therefore also exactly the set of graph vectors in the integer span of its own members.

Such a span is generated by $`O(p\log(p+1))`$ members. First take a rational basis from the members. At rank $r$ project onto $r$ coordinates with nonsingular basis minor. This is injective on the rational span. The initial lattice in these coordinates has index the absolute determinant, at most $`r!`$ by expansion. Each time a member outside the current lattice is added, this positive index drops by a factor of at least two. The empty case is immediate.

There are at most $`n!`$ graph vectors, so there are at most $`\exp(O(n^4\log^2 n))`$ fibres. Independently colour each vector by one of two fair colours. A specified fibre of size at least $`n^6`$ is monochromatic with probability at most $`2^{1-n^6}`$. The union bound tends to zero. The orbit has size tending to infinity, already by the choices of isolates, so with probability tending to one each part has density at least $`1/3`$.

For the score claim use at each vertex the degree times $`n^2+1`$ plus the sum of the labels of the neighbours in $`\{1,\ldots,n\}`$. Domination on the lower orbit forces equal degrees coordinatewise by the common degree sum. The total of the neighbour-label sums is then fixed by this degree vector. Thus equality holds everywhere, in particular on all singleton stars. Every edge has at least one such endpoint, so the two graphs coincide. Use the upward closure of either part's score vectors.

In particular one could split **every** term of a hypothetical separator by these two tests, doubling the terms and adding at most two distinct tests. The separator would remain correct with no large fibre inside any new term. This obstructs extracting a large fibre from an arbitrary given term. It leaves open a proof that takes advantage of redesign, or one using entirely different lower witnesses.

## Checks and comparison

[Sums.lean](Sums.lean) checks the pivot identity, the signed cancellation, both conversions of representations using the extra index and the shortening count. All five declarations pass at trust zero on the [pinned toolchain](shadow.md#checks). The printed assumptions are contained in `propext`, `Classical.choice` and `Quot.sound`. [sums.py](sums.py) checks 47,736 equivalences for each sign on lists modulo three, 144 corrections modulo eleven and 576 combinations of the independent indexing order and the actual order. The last calculation uses local blocks only. It does not approximate the asymptotic probabilities or test the enormous scale in (11). The sampling proofs, fibre count and interpretation of the tests are by hand.

Large set families can also be analysed through [Kupavskii and Zakharov, Observations 6–7](https://arxiv.org/pdf/2203.13379#page=6), which select a maximal conditioning set to control further degrees. The proof here only bounds the intersection and the marked part of the union of one equal-sum class. It uses neither a spread decomposition nor the independent sign theorem in (8). The four-label comparison remains the supervisor's input.
