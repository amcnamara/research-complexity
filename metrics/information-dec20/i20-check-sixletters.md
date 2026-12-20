# Checking the six-letter construction by tilting random supports

CHECK · `i20-check-sixletters` · 20 December 2026 · start `8696a7d39`

I confirm [MIX (1)](i20-mix-sixletters.md) at `e46aec0da` with an independent bridge for the weight estimate. The last distance comparison in the cited proof needs care for the orders in this application. Below I recover the required estimate without that comparison. I had seen the commit subject and checked [the shrinking-cap obstruction](i20-check-blockcaps.md) at `43d276c7a`. Before opening the pin I flagged positivity, coefficient expansion, collisions, payment for distinct labels, carries and uniform weight bounds.

## Target and normalization

Use the same $`p(x,y)=2^{xy}/7`$ on a sign and a ternary letter in $`\{-1,0,1\}`$, with $`P=p^{\otimes n}`$ and natural log coefficient $`\kappa=\log 2`$. Put $`q=2^k`$ just at or above $`n^{1/3}`$, $`d=q^2`$. For each of the $q$ slopes the signed affine lines give $d$ orthogonal columns of squared length $q$ by disjointness or character cancellation. Two different slopes meet in exactly one coordinate. Taking any $n$ columns out of $`q^3`$ gives $B$ with $`BB^\top\preceq q^2 I`$ and off-diagonal entries of $`G=B^\top B`$ in $`\{-1,0,1\}`$.

For each distinct $`s=Bx'`$ of a sign vector $x'$ the pin's unnormalized table has log, up to an additive constant,

```math
 2s^\top Bx+(\kappa/q)s^\top By
 -\sum_{i\lt j}G_{ij}\left(2x_ix_j+(\kappa/q)(x_i y_j+y_i x_j)\right).
```

Indeed the mixed diagonal exactly removes $`\kappa x_i y_i`$ from $`\log P`$, and the other diagonal is constant on signs. These are allowed visible fields and edges with combined entry cap two. Tables are strictly positive. Taking label probabilities proportional to their total masses gives the normalized sum of tables. Each of the $d$ coordinates is an integer of magnitude at most $n$. Thus $`\log M\le d\log(2n+1)=O(n^{2/3}\log n)`$. No efficiency claim about listing the distinct sums is needed.

For each word exactly one table contributes $P$ at $`s=Bx`$. All other terms divided by $P$ have the form

```math
 \exp\left((2\kappa/q)z^\top By-4\|z\|^2\right),\qquad z=(s-Bx)/2\in B\mathbb Z^n\setminus\{0\}.
```

They have distinct $z$ for this fixed word. Enlarge the sum to the whole nonzero integer span **before** taking expectation. Under $P$ the independent marginal letters $y_i$ have moment generating function $`(2+5\cosh t)/7\le\exp(t^2/2)`$. The conditional law given $x$ would invalidate this centered estimate. The excess mass is therefore bounded by $`\sum_{z\ne0}\exp(-3\|z\|^2)`$ on the span, since $`4-2\kappa^2\gt3`$. For excess $e$ the normalized sum has TV from $P$ at most $`e/(1+e)`$.

## Weight bound without a distance assumption

Use $`J=\lceil\log_2 k\rceil`$ and $`C=\mathrm{RM}(k+J,2k)`$. Its rate tends to one half, since $`J=o(\sqrt k)`$ and the largest binomial atom is $`O(k^{-1/2})`$. The first bullet of [Samorodnitsky and Sberlo v2, Proposition 1.3](https://arxiv.org/pdf/2008.07236v2#page=2) states a constant-prefactor estimate for positive-rate binary Reed–Muller families. Its base here tends to $`2^{2\ln 2}\lt4`$. However, the [last step of its first proof](https://arxiv.org/pdf/2008.07236v2#page=6) uses minimum distance of order at least $`\sqrt d`$ to absorb a subexponential factor. A single degree $`k+J`$ monomial has weight $`2^{k-J}=o(\sqrt d)`$ here. That absorption does not follow from the displayed $`o(\sqrt d)`$ exponent alone.

Use the derivative estimate in the [proof of Kudekar et al., Theorem 27](https://arxiv.org/pdf/1601.04689#page=10) for their family of limiting rate $`0.52`$. At $`2k`$ variables this larger binary code $A$ contains $C$ for large $k$. Indeed [its degree](https://arxiv.org/pdf/1601.04689#page=9) exceeds $k$ by a positive constant times $`\sqrt k`$ up to rounding. For coordinates $T$ let $`D(T)`$ be the dimension of the words of $A$ supported on $T$. Adding a coordinate increases $D$ by zero or one, by taking the kernel of evaluation there. Write $`\mathbb E_p`$ for independent inclusion at probability $p$ in this paragraph.

The derivative of $`\mathbb E_p D(T)`$ is $`d h(p)`$, with $h$ the average extrinsic erasure probability. Indeed differentiate in each inclusion parameter, then set all to $p$. The difference is one exactly when the coordinate can be changed by a word vanishing on all other observed coordinates. This also shows monotonicity of $h$. Integrating gives $`\int_0^1 h(p)\,dp=\dim(A)/d`$. Hence $`h(0.45)\le0.53/0.55`$ eventually. On $`[0.4,0.45]`$ the cited derivative estimate gives

```math
 h'\ge c\log d\log\log d\, h(1-h).
```

The interval stays inside the theorem's expanding range. Since $`1-h`$ is bounded below throughout, integration gives $`h(0.4)\le\exp(-\Omega(\log d\log\log d))`$. In particular $`\mathbb E_{0.4} D\le0.4d h(0.4)`$ is smaller than every inverse power.

Now tilt the law at density $`1/4`$ by $`2^{D(T)}`$ with normalizer $Z$. Given all other coordinates, the odds for inclusion are at most $`2/3`$, since one coordinate can at most double the weight. Thus the conditional inclusion probability is at most $`2/5`$, also after conditioning only on earlier coordinates by averaging. Sampling sequentially with shared uniform variables couples the tilted set inside a product set of density $`2/5`$. Relative entropy to the untilted law gives

```math
 \log_2 Z\le\mathbb E_{\rm tilt}D\le\mathbb E_{0.4}D .
```

As $`2^{D(T)}`$ counts the words supported in $T$, we have $`Z=\sum_{a\in A}4^{-\mathrm{wt}(a)}`$. In particular the number of weight $w$ words of $C$ is at most $`2\cdot4^w`$ eventually. More directly, at any argument from zero to $`1/4`$ its enumerator exceeds one by at most $`Z-1`$, smaller than every inverse power. This version needs no minimum weight.

## Carries and the sum over integer vectors

For a column, the multilinear coefficient on a set of $t$ binary variables is its alternating sum on the corresponding coordinate subcube with all other variables zero. A fixed field slope acts linearly over the binary field, so the line intersects this subcube in an empty set or an affine space of dimension at least $`t-k`$. The alternating signs multiply the column character by another character. On the intersection the sum vanishes by translation pairing or has magnitude equal to its size. Thus every coefficient of degree $t$ in an integer combination is divisible by $`2^{\max(0,t-k)}`$. If all values are multiples of $`2^j`$, the alternating sums are too. Division by $`2^j`$ and reduction modulo two leaves degree at most $`k+j`$.

Use binary digits of each absolute coordinate with its original sign. At a fixed signed prefix, the difference of two completions is divisible by $`2^j`$. Its quotient modulo two gives the difference of their digit support vectors, so at $`j\lt J`$ those supports lie in one translate of $C$. This argument handles carries without asserting that each digit belongs to $C$.

For $`0\le t\le1`$ the translate enumerator is

```math
 |C^\perp|^{-1}\sum_{a\in C^\perp}(-1)^{a\cdot v}
 (1+t)^{d-\mathrm{wt}(a)}(1-t)^{\mathrm{wt}(a)}
```

at shift $v$, by expanding the indicator via character orthogonality. It is largest at zero shift. A support of weight $w$ permits at most $`2^w`$ signs. All digits on one coordinate have the same sign when nonzero, so their squared contributions sum to at most the squared coordinate. Hence each early digit contributes a conditional factor at most $Z$ using $`t=2\exp(-3\cdot4^j)\lt1/4`$. The product $`Z^J`$ tends to one. Free ternary digits at all later levels add at most $`2d\sum_{j\ge J}\exp(-3\cdot4^j)=o(1)`$ to its log since $`4^J\ge k^2`$. The bounds are uniform in finite truncations by digit length. Increasing the truncation and removing the single zero vector proves vanishing excess.

## Hostile controls

[Python](i20-check-sixletters.py) counts supported words on all 65,536 subsets for $`\mathrm{RM}(2,4)`$ and checks the tilted comparison and all 32 translates. It separately integrates out the ternary letters on the full two-slope eight-column frame. There are 153 distinct sums for 256 sign strings and the largest fiber has size eight. Floating evaluation gives excess about 0.01382 and TV on the sign marginal about 0.00373. Counting identical tables repeatedly by their sign multiplicity raises that marginal error to about 0.28572. [Lean](i20-check-sixletters.lean) verifies the inclusion bound and finite entropy inequality at trust zero with standard axioms. Parent Python and Lean replayed. The derivative estimate is external. The other asymptotic steps are hand proofs. No weakening of the cap or independent priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-sixletters.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-sixletters.lean)
```
