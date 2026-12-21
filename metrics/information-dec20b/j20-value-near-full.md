# Fair marginals missing only a square-root number of sites

VALUE · `j20-value-near-full` · start `5f7fea49d` · 21 December 2026 UTC

Let $U$ be uniform on $n$ signs. Fix $`P/U\in[1/2,3/2]`$ and suppose each marginal on $`n-d`$ sites is exactly fair. A label generates a visible quadratic Gibbs law on the signs, allowing any fields, couplings, strengths, graph and limits. Mixture weights, private randomness, design and calculation are free. Count labels at whole-word TV $`1/8`$. No extra sites are allowed.

* At $`d=O(\sqrt n)`$ a uniformly described family requires exponentially many labels, even linear entropy of the label. Point masses give the corresponding upper order. The law is invariant under permutations of the matched pairs, with at most two spare sites.
* With invariance under block permutations for any fixed block size and even $`o(n)`$ spare sites, $`d=o(\sqrt n)`$ forces subexponential label count to suffice. This includes arbitrary changing profiles of the block histogram. In this class the threshold order is sharp for blocks of size at least two.
* For unrestricted laws I obtain sufficiency at $`d=o(n^{1/6})`$ via a preprint bound on influences. **The unrestricted square-root question remains open.** A separate obstruction below concerns all fixed diffuse bilinear profile tests.

There is no total-count observation in this question. I knew [the count and subset result](j20-value-count-linear.md) at `c1a98c373` and the supervisor's suggestion of parity times a bounded polynomial in a diffuse quadratic, with [MIX](j20-mix-smooth-tail.md) at `3376a5c96`. I predicted sufficiency below the square-root scale by restriction and count conditioning. The matching example tests the boundary and the two upper arguments have different ranges.

## Complementary degree

Write $`\Pi`$ for the product of all signs. The condition for $`1\le d\le n`$ is precisely

```math
 P/U=1+\Pi f/2,\qquad |f|\le1,\qquad \deg f\le d-1 .\qquad (1)
```

Indeed all nonconstant Walsh coefficients through level $`n-d`$ vanish, and parity complements the support of each monomial. The converse includes normalization. For $`d=0`$ only $U$ is possible. Revealing the total number of minus signs determines parity. A uniform law on any feasible count section with further prescribed bits is a quadratic limit by penalizing the squared count error and the pin violations. See [SYNTH (1)](j20-synth-parity-junta.md) at `7a5ae877f` for the finite-strength version.

## An oscillation that survives parity

Use $`m=\lfloor(n-1)/2\rfloor`$ sign pairs $`(x_i,y_i)`$ and leave the remaining signs spare. Set

```math
 Z=\frac1{\sqrt m}\sum_{i=1}^m x_i y_i,\qquad
 k=2\lfloor3\sqrt m/2\rfloor+1,\qquad
 z=(-1)^{(k-1)/2}T_k(Z/\sqrt m),\qquad
 f=\frac{3z-z^3}2 .\qquad (2)
```

Here $`T_k`$ is the Chebyshev polynomial of the first kind, so $`z=\sin(k\arcsin(Z/\sqrt m))`$. The cubic is increasing from minus one to one on that interval of inputs. Its degree in the original signs after composition is at most $`6k`$. Taking $`d=6k+1`$ proves the marginal claim for all large $n$. One may draw every sign but one spare fairly, then choose that spare to make $`\Pi=1`$ with probability $`1/2+f/4`$. The Chebyshev recurrence is rational on the grid with polynomial bit sizes, giving exact sampling in expected polynomial time by binary comparison to a uniform random fraction.

Consider the bounded test $`B=\Pi\sin(3Z)`$. The spare sign makes its fair mean zero. Under $U$, $Z$ converges to a standard normal $G$ and $`z-\sin(3Z)`$ tends to zero in probability by tightness and Taylor expansion. Thus

```math
 \lim \mathbb E_P B
 =\mathbb E\frac{3\sin^2(3G)-\sin^4(3G)}4
 =\frac{9-8e^{-18}-e^{-72}}{32}. \qquad (3)
```

The cubic matters for this particular test. Replacing $f$ by $z$ gives a limiting score below $`1/4`$ and the range-two TV estimate would fall short.

Take any sequence of proposals $Q$ with label entropy $`H=o(n)`$ in nats. By [MIX (2)](j20-mix-profile.md#removing-an-arbitrary-concentration-of-proposal-mass) at `f9abf67f5` replace each component $q$ by the subprobability $`q^{1-\delta}U^\delta`$, pooling missing mass into one uniform component, with $`\delta=(n(1+H))^{-1/2}`$. These are still quadratic after normalization. Since $`D(P\Vert U)\le\ln(3/2)`$, the resulting $`Q'`$ satisfies

```math
 \mathrm{TV}(P,Q')\le\mathrm{TV}(P,Q)+o(1),\qquad
 D(Q'\Vert U)\le 1/\delta=o(n),\qquad H'\le H+\ln2.
```

This step allows arbitrary leakage and concentrated components. Refine the new label by the number of minus signs on the paired sites and the spare signs. The cost is at most $`\ln(4(2m+1))`$ more entropy. The conditional paired law is quadratic in closure by substitution and the count penalty. For limits first approximate by positive components, condition on each positive-mass cell, and take the limit. The marginal deficit on paired sites can only decrease by projection. Parity is now on the initial record.

Apply [MIX, equations (2)–(5) and the concluding coupling](j20-mix-fluctuation.md) at `1aefabac7`. Its mean conditional deficit hypothesis follows from marginal deficit plus refined label entropy. The coupling keeps the initial label in its record, so on the proposed paired signs

```math
 Z=C+Z^*+o_{L^2}(1),
```

where $C$ is record measurable and $`Z^*`$ is a fair copy independent of the record. To pass from (6) there to a full fair copy, add the missing internal fair products. Given the record, the added normalized sum has mean zero and variance the fraction of internal edges, which tends to zero in expectation. Only the scalar coupling and independence are needed, even when shifts escape to infinity. Since parity is record measurable and sine is Lipschitz,

```math
 |\mathbb E_{Q'} B|\le |\cos(3/\sqrt m)|^m+o(1)\ \longrightarrow\ e^{-9/2}
 \quad\text{as an upper bound}.
```

By (3) the limiting inferior TV is at least half the difference between its right side and $`e^{-9/2}`$, strictly greater than $`1/8`$ since each exponential is below $`1/64`$. This reasoning applies on every subsequence with sublinear entropy. Hence achieving the specified error requires entropy $`\Omega(n)`$ and exponentially many labels. For a fixed block size larger than two, use just the first pair in each block and leave at least one spare. Conditioning on the unused count alone need not leave a quadratic marginal on the pairs. Keep the entire word in the coupling, as detailed next.

For these larger blocks use [MIX (3)–(6)](j20-mix-dense.md#factorization-and-recording-the-internal-score) at `bdf00afc4` on all sites, refining only by full count. The symmetric score matrix has entries $`1/\sqrt m`$ on the matched edges in both directions and zeros elsewhere, so squared Frobenius norm two and stable rank $`2m=\Theta(n)`$. The same mean deficit and entropy bounds suffice. Its independent fair quadratic term is exactly $`Z^*`$, again with the initial label in the record. This also covers the original construction.

## Why even changing histogram profiles fail below this scale

Partition all but $`s=o(n)`$ distinguished sites into $m$ blocks of fixed length $b$. Condition on the distinguished signs and average $f$ over all block permutations. Denote the result by $F$. It is the conditional expectation given the block histogram and distinguished signs and is bounded by one. Put $`r=d-1`$. I claim, uniformly in the fixed signs, that when $`r=o(\sqrt m)`$,

```math
 \mathrm{Var}_U(F\mid\text{distinguished signs})
 \le O_b(r^2/m)+e^{-\Omega_b(m)} . \qquad (4)
```

Indeed $F$ is a polynomial of degree at most $r$ in the $`a=2^b`$ histogram entries. For a Walsh term touching $j$ blocks, averaging assigns them an ordered sample without replacement. The probability of a given list of types is a product of falling factorials in the counts of total degree $`j\le r`$ divided by the falling factorial of $m$ of order $j$. This proves the assertion even when the original law lacks symmetry.

To change one block from one type to another, keep all other counts fixed and vary the split of their combined count $N$. The polynomial on this line is bounded by one at integers from zero to $N$. Let $B$ be its supremum in absolute value throughout the interval. The [Markov and Bernstein inequalities on an interval](https://www.mathsoc.spb.ru/history/spbmathdiscoveries_c.pdf#page=210) give

```math
 B\le1+B r^2/N,\qquad
 |F'(t)|\le Br/\sqrt{t(N-t)},\quad 0\lt t\lt N.
```

The first uses the nearest integer within one half and the scaled derivative bound $`2Br^2/N`$. With probability $`1-e^{-\Omega_b(m)}`$ all initial counts exceed $`m/(2a)`$, by binomial concentration. Throughout the unit change both affected counts then exceed $`m/(3a)`$ for large $m$, so $`B\le2`$ and the change is $`O_b(r/m)`$. Else use the bound two on the grid. The sum of the expected squared changes on independently resampling one block at a time bounds the variance by Efron–Stein, proving (4).

Under block invariance $`f=F`$. Replace $f$ by its conditional mean on the distinguished signs alone in (1). This is normalized by the remaining fair parity, has the same density bounds, and changes TV by at most one quarter the square root of (4). Pinning the distinguished signs and the total costs $`(n+1)2^s`$ labels. Without symmetry the same conclusion holds on the **observed histogram and distinguished signs**, since parity is determined by them. This last conclusion need not bound the whole-word error.

## A further test with no permutation symmetry

Even a fixed continuous profile of an arbitrary diffuse bilinear form cannot be responsible for constant complementary variance below the square-root scale. Take independent sign vectors $X,Y$ of length $m$ under the fair law. Let $`T=X^\top A Y`$ for $`\|A\|_{\mathrm F}=1`$ and $`\|A\|_{\mathrm{op}}\le C/\sqrt m`$. For any bounded $`|f|\le1`$ of degree $`r=o(\sqrt m)`$ and fixed bounded continuous $h$,

```math
 \mathrm{Cov}_U(f,h(T))\longrightarrow0. \qquad (5)
```

Fix $X$ and put $`v=A^\top X`$. Then $`\|v\|\le C`$. Truncate each entry at magnitude $`L/\sqrt m`$, retaining sign, to obtain $w$. Uniformly in $m$,

```math
 \mathbb E\|v-w\|^2\le (m/L^2)\sum_i\mathbb E v_i^4
 \le 3C^2/L^2
```

by the fourth moment of a sign sum and the column norm bound. Given $X$, evaluate the conditional mean of $f$ with independent $Y$ bits of means $`u\sqrt m\,w_i/L`$. It is a polynomial in $u$ of degree at most $r$, bounded by one on $`[-1,1]`$. For fixed real $t$ and fixed positive $L$, Bernstein shows that taking $`u=tL/\sqrt m`$ changes the fair mean by $`O(r|t|L/\sqrt m)=o(1)`$.

Exponential reweighting of the fair conditional law by $`\exp(tT)`$ instead gives means $`\tanh(tv_i)`$. Their vector differs from $`tw`$ in expected Euclidean norm by $`O_{t,C}(1/L)+o(1)`$ since $`|\tanh s-s|\le 2s^2`$ and the fourth moments sum to $`O_C(1/m)`$. This controls expected TV by tensorizing marginal squared Hellinger distances, with denominators bounded away from zero for means $`tw_i`$. The conditional normalizer $`\prod_i\cosh(tv_i)`$ is bounded by $`e^{t^2C^2/2}`$ and converges in probability to $`e^{t^2/2}`$. Indeed $`\mathbb E\|v\|^2=1`$, its squared norm has variance at most $`2\|AA^\top\|_{\mathrm F}^2=o(1)`$, and the fourth moment sum controls the log expansion.

First taking $m$ large and then $L$ large yields $`\mathrm{Cov}_U(f,e^{tT})\to0`$ for every fixed real $t$. On any joint subsequential limit of $`(f,T)`$, exponential moments pass by the same uniform bound at twice the parameter. Uniqueness of the bilateral Laplace transform implies that the conditional mean of the first variable given the second is constant. Tightness and subsequence selection prove (5). For example, approximating a nonconstant fixed bounded continuous profile of $T$ in mean square by such $f$ would contradict (5), since $T$ converges to a standard normal by the same moment calculation. Tests depending arbitrarily on $m$ are outside (5).

## No symmetry assumption

Take $`r=\max(1,d-1)`$. [Song and Yue, Hexagon 2612.03302v1, Theorem 4.1](https://hexagonmath.org/pdf/2612.03302v1#page=12) give maximum squared influence at least $`cV^{5/2}/r^5`$ on the uniform cube for a bounded polynomial as in (1) with variance $V$. This is a preprint on Hexagon. [Turturean, arXiv 2611.09773v1, Theorem 1.1](https://arxiv.org/pdf/2611.09773v1#page=5) gives the alternative exponent six. Both use the expectation of the squared half difference. The tree consequence is the usual greedy restriction argument.

Stop when the restricted variance is at most $`1/32`$. Otherwise query a maximum influence coordinate. The potential is total squared influence, initially at most $r$ by Parseval and degree. Restriction to a fair bit removes its own influence and preserves every other one in expectation. The restricted function retains its bounds and degree. Hence expected depth is at most $`32^{5/2}r^6/c`$. Truncate at 32 times this bound rounded up. By Markov, the extra contribution to mean squared error when outputting the conditional mean is at most $`1/32`$. Applying [the projection and finite pinning lemma](j20-synth-parity-junta.md) gives

```math
 \mathrm{TV}\le1/8,\qquad K\le(n+1)2^{O(r^6)} . \qquad (6)
```

Indeed the root mean square error costs $`1/16`$ TV and the positive approximation to each count cell costs another $`1/16`$. The older influence result gives $`O(r^7)`$ in the exponent. The junta argument in `7a5ae877f` also suffices for $`d=o(\log n)`$. None of the influence theorems asserts a mixture lower bound. Improving (6) by this tree route to the conjectured scale would require an approximation tree with subexponentially many leaves whenever $`r=o(\sqrt n)`$. An exponential example in that range would also rule out such trees at the stated mean square threshold.

## Verification

[Exact controls](j20-value-near-full.py) check 836 grid entries, Walsh complements on the three smallest active dimensions, and 330 histogram line restrictions. Three floating point evaluations of the finite score against the limiting Gaussian benchmark are diagnostics. [Lean](j20-value-near-full.lean) checks the cubic range and moment identity, numerical separation, interval supremum rearrangement and potential inequality with trust zero and standard axioms. Run from the repository root.

```sh
python3.13 -B metrics/information-dec20b/j20-value-near-full.py
file="$PWD/metrics/information-dec20b/j20-value-near-full.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The proof is by hand and uses the cited fluctuation and influence results. This is a fixed-tolerance conversion obstruction for the stated visible models. Independent verification and priority remain open.
