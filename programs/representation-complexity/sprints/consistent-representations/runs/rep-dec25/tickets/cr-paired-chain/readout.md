# A cost for extracting large input groups from arbitrary solutions

TIMING · `rep-dec25/cr-paired-chain` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

**Question about the lower-bound method.** Could we replace the prefix restriction of [profile (3)](profile.md#prefix-restriction-and-a-charge-for-exceptions) at `4948551ca0b389828869b660a573cf6a57ca6baa` by a more general linear combination of words that always works? To isolate the quantifier, require the same readout to work for every final-norm representation. It may depend on all link and boundary weights. The readout can access all coefficients at no circuit cost. We count how many copies of the original output vector it produces. For one group of $q$ new real variables the exact minimum is $`\lceil q/4\rceil`$ copies. This also rules out a direct, independent readout per group with low total copy cost. It is a restriction on the reduction, leaving the existence of cheap solutions open.

## Model and the exchange test

Write $z$ for a word of length $k$ in the four letters at each site and $`V_z\in\mathbb R^m`$ for its coefficient in a solution of [the assigned problem](chunk.md). Thus $`\lVert V_z\rVert^2=w_z\gt0`$. Let $`F_z(y)\in\mathbb R^r`$ depend linearly on $`y\in\mathbb R^q`$. Require

```math
\left\lVert\sum_z F_z(y)\otimes V_z\right\rVert^2
=\lVert y\rVert^2 \qquad (1)
```

for every $y$ and every solution. The tensor product means $r$ linear combinations of the vector coefficients, giving $`rm`$ scalar outputs. This convention also allows normalization by dividing the $`F_z`$ by weight roots. The same argument applies to any number $d$ of letters per site, replacing four by $d$.

Call $`(a,b)`$ an exchange of $`(z,w)`$ if the two unordered letters agree with multiplicity at every site. For (1) to hold one needs, for every $y$,

```math
\langle F_z(y),F_w(y)\rangle
=\langle F_a(y),F_b(y)\rangle . \qquad (2)
```

Indeed for a genuine exchange other than the identity or reversal all four words are distinct. Starting with the diagonal Gram of the $`V_z`$, add $`\epsilon`$ at the symmetric pair $`z,w`$ and subtract it at the pair $`a,b`$. This leaves the input polynomial unchanged, since the two ordered products are the same monomial. Both modified two-by-two blocks are positive definite for $`0\lt\epsilon\lt\min(\sqrt{w_z w_w},\sqrt{w_a w_b})`$. They are Gram matrices of real vectors. Subtraction of (1) before and after the change gives (2).

The test still works **among polynomial-cost solutions, provided one exists**. Start with any such family. Remove the four words by partitioning their complement according to the first prefix which differs from all four. The surviving prefixes form at most $`4dk`$ disjoint cylinders, since at each depth there are at most four prefixes still matching a removed word. Inside each cylinder keep the given amplitudes and set the unwanted variables at its fixed sites to zero. These are still linear leaves. Concatenate over cylinders. The squared norm now equals the desired polynomial minus the four diagonal terms. Put these four words back on separate output coordinates, using first the diagonal four-word Gram and then the two perturbed blocks. The two completions use the **same** remaining outputs and the same tree. The extra cost is polynomial, even if we copy all circuits, compile all squares and pay the new output sum separately. The perturbation can be chosen afresh for each test. One need only require uniformity of the readout on these completions.

Conversely (2) and $`\sum_z w_z\lVert F_z(y)\rVert^2=\lVert y\rVert^2`$ suffice. Group the expansion by the unordered letter pairs. The readout inner product is constant on each class, and the original Gram sums on mixed classes are zero by the final norm. This equivalence works pointwise even for nonlinear dependence on $y$.

## The dimension bound

Consider the linear space $L$ of arrays $`(F_z(y))_z`$ as $y$ varies. It has dimension $q$ by (1). Order the words by their integer values in base $d$. For each word $z$ take the subspace $`W_z\subseteq\mathbb R^r`$ of entries at $z$ of arrays in $L$ vanishing at every earlier word. Filtering by these successive vanishing conditions gives

```math
q=\sum_z\dim W_z.
```

**Orthogonality.** Let $`z\lt w`$ differ at two or more sites. Choose arrays $F,G$ in $L$ vanishing before $z,w$ respectively. Exchange one differing letter to get $`a,b`$, so $`a\ne z,w`$ and $`a+b=z+w`$ as integers. Applying (2) to $`F+G,F,G`$ gives

```math
\langle F_z,G_w\rangle+\langle G_z,F_w\rangle
=\langle F_a,G_b\rangle+\langle G_a,F_b\rangle .
```

The second term on the left is zero. On the right either $`a\lt z`$ or $`b\lt w`$, since equality of the two sums precludes both weak reverse inequalities unless $`a=z`$. Similarly either $`a\lt w`$ or $`b\lt z`$. Thus both terms on the right vanish. This proves $`W_z\perp W_w`$. One must not assume both exchanged words lie between the original two. In base four, exchanging the first letters of `01` and `10` gives `11` and `00`.

Color a word by the sum of its digits modulo $d$. Different words of one color differ in at least two places. Their spaces are pairwise orthogonal, so each color contributes at most $r$ to the dimension sum. Hence

```math
q\le d r . \qquad (3)
```

This is sharp for every $`k\ge1`$. In one output copy fix all letters but one. Any two of the $d$ remaining words have orthogonal original vectors, since changing just one letter gives a mixed coefficient with only the two orders. After dividing by their lengths these vectors carry $d$ coordinates isometrically. Repeat with disjoint input coordinates across copies, padding the last with zeros. This proof works for every positive diagonal polynomial on these letters, including rank-one resets.

## Independent blocks, and what remains possible

For $t$ new groups let the right side of (1) be $`\prod_i\lVert y_i\rVert^2`$, where $`y_i\in\mathbb R^q`$. For disjoint sets of original sites consider a readout of the form

```math
F_z(y)= c_z \bigotimes_{i=1}^t F^i_{z_i}(y_i),
\qquad F^i_{z_i}(y_i)\in\mathbb R^{r_i}.
```

Here $`z_i`$ is the local word on block $i$, the $`F^i`$ are linear and the scalar $`c_z`$ can depend on the **whole** word. Require the retained support to be a Cartesian product of allowed local words and a nonempty exterior set, with $`c_z\ne0`$ everywhere on that product. This includes the prefix test and permits nonfactorizing rescalings there. The copy count is $`\prod_i r_i`$.

Choose exterior words and local inputs from an actual nonzero output. Hold all blocks except $i$ fixed at these values. Apply (2) to exchanges within block $i$. The other blocks contribute a common nonzero squared norm, so the exchange test holds for the linear arrays $`(c_z F^i_{z_i}(y_i))_{z_i}`$ at this exterior. Their image dimension is at most $`4r_i`$. The local array at that exterior must be injective in $`y_i`$. Otherwise some nonzero $`y_i`$ kills every retained local word, hence every output for all choices of the other inputs. Equation (1) excludes this. Therefore, for this model,

```math
\prod_i r_i\ge (q/4)^t .
```

For $`q=\lfloor\sqrt k\rfloor`$ and $`t=\lfloor\sqrt{\log_2 k}\rfloor`$ this charge alone grows faster than the lower bound in [profile (5)](profile.md#quantitative-implication-under-euclidean-prices), so comparing that bound with this copy count cannot rule out polynomial $m$. The dimension argument is unconditional.

A joint readout depending multilinearly on all $`y_i`$ satisfies (3) with the **whole** copy count $r$ after fixing the other inputs to unit vectors. This only forces $`r\ge q/4`$. Reusing the same coordinates across groups can matter. The proof gives no product lower bound for joint readouts, arbitrary non-Cartesian support, signed products in place of real squares, or a readout tailored to the actual Gram. Nor does it bound the rank after further compression depending on the given solution. In particular the test in [edge.md](edge.md#four-entries-per-matrix) avoids the perturbations above because inconsistent paths have zero weight.

## Checks and comparison

Condition (2) says the readout Gram is invariant under transposing the indices in any subset of sites. [Kraus, Cirac, Karnas and Lewenstein](https://arxiv.org/pdf/quant-ph/9912010#page=1) study separability for a fixed operator including a partial-transpose invariance condition in two by $N$ dimensions. Here the object bounded is the dimension of a **linear family of factors** whose real Grams all obey (2). The proof uses neither separability nor a classification of such operators. The one-coordinate support calculation is the elementary case of [the mixed coefficient calculation](profile.md#the-scalar-polynomial-at-a-pair-of-words).

[Python](readout.py) checks 101,232 genuine one-letter exchanges and 8,568 same-color pairs through length four, two sharp readouts, a failed fifth coordinate and the prefix partition through length six. [Lean](Readout.lean) checks polarization, both order comparisons in the orthogonality step and the scalar probe inference. Its three trust-zero reports list `propext`, `Classical.choice` and `Quot.sound`. The implementation of the perturbation, dimension count, sharpness and block application are hand arguments.

```sh
python3 -B "$T/readout.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Readout.lean")
node graph/github_math.cjs "$T/readout.md"
```
