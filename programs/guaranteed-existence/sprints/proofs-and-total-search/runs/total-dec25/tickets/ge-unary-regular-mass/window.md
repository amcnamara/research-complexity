# From local signed observations to a price at every width

**Candidate sufficient condition.** Take a normalized signed law $`\mu`$ on finitely many raw bits. Given the entire raw assignment, generate Boolean outputs from independent coins. This conditional experiment is a genuine probability law even on inputs of negative signed weight. It is fixed for all tests. The following conditions suffice.

1. Each output uses a nonempty set of at most $w$ raw coordinates, and each raw coordinate belongs to at most $D$ such sets. Conditional on the raw assignment, outputs with pairwise disjoint sets are jointly independent. Every output takes each value with probability at least $1/4$ on every raw assignment.
2. For a cutoff $`q\ge1`$, assume for every $T$ of at most $2wq$ raw coordinates that the sum of absolute cell weights satisfies $`\|\mu_T\|_1\le C\exp(\eta |T|)`$ with $`\eta\ge0`$.
3. Let $`\nu`$ be the induced signed law on the outputs. Assume every violation refinement of width at most $q$ has absolute value at most $`\delta`$ under $`\nu`$.

Put $R=wD$, $b=1-1/(8R)$ and $`\rho=\exp(w\eta)(1+b^2)/2`$. The conclusion is useful when $`\rho\lt1`$. Define a **single** signed output law $`\nu_*`$ by keeping all sign moments through $q$ and setting all higher sign moments to zero. The sign of bit $`y_i`$ is $`(-1)^{y_i}`$. Its products form the Walsh basis, so this prescription is consistent and normalized.

The low violation prices remain bounded by $`\delta`$. In addition **every** output cube $W$ of width $t$, with arbitrary prescribed values, satisfies

```math
|\nu_*(W)|\le4C(t+1)\rho^t .
\qquad (5)
```

Thus if $`\delta`$ is exponentially small in $q$, $C$ is constant and $`\rho`$ is a fixed number below one, **all** violation refinements have exponentially small absolute value in $q$. In particular, for any one vector with $`\sum_W c_W W=1`$ pointwise, triangle inequality gives an exponential lower bound on $`\sum_W |c_W|`$ without any bound on the number of terms or their degrees.

## Keep cancellation inside a sign layer

Given the specified values in $W$, let $`Y_i`$ be $+1$ on agreement and $-1$ on disagreement. Number the tested positions from one through $t$. For each $`j\le\min(t,q)`$ let $`A_j`$ be the average under $`\nu`$ of the sign product on a uniform $j$-subset of these positions. Expanding each literal as $`(1+Y_i)/2`$ gives

```math
\nu_*(W)=2^{-t}\sum_{j=0}^{\min(t,q)}\binom tj A_j .
\qquad (6)
```

Bounding each sign product separately would lose cancellations at this step. Instead put $`r=\min(j,t-j)`$ and $s=2r$. Choose a uniform pool of $s$ positions, then a uniform half of this pool. If $`j\gt t/2`$ also include every position outside the pool. This procedure gives a uniform $j$-subset by symmetry and its size. The number of positions needed even **before** picking the half is $`j+r\le\min(t,2q)`$, counting the compulsory positions too. Thus their joint behavior needs at most $`w\min(t,2q)`$ raw coordinates. This is the reason for the factor two in the second hypothesis.

Fix the pool, the raw values on those coordinates and a realization of all relevant coins. With $a$ plus signs and $d$ minus signs in the pool, $a+d=s$, the half-sample average is

```math
\frac{[z^r](1+z)^a(1-z)^d}{\binom{2r}{r}} .
\qquad (7)
```

The compulsory positions contribute just an additional sign. This coefficient is a binary Krawtchouk polynomial. Pair $`\min(a,d)`$ opposite factors to make $`1-z^2`$. The numerator has absolute value at most $`2^{\max(a,d)}`$ by summing the absolute coefficients of the remaining factors multiplicatively. The denominator is at least $`2^s/(s+1)`$ since the middle coefficient is largest. The absolute average is at most $`(s+1)2^{-\min(a,d)}`$, also when $s=0$.

## Average over coins, then over the raw law

Inside the pool take a maximal collection of positions with disjoint raw sets. It has size $`h\ge s/R`$. Every pool position intersects the union of these sets, which has at most $wh$ coordinates, each used at most $D$ times. This is the [packing estimate](../ge-unary-three/Split.lean) at `d4337517778b933262517898188bfa71777b55a6`. No independence of the other positions is needed.

For fixed raw values the selected signs are independent. Each has probability $`p_i\ge1/4`$ of being positive. Since $a$ counts all positive signs,

```math
\mathbb E_{\rm coins} 2^{-a}\le
\prod_{i\ \mathrm{selected}}(1-p_i+p_i/2)\le (7/8)^h .
```

The same calculation holds for $d$. Use $`2^{-\min(a,d)}\le2^{-a}+2^{-d}`$. Bernoulli's inequality gives $`b^R\ge7/8`$ and hence $`(7/8)^h\le b^s`$. The extra compulsory signs, if present, have magnitude one even if their coin outcomes are correlated with the pool. Thus the absolute conditional mean costs at most $`2(s+1)b^s`$.

The coins here can be sampled on the union of raw coordinates just counted, since each output is a function of its stated raw inputs and the coins. Now integrate this bound against the absolute cell weights of that marginal. Average over the pool. The result is

```math
|A_j|\le 2C(t+1)\exp(w\eta t)\, b^{2\min(j,t-j)} .
\qquad (8)
```

Finally, extend the nonnegative bound in (6) to all $j$ and use

```math
\sum_{j=0}^t\binom tj b^{2\min(j,t-j)}
\le \sum_{j=0}^t\binom tj ((b^2)^j+(b^2)^{t-j})
= 2(1+b^2)^t .
\qquad (9)
```

This proves (5). The argument uses low raw marginals only for the samples inside (6). It places no bound on the variation of the full law or on arbitrary alternative completions.

## Where a late cutoff fails on the actual formula

The [occurrence gadget](../ge-unary-three/four.md#relays-and-exactly-three-literals) has an enforcer with the clause $`t\lor\neg a\lor\neg d'`$. The usual consistent extension sets every enforcer bit to one. Suppose one first extends the law by these constants and **then** retains its sign moments only through $q$. Test $t=0$ and $2q$ ones on distinct enforcer bits including $a,d'$, choosing extra enforcers as needed. This is an actual violation refinement whenever enough such positions exist, as for the linear cutoff used here on the cubic family. Its original value is zero. Under this late cutoff it is

```math
2^{-2q-1}\sum_{j=0}^q\left(\binom{2q}{j}-\binom{2q}{j-1}\right)
=2^{-2q-1}\binom{2q}q
\ge \frac{1}{2(2q+1)} .
\qquad (10)
```

The negative-index coefficient is zero. This control removes the conditional randomness of each observed bit. It rules out exponential rescaling of this completion for a linear cutoff. It gives no small proof. Applying the cutoff **before** the constant extension keeps this entire family of violations at value zero.

## Checks

[Window.lean](Window.lean) checks the paired coefficient bound, middle denominator, normalized half-sample estimate, layer summation and independent product estimate. The five printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. [window.py](window.py) compares direct sign sums with two-stage sampling on 23,821 triples of counts and degrees through width 40. It tests 256 extremal independent bias profiles and (10) for cutoffs one through 100. The conditional sampling argument, choice of marginals and use on every signed identity are hand proofs.

```sh
python3 -B window.py
file="$PWD/Window.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
