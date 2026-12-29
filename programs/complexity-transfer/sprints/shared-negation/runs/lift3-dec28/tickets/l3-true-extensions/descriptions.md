# An obstruction allowing Boolean descriptions at the merges

Use the [pinned words](pins.md) and the [masked subspace facts (7)](facts.md#facts). The test is on legal negative neighbors of a positive. A description may be wrong even at the positive itself.

**Claim.** Fix any description depth $`D_0`$. There is a constant $`\alpha\gt0`$, independent of $u$ and the physical degree, with the following property at all large orders. Fix a library of at most $`2^{n^\alpha}`$ Boolean descriptions, each of size at most $`2^{n^\alpha}`$ including its inputs. The connectives are arbitrary AND, OR, NOT of depth at most $`D_0`$ with unbounded fan-in for AND and OR. The inputs can be any (7) with allowance $`b\le n^\alpha`$, or arbitrary tables on at most $`n^\alpha`$ positions. Every mask, space and table is fixed per occurrence before drawing the center. The library may depend on the placement and the computation.

Choose $x$ uniformly in $K$, then a uniform $`k`$-subset $F$ of positions with $`k=\lceil n^{2\alpha}\rceil`$, and set $`y=x+\mathbf1_F`$. At all but a $`2^{-\Omega(n^{2\alpha})}`$ fraction of centers, **every** description $f$ in the library satisfies

```math
 \min_{a\in\{0,1\}}\Pr_F[f(y)\ne a]\le n^{-1/3}.                 \qquad (10)
```

This minimum is separate for each description and center. The conclusion holds for the entire library simultaneously at each such center. In particular the library cannot describe, even with error $`1/4`$ per state on that center's negative neighbors, all the intermediate bits of an exact binary computation. The depth bound applies only to the descriptions. There is no bound on the depth of the computation.

## Why the probes suffice

Each neighbor is a negative since $`1\le k\le h`$. At any fixed positive center let $`p_g`$ be the probability that a bit $g$ of the computation on a probe differs from its value at that center. Raw bits have $`p_g\le k/n`$ and constants have zero. A binary gate has $`p_g`$ at most the sum for its inputs, and a NOT preserves this probability. The correct output has $`p_g=1`$. The first gate in topological order reaching $`1/3`$ has $`1/3\le p_g\lt2/3`$. At this gate either constant has error at least $`1/3`$. Under (10) every description has error at least $`1/3-n^{-1/3}`$, strictly over $`1/4`$ for large $n$. This works even if the description is chosen separately at each center after the difficult gate is known. For positive computations it suffices to look at **any** successful trace. Include both inputs at a true AND and one chosen true input at a true OR. The same sum bound holds along this trace.

There is a version for purely logical justification. Allow assertions from the entire library as labels, even allowing arbitrary choice of them along a derivation tailored to $x$. In each step use up to $`n^\alpha`$ previous labels and a guard true at $x$ on at most $`n^\alpha`$ positions. The implication to the asserted label need only hold on these probes, even with exceptional fraction $`1/4`$ at each individual step. A label that is almost always false on the probes cannot be the first such label. Earlier ones fail on at most $`n^{\alpha-1/3}`$ of the probes together, and the guard fails on at most $`kn^\alpha/n`$. Adding $`1/4+n^{-1/3}`$ still gives less than one. Thus the final label cannot exclude every probe. Here the implication is from the **assertions**, with the guard. Information carried only by the set reaching the step must be included for this hypothesis to apply.

These tests concern a possible way of sharing across partial bases. Arbitrary overlap and changes of basis are allowed. For example a signed decision tree of depth $`\lfloor n^\alpha/4\rfloor`$ on the facts with arbitrary adaptive questions has a depth-three description by expanding accepting branches, within the size bound. Arbitrary shallow combinations of lists of alternative common spaces are allowed too. Merely recording the target membership at the root always works and is insufficient. For an implementation using only some described gates one can collapse a block between them to a single step if it reads few preceding bits and few raw positions, taking account of the resulting fan-in in the sum bound. There is no conclusion if substantial signed or positive subcomputations between those gates supply arbitrary extra bits.

## Replace the facts on the negative probes

Write $`t=\lceil n^{3\alpha}\rceil`$. In the notation of (7) and (8) replace a fact by the existence of a subspace of $`V_y`$ whose projection to the first summand $D$ has dimension at least $`\dim D-r`$ and whose union of used positions has size at most $`2t`$. This condition implies the fact, and is a DNF of width at most $`2t`$ and size $`n^{O(t)}`$. Indeed any successful such subspace persists on a cylinder fixing just the union of positions. Use all the resulting distinct cylinders. Their number is bounded by the count of small supports with bit assignments, irrespective of the number of witness spaces. We do not build this DNF as a physical subroutine.

If the fact holds and the replacement fails, the union over $`V_y`$ has size above $`2t`$. Averaging a uniform witness gives a mask of size at least $t$. In case some mask is in $`[t,n-t]`$, the pairing argument of [(9)](facts.md#a-single-changed-position) gives at least half of $`V_y`$ in the wider middle range. Otherwise at least half have masks larger than $`n-t`$ since translating a small mask by a large one gives a large one when the middle is absent. Thus a uniform element of $G$ is a witness of one of these two kinds with probability at least $`2^{-b-1}`$.

For each fixed element in the middle range the probability of being a witness is at most $`2^{-\lfloor t/3\rfloor}`$ by (4) and (8), conditioning on $F$. For a mask $I$ larger than $`n-t`$, condition instead on $x$. Equation (8) determines $`F\cap I`$ uniquely if possible, since two choices have difference supported on at most $`2k\le h`$ positions. The number of completions is at most $`\binom tk`$ since $`t\ge2k`$. Its ratio to $`\binom nk`$ is at most $`(t/n)^k`$. Averaging over the uniform element gives the bound per fact

```math
 \Pr_{x,F}[\text{replacement fails on a true fact}]
 \le 2^{b+1}\left(2^{-\lfloor t/3\rfloor}+(t/n)^k\right).        \qquad (11)
```

There are at most $`2^{2n^\alpha}`$ occurrences. By a union bound and Markov's inequality, except on a $`2^{-\Omega(n^{2\alpha})}`$ fraction of centers the probability of **any** mistaken replacement over the probe is below $`n^{-1}`$. This controls negations and interleavings of the tests too. Denote the replaced descriptions by $`\tilde f`$. They are ordinary constant-depth Boolean circuits on $n$ bits, of depth $`D\le D_0+O(1)`$ and size $`S\le 2^{n^{4\alpha}}`$, including expansions of the small tables. Increase the depth bound to at least two.

## Stability of the replacements

We give details because a bound on mean sensitivity alone would not justify the simultaneous choices. Write $`s_f(z)`$ for the number of sensitive positions of an ordinary Boolean function at $z$, those changing its value under a single flip. Choose $`\alpha\lt1/100`$ sufficiently small in terms of $D$ throughout.

**Uniform inputs.** By [Rossman, Theorem 6.1](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=6), for a circuit of depth $D$ of size $S$ one can leave each variable free independently with probability $`p\ge c_D/(\log(2S))^{D-1}`$, fixing the rest uniformly, with probability of decision tree depth at least $j$ bounded by $`\exp(-j)`$. We can ensure $`p\ge n^{-1/8}`$. Sample the fixed bits from a uniform full word $z$. If $`s_{\tilde f}(z)\ge n^{1/3}`$, then conditional on this word the expected number of sensitive positions retained is at least $`n^{5/24}`$. By the binomial variance bound at least $`\lfloor n^{1/6}\rfloor`$ are retained with probability at least one half. Any decision tree on the remaining variables must query all of those on the path at $z$. Hence

```math
 \Pr_{\mathrm{unif}}[s_{\tilde f}(z)\ge n^{1/3}]
 \le 2\exp(-\lfloor n^{1/6}\rfloor).                              \qquad (12)
```

**Transfer to the positive distribution.** Let $`q=\lceil n^{3\alpha}\rceil`$. For each fixed $`q`$-set $J$ the event that all its positions are sensitive has depth at most $`D+O(1)`$ and size at most $`2^{n^{5\alpha}}`$ by comparing the circuit with $q$ single changes. By [Harsha and Srinivasan, Corollary 14](https://arxiv.org/pdf/1604.08121v2#page=8), independence of order $`(\log S')^{O(D+1)}\log(1/\varepsilon)`$ suffices for error $`\varepsilon`$ at this depth and size $`S'`$. Set $`\varepsilon=2^{-n^{6\alpha}}`$. Choose $`\alpha`$ so small that $`4\alpha(D-1)\lt1/8`$ and $`5\alpha B_D+6\alpha\lt1`$, where $`B_D`$ is a sufficient fixed exponent in the corollary for the comparison circuits. This makes the required order below $h$. We use this for $`z=x+v`$ with **any fixed** translation $v$.

Average the sensitive-set event over uniform $J$. At uniform $z$ its probability is at most $`n^{-2q/3}+2\exp(-\lfloor n^{1/6}\rfloor)`$ by (12). At any $z$ with sensitivity at least $`\sqrt n`$ the conditional probability over $J$ is at least $`(1/(2\sqrt n))^q`$. Therefore

```math
 \Pr_x[s_{\tilde f}(x+v)\ge\sqrt n]
 \le (2\sqrt n)^q
 \left(n^{-2q/3}+2\exp(-\lfloor n^{1/6}\rfloor)+2^{-n^{6\alpha}}\right)
 \le n^{-q/8}                                                     \qquad (13)
```

for large $n$. Take the union over at most $`2^{n^\alpha}`$ descriptions and at most $`n^{k+1}`$ translations of weight at most $k$. The exceptional fraction is $`2^{-\Omega(n^{3\alpha})}`$. For each other center, expose the distinct flips in random order. At each prefix the next flip changes $`\tilde f`$ with probability at most $`\sqrt n/(n-k)`$. Thus $`f(y)`$ differs from the constant $`\tilde f(x)`$ with probability at most

```math
 n^{-1}+k\sqrt n/(n-k)\le n^{-1/3}
```

after removing also the exceptional centers of (11). This proves (10). There is no assertion of agreement between $`f(x)`$ and $`\tilde f(x)`$.
