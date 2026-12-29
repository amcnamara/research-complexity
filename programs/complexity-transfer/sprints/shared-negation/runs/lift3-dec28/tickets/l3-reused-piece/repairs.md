# Direct repairs of expensive negative labels

**Candidate · the first test with a changed promise.** The [first failure](survival.md#the-first-failed-move) rules out retaining the original rows. Here is a separate limit even if **every later class and exterior changes**. On the reviewed seven-rank selector, moving into a one-port repair of any member of a common hard negative label class costs $`\Omega(T)`$ rank when the required monotone cost is exponential in $T$. No hypothesis on dependencies of the top is needed at that scale.

Keep the fixed host, cost, group bounds and notation of [the two band tests](bands.md) at `f3e6fca3d0fe778960b04fd5000635d19d7991d1`. At a reached top $z$ let $Y$ be a class of negatives physically below $z$, against which separation of some positive set under $z$ needs more than $L$ monotone gates. Let $n$ bound the number of groups where **some** member of $Y$ differs from $z$, including fixed differences. All other groups agree with $z$ on every port. Suppose $p$ on $Y$ has integer span at most $`s_0`$ (zero for one label). Pick **any** $`y\in Y`$ after seeing the circuit and classes. Save any positive $`z'\subseteq z`$ with $`|z'\setminus y|\le b`$. This includes imposing any further deletions after adding $b$ repair ports. Require a strict drop on the physical sequence, with no demand that $y$ itself witness it.

## Charging the step

Suppose a monotone test of price at most $L$ separates every positive below $z$ from members of $Y$ with rank loss at most $d$. Then

```math
 r(z)-r(z')\ \ge\ d-5-7s_0-\rho b. \qquad (5)
```

Indeed, at least one member $`v\in Y`$ must have $`r(z)-r(v)\ge d+1`$. The interval of actual labels gives $`r(y)\le r(v)+7s_0+6`$ even for an exceptional choice of $y$. Adding $b$ ports affects at most $b$ group hulls, each of dimension at most $`\rho`$. Deletion cannot increase rank. These facts give (5). In particular a gap between the label of the chosen negative and that of its repair is fully paid. A condition on a *single* hard label is important here. A cheap exceptional label can be pooled with expensive ones to invalidate this inference without the span term.

The positive parts of the right sides of (5) sum to at most $`\rho F`$ along the **same** descending chain by (4), with $F$ distinct deleted physical ports. Use different cutoffs, price thresholds, groups allowed to change, promises and exteriors at each step if desired. Even returning to an earlier set of owners cannot undo a rank loss. The inequality only limits steps of the specified kind. It does not require the whole surviving comparison to arise from the same class as the chosen repair.

## Three cutoffs

With the bounded-degree property of [the negative test](bands.md#a-monotone-test-for-negatives-near-the-current-rank), use $`d=\Theta(\ell)`$ at $`L=P^8`$. For $`s_0+b=o(\ell)`$ this permits $`O(F/\ell)`$ direct steps.

For an **arbitrary top** use every subset of the $n$ groups of size at most $d$, in place of connected sets. Check nonempty lists, then require that on each subset some restriction of a point of $`\mathcal S(z)`$ lies in all of the input hulls there. This is increasing in the physical word. Any positive passes. For a word of rank loss at most $d$ with nonempty lists, the entire set of changed hulls has size at most $d$. The test on precisely that subset supplies a common point since every other hull agrees with the top. The case of no changes needs no new point. This rules out all such negatives. Counting the incidences of an enumerated tuple and its conjunction, the price for $`1\le d\le N`$, $`N\ge n`$, is

```math
 O\!\left(P+\sum_{j=1}^d \binom{N}{j} j 2^{\rho j}\right)
 \le O\!\left(P+d(2^\rho eN/d)^d\right).
 \qquad (6)
```

For the sum of the binomial coefficients multiply by $`(d/N)^d`$, bound by $`(1+d/N)^N`$, then use $`e^d`$. Enumeration uses only the fixed top. No algorithm for selecting the tests on varying circuit inputs is charged.

* For $`L=P^8`$ put $`N=\max(n,\lceil\ell\rceil)`$ and $`u=\log_2(2+N/\ell)`$. Take $`d=\max(1,\lfloor c\ell/u\rfloor)`$ for sufficiently small fixed $`c\gt0`$. For $d=1$ the cost is $O(P)$ using $`N\le P`$ (take $n$ at most the total group count). Otherwise $`d\ge c\ell/(2u)`$ and
  $`d\log_2(2^\rho eN/d)\le (c\ell/u)(\rho+\log_2(2e/c)+u+\log_2 u)`$.
  Choosing $c$ sufficiently small bounds the exponent by $`4\ell`$, so (6) fits. In particular logarithmic support gives a logarithmic charge even with arbitrary dependencies. With unrestricted linear support at the polynomial price, this estimate alone can become vacuous in (5).
* For $`L=2^{\varepsilon T}`$ with fixed $`\varepsilon\gt0`$, $`T\ge C\ell`$ and $`n\le C_1 T`$, take $`N=\lceil(C_1+1)T\rceil`$ and $`d=\lfloor c'T\rfloor`$. The exponent per owner in (6) is bounded by $`c'(\rho+\log_2(2e(C_1+2)/c'))`$ for large $T$. Take this below $`\varepsilon/2`$ and $C$ large enough to absorb the linear term. Thus (5) charges $`\Omega(T)`$ even for the best single repair of a one-label class, or for $`s_0+b=o(T)`$. On a piece with $F=O(T)$ only $O(1)$ such steps are possible. For varying sizes the sum of the sizes on these steps is $O(F)$ with uniform constants.

The stable columns and the re-extracted hard labels in [the survival proof](survival.md#one-law-for-every-future-top) meet the exponential price and support assumptions at their respective tops. Thus the [linear trajectory](seven.md) cannot be recovered by directly repairing an expensive opposing label at each step. Its comparison negatives have cheap individual tests. Their role is to enforce the order while the original hard promise survives below other inputs.
