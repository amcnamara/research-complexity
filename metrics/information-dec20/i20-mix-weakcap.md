# Vanishing cross coefficients suffice on the six-letter law

MIX · i20-mix-weakcap · Start `5891178ce` · Hand proof with partial formal checks.

## Decision

Take $`p(x,y)=2^{xy}/7`$ on $`x\in\{-1,1\}`$, $`y\in\{-1,0,1\}`$. The target is $`P=p^{\otimes n}`$. One label drawn in advance selects a visible Gibbs law on all pairs, with free sampling randomness and no more hidden variables. Its natural log score may contain arbitrary linear fields and cross terms $`(x_i,y_i)A_{ij}(x_j,y_j)^\mathsf T`$ between distinct pairs on the complete graph. There are no internal terms such as $`x_i y_i`$ or $`y_i^2`$. The cap applies to each entry of each combined cross matrix.

**Yes.** Some cap tending uniformly to zero permits subexponential count. In fact the construction below gives positive components, with $M$ the label count, satisfying

```math
 \max_{i\lt j}\|A_{ij}\|_{\rm entry}=O(1/\log n),\qquad
 \log M=o(n),\qquad
 \mathrm{TV}(P,Q_*)\to0. \qquad (1)
```

Here the norm denotes maximum entry magnitude. Thus for every **positive fixed** cap and every fixed tolerance strictly between zero and one the minimum count is superpolynomial and subexponential. The former conclusion follows from the [polynomial test](i20-mix-featurecap.md) checked at [`d6579429e`](i20-check-featurecap.md). A local positive quadratic matching $`\log p`$ modulo affine functions needs a nonzero mixed entry and a zero second diagonal, which is impossible.

The [shrinking-cap lower bound](i20-mix-blockcaps.md#six-letters-and-an-unbounded-local-price) checked at [`43d276c7a`](i20-check-blockcaps.md) still forces exponential cost at caps up to $`C\log n/\sqrt n`$ for fixed $C$. The [Gram reduction](i20-synth-recap.md) at `0bb1072a0` applies to scalar unit Gram certificates. Its cap reduction alone does not preserve integer sign constraints. The [constant-cap construction](i20-mix-sixletters.md) at `e46aec0da` used such constraints with a fixed penalty and a binary weight estimate. The proof here changes the constraint matrix and the representation of integer errors. [CHECK at `ae3013869`](i20-check-sixletters.md) supplied an independent proof of the earlier weight estimate after finding a distance issue in the printed proof of a cited theorem. Our argument below is independent of that estimate and uses only finite-dimensional linear algebra and convexity for the counting step.

## A tensor of signed lines with a common slope

Put

```math
 s=\left\lfloor\tfrac12\sqrt{\log_2 n}\right\rfloor,\qquad
 L=2^s,\quad k=s^2,\quad q=L^s=2^k,\quad d=q^2,\quad N=Ld .
```

Consider sufficiently large $n$. Use consecutive groups of at most $N$ pairs, filling each before starting the next. For every group we will use up to $N$ integer columns of length $d$.

For a fixed slope $a$ in the field of $L$ elements, use the signed lines on its affine plane. Each column is a function of $`(u,v)`$,

```math
 g_{a,b,h}(u,v)=\mathbf1_{\{v=au+b\}}(-1)^{h\cdot u}.
```

Here $h$ ranges over binary vectors of length $s$ and the dot product uses binary coordinates of $u$. As in [the real frames at `264764470`](i20-synth-frames.md#real-frames-for-every-size), varying $`b,h`$ gives a basis of orthogonal columns with squared lengths $L$. Distinct slopes have all cross inner products equal to signs, because two such lines meet once.

Take tensor products over $s$ separate copies of this plane, using the **same slope** in all factors but independent choices of intercept and character. For each slope the tensor columns form a basis of $d$ orthogonal columns of squared length $q$. Different slopes still give cross inner products of absolute value one. For a group of length $`m\le N`$, choose any $m$ of these $N$ columns to form a matrix $B$ with columns $`c_i`$. Then

```math
 B B^\mathsf T\preceq Lq I,\qquad \|c_i\|^2=q,\qquad
 |\langle c_i,c_j\rangle|\le1\quad(i\ne j). \qquad (2)
```

## The actual visible laws

Put $`\kappa=\log 2`$. Within one group take every **distinct** $`h_0\in B\{-1,1\}^m`$ once. At that label use an unnormalized table

```math
 p^{\otimes m}(x,y)
 \exp\left(\frac{\kappa}{q}\langle h_0-Bx,By\rangle
             -\frac1k\|h_0-Bx\|^2\right). \qquad (3)
```

The mixed term cancels the matched score $`\kappa\sum_i x_i y_i`$ exactly. The first-coordinate squares are constants. All remaining terms are allowed, with combined cross matrices

```math
 -\langle c_i,c_j\rangle
 \begin{pmatrix}2/k & \kappa/q\\[0pt]\kappa/q & 0\end{pmatrix}.
```

Thus the entry cap is at most $`2/k`$. Weight each normalized table proportionally to its original mass, giving the normalization of their sum. For different groups select the tuple of labels as a single label with product weights. Cross matrices between groups vanish. As each group has at most $`(2N+1)^d`$ labels and $`N\le n`$ for large $n$,

```math
 \log M\le\lceil n/N\rceil\,d\log(2N+1)
 \le (2n/L)\log(2N+1)=o(n).
```

On every word $`h_0=Bx`$ contributes exactly $`p^{\otimes m}`$. Each other label has $`h_0-Bx=2z`$ for a distinct nonzero $`z\in\Lambda=B\mathbb Z^m`$. Enlarge to **all** such $z$ before averaging so that the $`y_i`$ are unconditionally independent, symmetric and bounded by one. By $`\cosh t\le e^{t^2/2}`$ and (2), the mean exponential contribution per $z$ is at most

```math
 \exp\left(-\frac4k\|z\|^2+\frac{2\kappa^2}{q^2}\|B^\mathsf Tz\|^2\right)
 \le e^{-3\|z\|^2/k}
```

since $`2\kappa^2 L/q\le1/k`$ eventually. Consequently group excess mass and therefore group TV are at most

```math
 \sum_{z\in\Lambda\setminus\{0\}}e^{-3\|z\|^2/k} . \qquad (4)
```

We prove this is $`o(1/n)`$ uniformly in the choice of columns. Summing group TV by the product coupling will finish (1).

## Parities at several binary positions

On a single plane let $U$ be the binary linear span of the unsigned lines, and $V$ the ambient binary space of length $`L^2`$. We have

```math
 \dim U\le 3^s .
```

Indeed over the field of $L$ elements the indicator equals

```math
 1+(v+au+b)^{L-1}
 =1+\prod_{j=0}^{s-1}(v^{2^j}+a^{2^j}u^{2^j}+b^{2^j}).
```

Each bit position contributes either $v$, $u$ or neither to the corresponding monomial exponents. At most $`3^s`$ monomials occur, including the constant. The binary rank is the same as the extended-field rank by the minor criterion. Also $U$ is invariant under translations of the plane.

For $`0\le j\lt s`$ define $`C_j`$ in $`V^{\otimes s}`$ as the sum of product subspaces with $V$ in at most $j$ positions and $U$ elsewhere. This binary code is invariant under independent translations in every factor, a transitive action on the $d$ coordinates. It has rate

```math
 R_j=\dim(C_j)/d
 \le 2^s (3/4)^{s(s-j)} . \qquad (5)
```

This follows by adding dimensions over the choices of the exceptional positions. For $`J=\lceil 2\log_2 k\rceil`$ we have $`J\le s/2`$ eventually, hence $`R_J\le e^{-c k}`$ for some absolute $`c\gt0`$.

**Carry lemma.** For any $`z\in\Lambda`$ divisible coordinatewise by $`2^j`$,

```math
 (z/2^j)\bmod 2\in C_j \qquad(0\le j\le J). \qquad (6)
```

Choose a binary change of basis carrying $U$ to the first $`\dim U`$ coordinates. Lift its matrix to integers using zero and one entries. Each transformed signed line has even entries outside those first coordinates, since reduction modulo two removes all signs. Apply the tensor power of the integer matrix to $z$. At a multi-index with $b$ outside coordinates, every generating column contributes a multiple of $`2^b`$ by its product structure. This divisibility holds for every integer linear combination. The integer transform commutes with dividing the divisible input by $`2^j`$. After division, every position with $`b\gt j`$ vanishes modulo two. Binary inversion now gives exactly the inclusion in (6). No equality of the integer spans before and after the change of basis is needed.

## A transitive code bound valid at very small rates

Write $`C=C_J`$ and $`R=R_J`$. For any binary coset $E$ of $C$ and $`a\gt0`$,

```math
 \sum_{b\in E} e^{-a\,\mathrm{wt}(b)}
 \le (1+e^{-a/R})^{Rd}. \qquad (7)
```

To prove it, choose $Rd$ coordinate positions projecting the code bijectively onto all binary words of that length. Such an information set exists by column rank of a generator matrix. Take its translate $I$ by a uniform element of the translation group. Each position is included with probability $R$. Thus a fixed binary word $b$ has expected restricted weight $`R\,\mathrm{wt}(b)`$. Convexity of the exponential gives

```math
 e^{-a\,\mathrm{wt}(b)}\le
 \mathbb E_I e^{-(a/R)\mathrm{wt}(b|_I)}.
```

Sum over the coset. For every translate the restricted coset runs through every possible binary word exactly once, giving (7). In particular this controls the sum even on a shifted set of possible digits.

## Encoding negative and positive coordinates together

For an integer $x$ let $`b_j(x)`$ be bit $j$ of its residue modulo $`2^{j+1}`$, counting from bit zero, and put $`b_{-1}=0`$. Use the Gray digits

```math
 g_j(x)=b_j(x)\oplus b_{j-1}(x).
```

The digits determine the ordinary bits successively, and those determine the integer by its residues. The ordinary bits eventually stabilize, so only finitely many Gray digits are nonzero, including for negative inputs. This convention avoids paying for independent signs in the low digits.

If $`g_j(x)=1`$ for $`j\ge1`$, the residue modulo $`2^{j+1}`$ lies in $`[2^{j-1},3\cdot2^{j-1})`$, so $`|x|\ge 2^{j-1}`$. If $`j=0`$ and the digit is one then $`|x|\ge1`$. Summing the geometric progression through the highest nonzero digit gives

```math
 \sum_{j\ge0} 4^j\,\mathrm{wt}(g_j(z))\le (16/3)\|z\|^2 .
```

Here digits act coordinatewise. If two vectors in $`\Lambda`$ agree on the Gray prefix below position $j$, all residues modulo $`2^j`$ agree. Their digit difference at $j$ modulo two is therefore their integer difference divided by $`2^j`$ and reduced modulo two. For $`j\lt J`$, (6) places that difference in $C$. So the allowed next digit vectors of each prefix lie in one coset.

It follows that $`e^{-3\|z\|^2/k}`$ is at most the product of $`e^{-a_j\mathrm{wt}(g_j(z))}`$ for $`a_j=4^j/(2k)`$. Sum iteratively over digits. At every low digit use (7) for the possible next digits. At higher digits permit every binary word. The resulting bound, first for bounded digit length and then by increasing that bound, is

```math
 \sum_{z\in\Lambda} e^{-3\|z\|^2/k}
 \le (1+e^{-1/(2kR)})^{JRd}
    \prod_{j\ge J}(1+e^{-4^j/(2k)})^d . \qquad (8)
```

The logarithm of the right side is at most

```math
 Jd\,\exp(-e^{ck}/(2k)) + 2d\,\exp(-k^3/2)=o(1/n),
```

since $`4^J\ge k^4`$, $`d=4^k`$ and $`\log n=O(k)`$. The tail is bounded by twice its first term by successive ratios. The zero vector contributes one. This proves (4) is $`o(1/n)`$, completing (1).

## Remaining range

The construction gives one vanishing cap sequence in the actual visible model. The lower bound at $`C\log(n)/\sqrt n`$ leaves a gap to the present $`O(1/\log n)`$. Taking a polynomially small penalty in this same argument would require controlling many more digit levels before the unrestricted tail becomes negligible. In (5) the argument loses its small-rate guarantee by $`j=s`$, where $`C_s`$ under the same definition is the full space. A sharper boundary would need a stronger description of the integer sums or a different lower bound. No exact threshold for the cap sequence or count is claimed.

## Checks and formal scope

[Python](i20-mix-weakcap.py) with `python3.13 -B` and NumPy verifies the frame, tensor divisibility and 1,552 translated quotient columns on two or three factors at field sizes two and four. It tests 131,073 signed integers for exact decoding and weighted digit energy, and all 128 cosets of a length-16 product code against (7) using integer arithmetic. At five sites on two binary factors, 248,832 word-label scores agree with their legal expansion and the normalized TV is about 0.0004843. These small cases check identities independently of asymptotic bounds.

[Lean](i20-mix-weakcap.lean) verifies the finite averaging step of (7) from the expected restricted weights and each restricted sum bound. It also proves the middle-residue implication for negative and positive integers in the Gray digit estimate. Both pass on Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with trust zero and only standard axioms. The finite geometry, rank and quotient claims, hypotheses of the averaging lemma, full digit enumeration, TV and asymptotics are hand arguments. Independent review and priority are open.
