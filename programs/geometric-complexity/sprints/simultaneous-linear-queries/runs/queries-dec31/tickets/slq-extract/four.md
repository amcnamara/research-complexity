# Four queries detect the affine defects

**Author consequence for arbitrary nonlinear policies.** The [defect bound](defects.md) is robust on the full integer grid and on the Boolean cube. For any fixed policy of mean rank $s$ and bounded cell cost per position, a random relation among **four** queries reveals a defect outside *any* specified space of dimension below

```math
       u^2-O(s) \quad\text{on the full grid},\qquad
       u^2-O(s\log u) \quad\text{on the binary cube},                \qquad (45)
```

with probability bounded below by an absolute constant. The implied dimension constants allow fixed polynomial storage. This holds for every ordering of the original lists and for any new bounded-cell presentation covering the outputs, with whatever mean rank the new presentation uses. The space being tested can be chosen after the policy. It must be fixed before the random relation.

### Test and dependency

Write $`I=\{0,\ldots,Q-1\}`$. Draw $a,b$ independently and uniformly from $`I^m`$. Conditional on their **integer** sum, independently redraw an ordered pair $`c,d`$ with that same sum, uniformly among all choices. Each of the four points is marginally uniform. The quadruples in different coordinates are independent since all the choices factor. For a function $G$ into a real vector space write

```math
                \Delta G=G(a)+G(b)-G(c)-G(d).
```

**Stability lemma.** With an absolute constant $C$, independent of $`m,Q`$ and the range dimension, there is a real affine function agreeing with $G$ except on a fraction at most $`C\Pr[\Delta G\ne0]`$ of $`I^m`$.

We use [Andrej Bogdanov and Gautam Prakriya, ICALP 2021, Theorem 1, p. 33:3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol198-icalp2021/LIPIcs.ICALP.2021.33/LIPIcs.ICALP.2021.33.pdf#page=3). Their four-query test takes two independent product inputs and exchanges their coordinates on a uniform random subset. Rejection bounds, up to an absolute factor, the distance to a sum of one-coordinate functions for **arbitrary abelian range groups**. We use the uniform product measure and the additive group of the entire vector space. On a binary product those sums are affine. On a longer interval they need not be. The following argument supplies that step for real targets and avoids a factor depending on the growing alphabet.

## One interval

Let $`g:I\to V`$ into any real vector space have rejection probability $`\epsilon`$. We show that its distance in fraction of positions to some $`z\mapsto w+zv`$ is at most $`10^{10}\epsilon`$. Suppose $`\epsilon\lt10^{-10}`$, since otherwise the statement is immediate. Every legal ordered quadruple has probability at least $`Q^{-3}`$, as there are at most $Q$ redraw choices. For $`Q\lt64`$ there can be no failure, and comparing first differences gives the claim.

For $`0\le h\le\lfloor Q/2\rfloor`$ take a most frequent difference $`M_h`$ of $`g(z+h)-g(z)`$, over all $`0\le z\lt Q-h`$. Let $`e_h`$ be its exceptional fraction. Among ordered choices of $`z,z'`$ at this step, at least $`e_h(Q-h)^2`$ pairs of differences disagree because the collision probability of a distribution is at most its largest atom. Each disagreement gives a distinct failing quadruple $`(z+h,z',z,z'+h)`$, also distinct across $h$. Consequently

```math
      \sum_h e_h\le 4\epsilon Q,\qquad
      |\{h:e_h\gt1/10\}|\le40\epsilon Q.                            \qquad (46)
```

Call the other steps good. For good $`h,k,h+k`$ we have $`M_{h+k}=M_h+M_k`$. Indeed at least $`Q/2`$ starting positions are available for the whole path and at most $`3Q/10`$ violate one of the three required differences, using the second step at the shifted position.

Put $`T=\lfloor Q/8\rfloor`$. For each $`0\le d\le T`$ the value $`M_{j+d}-M_j`$ is the same for all $`0\le j\le 2T`$ with both steps good. Such $j$ exist by (46). To compare two choices $`j,j'`$, take $`0\le i\le T`$ with

```math
                     i,\ i+d,\ i+j+d,\ i+j'+d
```

all good. This is possible since at most $`160\epsilon Q`$ choices are forbidden and the largest step is at most $`4T`$. Additivity on good triples gives $`M_{j+d}+M_i=M_j+M_{i+d}`$, and the same with $`j'`$. Thus the common value $`N_d`$ is well defined. For $`d+e\le T`$, choosing $`0\le j\le T`$ with $`j,j+d,j+d+e`$ good gives $`N_{d+e}=N_d+N_e`$ by telescoping. Hence $`N_d=dv`$ for $`v=N_1`$, and $`M_d=N_d`$ at good steps by taking $`j=0`$.

In $`g(z)-zv`$ there are at most $`88\epsilon Q^2`$ disagreeing ordered pairs of distance at most $T$. This follows from (46) by charging all pairs for bad steps, the exceptional fraction for good steps and both orientations. Partition the interval into $32$ successive blocks with endpoints $`\lfloor jQ/32\rfloor`$. Each has at least $`Q/64`$ positions. Any two adjacent blocks together have at most $T$ positions and at least $`Q/32`$. Thus in each such union the most frequent corrected value misses at most a fraction $`88\cdot32^2\epsilon`$, again by the collision inequality. Consecutive unions have the same most frequent value since the sum of their two exceptional counts is smaller than a single block. Taking disjoint adjacent pairs that cover the interval proves the asserted one-dimensional bound.

## From intervals to all coordinates

Put $`\rho=\Pr[\Delta G\ne0]`$. The coordinate-exchange test rejects with probability at most $`2\rho`$. In fact, fix the random exchange mask and compare both the original pair and the exchanged pair with the independent redraw. Conditional on the sum the exchange permutes the uniform ordered pairs. Both comparisons therefore fail with probability $`\rho`$ after averaging. If neither fails then the two tested sums of values agree.

By the cited theorem there is a function $`G_0(x)=\sum_i g_i(x_i)`$ disagreeing with $G$ on a fraction at most $`C_0\rho`$ for an absolute constant $`C_0`$. By the four uniform marginals, $`\delta=\Pr[\Delta G_0\ne0]\le(1+4C_0)\rho`$. We may assume $`\delta\le1/4`$, since otherwise the desired conclusion follows by increasing $C$.

The one-coordinate errors $`\Delta g_i`$ are independent and symmetric about zero, by swapping the two ordered pairs in a coordinate. Write $`p_i=\Pr[\Delta g_i\ne0]`$. Independently multiplying each error by a random sign preserves their joint distribution. Given any realization with some nonzero error, at most one sign for that error can make the signed sum zero after fixing all the other signs. Here one uses that a nonzero real vector is different from its negative. It follows that

```math
     1-\prod_i(1-p_i)\le 2\delta,\qquad
     \sum_i p_i\le-\ln(1-2\delta)\le4\delta.                        \qquad (47)
```

Apply the interval bound to each $`g_i`$ and add the affine approximations. The error fraction is at most $`C_0\rho+10^{10}\sum_i p_i`$ by the union bound. This proves the stability lemma. Testing only coordinate exchanges would miss, for example, a square of a single coordinate for $`Q\ge3`$.

## Applying the test to common lists

Use $`m=u`$ and $`a(x)=x`$. Use a single tag in [the setup of (41)](defects.md#what-gets-discarded), with $`p=u`$ and mean rank at most $s$. Let $`Z\subseteq V`$ be any fixed subspace and put

```math
             G(x)=(g_i(x)+Z)_i\in\prod_i(V/Z).
```

The test rejects exactly when at least one position has a defect outside $Z$. This is **one joint application** of stability, regardless of the number of positions. If rejection is below $`1/(4C)`$, one common affine fit works on at least three quarters of the grid. At least half the grid is in that set and has rank at most $`4s`$ by Markov's inequality.

Apply the maximizing subset proof on that half with $`R=\log_2 Q`$ and $`t=R/2`$. The value of the objective is at least $`uR/2-1`$. Pivot projection bounds the objective of the maximizer of affine dimension $r$ by $`rR/2`$, hence $`r\ge u-2/R`$. As in [the quotient bound (42)](defects.md#proof-and-quantitative-form), the images of the fitted functions have joint dimension at least $`ur-\dim Z`$ on this maximizer. The representations by $k$ cells persist after projection, with $`B=\log_2(2L)`$. Thus rejection below the indicated constant implies

```math
                 n-\dim Z\le 2u/R+12ks(1+2B/R).                    \qquad (48)
```

This proves (45) for bounded $k$ and polynomial $L$, since $`s\ge(1-Q^{-u})u`$. The conclusion uses only data-independent lists and exact linear decoding, with arbitrary nonlinear decisions in the query. If one actually reads the four lists their union costs at most four times the worst access, and at most $`4s`$ in expectation if $s$ bounds mean list length. The statistical proof needs only the lists and their forms. There is no probability of error in the data structure.

**Accumulation.** Set $`q=\max(0,\lceil n-2u/R-12ks(1+2B/R)\rceil)`$. Draw independent relations, adding their entire defect spans to the running space, starting at zero. Until dimension $q$ is reached there is success probability at least $`1/(4C)`$ conditional on the past. The expected number of draws to reach that dimension is at most $`4Cq`$ by summing conditional geometric tails. This also gives success probability at least one half in $`\lceil 8Cn\rceil`$ draws. The policy must be fixed before sampling. The tested subspace may change with the preceding samples.

**What would settle the binary targets?** If, under a redesign at comparable cost to a hypothetical violation, all defects of a random relation were inside one space of codimension $`\Omega(u^2)`$ with probability $`1-o(1)`$, (48) would force the sharper threshold. Even codimension $`\Omega(u^{3/2}\log u)`$ suffices at the smaller threshold. A bound only on how many directions each individual relation reveals cannot establish this concentration in a common space. Four lists alone have rank at most four times the worst access even when their defect spans vary over the whole ambient space.

## Prior bounds and scope

The stability argument depends on [Bogdanov and Prakriya's theorem](https://doi.org/10.4230/LIPIcs.ICALP.2021.33), including its arbitrary finite product domains and arbitrary abelian range. We use no numerical value for its absolute constant. [Amireddy, Srinivasan and Sudan, Theorem 1.3](https://arxiv.org/pdf/2305.04983#page=5), [RANDOM 2023](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2023.41), give a one-sided test on powers of arbitrary finite subsets of a field with a bound depending on the alphabet size and degree. Here degree is one and the alphabet is a consecutive integer interval growing as $`u^4`$. The four-query estimate uses that interval structure. The particular stability proof and the application to rank are author deductions with priority open. Neither the external theorem nor the stability argument is formally verified here.

**Exact adverse examples.** Run `python3 -B equal_sums.py` in this directory. [The finite test](equal_sums.py) checks all four marginals, the difference estimate (46) on all $243$ ternary-valued functions of a five-point interval, and the exchange comparison on all $512$ Boolean-valued functions on a three-by-three grid. On the latter grid $`x_1^2`$ and $`x_1^2-x_2^2`$ both pass every coordinate exchange. Equal-sum resampling rejects the first with probability $`4/27`$. For the difference, a coordinate rejects with union probability $`200/729`$ and the difference rejects with probability $`64/243`$. Thus a nonzero coordinate failure can be hidden by another, and (47) handles actual cancellation. The examples do not prove stability at growing sizes.
