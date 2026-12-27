# When a term contains a whole level set of component statistics

**GLOBAL · candidate for the added OR.** Use [the same pair and scores](shadow.md#statement). A single term may accept a family far smaller than the density in (1). It suffices that the term accepts every member of a particular level set described below. None of its tests need use that description. There is no bound on the dimension of the statistic.

For example, colour every labelled isolate, single edge and path of order three in any way. Use separate palettes with any numbers of colours, and record the counts of components by colour. Call the family with a specified vector of counts a *fibre*. A separator with at most $`\exp(n^{9/10})`$ distinct tests needs more than

```math
 n^{\Omega((\log n)^{1/3})} \qquad (5)
```

such fibres to cover the lower labellings, if each fibre used is wholly accepted by a single term. The palettes may vary even between fibres. In particular one cannot assign a polynomial list of count vectors to each of polynomially many terms in this way. The condition is on how the lower labellings are covered. It does not automatically hold with a short list for arbitrary terms.

## The general form

Give each labelled component $C$ an arbitrary vector $`w(C)\in\mathbb R^p`$. On graph $X$ use $`W(X)=\sum_C w(C)`$ over its components. Only exact equality of vectors is used. Denote isolate weights by $`w(u)`$, single weights by $`w(uv)`$ and triple weights by $`w(uca)`$, with $c$ the centre. Use two increments

```math
\begin{aligned}
 b(u,v)&=w(uv)-w(u)-w(v),\\[0pt]
 g(u,c,a)&=w(uca)-w(ca)-w(u).
\end{aligned}\qquad (6)
```

The first joins two isolates. The second promotes an edge and an isolate to a triple. In each case the arguments range over ordered distinct physical labels.

Let $`1\le k\le z`$ be an integer, possibly growing, and $`R=\lfloor(z-1)/2\rfloor`$. Suppose projection onto **any** at most $`k-1`$ coordinates takes at most $R$ values on the range of $b$, and likewise on the range of $g$. For all sufficiently large orders at fixed $h$, for any vector $v$ with

```math
 \Pr_{X\sim A}[W(X)=v]\ge n^{-k/3}, \qquad (7)
```

and for any list of at most $`\exp(n^{9/10})`$ tests, one labelling of $B$ dominates, test by test, members of this very fibre. Here $`X\sim A`$ denotes a uniform labelling. No term accepting this whole fibre can reject every upper labelling. The bound is uniform over $p$, weights, $v$ and tests.

Two applications explain the choice of parameters.

* For colour counts, each weight is a coordinate unit vector. A projection of either increment onto $`k-1`$ coordinates takes at most $`k^3`$ values, since each of its at most three summands can also project to zero. Use $`k=\lfloor R^{1/3}\rfloor`$. Summing the density bound for the fibres gives (5).
* Suppose each coordinate of the weights takes values in its own alphabet of size at most $`L\ge2`$. It is enough that $`L^{3(k-1)}\le R`$. For fixed $L$ this gives $`n^{\Omega(\log\log n)}`$ fibres. This applies to exact joint counts of arbitrarily many overlapping predicates on individual components. The predicates need not be disjoint.

## Why a dense fibre has few typical increments

Take $`\eta=(\log n)^{-6}`$, using natural logarithms. For each of $b,g$ separately, at most $R$ values cover all but probability $`\eta`$ under a uniform tuple. Otherwise, by the projection hypothesis, every affine space of dimension less than $k$ misses more than $`\eta`$ of the mass. Indeed a basis of its direction space has a full-rank minor on that many coordinates, giving an injective coordinate projection on the space.

We prove the contrapositive using independent two-way exchanges within a uniform labelling of $A$.

* For $b$ use a group of one single edge and two isolates. Swap the labels on the pair with those on the two isolates in a fixed order. The weight change is the difference of two values of $b$.
* For $g$ use a triple together with a single and an isolate. Interchange the three labels on one side with the three on the other, matching the order of the isolate and the oriented edge to the leaf, centre and other leaf. The change is a difference of two values of $g$.

Reserve $`J=\lfloor n\eta/100\rfloor`$ disjoint groups of the appropriate kind, available since the three counts are linear in $n$. Draw a uniform labelling. Reveal the groups in order, exposing the first tuple of each difference before its second tuple. Accumulate independent directions over the reals by retaining a difference whenever it is outside the span of the current batch. Reset on reaching rank $k$.

Conditional on the past and the first tuple, the probability of retention is at least $`\eta/2`$. The excluded span, translated by the first value, has dimension below $k$. A fresh uniform tuple intersects the at most $`6J`$ used labels with probability at most $`18J/n`$. Conditioning it to avoid those labels gives the actual law of the second tuple and leaves the claimed lower bound. Thus except with probability $`\exp(-\Omega(J\eta))`$ there are at least $`J\eta/4`$ retentions. For instance, each step multiplies the conditional expectation of two to the negative retention count by at most $`1-\eta/4`$, as in (4). Keep an even number $`\ell`$ of complete batches, discarding at most one complete batch. Then $`\ell=n^{1-o(1)}`$ uniformly for $`k\le z`$.

Now independently exchange or keep each group with equal probability. The final labelling is uniform because each fixed pattern acts by a permutation. Condition on the first labelling and the extra coins outside the retained batches. The random part of its total weight, up to translation and scaling, is a sum with independent uniform signs on $`\ell`$ batches of rank $k$. The point probability is at most

```math
 \left(2^{-\ell}\binom{\ell}{\ell/2}\right)^k
 =n^{-(1/2-o(1))k}. \qquad (8)
```

This is the equal-rank case of [Ferber, Jain and Zhao, Theorem 1.10, p. 459](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/887EFBBF79B804BCDD942029283D4CD7/S0963548321000377a.pdf/div-class-title-on-the-number-of-hadamard-matrices-via-anti-concentration-div.pdf#page=5), published online 10 September 2021 in *Combinatorics, Probability and Computing* 31 (2022). For completeness, average the characteristic function multiplied by the negative target phase over a cube in $`\mathbb R^p`$ centred at zero. As the cube expands, the average tends to the atom since each nonzero frequency has vanishing average. Take absolute values and apply Hölder to the $`\ell`$ batches. Inside each batch this averages a product of $k$ cosines raised to the even power $`\ell`$. Independence of the directions forces zero frequency in every factor for a surviving term. Each constant coefficient is the central binomial fraction in (8). This gives the bound, with the final estimate by Stirling. The limit is taken at each fixed order.

Even adding the exceptional probability, the bound is smaller than (7). This proves concentration on at most $R$ values of each increment. The independent signs belong only to this counting argument.

## One upper graph and many exact lower witnesses

Choose a value $`b_*`$ of $b$ with probability $`\delta\ge(1-\eta)/R`$. Keep at most $R$ values of $g$ as above, dropping any of probability below $`\eta`$. Denote the resulting set by $D$. Its missed mass is at most $`(R+1)\eta`$.

We will choose one labelling $X$ in (7) that supplies all of the following disjoint positions.

1. One single $`u_0v_0`$ of increment $`b_*`$, with two more singles $`c_0a_0,d_0e_0`$.
2. For each value in $D$, two disjoint groups consisting of an isolate and a single with that promotion increment. Complete the list arbitrarily to $`z-1`$ such groups.
3. For each test, a pair of triples $`uca,vde`$ with centres $c,d$ for which

```math
 b(u,v)=b_*,\qquad g(u,c,a),g(v,d,e)\in D,\qquad
 s_u(\{v\})\le s_u(\{c\}),\qquad s_v(\{u\})\le s_v(\{d\}). \qquad (9)
```

Here $`s_x`$ is the test's score at $x$. The trials use the original triples, disjoint from items 1 and 2. Different tests may reuse trials.

To see existence, work before conditioning on (7). On six uniform distinct labels the bridge condition and both score inequalities in (9) hold together with probability $`\Omega(\delta^3)`$. Refine ties arbitrarily. Among all ordered pairs, at most $`2\lfloor\delta(n-1)/4\rfloor/(n-1)`$ have either endpoint ranking the other in its top $`\lfloor\delta(n-1)/4\rfloor`$. This leaves at least $`\delta/2`$ mass of pairs of the chosen value with at least that many better choices at both ends. Pick $c,d$ among those choices, avoiding collisions. Each choice has probability $`\Omega(\delta)`$. The two promotion conditions cost at most $`2(R+1)\eta=o(\delta^3)`$ by the union bound on the unconditional tuple. Thus a uniform trial works with probability $`\Omega((\log n)^{-3})`$ for every test.

For each desired event use $`\lfloor n/(\log n)^{10}\rfloor`$ disjoint trials. Use separate pools of singles for item 1 and for each of the two copies of each value in item 2, with matching isolates for item 2. Assign two extra singles and enough spare groups before any choices. This costs $`o(n)`$ positions. In item 3 the same pool of disjoint triple pairs works for every test. Within any one pool the chance of hitting a previously exposed label in an independent trial is $`O((\log n)^{-10})`$. Thus successive exposures leave at least a constant times $`\eta`$ chance of success each time. The failure probability for any one requirement is $`\exp(-n^{1-o(1)})`$. Sum these bounds over all requirements, including the tests. The result is below (7), so a suitable $X$ in the fibre exists.

Use item 1 to make two triples $`u_0c_0a_0,v_0d_0e_0`$ as in the [six-position switch](shadow.md#one-labelling-for-the-entire-conjunction). Carry out all $`z-1`$ promotions in item 2. This is the **same** copy of $B$ for all tests. For a given test reverse the switch on its pair in item 3. Shorten both triples made in item 1 back to their retained single and an isolate. Undo every promotion in item 2 **except** two matching the two values of $g$ in (9), using two copies if the values coincide.

There have been one reverse switch and $`2+(z-1)-2=z-1`$ shortenings, so the resulting graph has the lower counts. Relative to $X$ its weight change is exactly

```math
 -b_* + g(u,c,a)+g(v,d,e)
       + b(u,v)-g(u,c,a)-g(v,d,e)=0. \qquad (10)
```

The three contributions come respectively from removing the original single, keeping the two selected promotions, and replacing the trial triples by three singles. Thus the result is a member of the specified fibre. The only added edge relative to $B$ is $uv$. Its singleton comparisons are (9), and the other neighbourhoods are subsets. This proves the simultaneous assertion.

## Boundary

The weights may encode many label-dependent tests of components, even with a different list in each fibre. The deduction needs the **entire fibre** accepted by one term. A subset of a fibre can omit the adjusted witnesses. The result does not assume that checking membership in a fibre is itself positive or cheap.

## Verification

[Signatures.lean](Signatures.lean) checks the finite injection bound after an injective projection is supplied, the weight preservation in an arbitrary additive commutative group, and the component counts. The three declarations pass at trust zero on the [same toolchain](shadow.md#checks) with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [signatures.py](signatures.py) checks 126 lower witnesses on one upper labelling of order 3,102, verifies the comparisons for 500 systems of singleton orders with 21 different first successes, and tests 1,332 rank-two instances of (8). The probabilistic and linear-algebraic arguments and the transfer to a shared term are by hand. The anti-concentration estimate is previously published. The application to these fibres and the changes in (9)–(10) are proposed deductions.
