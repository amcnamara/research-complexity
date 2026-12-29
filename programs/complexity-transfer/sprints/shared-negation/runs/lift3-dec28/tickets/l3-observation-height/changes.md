# Linear height with binned ranks and shallow extra flags

**STRESS · candidate for circuit.** In the [fixed model](decoder.md) the following lower bound applies even when every flag can use the exact raw weight and all small-group rank data simultaneously. In particular the score bins can have logarithmic width. The lower bound counts changes of the vector on one physical chain, regardless of the number of incomparable values at any one level. It uses the expansion of the supplied host and bounded independence results. It does not use the Index lifting or rational degree assumptions.

## Conditions on the observation

Let $H$ be a vector of outputs of one monotone circuit costing at most $`P^8`$. Discard duplicate wires. There are at most $`P^8+P+2`$ coordinates. The decoder, given just $H$, must decide the two full closures with zero error. First allow the whole graph, empty exterior and no other reads. In fact the proof allows the [compatible pins](installation.md) and any deterministic decoder that additionally reads ports on at most $`r=o(P)`$ distinct vertices adaptively on each **positive** input. No condition on its running time or its negative paths is needed.

Use one test $`X(y,S)`$ from [the installation](installation.md). For each $`S\subseteq[m]`$ and $`i\in S`$ form the event on the $n$ parameter bits

```math
 E_{S,i}(y)=[H(X(y,S))\ne H(X(y,S\setminus\{i\}))].
```

It suffices that the probability of each such event under **any** coset of $U$ differ from its probability under uniform $y$ by at most $`\delta`$. This condition concerns just a binary comparison, not the complexity of the decoder. No cost for computing the event is added to the decision. The conclusion on **each** sign is an increasing chain of inputs of that sign with at least

```math
 m(1-2\delta)-\sum_{j=1}^m\min(1,r/j)
 \quad\text{changes of } H,\qquad m=\Theta(P).\qquad (4)
```

One can take $`\delta=1/P`$ under any one of these separate sufficient conditions, with constants independent of $S,i$.

1. The event itself admits Boolean circuits of polynomial size and fixed depth with unbounded fan-in AND and OR and arbitrary NOTs on $y$.
2. After fixing all the rank data below, **each** observed bit on the original ports admits such a description. This implies condition 1 by using the literal substitutions twice and a final OR of differences. This condition includes polynomially many flags whose descriptions can be different in every bin.
3. After the same fixing, each bit has a deterministic decision tree reading at most $`c_2\sqrt P`$ raw ports for a sufficiently small constant $`c_2\gt0`$. The tree can be different for each flag. More generally, the event can have arbitrary one-certificates on $y$ of length at most $`c_3\sqrt P/\log_2 P`$ at each true point, with sufficiently small $`c_3\gt0`$.

The fixed data may include the exact ordinary weight, and the dimensions of feasible binary boundary lists or internal assignment sets for **all** groups of at most $`cP`$ vertices, including every partition into such groups, with $c$ as in the installation. Each group can even report the direction space of its hull, invariant under the same translation. Arbitrary dependence on these data is allowed, including choosing tests and partitions from them. The bits must still be real outputs computed within the original physical size. The shallow descriptions are only needed on the corresponding promised inputs. For the two endpoints of an edge the data need not be equal to each other. At each endpoint separately they are independent of $y$.

This proves height $`\Omega(P)`$ even if the decoder is unlimited and a single level has exponentially many incomparable codes. For example flags based on raw coordinates gated by the current weight interval qualify, even when all ports are reported separately inside each interval. A collection of polynomially many arbitrary functions of logarithmically many inspected raw ports per flag also qualifies. The magnitude matches the universal height upper bound $P$.

### Independence estimates

For condition 1 use [Braverman's Main Theorem](https://www.cs.toronto.edu/~mbraverm/Papers/FoolAC0v7.pdf#page=1), or [Harsha and Srinivasan v2, Corollary 14](https://arxiv.org/pdf/1604.08121v2#page=8). For any fixed depth, polynomial size and inverse polynomial error, polylogarithmic independence suffices. For condition 3 use [Bazzi and Razborov as stated in Braverman, Theorem 1](https://www.cs.toronto.edu/~mbraverm/Papers/FoolAC0v7.pdf#page=1). A DNF of size $L$ is fooled to additive error $`\delta`$ by $`O(\log^2(L/\delta))`$-wise independence. Post-fixing, a query tree of depth $d$ at each endpoint gives a difference DNF with at most $`2^{2d}`$ terms of length at most $`2d`$ per flag, by combining pairs of histories. OR over the polynomial list. With arbitrary certificates of length $u$ on $y$ the number of distinct terms is at most $`(1+2n)^u`$. Counting every literal occurrence is harmless. The asserted choices fit $`\lfloor cP\rfloor`$-wise independence, by taking the constants small. The event argument also works directly for two real multilinear polynomials of degree at most $`\lfloor cP\rfloor`$ sandwiching its indicator pointwise with mean gap at most $`\delta`$ under uniform measure. Every monomial then has its uniform mean on every coset.

## One chain for all the steps

For fixed nonempty $S$ draw the parameter $y$ uniformly in

```math
 U+\sum_{i\in S} e_i .
```

At the upper endpoint the input is positive. Closing **any single enabled switch** makes it negative, by independence of these unit vectors modulo $U$. For a given $y$ the same upper input works for every choice of removal. If the observation were unchanged for some removal, its unique port must lie on a vertex visited on the upper continuation path. Otherwise the same deterministic path and answer would be reproduced on the negative. The switches are on separate permission vertices, one dedicated tuple per switch. This proves

```math
 \frac1{|S|}\sum_{i\in S}\Pr[E_{S,i}]\ge 1-\min(1,r/|S|).
```

The continuation can have chosen the path using all of $H$. Nothing about the path needs to be fooled. The probability comparison for each edge transfers the average, losing at most $`2\delta`$, to either of two **fixed** parameter laws.

* With uniform $y$ in $U$, **all** switch sets are positive.
* With uniform $y$ in $`U+e_*`$, **all** switch sets are negative.

Under either law choose **one** $y$ and independently a uniform permutation of the $m$ switches. Enable them in that order from the empty set. Conditional on the size-$j$ prefix set being $S$, the last added index is uniform in $S$. Thus the transferred inequality bounds the expected change at step $j$. Sum the expectations, then fix a realization attaining at least the mean. This gives (4) without any assumption of independence between change events. The probe loss is zero at $`r=0`$, and otherwise is at most $`r(1+\ln(m/r))`$ for $`1\le r\le m`$. It is $`o(P)`$ for the stated adaptive budget. The two signs need not attain their maxima with the same permutation or parameter.

**A necessary escape for small height.** Suppose the maximum height on either one of these fixed-sign families is $`o(P)`$. On a uniform permutation and uniform step the mean probability of change at that sign is $`o(1)`$. The moving upper cosets force mean probability $`1-o(1)`$. Thus for a $`1-o(1)`$ fraction of these set-index pairs, the event probabilities differ by $`1-o(1)`$ between the two indicated laws, by Markov's inequality on the total deficiency. At least one coset then differs from uniform by $`1/2-o(1)`$. This necessity, with the same quantifiers on **each** permitted installation, uses no circuit fooling theorem.

## Why the test stops at this hypothesis

There is one correct small design for any fixed installation whose entire vector changes at most once as switches are enabled, for **every** fixed $y$. In particular the preceding hypothesis does not follow from polynomial monotone gate count.

For the unpinned installation, each parameter bit has its two signs available from a designated pair of parity ports. The following guard generalizes to all repeated literals, fixed ports and arbitrary switch values. Let $A$ require all constant-one ports and require at least one sign in each designated pair. Let $B$ flag any constant-zero port high, any pair simultaneously high, or any mismatch with another occurrence of a literal. To implement the latter positively, for a port representing literal $l$ include in $B$ its AND with the opposite designated sign, and in $A$ require the port OR that opposite sign. Then $`A=1,B=0`$ holds exactly on the installation. Switch bits are unconstrained. The guards cost $`O(P)`$ gates.

On that domain compute the coordinates of $y$ modulo $U$ in a fixed basis starting with the switch unit classes. These are fixed binary linear forms. Both input signs are available, so both signs of the results cost $`O(P^2)`$ monotone gates by the two XOR truth tables. Accept when every nonswitch component is zero and for every switch component either it is zero or its switch is enabled. Let $J$ denote this monotone flag. It is exact on the whole installation. At fixed parameter it is a constant or a conjunction of a fixed subset of switches. Thus the moving upper coset can force changes on all its incident edges even though each fixed-sign law sees none.

Use any correct old observation $H_0$, supplied on the two vectors of raw inputs $`x\lor A`$ and $`x\land B`$ coordinatewise. Give the decoder these two reports and $`A,B,J`$. On the installation the old reports are constant. Elsewhere one of them is the original report, selected by the two guards. A decoder recovers the correct answer everywhere. Starting with [the reviewed width-seven circuit](../l3-review-windows/review.md) encoded as in [the decoder calculation](decoder.md#price-on-the-full-graph), this fits $`O(P^7)`$ gates, including decoding, at most $`\lceil\log_2 P\rceil-17+O(1)`$ NOTs by first multiplexing the two records and then using one search. Thus even a test of every parameter word, order and weight on this **one** installation misses an allowed implementation. This construction may depend on the chosen installation. It does not simultaneously evade every installation with one circuit.

## Separate NOT implication

For a signed separator with $k$ NOTs let $p$ be the integer of their inputs in topological order. If the event of a change of $`(p,f)`$ at the two switch endpoints satisfies the same comparison hypothesis, take this pair as the observation in the proof of (4), with $`r=0`$ and answer $f$. The proof only used determinism and the edge event. On either fixed-sign chain $p$ is lexicographically nondecreasing, so at most $`2^k-1`$ changes are possible. This gives $`k\ge\log_2 P-O(1)`$ under the hypothesis with $`\delta\le1/4`$. No unfolding or gate overhead is incurred for this implication. The hypothesis does **not** follow just from a shallow description of $p$, since the decision itself may change without a change of transcript. For arbitrary $p,f$ the monotone unary encoding of $`2p+f`$ costs $`O(2^k s)`$. At a starting cost $`P^8`$ this conversion alone can exceed the original cap.
