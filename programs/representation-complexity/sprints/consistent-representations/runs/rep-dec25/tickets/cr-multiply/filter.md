# Detect a mismatch with short parity sums and explicit square certificates

TIMING · `rep-dec25/cr-multiply` · 26 December 2026 UTC · [simulation](../../../../../../OBLIGATIONS.md) · candidate auxiliary lemma

A block will contain $b$ Boolean mismatch flags $`h_i`$. We must suppress a large quantity on a mismatch and preserve a constant on equality. A number that merely estimates equality to high accuracy would leave the exact representation problem unresolved. We need explicit sums of squares for the inequalities used in that estimate.

A character of $h$ is a parity sign $`(-1)^{u\cdot h}`$ with $`u\in\{0,1\}^b`$. Products of characters are characters. In this note $`U\preceq V`$ means that $`V-U`$ on the Boolean cube is a sum of polynomially many squares of real linear combinations of polynomially many characters. The bounds are polynomial in $`b+2`$ and $`2^t`$, where $`t\ge1`$ is the walk length. All inequalities apply to functions on the same inputs. A nonnegative linear combination of polynomially many certificates is affordable. Multiplying two lists is allowed only when the resulting count is controlled. In particular we track the cost of iteration below.

**Lemma.** There is an absolute $`0\lt\rho\lt1`$ and a real character sum $Z$ of polynomial length, with $`0\le Z\le1`$ and $`Z(0)=1`$, such that

```math
(1-Z)^2\preceq t\sum_i h_i,\qquad
h_i Z^2\preceq \rho^t h_i\quad\text{for every }i . \qquad (1)
```

In the application, a parity sign has a small circuit even with tests involving several input groups. By contrast, multiplying many general sums of such signs could be expensive. We give the construction including that accounting.

## First obtain a constant gap

Take the least $`a\ge2`$ with $`a^a\ge b`$, let $`r=\max(1,\lceil\log_a b\rceil)`$ and choose a power of two $`4a^2\le q\lt8a^2`$. Then $`r\le a`$ and $`q^a`$ is polynomial in $`b+2`$. Indeed $`a\log a=O(\log(b+2))`$ by minimality. Pad the flags by zeros into an array of shape $`a^r`$ over $`\mathbb F_q`$, with $a$ entries on each axis.

Encode along successive axes. On a line of $a$ symbols use the polynomial of degree less than $a$ taking those values on $a$ fixed distinct field elements. Output its values on the full field. If a selected input symbol is nonzero, at most $`a-1`$ outputs are zero. Writing $`\delta=1-(a-1)/q`$, this proves the local inequality

```math
\delta\,{\bf1}_{\text{selected symbol nonzero}}
\preceq \frac1q\sum_{\text{line outputs}}{\bf1}_{\text{symbol nonzero}} .
```

To justify the square certificate, expand the nonnegative difference on all $`q^a`$ input tuples to this line. Use one square per tuple with the square root of the local slack times the tuple indicator. Every intermediate field symbol is binary-linear in the original flags by linear interpolation over a field of characteristic two. A tuple indicator is a product of at most $`a\log_2 q`$ tests of affine binary equations. Each test is half of one plus or minus a parity sign. Thus each indicator has a character expansion of length at most $`q^a`$. Consistency of the equations need not be checked.

Fix an original position $i$. After encoding $j$ axes let $`s_j`$ be the fraction of nonzero entries on the slice with the remaining axes fixed to the coordinates of $i$. Then $`s_0=h_i`$. Average the local inequality over the previously encoded coordinates. This gives $`\delta s_{j-1}\preceq s_j`$. Adding these inequalities with the appropriate powers of $`\delta`$ gives $`\delta^r h_i\preceq s_r`$. The number of positions touched is at most $`r q^r`$ per flag. No earlier list is multiplied by another list. The choice of alphabet and line length ensures $`\delta^r\ge1-r(a-1)/q\ge3/4`$.

For each output symbol include all $q$ binary linear functionals, including zero. Use a mask bit $`y_j`$ equal to one when the chosen functional vanishes. This gives $`N=q^{r+1}`$ bits, each one half of one plus a character. Half the functionals vanish on a nonzero symbol and all vanish on zero. With $`m=N^{-1}\sum_j y_j=1-s_r/2`$ and $`\beta=3/4`$, we have

```math
h_i m\preceq \beta h_i . \qquad (2)
```

Indeed multiply the slice certificate by $`h_i=h_i^2`$ and add the nonnegative constant slack times $`h_i`$. This conditional inequality holds for every index on the same set of masks.

## A sparse walk with a constant gap

Use a real symmetric stochastic matrix $P$ on these $N$ indices of constant row support and spectrum in $`[0,\lambda]`$ off the constants for an absolute $`\lambda\lt1`$. We include a short existence argument. Take $`d=64`$ permutations such that every set of $`1\le s\le N/2`$ indices has at least $`3s/2`$ different images across the permutations. For independent uniform permutations, failure for some set of a given size is bounded by

```math
\binom Ns\binom Nu(u/N)^{ds}
\le \left[\mathrm e^{5/2}(3/2)^{64}(s/N)^{64-5/2}\right]^s,
\qquad u=\lfloor3s/2\rfloor.
```

Use sampling without replacement into a chosen set of size $u$ and $`s\le u\le3s/2`$. The bracket is less than $`10^{-5}`$, so the geometric sum is less than one. Put $`P=I/2+\sum_j(P_j+P_j^\top)/(4d)`$ using their permutation matrices. This is positive semidefinite, and the mass flowing out of a set of size $`s\le N/2`$ is at least $`\phi s`$ with $`\phi=1/(8d)`$, since at least $`s/2`$ different images are outside.

For a nonnegative vector $u$ supported on at most half the indices, integrating the cut estimate over level sets of $`u_i^2`$ gives $`\sum_{ij}P_{ij}|u_i^2-u_j^2|\ge2\phi\sum_i u_i^2`$. Cauchy–Schwarz bounds the square of the left side by $`8(u^\top(I-P)u)\sum_i u_i^2`$. For a mean-zero vector subtract a median and apply the resulting inequality to both the positive and negative parts. The sum of their energies is at most the original energy by the difference-of-values formula for $`I-P`$. Their squared norms sum to at least the original squared norm since the original vector has mean zero. Hence one may use $`\lambda=1-\phi^2/2`$. All constants here are for existence, with no attempt at practical parameter sizes.

## A square certificate for every step

Use averages $`\langle v\rangle=N^{-1}\sum v_i`$ and normalized squared norm $`\|v\|^2=\langle v^2\rangle`$. Put

```math
v_0={\bf1},\quad f_j=y\odot v_j,\quad v_{j+1}=P f_j,\qquad
Z=\langle v_t\rangle,\quad l=\lambda^2,\quad\rho=l+(1-l)\beta .
```

Every entry at step $j$ is a convex combination of products of $j$ masks on walks starting from that entry. There are at most $`(1+2d)^j`$ paths per starting point. A product of $j$ masks expands into at most $`2^j`$ characters. Hence every coordinate is a polynomial-length character sum even at step $t$. The expression is exact, without sampling. Also $Z$ is between zero and one and equals one on the zero word.

For a step write $`v=v_j`$ and $`f=y\odot v`$. We have

```math
\begin{aligned}
\rho\|v\|^2-\|P f\|^2
&=\rho\|v-f\|^2\\[0pt]
&\quad +(1-l)\big((\beta-m)\|f\|^2 + m\|f\|^2-\langle f\rangle^2\big)\\[0pt]
&\quad +l\|f\|^2+(1-l)\langle f\rangle^2-\|P f\|^2 .
\end{aligned} \qquad (3)
```

Multiply throughout by $`h_i=h_i^2`$. The first term uses that the mask is Boolean. Apply (2) to the term with $`\beta-m`$ and multiply its squares by individual entries of $f$ with normalization. For the remaining term in parentheses use

```math
m\|f\|^2-\langle f\rangle^2
=\frac{1}{2N^2}\sum_{u,v}(y_u f_v-y_v f_u)^2
```

since $`y\odot f=f`$. The last line of (3) is a fixed positive semidefinite quadratic form in $f$ by the spectral bound, so it uses at most $N$ squares of linear combinations of its entries. This proves a conditional loss certificate for the step.

Add (3) times $`h_i\rho^{t-1-j}`$ over the steps. Add the conditional variance $`h_i\|v_t-Z{\bf1}\|^2`$ at the end. This gives exactly the second assertion of (1). The step certificates use (2) and the **computed values** of the walk coordinates. They never multiply two earlier step certificates. The local line enumeration, the path expansion, multiplication by a single mask or coordinate, and summation over indices, steps and pairs therefore keep both the number of squares and the number of character terms per square polynomial.

## The other direction

On a fixed walk let $Y$ be the product of the $t$ masks. For a parity on a subset of the original flags its value in $`\{0,1\}`$ is bounded in the square order by the sum of those flags. Indeed for a prefix parity $p$ appending a flag $h$ gives $`p+h-(p\mathbin{\mathrm{xor}}h)=2ph=2(ph)^2`$. All prefix parities are half of one minus a character. Thus $`1-y_j\preceq\sum_i h_i`$ for every mask. Similarly $`1-Y\preceq\sum_{\text{visits}}(1-y_j)`$ by the Boolean union bound. The slack at an additional mask $u$ after a prefix product $v$ is $`(1-u)(1-v)`$, an indicator and hence its own square. Its expansion still has length at most $`2^{t+1}`$.

Finally $`(1-Z)^2\preceq\mathbb E(1-Y)^2=\mathbb E(1-Y)`$ by the variance squares over all walks started uniformly. This proves the first assertion of (1) with the same polynomial costs.

## Comparisons and checks

[Ben-Sasson and Sudan, Theorem 2.7 and discussion](https://arxiv.org/pdf/cs/0408066#page=6) already use high tensor powers of short high-distance codes, including the Reed–Solomon choice. Here the axis size makes **exhaustive enumeration of an input line** polynomial as well. [Jeronimo, Srivastava and Tulsiani, Sections 1.1–1.2](https://arxiv.org/pdf/2311.02263#page=3) study distance proofs as sum-of-squares certificates for Tanner and expander-amplified codes. The walk estimate follows the standard spectral method, compare [the expander hitting theorem, Theorem 1](https://people.seas.harvard.edu/~salil/cs225/spring07/lecnotes/lec8.pdf#page=2). The proof here specifies conditional identities in the original binary flags, pricing character sparsity and the full list of squares. No decoding result or external spectral assumption is needed. Priority is open.

[Lean](Filter.lean) checks the parity step, masking loss, the pairwise square identity, (3) after substituting the mask equality, and the weighted telescope. Its five axiom reports at trust zero list `propext`, `Classical.choice` and `Quot.sound`. [Python](filter.py) checks 1,024 and 1,048,576 symbol-probe values over the fields of size four and eight, respectively. It compares the finite loss calculation against 262,144 explicitly evaluated walk decisions. This uses smaller line dimensions and a lazy cycle at a single size, with its own rational spectral estimate. It tests the identities, without establishing a uniform gap for cycles. The tensor parameters, expander existence, spectral proof and representation bounds are hand arguments awaiting independent review.

```sh
python3 -B "$T/filter.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Filter.lean")
node graph/github_math.cjs "$T/filter.md"
```
