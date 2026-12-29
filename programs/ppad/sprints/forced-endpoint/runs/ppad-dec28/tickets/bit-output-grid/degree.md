# A degree obstruction one bit below the quadratic

Let $`q=2^k`$, $`n=2q-1`$ and $`Q=2^b`$ for nonnegative integers $`k,b`$. Write $`|x|`$ for Hamming weight. The following result concerns an ordinary Boolean cube. There is no symmetry condition.

**Claim.** For all sufficiently large $k$, if $`b\lt 2k`$ then every function

```math
g:\{0,1\}^n\longrightarrow\{0,1,\ldots,Q\},
\qquad g(0)=Q,\qquad g(x)=0\ \text{when } |x|=q
```

has real multilinear degree greater than $`D=\lfloor k^2/16384\rfloor`$. At $`b=2k`$ the example $`g(x)=(q-|x|)^2`$ has degree two. We will apply the claim to a scaled gap from the red value.

The difficulty is that averaging an integer function over permutations can lose integrality. We take small restrictions through **each** of many rows, obtain a short list of possible integer values there, and propagate the list as a polynomial identity. The lists are common even though the restrictions and the functions on them can change from row to row.

## Two elementary layer facts

On a cube of dimension $m$, the mean of a degree at most $d$ function on the slice of weight $t$ is a polynomial in $t$ of degree at most $d$. A multilinear monomial on $j$ positions contributes $`\binom{t}{j}/\binom{m}{j}`$. Products can always be multilinearized, without increasing degree. Consequently a real function of degree at most $d$ vanishing on $`2d+1`$ whole slices vanishes everywhere. Apply the mean statement to its square and use nonnegativity on the remaining slices.

We need a bound on how many positions can matter on **one** slice. Suppose $`d\ge1`$, $`m\ge24d`$, $`m/3-d\le t\le 2m/3+d`$ and $f$ is nonnegative and integer valued on that slice with mean $`\mu`$ and degree at most $d$. There is a set of at most

```math
8d\,576^d\,\mu^2 \qquad (1)
```

positions such that $f$ is unchanged by every transposition outside this set. The dependence on the mean allows an alphabet growing with $m$.

**Lower bound for a change.** A nonzero polynomial function of degree at most $d$ on this slice is nonzero on at least an $`8^{-d}`$ fraction of it. For a nonconstant function take a transposition changing its value somewhere. Subtract the two restrictions at patterns $`10`$ and $`01`$. This nonzero difference on the smaller slice has degree lower by at least one, as seen on monomials. Wherever it is nonzero, at least one of the two patterns has a nonzero original value. Each pattern has probability $`t(m-t)/(m(m-1))`$. During at most $d$ such steps the weight and its complement are each at least $`m/4`$ in the original units. Thus each current density is between $`1/4`$ and $`3/4`$ and the pattern probability exceeds $`1/8`$. Iterate until the function is a nonzero constant. Apply this argument to the difference of $f$ and its transposed copy. By integrality, a transposition changing $f$ has mean absolute change at least $`8^{-d}`$.

**Upper bound for many changes.** Take a maximal matching of $l$ disjoint transpositions changing $f$ on the slice. Start at a uniform row and independently apply or skip each matched swap according to a uniform sign. Conditional on the starting row the result $H$ as a function of the signs has degree at most $d$, since each coordinate is affine in at most one sign. For any real degree at most $d$ function on signs,

```math
\|H\|_4\le 3^{d/2}\|H\|_2,\qquad
\|H\|_2\le 3^d\|H\|_1.
```

For the first bound induct on the number of signs, splitting off the last as $`U+\epsilon V`$ with degrees at most $`d,d-1`$. The constant case is immediate. Cauchy–Schwarz bounds the fourth moment by $`\|U\|_4^4+6\|U\|_4^2\|V\|_4^2+\|V\|_4^4`$. Induction bounds this by $`3^{2d}(\|U\|_2^2+\|V\|_2^2)^2`$. The second bound follows by Hölder interpolation between the first and fourth norms.

Write $`H^{(i)}`$ for a flip of sign $i$. Orthogonality of sign monomials gives $`\sum_i\|H-H^{(i)}\|_2^2\le4d\|H\|_2^2`$, since a monomial changes sign only on its own coordinates. Hence the sum of the mean absolute changes is at most $`2\sqrt{ld}\,3^d\|H\|_1`$. Average over the starting row. The new row is uniform, and flipping sign $i$ applies exactly its transposition to that row. This gives

```math
 l\,8^{-d}\le 2\sqrt{ld}\,3^d\mu .
```

The endpoints of the matching meet every changing pair by maximality. Bounding $`2l`$ gives (1), including the empty case.

## A large restriction of small degree through every required row

Assume $`\deg g\le D`$. The multilinear coefficients are integers by inclusion-exclusion on values. If a monomial on a set $S$ is inclusion-maximal among nonzero terms, its Fourier coefficient on the same set after writing $`x_i=(1+z_i)/2`$ is its original coefficient divided by $`2^{|S|}`$. No strict superset contributes. Parseval and $`|g|\le Q`$ give at most $`4^D Q^2`$ maximal sets. Taking their subsets bounds the number of all nonzero terms by $`8^D Q^2`$.

Choose

```math
 m=2^{\lfloor 15k/16\rfloor},\qquad d=\lfloor k/64\rfloor.
```

Fix **any** row $x$ of weight $`q-h`$, with $h$ an integer in $`[m/3,2m/3]`$. It has at least $q$ zeros. Free a uniform set of $m$ of these zeros and hold all other bits at their values in $x$. For each monomial, the chance it contains more than $d$ free variables is at most $`2^D(m/q)^{d+1}`$ by a union bound on subsets and sampling without replacement. The chance of this happening anywhere is at most

```math
 16^D Q^2(m/q)^{d+1}
 \le 2^{4D+4k-k(d+1)/16}=o(1).
```

Thus for this row there exists a restriction of degree at most $d$. Write $f$ for that function on $m$ variables. It is nonnegative and integer valued, bounded by $Q$, vanishes on weight $h$, and has $`f(0)=g(x)`$. The existence argument is separate for each row. There is no union bound over rows.

## Near the zero slice

Write $`P(t)`$ for the mean of $f$ at weight $t$. We bound it at every integer $`|t-h|\le d`$. Let $`L=\lfloor m/(3d)\rfloor`$, so for large $k$ we have $`L\ge m/(4d)`$ and $`L\ge d`$. Define a polynomial $W$ of degree at most $d$ by

```math
 W(v^2)=P(h+Lv)+P(h-Lv).
```

The right hand side is even. We have $`W(0)=0`$ and $`0\le W(j^2)\le 2Q`$ for $`1\le j\le d`$ since both weights are in range. Interpolate at $`0,1^2,\ldots,d^2`$. At $`0\le z\le1`$ the absolute value of the basis polynomial at node $`j^2`$ for $`j\ge1`$ is at most

```math
 \frac{z}{j^2}\prod_{\substack{1\le i\le d\\[0pt]i\ne j}}\frac{i^2}{|i^2-j^2|}
 =\frac{z}{j^2}\frac{2(d!)^2}{(d-j)!(d+j)!}\le\frac{2z}{j^2}.
```

Here the identity follows by factoring $`i^2-j^2`$, and the ratio of factorials is at most one. Since $`\sum_{j=1}^d 1/j^2\le2`$, substitute $`z=(t-h)^2/L^2`$ and use nonnegativity of each mean to obtain

```math
 P(t)\le8Qd^2/L^2\le 128d^4(q/m)^2.
```

Take the union of the exceptional sets in (1) across all $`2d+1`$ slices around $h$. The union has size at most

```math
 (2d+1)\,8d\,576^d \bigl(128d^4(q/m)^2\bigr)^2=o(m).
```

Indeed $`\log_2 576\lt10`$, $`d\le k/64`$ and $`q/m\le2^{1+k/16}`$. Each transposition outside the union fixes $f$ on these slices, so its difference vanishes everywhere by the squared layer argument. **Fix every exceptional bit to zero.** We retain the original row at weight zero and get a symmetric function on $`M\ge m-o(m)`$ bits.

## The list and its propagation

This last function is a polynomial $`R(t)`$ in weight, since it equals its own layer mean. It is bounded between zero and $Q$ and integer valued on every integer from zero to $M$. If its degree is $`j\ge3`$, its unit-step difference of order $j$ is a nonzero integer. Taking step $`u=\lfloor M/j\rfloor`$ multiplies that difference by $`u^j`$ by the leading coefficient formula. The difference at zero has magnitude at most $`2^j Q`$, giving

```math
 Q\ge (u/2)^j\ge(m/(8d))^3\gt q^2
```

for large $k$, using $`j\le d`$ and $`M\ge m/2`$. This is impossible. Thus $R$ has degree at most two and $`R(h)=0`$. Both neighbours are available since $`h\in[m/3,2m/3]`$ and $`M=m-o(m)`$. Put $`a=R(h-1)`$ and $`c=R(h+1)`$. Interpolation gives

```math
 2g(x)=2R(0)=a h(h+1)+c h(h-1). \qquad (2)
```

These two coefficients are nonnegative integers. Since $`h(h-1)\ge m^2/18`$ for large $m$, both are at most $`B=64(q/m)^2`$.

Take the ordinary polynomial in the original input bits

```math
 T(x)=\prod_{a,c=0}^{B}\left(2g(x)-a w(w+1)-c w(w-1)\right),
 \qquad w=q-\sum_i x_i.
```

Here both indices vary independently. Its degree is at most $`(B+1)^2\max(D,2)=O(k^2 q^{1/4})=o(m)`$. By (2) it vanishes at every point on each of the specified layers $`q-h`$. Their number is at least $`m/3-1`$. Therefore its **mean** polynomial vanishes identically and in particular $`T(0)=0`$, since weight zero contains just one point. We did not average the list indices or assume they were shared by different rows.

It follows that $`2Q=a q(q+1)+c q(q-1)`$ for some nonnegative integers $`a,c`$. Here $`2Q\le q^2`$ and $`q\ge4`$, so $`a+c=1`$. This is impossible. Neither $`q(q-1)`$ nor $`q(q+1)`$ is a power of two. This proves the claim. The size hypothesis matters. At $`q=2`$, $`g(x)=(2-|x|)(1-|x|)/2`$ already gives a Boolean gap.

## Checks and scope

[Quadratic.lean](Quadratic.lean) proves the quadratic interpolation identity in centred coordinates, the dyadic exclusion, and `propagate` for any finite list given the polynomial of means, its zeros, degree bound and evaluation at zero. The three declarations print only `propext`, `Classical.choice` and `Quot.sound`. The sparse restriction, moment and matching estimates, slice calculations and construction of the mean polynomial remain hand proofs. [The replay](slices.py) checks finite examples and the concrete inequalities. Run from the repository root with Lean 4.19.0 and the built sibling Mathlib checkout.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-grid
python3 -B "$ticket/slices.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Quadratic.lean"
)
```

The matching step is related to [Filmus and Ihringer, v2, 22 January 2018, Theorem 1.1](https://arxiv.org/pdf/1801.06338v2#page=1) on Boolean functions on the slice ([journal version](https://doi.org/10.1016/j.disc.2019.111614)), and [Filmus, v2, 14 March 2022, Theorem 1.2](https://arxiv.org/pdf/2203.04760v2#page=2) on a given finite alphabet ([journal version](https://doi.org/10.37236/11115)). Here (1) controls dependence using an integer gap and its first moment when the number of possible outputs grows. We derive the bound above using only moments on independent signs. The final propagation uses many exact real zeros and a degree bound. [Srinivasan, TheoretiCS 2023](https://doi.org/10.46298/theoretics.23.5) studies layer propagation in positive characteristic with different hypotheses. These are comparisons. No external result on juntas or on layer propagation is assumed. Independent review and priority are open.
