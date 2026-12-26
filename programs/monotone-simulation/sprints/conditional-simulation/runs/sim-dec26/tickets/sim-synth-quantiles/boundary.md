# What the direct error boundary means with unrestricted redesign

Use [the positive score model](paths.md#setup-and-gap). A capacity of $K$ permits a score from zero through $`2K-1`$. All its cuts are computed jointly by a positive circuit. An exact score has the required parity everywhere. For a finite external law put $`\gamma=1-2\epsilon`$, where $`\epsilon`$ is the largest pointwise parity error. Arbitrary real probabilities are allowed. Every polynomial and inverse-polynomial bound below has a fixed exponent independent of length. This comparison changes the rank freely.

## A one-rank difference

**Candidate.** For any increasing single bit family, take any schedules $`2\le K\lt L`$ of polynomial magnitude. Write $`b=K-1`$, $`a=L-1`$. At all sufficiently large lengths the following are equivalent as existence statements at polynomial prices.

* There is an exact score at capacity $L$.
* There is a law at capacity $K$ of polynomial mean joint size with $`\gamma\ge b/a`$.
* There is such a law even with polynomial maximum size and $`\gamma\gt b/a`$, with no prescribed lower bound on the excess.

If instead the excess is **at least inverse polynomial**, the corresponding law exists exactly when a polynomial-price exact score exists at capacity $`L-1`$. This version works for arbitrary target bits. All the implications use the same input lengths and no ordinary-size premise. They also apply on any common infinite sequence of lengths with the stated bounds there.

In particular, for $`L=K+1`$ the weak inequality means $`2K\epsilon\le1`$. Even $`2K\epsilon\lt1`$ without quantitative slack characterizes **exact capacity at most** $`K+1`$ for increasing outputs. An implication at this strict boundary giving capacity $K$ on native HALF-CLIQUE is therefore equivalent to compression from exact $`K+1`$ to exact $K$ there, under whatever common family premise is imposed. This leaves the compression question open. With inverse-polynomial slack one does obtain $K$ by [the direct test (6)](paths.md#test-by-error-at-the-assigned-addresses).

### From a law to a score

Use the [finite count at beb89e357, (1)–(3)](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/capacity.md#exact-count-of-the-falls). For $m$ equally likely draws with maximum error count $e$, let $`w=m-2e\gt0`$. Sum the even cut bits across all draws to get $U$ and the odd cut bits to get $`U+Y`$, where $Y$ counts odd answers. These are two positive counts without extracting any parities. Give the new rank $`\lfloor U/w\rfloor`$ its even cuts, and use the following odd comparison in cell $j$.

```math
[U\ge(j+1)w]\lor\left([U\ge jw]\land[U+Y\ge(j+1)w+e]\right).
\qquad (19)
```

Inside the cell a no has $`Y\le e`$ and a yes has $`Y\ge e+w`$. Thus the required capacity is at most $`1+\lfloor mb/w\rfloor`$. Both counters and the final comparisons cost at most $`4(mK)^2+2L`$ gates beyond the list when the resulting capacity is at most $L$.

For mean size $S$ and $`\gamma\ge b/a`$, set $`\delta=b/(a(a+1))`$. Sample

```math
m=\lceil16(n+4)/\delta^2\rceil
```

draws. Hoeffding and a union bound over all words give empirical signed advantage at least $`\gamma-\delta/2`$ except with probability at most $`2^n\exp(-m\delta^2/8)\lt1/4`$. Markov gives total price at most $`4m(S+1)`$ except with probability at most $`1/4`$. Hence one list has $`w/m\gt b/(a+1)`$ and gives capacity at most $`a+1`$. For $`\gamma\ge b/a+\eta`$ with positive inverse-polynomial $`\eta`$, use $`\delta=\eta`$. Then $`w/m\gt b/a`$ and capacity is at most $a$. Compare [the earlier calibration](https://github.com/amcnamara/research-complexity/blob/36e454eadc45980861efc7439745d05f1ac1a491/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-advantage/calibration.md) for one NOT per trial.

### From an exact score to a strict law

Start with an exact score $Z$ at capacity $`a+1`$, with cuts $`C_i`$ and exterior constants. Retain $b$ consecutive pairs $`(2d-1,2d)`$ cyclically among $`d=1,\ldots,a`$ using a uniform start. Arrange the retained indices in **ordinary increasing** order and add sentinels

```math
0=d_0\lt d_1\lt\cdots\lt d_b\lt d_{b+1}=a+1.
```

In the [earlier construction at 82c661036, (3)](https://github.com/amcnamara/research-complexity/blob/82c6610361ff2ce6b634954eccac2f6ebe80e3f6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-coins/examples.md#a-scalar-construction-from-positive-cuts) the common default on removed pairs is a fair bit. Use **one common positive test** $T$ instead, drawn independently of the start. For $`0\le j\le b`$ use

```math
C'_{2j}=C_{2d_j},\qquad
C'_{2j+1}=C_{2d_{j+1}-1}\lor(C_{2d_j+1}\land T).
\qquad (20)
```

The odd cut lies between its even neighbours. In the cell from $`2d_j`$ through $`2d_{j+1}-1`$, the left endpoint returns zero, the right endpoint returns one, and the entire interior reads $T$. This also handles consecutive removals. The extra cost is at most $`2K`$ gates and one copy of $T$. If $T$ has signed advantage at least $`\tau`$ on every word, this law has

```math
\gamma\ge b/a+(1-b/a)\tau .
\qquad (21)
```

Indeed the two exterior endpoints are always correct. Else the pair containing $Z$ is retained with probability $`b/a`$. Fair $T$ already proves the weak direction. Applied to capacity $a$ with $`a-1\ge b`$ pairs it gives $`b/(a-1)`$, an inverse-polynomial increase over $`b/a`$, even for targets that are not increasing.

For an increasing bit take the positive DNF of the minimal yes words, with $R$ terms. Constant targets are immediate. Give constant one probability $`(R-1)/(2R-1)`$ and each term probability $`1/(2R-1)`$. A no accepts only the constant and a yes accepts at least one term besides it. Thus $`\tau\ge1/(2R-1)`$ at cost at most $n$ per draw. This uses [LIMIT's positive vote at 392ace1af](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/votes.md#positive-draws) inside (20). On native inputs one may take the clique terms. Their count can be exponential in the vertex count. This proves strictness, with no sampling argument at that tiny excess.

## Three controls

**Polynomial total cost across the support.** Suppose the whole support of $H$ draws fits in one polynomial joint circuit with polynomial $H$. Then the strict bound $`\gamma\gt b/a`$ already suffices for exact capacity $`L-1`$, with no quantitative margin. Apply (19) to **probability-weighted** sums with total weight one, $`e=\epsilon`$ and $`w=\gamma`$. The same half-open cell argument works over the reals. Each comparison on at most $`HK`$ bits is a monotone weighted threshold. Separate the finitely many rejected sums from the accepted ones, perturb nonnegative weights inside the gap to rational weights and clear denominators, handling constants separately. [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) gives polynomial positive size. With $P$ unbounded fan-in gates per comparison, a sufficient additional binary price for all cuts is $`2L(P(HK+P+2)+1)`$ using distinct predecessors. See also [RANK at 34a6af5b2](https://github.com/amcnamara/research-complexity/blob/34a6af5b2fa174b10a24cb083f7be0ef3b6746e9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-hubs/price.md#comparisons-certificates-and-rank-thresholds). Similarly, when $`\Delta\gt0`$ in [the ordered criterion](paths.md#exact-threshold-criterion), replace the sampled thresholds there by at most $`Bt`$ such comparisons on $H$ bits each. This needs the same band answers as before.

Polynomial $H$ and polynomial **mean** size alone still give the three-way equivalence. From an exact score at capacity $L$, use (20) with a fair default, on at most $`2a`$ draws. With additional probability $`1/((n+1)2^n)`$ instead use the entire exact positive DNF, costing at most $`(n+1)2^n`$ gates. Mean size increases by at most one and the inequality becomes strict. Thus even imposing polynomial support count in the mean-size problem leaves precisely the same one-rank question.

**Endpoints of the claim.** For $`K=1`$ and increasing targets the positive term vote alone always supplies strict success at polynomial maximum price. The argument using $`b/(a(a+1))`$ requires $`b\gt0`$. For a control outside the increasing promise, take weight parity on $`2a+1`$ bits with score equal to weight. There are $a$ disjoint falling pairs along a chain. A draw with $K$ levels can fall on at most $b$ of them, since a fall strictly increases the rank. Each pair has probability at least $`\gamma`$ of both ends being correct. Thus $`a\gamma\le b`$ by [Morizumi's count, Theorem 2](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1799-13.pdf#page=2). Equality is attained by a fair default but strictness is impossible. This control supplies no lower bound on increasing targets.

**Amplification using output bits alone.** The supervisor supplied the following separate test. A rule receives just $s$ independent answers. Under the two labels let the answers have Bernoulli parameters $`(1+\gamma)/2`$ and $`(1-\gamma)/2`$. For the resulting laws $P,Q$ the affinity $`A=\sum_z\sqrt{P(z)Q(z)}`$ factors, so $`A=(1-\gamma^2)^{s/2}`$. By factoring the difference of probabilities into the difference and sum of square roots and applying Cauchy–Schwarz,

```math
\frac12\sum_z |P(z)-Q(z)|
\le\sqrt{1-A^2}
=\sqrt{1-(1-\gamma^2)^s}\le\sqrt{s}\,\gamma .
\qquad (22)
```

Error at most $`1/4`$ on each label would separate acceptance probabilities by at least $`1/2`$, so $`s\ge1/(4\gamma^2)`$. At $`\gamma=O(\log^2 n/n)`$ this already exceeds $n$ eventually. The naive additive allocation $`1+s(K-1)`$ for $`K\ge2`$ exceeds $n$ as well. This is about a universal rule seeing only independent answers under these two laws. It leaves open shared comparisons, conditioning on reached addresses, access to the input and redesign. In particular it is not a lower bound on the actual circuit size of an amplifier for a specific family.

## Checks

Run from this directory.

```sh
python3 -B boundary.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Boundary.lean
```

[Finite arithmetic](boundary.py) checks 179,916 score and default cases including all choices of retained indices through eleven pairs, 8,910 cyclic weighted vote cases and 3,570 binomial variation estimates. [Lean](Boundary.lean) checks the nesting, endpoint values, common interior default and integer count cell. All four axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The probability, price and asymptotic arguments remain hand derivations.
