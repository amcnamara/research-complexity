# Energy of a nonzero rounding

Let $P$ be a real polynomial of degree at most $d$ on a Boolean cube or one of its weight slices. Use a multilinear representative. Suppose $`|P-G|\le\eta`$ everywhere on the specified domain for some integer function $G$ and fixed $`0\le\eta\lt 1/2`$. Write $K$ for bounds of the form $`\exp(O_{\eta}(d\log(d+2)))`$, allowed to increase from line to line, and take $`d\ge1`$. In particular any fixed product of these bounds is of the same form.

We prove three facts.

* On a product cube of any dimension, with common bit bias $`p\in[1/4,3/4]`$, if $G$ is nonzero somewhere then $`\mathbb E P^2\ge 1/K`$.
* On a full cube, if $`\eta\lt1/64`$, then $`\deg G\le 4+K(\mathbb E P^2)^{1/5}`$ under the uniform law. The constant in $K$ can now depend on the margin $`1/2-32\eta`$.
* The first bound holds also under the uniform law on a weight $t$ slice of $m$ bits for $`m/4\le t\le3m/4`$ and $m$ sufficiently large compared with $`d^2`$.

The second moment always belongs to the **approximant**. There is no bound assumed on a representation of the integer rounding.

## A witness near every point

Suppose $G$ is nonzero somewhere on the cube. From any starting point take a nearest point where its value is nonzero, at distance $l$. Restrict to the face between them. Only this last point can have a nonzero integer value on the face, by minimality. Average the restricted $P$ at distance $u$ from that point. This gives a polynomial $`R(u)`$ of degree at most $d$ since a monomial on $i$ disagreement bits averages to $`\binom{u}{i}/\binom{l}{i}`$. Thus $`|R(0)|\ge 1-\eta`$ and $`|R(u)|\le\eta`$ at integers $`1\le u\le l`$.

Choose a fixed positive integer $B$ so that $`\eta e^{2/B}(1+4/B)\lt1-\eta`$. If $`l\ge1+Bd^2`$, interpolate at $`1+Bj^2`$ for $`0\le j\le d`$. At zero the absolute weight at the first node is at most $`\prod_{i=1}^d(1+1/(Bi^2))\le e^{2/B}`$. For node $`j\ge1`$ it is bounded by

```math
 \frac{e^{2/B}}{Bj^2}
 \prod_{\substack{1\le i\le d\\[0pt]i\ne j}}\frac{i^2}{|i^2-j^2|}
 = \frac{e^{2/B}}{Bj^2}\frac{2(d!)^2}{(d-j)!(d+j)!}
 \le \frac{2e^{2/B}}{Bj^2}.
```

Factoring the differences of squares gives the equality. Summing gives $`|R(0)|\lt 1-\eta`$, a contradiction. Every point therefore has such a witness within $`Bd^2`$ flips.

## Product energy and degree

Write $`\partial_S`$ for the multilinear difference on positions $S$, using value at one minus value at zero in each. It is a function of the other positions. For $`S=\varnothing`$ it is the function itself. For any point $x$, take a witness reached by flipping the set $T$ above. By multilinearity the value of $P$ there is

```math
 \sum_{\substack{S\subseteq T\\[0pt]|S|\le d}}
 \partial_S P(x)\prod_{i\in S}(1-2x_i).
```

The sum has at most $`(1+Bd^2)^d`$ terms, by encoding a subset as a sorted padded list. Cauchy–Schwarz and the witness magnitude give

```math
 (1-\eta)^2\le (1+Bd^2)^d\sum_S |\partial_S P(x)|^2.
```

The expectation of the sum has a dimension-free bound. In the orthonormal product basis with factors $`(x_i-p)/\sqrt{p(1-p)}`$, the difference removes the factors indexed by $S$ and contributes $`[p(1-p)]^{-|S|/2}`$ on each surviving basis term. For fixed $S$ the surviving supports are still distinct. Summing squares over $S$ gives

```math
 \sum_S\mathbb E|\partial_S P|^2
 =\sum_U \widehat P(U)^2\left(1+\frac1{p(1-p)}\right)^{|U|}
 \le 7^d\mathbb E P^2. \qquad (1)
```

This proves the first bound and allows the witness to depend on the whole point.

Now assume $`32\eta\lt1/2`$. Take a monomial of largest size $a$ in the unique multilinear expansion of $G$ if it is nonzero. For every five-subset of its support, $`\partial_S G`$ is a nonzero integer function. Indeed the remaining part of this monomial has its original nonzero coefficient in that difference. Also $`|\partial_S P-\partial_S G|\le32\eta`$ by the alternating sum on 32 points. Apply the first bound at that error to each of these differences. By (1),

```math
 \binom{a}{5}/K \le 7^d\mathbb E P^2.
```

For $`a\ge5`$ the binomial is at least $`(a-4)^5/120`$, proving the second bound. This argument also works on every further restriction.

## A slice through a witness

Suppose the integer function on the slice has a nonzero value at $x$. Complement if needed to make its weight $`t\le m/2`$. Match its $t$ ones to distinct zeros by a uniform injection. Each matched pair may swap independently, giving a cube through $x$ on which $P$ has degree at most $d$. Give each swap probability $`p=(m-t)/m`$. The first bound applies for every matching.

Average over matchings. Conditional on the number $u$ of swaps, the row is uniform on the shell at distance $`2u`$ from $x$ by permutation symmetry within both groups. Write $`R(u)`$ for the shell mean of $`P^2`$. This is a polynomial of degree at most $`2d`$. Indeed a monomial using $i$ original one positions and $j$ original zero positions has average

```math
 \frac{\binom{t-u}{i}}{\binom{t}{i}}
 \frac{\binom{u}{j}}{\binom{m-t}{j}}.
```

For the matching experiment the swap count $V$ is binomial with parameters $`t,p`$. For a uniform point of the slice the shell index $U$ has probabilities

```math
 \Pr(U=u)=\binom{t}{u}\binom{m-t}{u}\Big/\binom{m}{t}.
```

Both means are $`\mu=t(m-t)/m`$. We show $`\mathbb E R(V)\le K\mathbb E R(U)`$, which proves the third bound. No pointwise comparison in the far tails is needed.

Every integer within $`\sqrt m`$ of $`\mu`$ has $U$ probability at least $`c/\sqrt m`$ for an absolute $`c\gt0`$ and large $m$. The variance is at most $m$, by summing the negatively correlated indicators of sampling original zeros in $t$ draws without replacement. Thus at least three quarters of the mass is within $`2\sqrt m`$, and one integer there has probability of order at least $`1/\sqrt m`$. Throughout this latter interval consecutive probability ratios are

```math
 \frac{(t-u)(m-t-u)}{(u+1)^2}=1+O(1/\sqrt m).
```

Indeed the numerator minus the denominator is $`m(\mu-u)-2u-1`$, the denominator has order $`m^2`$, and the interval lies inside the support. The product over $`O(\sqrt m)`$ steps is bounded above and below by constants.

Choose $`2d+1`$ separated subintervals of length and spacing at least $`c'\sqrt m/(d+1)`$ within the central $`\sqrt m`$ window, for example by taking alternate pieces of an equal subdivision into $`4d+1`$ parts. When $m$ exceeds a sufficiently large multiple of $`(d+1)^2`$, each gets probability at least $`c''/(d+1)`$. By nonnegativity at integer arguments, select one integer in each where $R$ is at most $`(d+1)\mathbb E R(U)/c''`$. Lagrange interpolation at these points gives for every integer in the support

```math
 |R(u)|\le K\mathbb E R(U)
 \left(1+\frac{|u-\mu|}{\sqrt m}\right)^{2d}.
```

Each of the $`2d`$ numerator factors is at most $`\sqrt m+|u-\mu|`$ and each denominator factor is at least the spacing. Finally $`\mathbb E(V-\mu)^{2d}\le K m^d`$. Expand in independent centred Bernoulli variables. Terms containing a singleton index vanish, so at most $d$ distinct indices occur in a surviving term. There are at most $`(d+1)m^d(2d)^{2d}`$ such terms and each has magnitude at most one. This bounds the expectation of the parenthesis raised to $`2d`$ by $K$, as required.

## A limit to using rounding alone

Consider trying to extend the fifth-difference method to tolerance $`1/8`$. On $`a\gt4`$ bits with weight $s$, take

```math
 P=1+s^4/16-1/32.
```

An even fourth power is zero modulo 16 and an odd one is one. Thus $P$ lies exactly $`1/32`$ from its nearest integer, which equals $`1+s^4/16-(s\bmod2)/16`$. The parity term has degree $a$ since its top coefficient is $`(-2)^{a-1}`$. The second moment of $P$ is at most $`O(a^8)`$, so the bound with exponent $`1/5`$ on that moment alone would give $`O(a^{8/5})`$, which is vacuous here. More precisely, what fails is the **individual fifth-difference energy lower bound**. Every fifth difference of $P$ vanishes while those of the rounded table are nonzero functions. This rules out that proof step at $`1/8`$. The example does not meet the two endpoint conditions.

## Evidence and prior work

[Energy.lean](Energy.lean) checks the Cauchy–Schwarz aggregation of the adaptive witness from the expansion, cardinality and second moment budget. It also checks the 32-term error estimate and the conversion from the sum of the fifth-difference energies to a bound on $`(a-4)^5`$ for $`a\ge5`$. All three declarations use only `propext`, `Classical.choice` and `Quot.sound`. The witness construction, product identity, support interpretation and slice transfer are hand arguments. [The finite replay](energy.py) checks interpolation weights, the product identity with biased and unbiased bits, the shell distributions, and the fourth-power control.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-grid-slack
python3 -B "$ticket/energy.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Energy.lean"
)
```

[Nisan and Szegedy, 1994, Lemmas 2.2 and 2.6](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=5) use Parseval and nonvanishing of a low-degree polynomial. [Aaronson, Ben-David, Kothari, Rao and Tal, v1, 23 October 2020, Theorem 4](https://arxiv.org/pdf/2010.12629v1#page=3) ([STOC 2021](https://doi.org/10.1145/3406325.3451047)) give a quadratic relationship for total Boolean functions. Here the range of the target grows. [Amireddy, Behera, Srinivasan and Sudan, v1, 3 July 2025, Theorem 1.1](https://arxiv.org/pdf/2507.03193v1#page=4) ([ICALP 2025](https://doi.org/10.4230/LIPIcs.ICALP.2025.11)) study support of a nonzero low-degree function on a slice. We need energy when an integer function being approximated is nonzero somewhere. The small values of its approximant can already have full support. The proofs above are self-contained. Independent review and priority are open.
