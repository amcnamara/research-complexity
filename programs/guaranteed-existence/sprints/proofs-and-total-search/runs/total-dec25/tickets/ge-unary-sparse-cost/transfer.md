# Passing from matched integer slices to a signed count chain

**Candidate transfer lemma.** This connects the [pointwise routing estimate](slice.md) to the original two-bit lift. A crude exponential interpolation loss per observed wire could require a much longer parity. A quadratic grid keeps the loss below the saving from one free bit per parity word.

## One fixed functional

Use $`n\ge2^{24}`$ and choose parameters

```math
 A=4096,\qquad D=\left\lfloor\frac{n}{64(A+1)}\right\rfloor,\qquad
 q=\lfloor D/8\rfloor,\qquad
 M=2^{\lceil\log_2(8n)\rceil}.
 \qquad (1)
```

Thus $`8n\le M\lt16n`$. Give layer $i$ its own $2n$ activity bits with sum $`C_i`$. Use (1) of [the slice calculation](slice.md) at parameter $`c_i=n+2^{-i}`$ on these $2n$ bits. These signed laws are independent. A list sum denotes the actual list of bits, a multiple means repetition with the same bit names and constants denote lists of ones. Set $`C_0=n+1`$. Pad by zeros to $M$ positions on each side.

| Link | Left $X$ | Target $Y$ | Kernel parameter |
| --- | --- | --- | --- |
| Main $`1\le i\le n`$ | $`n+C_{i-1}`$ | $`2C_i`$ | $`z_i=2n+2^{1-i}`$ |
| Terminal | $`C_n`$ | $n$ | $n$ |

In each link send $X$ through $512$ successive fixed Beneš networks. Give each row output its own bits, used directly as the next row's input. In particular the last row output $`\widehat Y`$ has its own bits. Require conservation of the sum at every two-input two-output switch and each bit equality $`\widehat Y_a=Y_a`$. A raw violation fixes a complete local pattern making one requirement false, simplified for constants.

To define the functional, independently choose uniform permutations for every block of every link, and use the fixed routes to fill all wires from each $X$. At this point every switch is legal. Multiply the signed weight by the product over links of

```math
 \sum_{j=0}^{D} K_j(z;\widehat Y,Y)
 \qquad (2)
```

using the indicated kernel parameter and (3) of [the slice calculation](slice.md). The denominator is positive since $`D\le n`$ and $`z\le2n+1\lt M/2`$. Average over the permutations. This gives a signed law $`\mu`$ on actual assignments. Holding the endpoints fixed, each unobserved link has average one, even off slice, by the vanishing of the nonconstant harmonic means. Thus the law is normalized and preserves every activity marginal.

A test is a product of literals or signs $1-2x$ on distinct raw input bits. Assign each tested activity in layer $i$ to main link $i$ as a target factor, using one of its two equal ports. All other tested bits belong to unique links. This convention keeps each forced mismatch inside its own link, including at constant targets. Write $k$ for a single link's number of tests. For fixed endpoints use $`g_j(z;X,Y)`$ from (6) of [the routing estimate](slice.md) including these target factors. Put $`G_L=\sum_{j=0}^L g_j`$. On fixed activity words the conditional contribution is the product of $`G_D`$ over the links. The test signs and literals on the internal wires use only the copying property. They have no independence requirement. The average and the kernel in (2) are the same for every test.

Let $`\|F\|=(E F^2)^{1/2}`$ use the independent signed laws on the incident layers, at their physical parameters. Each $`g_j`$ has degree at most $j+k$ in each layer separately, also with repeated target coordinates. For $`k\le q`$, positivity through degree $D+q$ follows from the real slice calculation since $`D+q\le n-1`$. This gives a seminorm, so triangle and Cauchy apply. We will show

```math
 \|G_D\|\le 2^{k/2},\qquad
 \|G_D\|\le 2^{-249D}\quad\text{if the test forces a final mismatch}.
 \qquad (3)
```

## Main links and polynomial degree

Fix $`1\le L\le D`$ with $`k\le L/8`$. Let $F$ denote either $`G_L`$ or the single $`g_L`$. Vary $z$ with the left activity parameter $z-n$ and the right activity parameter $`z/2`$. In the **first link**, replace just the $n+1$ ones of $`C_0`$ by a fictitious layer of $n+1$ bits with parameter $z-n$. At $`z=z_1=2n+1`$ this is all ones almost surely. Leave the other $n$ permanent ports fixed. This supplies the required polynomial family without changing any physical observation. All remaining main links have $2n$ bits in both layers.

Use the common denominator $`B(z)=(z)_{\underline L}(M-z)_{\underline L}`$. The expression $B(z)F(z;X,Y)$ has polynomial coefficients of degree at most $2L$ in $z$, because (2) of [the slice calculation](slice.md) divides out the shorter products. The permutations and routing choices are independent of this parameter. Thus

```math
 P(z)=E_{z-n,\,z/2}\left[(B(z)F(z;X,Y))^2\right]
 \qquad (4)
```

is a polynomial of degree at most $`4L+4(L+k)\le10L`$. Squaring first costs at most $4L$ in the coefficients, then at most $2(L+k)$ in each layer by the falling moments. This holds on the Boolean cube, including any coordinate coincidences. For even integer $`3n/2\le z\le2n`$ both layers are genuine slices with the two port lists of weight exactly $z$. Here $`z\le M/4`$. We can use the earlier pointwise estimates at every such pair, despite the duplicated target positions.

## A low-loss grid at the endpoint

Put $h=10L$, $`x_j=j+\lfloor Aj^2/h\rfloor`$ for $`0\le j\le h`$ and use the nodes $`z^{(j)}=2n-2x_j`$. They are distinct even integers in the stated interval since $`2x_h=2h(A+1)\le 20n/64`$. In $x$ coordinates the desired point is $-t$, $`t=2^{-i}\le1/2`$. We show that the Lagrange weights $`\ell_j`$ there obey

```math
 \sum_{j=0}^h|\ell_j|\le\exp\big((\log A+5)h/A\big)\le 2^{h/128},
 \qquad (5)
```

with natural log in the exponential. Write $`b=h/A`$. Then $`\sum_{j=1}^h 1/x_j\le2b`$ since $`x_j\ge j^2/b`$ and $`\sum_{j\ge1}1/j^2\le2`$. The central weight is $`\ell_0=\prod_{j=1}^h(1+t/x_j)\le e^b`$. At $`i\ge1`$ the absolute ratio to it is

```math
 \frac{|\ell_i|}{\ell_0}
 =\frac{t}{x_i+t}\prod_{1\le j\le h,\,j\ne i}\frac{x_j}{|x_j-x_i|}.
```

The added linear term in the nodes absorbs the rounding error. In fact $`|x_j-x_i|\ge|j^2-i^2|/b`$ while $`x_j\le(j^2/b)(1+b/j)`$. The product of ideal ratios is

```math
 \prod_{1\le j\le h,\,j\ne i}\frac{j^2}{|j^2-i^2|}
 = \frac{2(h!)^2}{(h-i)!(h+i)!}\le2
```

by factoring the differences. For the excess sum of logs use a decreasing integrand,

```math
 \sum_{j=1}^h\log(1+b/j)\le\int_0^h\log(1+b/u)\,du
 = h\log(1+1/A)+b\log(1+A)\le b(\log A+2).
```

Thus $`|\ell_i|\le\ell_0 e^{b(\log A+2)}/x_i`$. Summing yields (5) using $`1+2b\le e^{2b}`$, $`\log A\lt9`$ and $`\log 2\ge1/2`$.

Each factor $(z-a)(M-z-a)$ in $B(z)$ is positive and increasing from the nodes up to $`z_i\le M/2`$. Accordingly no denominator ratio is lost. Interpolate (4) and divide by $`B(z_i)^2`$. Taking square roots gives

```math
 \|F(z_i)\|\le 2^{10L/256}\max_{\mathrm{nodes},\,X,Y}|F(z;X,Y)|,
 \qquad (6)
```

where the maximum uses the supported list pairs at each node. This is the step that lets us work on equal-size **integer** slices throughout the harmonic estimate.

## Norms in main and terminal links

For any observed main link with $`1\le k\le q`$, apply (6) to $`G_{8k}`$, then separately to each $`g_j`$ with $`8k\lt j\le D`$. By (8) of [the routing estimate](slice.md) and the full conditional expectation bound,

```math
 \|G_D\|\le 2^{5k/16}(1+2^{-250\cdot8k})
       +\sum_{j=8k+1}^D 2^{-249j}\le 2^{k/2}.
```

Indeed the two error factors after dividing by $`2^{5k/16}`$ sum to less than $`1/16`$, and $`(17/16)^8\lt2`$. For a forced final mismatch use (6) at $L=D$ directly. The entire conditional value on each node before truncation is zero, so the norm is at most $`2^{10D/256}2^{-250D}\le2^{-249D}`$. This proves (3) in main links. Applying the large cutoff to every generic observation would multiply large interpolation losses even in links with one test.

For the terminal link freeze the kernel parameter at $n$. Only the left activity law varies. At the uniform slice of $n$ ones the pointwise bounds for $`G_D`$ are $`1+2^{-250D}`$ generically and $`2^{-250D}`$ on a forced mismatch. On any left assignment, (3) of [the slice calculation](slice.md) bounds the numerator at degree $j$ by $`\binom Mj`$, and $`\alpha_j(n)\ge64^{-j}`$ for $`j\le D`$. Indeed each paired numerator has factors at least $`n/2,M/2`$ and the paired denominator is at most $`M^2`$. Thus

```math
 |G_D|\le(D+1)(64eM/D)^D\le 2^{33D}.
 \qquad (7)
```

Here $`n/D\lt2^{20}`$, $`M\lt16n`$ and $`D+1\le2^D`$. For $`\delta=2^{-n}`$ the full signed law at $`n+\delta`$ differs from the $n$-slice by at most $`8n\delta`$ in sum of absolute atom differences. Indeed (1) of [the slice calculation](slice.md) on $2n$ variables is exactly Lagrange interpolation of the integer slices on $`0,\ldots,2n`$ by degree. At $`n+\delta`$ the central weight is $`\prod_{a=1}^n(1-\delta^2/a^2)`$ between zero and one. For $`s\ne n`$ the absolute ratio to that weight is

```math
 \frac{\delta}{|n+\delta-s|}\frac{\binom{2n}s}{\binom{2n}n}\le2\delta.
```

The central change is at most the sum of the other magnitudes by normalization. Therefore changing the law in $`E G_D^2`$ costs at most $`8n\,2^{-n+66D}\le2^{-500D}`$, using (1). The resulting norm is bounded by the pointwise slice cap plus $`2^{-250D}`$. This proves (3) for $`k\ge1`$ at the terminal link as well. At every unobserved link use the exact value one.

## Composing the links

Separate the consecutive links into odd and even indices, including the terminal link last. Within each class the incident random layers are disjoint. The product over a class has degree at most $D+q$ per layer. Apply Cauchy to the two products under the signed activity law using its **per-layer** positive semidefiniteness. Each squared norm factors over its own class. Hence the absolute test value is bounded by the product of the individual norms in (3). No independence of consecutive links is needed.

For any sign or literal product on $`s\le q`$ actual raw bits, this gives

```math
 |\mu(\mathrm{test})|\le 2^{s/2}.
 \qquad (8)
```

A refinement of a switch violation vanishes identically under the routing. A refinement of an equality violation forces a final mismatch in its assigned link. Thus for a raw violation refinement $W$ on $`s\le q`$ bits,

```math
 |\mu(W)|\le2^{-249D+s/2}.
 \qquad (9)
```

These are low-order statements. No claim on large raw tests is needed before completing the sign moments.

## Verification

[Transfer.lean](Transfer.lean) verifies the node spacing after rounding, the sum bound from the individual weight and reciprocal estimates in (5), and the finite squared perturbation inequality used with (7). All three print `propext`, `Classical.choice` and `Quot.sound`. Interpolation, the analytic estimates and the signed composition are hand arguments.

[transfer.py](transfer.py) checks (5) exactly for $A=4096$ and degrees 10, 80, 160 at displacements one half and one eighth. At degree 80 and displacement one half the absolute weight sum is about $1.04449$, versus over $`3.7\cdot10^{18}`$ for equally spaced nodes with the same span. The script tests terminal weights through $n=32$. On eight wires it computes (4) for a degree-one kernel truncation with an internal sign and a final mismatch, enumerating 40,320 permutations of one network. It compares direct squared averages with polynomial interpolation at five additional parameters for both kinds of left layer. This last test deliberately uses small parameters outside (1) to check the polynomial identity alone. The cleared squared values at $z=4$ are $`3014852/99225`$ and $`2940932/99225`$. The example also exhibits a nonzero mismatch after an insufficient truncation.

```sh
python3 -B transfer.py
file="$PWD/Transfer.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
