# Independent check of unary affine mass

**Confirmed for both constant conventions.** I checked the [unary claim](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md#L1-L13) of `bit-affine-terms` at `2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2` for `mass`. With $`w=3+\lceil\log_2(m+1)\rceil`$ and $`N=2mw`$, the least absolute coefficient sum satisfies

```math
\begin{aligned}
\log_2 C_m(0)&=\Theta(N),\\[0pt]
\log_2 C_m(\eta)&=\Theta_\eta(\sqrt m\log m)
=\Theta_\eta(\sqrt{N\log N})\qquad(0\lt\eta\lt1/2).
\end{aligned}
```

These are bounds for all large $m$. They concern one deterministic real sum of affine-system indicators on the entire print. Each system can have arbitrary rank, with no auxiliary bits. The guarantee is pointwise on all promised prints, with one-based names, arity and both table positions included in the length. Other values are free. I use paid constants for both upper bounds and allow one free offset for both lower bounds.

I previously checked the model, agreement, locality-two, parity-pool and ordered gate statements. Before reading this evidence I froze tests of the two fixed sets, unrestricted affine characters, constant cancellation, error near one half, and padding across name widths. The full disclosure and the twelve pinned digests accompany the result.

## Common test for arbitrary ranks

Write $`\chi_a(z)=(-1)^{a\cdot z}`$ for a character on the printed bits. The indicator of a nonempty solution set $`u+V`$ is the uniform average of $`\chi_a(z)\chi_a(u)`$ over $`a\in V^\perp`$, by cancellation in pairs. This includes the full cube. Inconsistent systems give zero. Fixing printed bits preserves this description, possibly with repeated or constant characters.

Let $f$ be the promised bit. Take any real signed weights $`\mu`$ supported on promised strings, of total zero, with $`|\mu(\chi_a)|\le B`$ for every whole-print character. Write $`\|\mu\|_1`$ for total variation. For every feasible sum of mass $C$, expanding against the same weights gives

```math
|\mu(f)|\le\eta\|\mu\|_1+BC.
```

The offset is killed exactly. No upper bound on the precision, number of terms or off-promise error is needed.

## Upper bounds on the full promise

An exact paid sum can use one singleton system per accepting word, already enough for the claimed order. The [pinned Parseval estimate](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/upper.md#L20-L24) also follows since a Boolean completion has sum of squared normalized Fourier coefficients at most one and a character costs at most two.

For positive error I checked the [three-value formula](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/upper.md#L62-L72) against **all** endpoint types. With zero as source, tails and heads are respectively the fixed sets of $`PS`$ and $`SP`$. Both are affine since each coordinate is constant, a copy or a negated copy. Their symmetric difference comprises exactly the vertices with one incident direction. Loops have both directions and isolated vertices have neither. The maps restrict to inverse bijections between tails and heads. Zero belongs only to the tails, so some other endpoint exists.

Let $`u=S(0)`$, $`v=S(u)`$, $`z=S(v)`$, $`I=[P(v)=u]`$ and $`J=[P(z)=v]`$. If $I=0$, then $u$ is a nonzero sink. If $I=1$ and $J=0$, then $v$ is a nonzero sink. If both tests pass, $`u,v`$ are distinct nonzero internal vertices by the source conditions. Closure of the tail set under threefold XOR puts $`u\oplus v`$ there as well, using zero. It cannot be a head since the same closure with $u,v$ would put zero among the heads. Writing $c$ for first bit, a completion is therefore

```math
c(u)+(c(v)-c(u))I+(c(u\oplus v)-c(v))IJ .
```

I counted paid mass directly. It is subadditive and submultiplicative because intersections concatenate systems, with inconsistent intersections discarded. Decode malformed records locally as zero. Each single coordinate mismatch or colour term above reads a bounded number of records adaptively. Its complete transcripts are disjoint literal systems on $`O(w)`$ bits, so its mass is polynomial in $m$. This accounts for queries on either map, including repeated reads.

For either conjunction let $k$ count mismatches. At $`m\ge2`$ use

```math
Q(k)=\frac{T_D((m+1-2k)/(m-1))}{T_D((m+1)/(m-1))},
\qquad D=\lceil\sqrt m\ln(2/\delta)\rceil,\qquad \delta=\eta/10 .
```

Here $`T_D`$ is the Chebyshev polynomial of the first kind. At zero the ratio is one. For $`1\le k\le m`$ the numerator has magnitude at most one. The denominator is $`(a^D+a^{-D})/2`$ for $`a=(\sqrt m+1)/(\sqrt m-1)`$, with $`\ln a\ge2/\sqrt m`$. Thus each replacement has error at most $`\delta`$ and the displayed completion incurs error at most $`(3+\delta)\delta`$. Summing the row bounds and rescaling $k$ gives a polynomial mass bound $`H\ge1`$. The Chebyshev recurrence $`T_{j+1}=2xT_j-T_{j-1}`$ bounds the numerator's mass by $`(2H+1)^D`$. The denominator exceeds one. The constant number of sums and products therefore gives logarithmic cost $`O_\eta(\sqrt m\log m)`$.

## Promised support and one-based names

Use the [pinned family](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md#L15-L38) on triples $`(c,t,v)`$, with distinguished position $o$ in $t$,

```math
S(c,t,v)=(t_o,\mathbf1,L(t)),\qquad
P(c,t,v)=(0,R(v),\mathbf0).
```

Rows of $L$ are copies or constant zero (dead), and rows of $R$ are copies. Pad unused coordinates with zeros on both sides. The source goes to $`(0,\mathbf1,\mathbf0)`$ and both have predecessor proposal zero. Every tail has the form $`(0,t,\mathbf0)`$ with $`t=R(L(t))`$, and conversely. Following the copy dependencies from $o$ to a dead row forces $`t_o=0`$ at **every** tail. All edge ends then have colour zero, regardless of additional cycles. A dependency cycle through all positions of $t$ instead gives exactly the two constant solutions and the path from zero through the middle vertex to a sink of colour one.

For even $d$ and $`M=2^d`$ take the actual names from $`2M`$ through $`4M-1`$. In the low $`d+1`$ bits split them into live $`b_j=(j,q(j))`$ and dead $`e_j=(j,1\oplus q(j))`$ lists. Here $q$ is the sum modulo two of the products of disjoint adjacent bit pairs of $j$. A nontrivial character ignoring the last bit averages to zero on each list. One using it has mean of magnitude $`M^{-1/2}`$, since the signed sum on each pair has magnitude two for each of its four linear shifts. The high bits are constant even when padding increases the width. Copies use arity one and table `01`. Dead records have zero arity and zero padding. The colour has name one.

## Positive error with a bounded signed test

Use [the pinned distribution](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md#L40-L60) with $`M=2n`$, $`n\ge2`$. The $n$ positions of $t$ have names $`n,\ldots,2n-1`$ and cyclic successor. A uniform injection assigns positions to live labels. Each assigned $L$ row copies the next position. Each unused live row independently copies a uniform position. At each $R$ row independently, read its assigned live name with probability $`1-p`$ or a uniform dead name with probability $p$. Denote this distribution on complete words by $`D_p`$. No failure gives the full cycle. Any failure breaks the walk from $o$. Thus $`D_p(f)=(1-p)^n`$.

A character is active at an $R$ row if it uses any variable low name bit there. Its expectation is a polynomial in $p$ of degree at most the number of active rows by conditioning on the injection and $L$. Frequencies on the latter map can be arbitrary.

### Independent check of high frequencies

Here is an alternative to the [concentration and deletion argument](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md#L62-L78). For $`1\le s\le\sqrt n`$ choose $s$ active rows and condition on the entire live/dead pattern. If at least half the chosen rows are dead their independent mean factors give at most $`(2n)^{-s/4}`$ in magnitude. Otherwise use $`h\ge s/2`$ chosen live rows, $`h\le s`$.

Generate the injection by uniformly permuting the $`2n`$ labels into $n$ assigned and $n$ unused slots. Group each selected live slot with $`g-1`$ distinct unused slots, disjoint across groups, where $`g=\lfloor n^{1/4}\rfloor`$. Reveal just the sets of labels in the groups, then the arrangement outside. Inside each group $G$ the assigned label is independently uniform. The unused slots suffice because $`h(g-1)\le n`$. Call an $L$ row marked when its variable name bits carry a nonzero frequency. A missed marked row integrates to zero since the low bits of its independent name cover a full cube.

* Two or more marked labels in $G$ force a miss.
* One marked label must be the selected one, costing a factor at most $`1/g`$.
* With none marked the magnitude is the absolute group average of the selected row's sign $`\phi(j)=\chi(b_j)`$, up to fixed phases.

Other factors have magnitude at most one. Bound each group by $`1/g+|\sum_{j\in G}\phi(j)|/g`$. Reveal the groups in order. Given earlier groups, the next is a uniform sample from a population of size $`D\ge2n-hg`$. Its population mean $u$ has magnitude at most $`(\sqrt{2n}+hg)/(2n-hg)=O(n^{-1/4})`$. The variance of the sample mean is

```math
\frac{D-g}{g(D-1)}(1-u^2)\le\frac1g .
```

Indeed the sum of pairwise products of distinct centred values over ordered pairs is minus their sum of squares. Thus the conditional mean of the group bound is at most $`1/g+|u|+1/\sqrt g=O(n^{-1/8})`$. Successive conditioning, starting with the last factor, bounds the product expectation by $`(O(n^{-1/8}))^h`$. Only the arrangements inside given sets need to be independent. Uniformly in $p$, every character with at least $s$ active rows consequently has mean of magnitude at most $`n^{-s/32}`$ for large $n$.

### Cancelling the low degrees

I replaced exterior polynomial growth by interpolation. Fix $`b\gt0`$ and $`A\ge4b`$, put $`s=\lfloor\sqrt{n/A}\rfloor`$ with $`A\ge1`$, and interpolate at

```math
p_0=b/n,\qquad p_j=Aj^2/n\quad(1\le j\le s-1).
```

For large $n$ these are distinct in $`[b/n,1]`$. Let $`\ell_j`$ be the weights for evaluation at zero on degree below $s$, and $`\alpha=b/A`$. The weight at the first node is at most $`(1-2\alpha)^{-1}`$, using $`\prod_{j\ge1}(1-\alpha/j^2)\ge1-2\alpha`$ since $`\sum_{j\ge1} j^{-2}\le 1+\int_1^\infty x^{-2}\,dx=2`$. For $`1\le j\le l=s-1`$ the remaining weights satisfy

```math
|\ell_j|=\frac{\alpha}{j^2-\alpha}
\prod_{1\le i\le l,\ i\ne j}\frac{i^2}{|i^2-j^2|}
=\frac{\alpha}{j^2-\alpha}\frac{2(l!)^2}{(l-j)!(l+j)!}
\le\frac{4\alpha}{j^2}.
```

Thus $`\sum_j|\ell_j|\le L=(1-2\alpha)^{-1}+8\alpha`$. Use $`\mu=D_0-\sum_j\ell_j D_{p_j}`$. This annihilates the constant and every character with fewer than $s$ active rows. Other character integrals have magnitude at most $`(1+L)n^{-s/32}`$. Meanwhile $`\mu(f)\ge1-Le^{-b}`$ and $`\|\mu\|_1\le1+L`$. Choose $b$ large and then $A$ large so that $`1-\eta-L(\eta+e^{-b})\gt0`$, possible for every fixed $`\eta\lt1/2`$ since $L$ tends to one. The common test gives $`\log_2 C_m(\eta)=\Omega_\eta(\sqrt n\log n)`$. No variation bound for the exact test below is needed.

## Exact error with a test depending on later frequencies

Set $`M=n`$ and $`r=\sqrt n/2`$, with $`d\ge2`$ even. In addition to the colour and split block use $`2n`$ positions $`A_i,C_k`$ in $t$ and $n$ extra positions $`D_i`$ in $v$. For independent uniform permutations $`\pi,\sigma`$ the [copy diagram](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md#L105-L118) is

```math
A_i\longrightarrow b_{\pi(i)}
\longrightarrow C_{\sigma(i)}
\longrightarrow D_{i+1}
\longrightarrow A_{i+1}.
```

Arrows follow reads, with cyclic indices and $`o=A_1`$. In this diagram all positions of $t$ are on the cycle. Allow only the first arrows to vary at fixed permutations. Each name can use **all** $`2n`$ suffixes. If the earliest change in order $`1,\ldots,n`$ points to a dead row, the path from $o$ reaches it regardless of all subsequent names. The test below assigns no weight to a first change to a different live name, even if such a print is promised.

### Correction and support

Use groups of $r$ consecutive first arrows. Write $`\lambda_i`$ for their suffix frequencies. On the dead list project $`\chi_{\lambda_i}`$ orthogonally onto the span of the constant and the characters at **later positions in its group**. Evaluate this fitted linear combination on the live list and subtract it from the original character. Write $`U_{ij}`$ for the residual at $`b_j`$.

To check that this is well defined, take a set of at most $`r+1`$ distinct frequencies. On either list their normalized Gram matrix has unit diagonal and off-diagonal magnitudes at most $`1/\sqrt n`$. By $`2|xy|\le x^2+y^2`$ the mean square of any combination with coefficient vector $a$ lies between $`\|a\|_2^2/2`$ and $`3\|a\|_2^2/2`$. In particular the fit has unique coefficients. For fixed later frequencies its evaluation at $`b_j`$ is a linear functional of the input's dead values. These are exactly the [interpolation weights](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md#L120-L143) obtained by inverting the dead Gram matrix. The functional itself is independent of $`\lambda_i`$.

For each pair of permutations define the signed measure on the suffixes by character integrals $`\prod_i U_{i,\pi(i)}`$. This is valid by inversion on the complete product of suffix cubes, keeping the other printed fields fixed. Inverting in order, at a live input name $`x_i`$ the row average over $`\lambda_i`$ of $`\chi_{\lambda_i}(x_i)U_{i,\pi(i)}`$ is $`[x_i=b_{\pi(i)}]`$. Every correction is a combination of evaluations on dead names and vanishes in this average. Later factors are unchanged. Thus the intended description has weight one and a first difference at any other live name has weight zero. Every remaining support point is blue. The constant is fitted exactly, so the all-zero frequency has integral zero. The measure has total weight zero and integrates the answer to one. Both facts survive averaging over permutations.

### Norm and full print characters

A zero or repeated frequency in a group kills the product since some projection then reproduces its input. Otherwise, within each group the residuals on the dead list are mutually orthogonal. Each is orthogonal to the span containing all later residuals, and each has mean square at most one. Every combination of these residuals uses the same coefficients on the original characters and constant when evaluated on either list. The two Gram estimates therefore give, for a group of rows $G$ and arbitrary scalars $`a_i`$,

```math
\sum_j\left(\sum_{i\in G}a_i U_{ij}\right)^2
\le 3n\sum_{i\in G}a_i^2 .
```

This independently checks the [operator bound](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md#L159-L168). Transpose the estimate and add squared norms over $`n/r`$ groups to get $`\|U\|_{\rm op}\le\sqrt3\,n/\sqrt r`$.

A whole-print character also reads second and third arrows. Their contributions are signs $`V_{jk}`$ and $`Z_{ki}`$ from the records reading $`C_k`$ at $`b_j`$ and $`D_{i+1}`$ at $`C_k`$. The last arrows and all other fields give a fixed sign. Apart from this sign the integral is

```math
\frac1{(n!)^2}\sum_{\pi,\sigma}
\prod_i U_{i,\pi(i)}V_{\pi(i),\sigma(i)}Z_{\sigma(i),i}.
```

For independent uniform sign vectors $z,y$ let $`H=U\,\mathrm{diag}(z)V\,\mathrm{diag}(y)Z`$. The numerator equals the expectation of $`(\prod_j z_j)(\prod_k y_k)\prod_i H_{ii}`$. In the expansion a missing label cancels under flipping its sign. Hitting all labels once in each list gives precisely the two permutations. By Cauchy–Schwarz on entries,

```math
\sum_i |H_{ii}|\le
\|U\,\mathrm{diag}(z)V\|_F\|\mathrm{diag}(y)Z\|_F
\le n^2\|U\|_{\rm op}.
```

The arithmetic-geometric mean bound and $`n!\ge(n/e)^n`$ now give character magnitude at most

```math
\frac{(n\|U\|_{\rm op})^n}{(n!)^2}
\le(\sqrt3\,e^2/\sqrt r)^n
=2^{-(n/4)\log_2 n+O(n)} .
```

Applying the common test at zero error proves the exact lower bound. The possibly large signed variation cannot be discarded at positive error.

## Size and limits

For exact error the split block occupies $`[2n,4n-1]`$. Among $`5n+1`$ coordinates, excluding the colour and this block leaves exactly $`3n`$ positions for the other three lists. For positive error the corresponding split block occupies $`[4n,8n-1]`$, disjoint from the colour and the $`[n,2n-1]`$ positions of $t$. The admissible $n$ in each case grow by factors of four. Choosing the largest fitting size gives $`n=\Theta(m)`$ even immediately below a transition. In particular $`N=\Theta(m\log m)`$ and $`\log N=\Theta(\log m)`$, proving the two asserted rates.

This verifies coefficient costs on the stated unary promise. The calculation supplies no unrestricted time or circuit lower bound. The [pinned comparisons](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/result.md#L43-L51) include Nisan and Szegedy on Chebyshev approximation and Eberhard, Manners and Mrazović on Fourier coefficients of bijections. No external lower bound is a premise here. Priority, larger localities and later revisions were outside this review.

## Reproduction and formal coverage

* [words.py](words.py) checks all semantic pairs through $m=4$ with the given source conditions, including loops and multiple endpoints. At $m=4$ alone, 366 promised pairs reach the third branch. It checks 91 layout boundaries, all 1,024 frequency masks on the ten varying bits of the positive test at $n=2$, and all 2,341 intended or first-dead continuations for one exact diagram at $n=4$. The latter include blue words with eight tails.
* [duals.py](duals.py) tests interpolation through 50 nodes and errors up to 0.499999, the sampling identity and 280,736 group and mask cases. It inverts every ordered pair of distinct labels at $n=16$ with the prescribed group size two, then checks rational orthogonalization on larger groups.
* [Moments.lean](Moments.lean) checks the signed test with a free offset, the covariance and conditional group estimates, the two-sided Gram estimate, transfer from dead to live residuals and transposition. [Select.lean](Select.lean) checks both permutation sums by sign averaging for an arbitrary three-index array. Lean 4.19.0 at trust zero reported only `propext`, `Classical.choice` and `Quot.sound` across the listed theorems. The graph and print interpretation, conditional sampling construction, interpolation, projection and Fourier instantiations, polynomial norm argument and asymptotics remain hand proofs.
* I replayed the pinned [unary.py](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.py) and [Suffix.lean](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/Suffix.lean). They passed the finite tests and the inverse-prefix check under its stated shift and row hypotheses.

Run from the repository root with the existing pinned Mathlib build.

```sh
set -e
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-unary
python3 -B "$here/words.py"
python3 -B "$here/duals.py"
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for f in Moments Select
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/$f.lean"
done
```
