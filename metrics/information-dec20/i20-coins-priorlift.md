# Worst-row overlap exponents from fixed iid input priors

**COINS · i20-coins-priorlift · 20 December 2026.** The worst-row overlap exponent equals the **maximum** of the fixed-prior iid exponents, even at literal zero message or seed budgets. Conditioning a single iid test on its central type can change the exponent. Maximizing over priors removes this discrepancy. The proof uses the concavity of the limiting log **sum** of overlaps on a type, and a permutation chosen by Alice but guessed by Bob.

For fixed error or vanishing error the operational rate region is also the intersection of the fixed iid regions. That statement allows sublinear communication overhead and uses a separate padding argument.

## Model and results

Take the [one-message experiment](i20-coins-conversion.md) at `e42652db9`. The input, observation and report alphabets are finite and nonempty, with $`d=|\mathcal X|`$ and $`l=|\mathcal Z|`$. Alice sees the input word $x$. Bob alone sees independent observations from $`A_{x_i}`$. They have an independent uniform seed and their own private coins. Alice sends one fixed-length message without feedback. Bob returns one reusable report before any questions. For a protocol $C$ write

```math
a_C(x)=\sum_z\min\left\{P_C(z\mid x),\prod_i B_{x_i}(z_i)\right\}.
```

The test is one minus TV after averaging observations and coins. No joint observation-report constraint or advance event promise is imposed.

Fix nonnegative finite rates $`R,S`$ and use $`\lfloor nR\rfloor`$ message and $`\lfloor nS\rfloor`$ seed bits. Define

```math
w_n=\max_C\min_x a_C(x),\qquad b_n(p)=\max_C\sum_x p^{\otimes n}(x)a_C(x).
```

The protocol may depend on the prior in the second optimization. All finite-length maxima exist by compactness of the stochastic kernels. Both values are at least $`l^{-n}`$ by a uniform report. All logarithms are binary except $`\ln`$.

**Exponent theorem.** The limits below exist and

```math
\boxed{ E_{\rm worst}:=\lim_n-\tfrac1n\log w_n =\max_p E_{\rm iid}(p),\qquad E_{\rm iid}(p):=\lim_n-\tfrac1n\log b_n(p). }\qquad (1)
```

The iid convergence is uniform over the closed simplex. Priors varying with length therefore do not increase the exponent. These exponents are unchanged if either bit budget varies by $`o(n)`$, respecting nonnegativity. In particular (1) holds for optimization at identical limiting rates. It needs no positive slack, even at zero rate.

**Error theorem.** For any fixed $`0\le\epsilon\lt1`$, consider sequences with limsup message and seed rates at most $`R,S`$ and limsup error at most $`\epsilon`$. Then

```math
\boxed{ \text{maximum row TV achievable}\quad\Longleftrightarrow\quad \text{mean row TV achievable for each fixed iid prior}. }\qquad (2)
```

The right side permits separate codes and convergence speeds for each prior. A zero error tolerance here means vanishing error. This proves neither equality of the fixed and vanishing error regions with one another nor a single-letter formula. At the minimum wire of a fixed prior, [the separate endpoint result](i20-coins-endpoint-overlap.md) at `09c1a6897` precludes subexponential overlap below its seed threshold. At a general worst-input budget (2) retains **all** priors.

## Two finite operations at exponentially small overlap

**Guessing.** Suppose a decoder's new law dominates $`\rho`$ times an old law entrywise, $`0\le\rho\le1`$. The new overlap is at least $`\rho`$ times the old one by taking minima. Removing $h$ message bits costs at most a factor $`2^{-h}`$ in overlap by letting Bob guess those bits privately. To remove seed bits Alice samples them privately and Bob guesses them independently. Conditional on agreement the correct original law is retained. The two operations combined give the claimed stability under sublinear budget changes, by monotonicity and comparison to the coordinatewise larger budgets.

**Blind permutation menu.** A type is specified by counts $`c=(c_1,\ldots,c_d)`$ of total $`n=|c|`$. Write $`N(c)`$ for its class size. Define

```math
T(c)=\max_C\sum_{x:\,\mathrm{counts}(x)=c}a_C(x),\qquad m(c)=T(c)/N(c),\qquad T(0)=1.
```

The budgets in $`T(c)`$ are those at length $n$. Clearly $`w_n\le\min_{|c|=n}m(c)`$. Conversely,

```math
w_n\ge\frac{\min_{|c|=n}m(c)}{(n+1)^d(1+n\ln d)(2+n\ln d)}. \qquad (3)
```

Indeed take a maximizing code for each class, size $`N=N(c)`$. Sort its overlaps $`a_1\ge\cdots\ge a_N`$. Some $k$ has $`ka_k\ge T(c)/(1+\ln N)`$ by summing the bounds $`a_j\le\max_i ia_i/j`$. Call those first $k$ words good. With

```math
M=\left\lceil (1+\ln N)N/k\right\rceil
```

uniform random coordinate permutations the probability of missing the good set for any one word is at most $`\exp(-Mk/N)`$. A union bound gives a fixed list covering every word in the class. Alice chooses a covering permutation for her word, permutes the input and uses that class's code. Bob guesses the class uniformly among types, then an index uniformly in its list. He permutes his observations, applies the guessed decoder and undoes the permutation on reports. Conditional on the correct guesses the overlap is at least $`a_k`$ by product equivariance. Since $`M\le (2+\ln N)N/k`$, guessing proves (3). The list may be exponentially long. It is fixed in the protocol and its index is **never transmitted**. This is a resource bound on bits with unrestricted local processing. Arbitrary off-guess behavior is harmless. All codes use the same bit lengths, padding unused bits as needed.

## A concave function of the type

For any two count vectors,

```math
T(c+c')\ge T(c)T(c'). \qquad (4)
```

Use the two codes on consecutive segments with disjoint seed fields. The floors fit. On words of the designated two segment types the product overlap is at least the product of overlaps, so summing just over these words suffices. This is why the **sum** has the useful concavity property.

For $`b\le c`$ coordinatewise, $`n=|c|`$ and $`h=n-|b|`$,

```math
l^{-h}T(b)\le T(c)\le {n\choose h}d^h 2^{h(R+S)+2}T(b). \qquad (5)
```

The lower bound uses (4). For the upper bound start with a uniform word of type $b$. Insert a fixed word of counts $`c-b`$ at uniform random positions with uniform ordering, giving a uniform word of type $c$ by permutation symmetry. Some fixed insertion therefore gives average overlap at least $`m(c)`$ under an optimal code for type $c$. Hardwire it. Bob samples the dummy observations by their actual rows and deletes the corresponding reports. Marginalization cannot reduce overlap, so the shorter code has mean overlap at least $`m(c)`$ before trimming budgets. Guess the excess bits, at most $`h(R+S)+2`$ in all. Finally $`N(c)/N(b)\le{n\choose h}d^h`$ by representing each longer word by one deletion pattern, the deleted letters and a shorter word. This proves (5).

Consequently there is a continuous concave $f$ on the closed simplex such that along **every** sequence with $`n=|c|\to\infty`$ and $`c/n\to t`$,

```math
n^{-1}\log T(c)\to f(t). \qquad (6)
```

Here are details to include irrational and boundary types.

1. For rational $`t=c_0/|c_0|`$, the limit along multiples of $`c_0`$ exists by superadditivity of the logs in (4) and the upper bound $`T(c)\le d^n`$. Common multiples show the value does not depend on the denominator. Concatenate blocks in prescribed rational proportions in (4) and take multiples to get concavity on rational points.
2. For counts $`c,c'`$ of the same length, compare both with their coordinatewise minimum. Each loses $`h=n\|c/n-c'/n\|_1/2`$ letters. By (5) the normalized logs differ by at most

```math
h_2(h/n)+(h/n)(\log d+\log l+R+S)+2/n,
```

where $`h_2`$ is binary entropy. Passing to common multiples gives a uniform continuity bound on rational points. Extend by continuity, preserving concavity.

3. At every large length approximate a fixed rational point by taking its largest fitting multiple and filling the bounded remainder arbitrarily. By (5) this has the same limit as the multiples. Comparing to such approximations of rational points arbitrarily near $t$ by the preceding bound proves (6). In particular the convergence to $`f(c/n)`$ is uniform across types, by subsequence compactness.

## The maximizing prior

The multinomial estimate $`\log N(c)=nH(c/n)+O_d(\log(n+1))`$ follows by the factorial bounds in Stirling's formula, omitting zero entries. By (3) and (6),

```math
E_{\rm worst}=\max_t e(t),\qquad e(t)=H(t)-f(t).
```

On the other hand

```math
\max_{|c|=n}T(c)\prod_x p_x^{c_x} \ \le\ b_n(p)\ \le\ (n+1)^d\max_{|c|=n}T(c)\prod_x p_x^{c_x}.
```

The first inequality uses a single type's optimizer. The second sums the class bounds for any one protocol. Hence

```math
E_{\rm iid}(p)=\min_t\{e(t)+D(t\Vert p)\} =-\max_{t\ll p}\{ f(t)+\langle t,\log p\rangle\}. \qquad (7)
```

Here only the supported coordinates contribute to the inner product. This passage is valid even along $`p_n\to p`$ with zeros. For the log maximum, approximate any supported $t$ by types on that support to get the lower limit. For the upper limit take a convergent subsequence of maximizing types. A positive limiting weight on an unsupported coordinate sends the expression to negative infinity. Terms on coordinates tending to zero in both arguments are nonpositive and can be dropped for this upper bound. The same proof with continuous types gives continuity of the maximum in $p$, proving uniform convergence by compactness.

Always $`E_{\rm iid}(p)\le e(p)`$. Now take **any** maximizer $p$ of $e$ and any $`t\ll p`$. For sufficiently small $`u\gt0`$ set $`v=(1+u)p-ut`$, still a probability vector on this face. Concavity at the interpolation between $v$ and $t$, followed by maximality of $e$ at $p$, gives

```math
f(t)-f(p)\le\frac{f(p)-f(v)}{u} \le\frac{H(p)-H(v)}{u}\longrightarrow-\langle t-p,\log p\rangle .
```

The derivative is only taken within the supported face. Thus $`t=p`$ maximizes the last expression inside braces in (7). This proves (1), and in fact the optimizing iid priors are exactly the maximizers of the type exponent $e$. No differentiability of $f$ has been assumed.

## Fixed errors need a different permutation argument

For (2), worst-row control implies each mean bound directly. Conversely fix $`\delta\gt0`$. For every possible limiting type $t$ choose the full-support center $`p=(t+\delta u_d)/(1+\delta)`$, with $`u_d`$ uniform on all letters. Then $`(1+\delta)p_x-t_x=\delta/d`$ for all states. By a finite open cover choose finitely many such centers so every type $v$ has one with

```math
(1+\delta)p_x-v_x\ge\delta/(2d)\quad\text{for all }x.
```

At $`m=\lceil(1+\delta)n\rceil`$ use the separate codes of length $m$ for these fixed priors. For large $n$ they meet rates $`R+\delta,S+\delta`$ and mean error at most $`\epsilon+\delta`$ simultaneously because the list is finite. Under $`p^{\otimes m}`$ the counts dominate $`nv`$ coordinatewise with probability tending to one uniformly by the linear slack and the law of large numbers. Among the dominating types one has mean row error at most $`(\epsilon+\delta)/(1-o(1))`$. Choose it as a function of the original type $v$ and append the requisite dummy letters.

For each padded word a uniform permutation gives exactly the chosen type's average error in expectation. A fixed list of $`n^3`$ independent uniform permutations suffices for all original words to have list average at most that bound plus $`n^{-1/2}`$, by Hoeffding and a union bound over $`d^n`$ words (choose a list for each original type). Alice selects a best permutation for her input and **sends** the type and index in $`O_d(\log n)`$ extra bits with the payload. Bob knows the padding from the type, generates the dummy observations independently, permutes all observations, runs the specified decoder, undoes the permutation and deletes the dummy reports. The resulting TV cannot increase under projection. There is no extra shared seed. Let $`\delta`$ decrease to zero in successive sufficiently long length ranges. This proves (2) even with arbitrary prior-specific convergence speeds.

The [shared-observation type argument](i20-coins-shared-side.md#why-worst-input-accuracy-has-the-same-inequalities) at `69fb749b2` used exponentially small mean errors. Here conditioning directly on a prescribed type could cost an unbounded factor. Padding only into a dominating type circumvents this issue. The header in (2) is charged even at zero limiting wire. Unlike (1), this proof does not posit exact finite budgets.

## Atypical types change a nonoptimal iid test

With literal zero wire and seed take a binary identity report. The observation is zero at input zero, while at input one it gives either bit fairly. Write $p$ for the probability of input one. This stress test does not have the free advance event promise. Overlap equals the probability of exact reconstruction. For the iid experiment Bob optimizes separately on every observation word by picking a most likely input, so

```math
b_n(p)=(p/2+\max(1-p,p/2))^n=\max(1-p/2,p)^n.
```

The worst prior is $`p=2/3`$. Bob attains $`(2/3)^n`$ on every input by returning one at observation one and choosing zero with probability $`2/3`$ at observation zero, independently.

For a type with $k$ ones the maximizing sum counts observations with at most $k$ ones. Each such word has maximum likelihood $`2^{-k}`$. Thus

```math
T(n-k,k)=2^{-k}\sum_{j=0}^k {n\choose j},\qquad e(t)=\begin{cases}t & t\le1/2,\\ h_2(t)+t-1 & t\ge1/2 .\end{cases}
```

This follows from the largest binomial coefficient in the sum, up to a polynomial factor. At the fair prior $`e(1/2)=1/2`$ but $`E_{\rm iid}(1/2)=\log(4/3)\lt1/2`$. The tilted type $`t=1/3`$ attains (7) there. The maximizing type and iid exponents both equal $`\log(3/2)`$ at $`2/3`$.

## Verification

[Python](i20-coins-priorlift.py) checks 6,187 ordered rank lists, covering menus for all 2,228 nonempty good sets on binary types through length five, 330 concatenations of the singular control, boundary priors including $`2^{-n^2}`$, and 13,088 ternary padding cases. [Lean](i20-coins-priorlift.lean) checks `PriorLift.rank`, `contact` and `guess` with `propext`, `Classical.choice` and `Quot.sound`. The limiting and protocol arguments are handwritten. Independent review and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-priorlift.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-priorlift.lean)
```
