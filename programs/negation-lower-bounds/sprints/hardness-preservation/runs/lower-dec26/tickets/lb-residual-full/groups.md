# Mixing arbitrary conjunctions and disjunctions with bounded support

We extend [the masking argument](patterns.md) to vectors in which **each output separately** is either an arbitrary increasing function of at most $r$ source bits, a conjunction of any subset of source bits, or a disjunction of any subset. Arbitrary overlap, repetitions and sharing are allowed. The classification concerns the function computed at each supplied position, regardless of implementation. It is preserved under pinning. The last two types can each depend on all $m$ bits.

Simply bounding the sum of pivotal probabilities by one loses uniformity here. A single input can occur in many large groups. We first obtain a uniform probability that no output detects a change at a low-charge input. We then obtain short tests for [the embedding](embedding.md). We use the parameters and notation of [the list lemma](patterns.md), including $`u\in[u_0,1-u_0]`$.

## Uniform slack at a position of charge below one

Under any partial assignment, consider the functions on the free coordinates. For one free position $x$, an output detects $x$ if toggling it changes that output, holding all other coordinates at their sampled values. Its pivotal probability is the integral over $`z\in[0,1]`$ of its detection probability under independent bits of density $z$. Indeed assign independent uniform arrival times to the free positions and condition on the arrival time of $x$. Thus this is exactly the charge used in (1).

Choose a fixed integer $`h\ge1`$ with $`2h\ge r`$. Call a slot small if it depends essentially on at most $`2h`$ arguments. Its detection probability is a polynomial in $z$ of degree at most $`2h-1`$. Every other nonconstant slot is a pure AND or OR on some $`d\gt2h`$ distinct arguments. When it includes $x$ its detection probability is $`z^{d-1}`$ or $`(1-z)^{d-1}`$, with integral $`1/d`$.

Apply the $h$-node Gauss–Legendre rule on $`[0,1]`$ to all these probabilities. The rule is a probability law $`\nu`$ on finitely many interior points. Its average is exact on the small slots. For a group of size $`d\gt2h`$ its average is at most

```math
(1-\eta)/d \qquad (8)
```

for a single $`\eta\in(0,1)`$ depending only on $h$. For either power the derivative of order $`2h`$ is strictly positive in the interior. The error formula in [NIST DLMF §3.5(v), (3.5.18)–(3.5.20)](https://dlmf.nist.gov/3.5#v) gives strict underestimation. Because the nodes stay away from the endpoints, $d$ times the estimated integral tends to zero as $d$ tends to infinity. The remaining finite set of strict inequalities gives (8).

Suppose the sum of the original charges at $x$ is strictly below one. Let $a$ be the contribution from small slots. Each small charge is an integer multiple of $`1/(2h)!`$ by counting relative permutations. Hence $`a\le1-1/(2h)!`$. Mixing product laws according to $`\nu`$, the expected number of detecting slots is at most

```math
a+(1-\eta)(1-a)\le 1-\eta/(2h)! .
```

This estimate counts slots separately even when their tests are correlated. It gives a uniform gap $`g=\eta/(2h)!`$.

## Transfer to the actual background density

We will need only a bounded change of measure. Choose $`\lambda\gt0`$ such that the nodes and $`[u_0,1-u_0]`$ are contained in $`[\lambda,1-\lambda]`$. Take a fixed integer $`J\ge 2h`$ so large that

```math
\sup_{d\gt J} d(1-\lambda)^{d-1}\le g/2 .
```

Collect in $V$ all other arguments of slots of essential arity at most $J$ depending on $x$. This is a bounded set. There are at most $`(2h)!`$ incident small slots by the charge condition, and at most $J$ incident groups of sizes between $`2h+1`$ and $J$ since each contributes at least $`1/J`$. In particular $`|V|\le J((2h)!+J)`$.

Choose a node from $`\nu`$ and use its density only on $V$. Use the original density $u$ everywhere else, with independent bits given the node. The shorter slots have the same detection probabilities as in the mixture. Each longer incident group has conditional detection probability at most $`(1-\lambda)^{d-1}`$, so together they cost at most $`g/2`$ because their charges $`1/d`$ sum to at most one. The chance of no detection is therefore at least $`g/2`$. Every assignment to $V$ under the original product law has mass at least $`u_0^{|V|}`$, and the outside law is unchanged. Under the original law, the chance of no detection is at least

```math
v=(g/2)u_0^{J((2h)!+J)}\gt0. \qquad (9)
```

This is uniform in the number of groups, the partial assignment and the density in the given range. Changing the density of **all** inputs could have lost an exponential factor in $m$.

## Local tests with controlled tails

Use (1) after any bounded number of pins. For each candidate position $x$ of total charge below one, define $`J_x^D`$ to test that none of the restricted outputs of essential arity at most $D$ detects $x$. For $`D\ge 2h`$ it uses at most $`D((2h)!+D)`$ other free positions. The test omits $x$. It has probability at least $v$ by (9). For $`D'\ge D`$ the only way to pass $`J_x^D`$ and fail $`J_x^{D'}`$ is detection by a longer group, so under the conditional product law on the free bits

```math
\Pr[J_x^D=1,\ J_x^{D'}=0]
 \le \sup_{d\gt D} d(1-u_0)^{d-1}. \qquad (10)
```

Take $`D'=\lceil C\ln m\rceil`$ for a sufficiently large fixed $C$. Repeat [the simultaneous list argument](patterns.md#simultaneous-lists-despite-shared-arguments) with success threshold $`v/4`$ and with the test $`J_x^{D'}`$ in place of the assignment on additional positions. The actual test for the embedding also requires agreement with all auxiliary pins. The following change ensures those pins remain bounded in number.

At a given list, let $`a\gt0`$ be the lower bound on the mass of the preceding event $A$. If the average conditional success under $A$ and the current pins is below $`v/2`$, some candidate has conditional probability below $`v/2`$. Choose $D$ **constant**, depending on $`a,v,u_0`$, so the right side of (10) is at most $`av/4`$. Take lengths large enough that $`D'\ge D`$. The conditional success of $`J_x^D`$ under $A$ and the pins is below $`3v/4`$, while under the pins alone it is at least $v$. On its passing event the relative mass of $A$ is therefore below $`3/4`$ of the old value. Averaging gives an assignment of the arguments of $`J_x^D`$ that increases the old value by a factor at least $`1+v/4`$. This costs at most $`D((2h)!+D)`$ pins per increase, and only boundedly many increases are possible. If the average is at least $`v/2`$, the same success estimate as before applies to the actual tests.

Consequently the resulting lists have simultaneous positive passing fractions with probability bounded below by a constant. Their tests, including their pins, use $`O((\log m)^2)`$ positions. This fits (5).

## From detection tests to a whole interval

Choose the upper bound on $u$ small enough for [the seed embedding](embedding.md). On the interval $`[R',R'\cup U']`$, with probability $`1-o(1)`$ **all original pure groups of size above** $`D'`$ are constant. For a disjunction the chance of missing $`R'`$ is at most $`(1-u_0)^{D'}`$. For a conjunction choose a fixed $`D'`$-subset of its inputs. Its probability of being entirely present at the top of the interval is at most

```math
(u+Lk/m)^{D'} .
```

Indeed, sum over which points are required from the product mask and which from the independent union. Any specified $`d\le D'\le c`$ points occur in that union with probability at most $`(Lk/m)^d`$ by interpolation and assignment of distinct evaluation positions. Since $L$ is fixed, one choice of $C$ makes the two errors summable over $`O(m)`$ original slots with total $`o(1)`$. It suffices to use $`u+Lk/m\le 1-u_0/2`$ eventually. The choice of $C$ precedes that of $L$.

For a passing point in (5), its auxiliary pins and all other arguments of the tested restricted slots are fixed to their tested values throughout the interval. Each original slot of size at most $`D'`$ has restricted size at most $`D'`$ and cannot detect that point. All larger original slots are already constant on the interval. Hence on this interval the **entire vector** ignores each selected point for its own list. This conclusion holds even when several such bits are changed, by changing them one at a time. We have paid the exceptional probability before requiring success in (5).
