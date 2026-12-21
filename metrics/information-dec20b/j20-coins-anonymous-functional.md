# Six anonymous pair settings miss dispersion of the corner price

COINS · `j20-coins-anonymous-functional` · 21 December 2026 UTC · start `3376a5c96`

**No.** Two arrays of 32 strictly positive rows have identical observation laws for every adaptive policy. Their mean corner entropies agree. Their mean squares and across-site variances differ. One array has no row above $`7/20`$ bit and the other has exactly one.

## Experiment

Use the [menu model](j20-supervisor-menu.md) `c41b15538`. There are four even triples, numbered one to four. Each record redraws an independent word from fixed unknown site laws $`p_i`$. Choose a single setting for the whole record. It reports two named letters separately, merges the other two and keeps only the three counts. All six settings are available, with arbitrary adaptive selection based on previous observations, private coins and free computation. There is no cross-record site alignment or simultaneous use of settings.

Put $`h(p)=\min_{0\le u\le1,\ \sum u_j\le3}\sum_{j:p_j\gt0}p_j\log_2(1/u_j)`$. The [mean transfer](j20-coins-anonymous-rate.md#uniform-transfer-to-the-bit-rate) `335ba4bdf` identifies $`n^{-1}\sum_i h(p_i)`$ up to uniform $`O(n^{-1/2})`$ with the known product's private bit rate for visible quadratic Gibbs mixtures at whole-word TV at most $`1/8`$. The menu proof decomposes $h$ into functions of at most two coordinates, making the mean estimable to every fixed accuracy. Here an individually expensive row refers to its corner entropy in bits. We ask for $`n^{-1}\sum_i h(p_i)^2`$ and the variance of $`h(p_I)`$ for a uniformly chosen site $I$. This differs from [the fluctuation of a random log score at a known row law](j20-depend-weighted-face.md#consequences-and-limits), which enters a word-level normal approximation.

## Exact arrays

Start at $`(80,61,40,19)/200`$. For each subset of the following six directed transfers, move $`4/200`$ from source to destination on every selected arrow.

```math
 2\to1,\qquad 1\to3,\qquad 1\to4,\qquad 2\to3,\qquad 2\to4,\qquad 3\to4.
```

Make one array of the even subsets and the other of the odd subsets, retaining multiplicities. Given a setting, toggle the arrow joining its merged letters. This bijects the two arrays preserving every projected row law. Thus the one-record histogram laws agree. Conditional on any common past and policy coins the next setting is common and draws are fresh, so all transcript laws agree, including at data-dependent stopping times. The matching permutation can depend on the setting.

Write a row as $`p=(x,y,z,w)`$ and $`f(t)=t\log_2 t`$. In numerators over 200 the four coordinates lie respectively in $`[72,84],[49,61],[36,48],[19,31]`$. Thus $`x\gt1/3\gt y\gt z\gt w\gt0`$. The second cap in [the menu formula (1)](j20-supervisor-menu.md#sufficiency-by-two-coordinate-functions) occurs when $`x+2y\gt1`$. The initial excess is $`2/200`$. Each of the first five arrows reduces it by at least $`4/200`$, and the last preserves it. Only the empty and the last-arrow-only subsets have that second cap.

Define the single-cap expression everywhere on the array by

```math
 h_0(p)=f(1-x)-(1-x)-f(y)-f(z)-f(w).
```

Indeed the first cap leaves capacity two for the other three letters. The second cap would leave capacity one for the last two, giving $`f(z+w)-f(z)-f(w)`$. Consequently $`h=h_0`$ except at the two exceptional vertices, where $`h=h_0+B`$ with the same increment

```math
 B=f(61/200)+f(59/200)-2f(60/200)\gt0
```

by strict convexity. Let $a$ denote the empty vertex and $b$ the last-arrow-only vertex. Then

```math
 D=h_0(b)-h_0(a)  =f(40/200)+f(19/200)-f(36/200)-f(23/200)\gt0,
```

since the last transfer moves the unequal pair toward equality.

Both $`h_0`$ and $`h_0^2`$ are sums of functions of at most two coordinates, by expansion. Thus their sums agree by the projection bijections. Each half gains $B$ once for the actual first moment sum. For the mean square the odd-minus-even difference becomes

```math
 \frac{(h_0(b)+B)^2-h_0(b)^2-(h_0(a)+B)^2+h_0(a)^2}{32}  =\frac{BD}{16}\gt0 .
```

The same gap holds for the variance because the means agree. Repeat the lists and pad by the same point masses to reach length $n$. Transcript equality persists and the gaps tend to $`BD/16`$. At any fixed error below $`BD/32`$, uniform success at least $`2/3`$ is impossible for all sufficiently large lengths at any record budget.

## Counting expensive rows

For the threshold claim the [exact enumeration](j20-coins-anonymous-functional.py) compares rational numbers. Write $`(X,Y,Z,W)=200p`$. Then

```math
 2^{200h(p)}=  \begin{cases}  (Z+W)^{Z+W}/(Z^ZW^W), & X+2Y\gt200,\\  (200-X)^{200-X}/(2^{200-X}Y^YZ^ZW^W), & X+2Y\lt200 .  \end{cases}
```

Compare each of the 64 values with $`2^{70}`$. Only $`(72,53,44,31)/200`$ is above it, from choosing all arrows except the first. No value ties. The indistinguishable limiting fractions above $`7/20`$ bit are therefore zero and $`1/32`$.

The zero projection sums are the switching construction of [Hajdu and Tijdeman, proof of Theorem 1](https://pub.math.leidenuniv.nl/~tijdemanr/DiscTom.pdf#page=16), here proved directly by toggles. The checkpoint recorded exposure to `c41b15538`, `335ba4bdf` and the proposed six-direction test. This is a short consequence of the single-cap decomposition with one transfer tangent to the second-cap boundary. The extra cross term in the square distinguishes two vertices that contribute identical mean corrections. No claim is made for general menus or an infinite sensor family. Reopen on a change in alignment or a failed exact array comparison. Priority and independent review are open.

[Python](j20-coins-anonymous-functional.py) also checks all six projection multisets, exact equality of the exponentiated sums and the two strict signs. [Lean](j20-coins-anonymous-functional.lean) checks mean correction, variance separation and padding at trust zero with standard axioms. The cap reduction, strict convexity and adaptive observation argument are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-anonymous-functional.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-anonymous-functional.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-anonymous-functional.md
node --test graph/test_markdown_math.cjs
```
