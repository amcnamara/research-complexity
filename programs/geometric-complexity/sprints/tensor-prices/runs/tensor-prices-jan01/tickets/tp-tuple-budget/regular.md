# Regular systems and extra dense equations

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · 1 January 2027. Author application of a preprint result. The direct [two-entry proof](girth.md) and the [two-sided rank obstruction](dual.md) are independent of this citation.

## Which matrices are excluded

Consider the original real addition and the independent maps after the designer chooses it. Write $a$ for the size of a single presentation or deficit representation, at most polynomial. Let $U$ be one of the following matrices with $p\le a$ columns.

* **Primal.** The interval equation matrix of [the deletion test](flow.md), or the slack direction equation matrix $`A_M`$ of a lift. Take $`\lambda=1`$.
* **Dual.** A matrix $`W_H`$ of the [invisible changes](dual.md#1-two-necessary-conditions) of the deficit representation, with row space $H$. Take $`\lambda=1/2`$.

Say a real matrix qualifies for the following estimate if its column matroid is regular, or it has at most two nonzeros per column, or its kernel is the row space of such a two-entry matrix. These conditions are alternatives. A regular matroid has a representation over every field preserving its independent sets. In particular a totally unimodular matrix gives one, since a nonzero square minor is $`\pm1`$ over the integers and stays nonzero in every characteristic. Independent real row operations and nonzero individual column scalings preserve the matroid.

**Result.** One may discard $`o(n^2)`$ exceptional columns. On the rest suppose $U$ is a qualifying matrix with at most $f$ arbitrary extra dense equations, or differs from a qualifying matrix by a matrix of rank at most $f$. If for fixed $`0\lt\epsilon\lt\lambda`$
```math
                 (1+f)p=O(n^{2+\lambda-\epsilon}),
```
then the price of the product test with $`m=\lfloor n/12\rfloor`$ is at least $`\exp(\Omega(n^\kappa))`$ for some $`\kappa\gt0`$. In the primal case one can use $`\kappa=1/32`$. Thus even at $`O(D\log D)`$ cost, $`O(n^{1-\eta})`$ arbitrary extra balance equations on a network for any fixed $`0\lt\eta\lt1`$ cannot make that design escape. This charges interval inequalities and allows all free equations as in the model. It only restricts the form and number of extra equations for this conclusion. It does not restrict the affine image, the real right hand side or the individual capacities.

## Source and derivation

[Knauer, *Logarithmic basis number of graphs and regular matroids*, v2, Theorem 1.4, page 3](https://arxiv.org/pdf/2609.02080v2#page=3) gives an absolute $C$ such that a regular matroid on $`p\ge2`$ elements has a circuit basis of its **binary** cycle space with every element in at most $`C\log p`$ basis circuits. The [version record](https://arxiv.org/abs/2609.02080v2) dates v2 to 14 September 2026. The application uses that theorem as an external premise. The proof in that paper uses decomposition of regular matroids and a priority form of the graph bound. No new proof of the source theorem is claimed here.

For any column restriction of the regular matrix the matroid stays regular. Its binary cycle space is the kernel in the binary representation, since any dependency there decomposes into disjoint minimal ones by removing one at a time. Its dimension $z$ is the same as the real nullity by equality of ranks. Counting all incidences of that basis gives a circuit of size at most
```math
                  C' p\log(2p)/z\qquad(z\gt0).                       \qquad (1)
```
It is a real circuit by equality of independent sets. The one-column case is immediate. We need no identification of binary combinations with real ones. For each of the two-entry hypotheses the same estimate follows directly by [the walk and potential bounds](girth.md#1-how-much-rank-a-sparse-presentation-can-retain) on the restriction. Indeed their bounds hold on every further subset without short dependencies, so choose $k$ just below a quarter of the shortest length, adjusting the constant for bounded lengths.

Consider now a restriction where every subset of at most $l$ columns is independent in $U$. Dropping the exceptional columns reduces its nullity by at most their number. On the other columns let $z$ be the nullity in the qualifying system. Nullity in the modified system is at most $`z+f`$. For $`z\ge2(f+1)`$, choose $`f+1`$ circuits successively by (1), each time deleting one coordinate of the chosen circuit. Remaining nullity before each choice is at least $`z/2`$. These are independent **real** dependencies in the qualifying matrix by the deleted coordinates. Some nonzero linear combination is killed by the added rows or rank perturbation, so is a dependency of the modified system, on at most $`2C'(f+1)p\log(2p)/z`$ coordinates. This exceeds $l$. Including small $z$ gives
```math
 G_l(U)\le o(n^2)+O\left((f+1)(1+p\log(2p)/l)\right).
```
We can always take $`f\le p`$ by restricting to independent extra rows or using the actual perturbation rank. If $`p=o(n^2)`$ the result follows directly. In all cases $`f+1=O(1+n^{(2+\lambda-\epsilon)/2})=o(n^2)`$ for $`p\ge1`$ by the displayed size hypothesis and $`f\le p`$.

Take $`l=\lfloor n^{\lambda-\epsilon/2}\rfloor`$. The bound is $`o(n^2)`$. In the primal case [one cube](girth.md#2-charging-a-single-physical-lift) loses $`\Omega(n^2)`$ reading dimensions and forces the result. In the dual case use [the power version](dual.md#5-the-other-side-at-this-same-mixture) with $`\alpha=\lambda-\epsilon/2`$. The two exclusions test one physical cost and can be used separately.

## Scope

Regularity of the hidden matrix does not follow from regularity of the presentation, and neither is assumed universally. For example take four interval variables without equations and map to two independent reading directions using four pairwise nonproportional planar columns. In these variables the hidden space is two-dimensional and every two coordinates on it are independent, since setting them to zero forces the other two to vanish. In slack variables for the box this just appends the negatives of the four changes. The restriction to the original four columns of the hidden matrix cannot be binary, since there are only three nonzero binary vectors in dimension two. The slack equations merely fix the sum of each opposite pair. For instance a dense real matrix of powers at distinct points has no short column dependencies up to its row rank. Small lift cost alone supplies no estimate (1) of the required strength. The lower bounds here apply to the listed designs and to the support price on them. The unrestricted counting-order question for $B$ and the full objective $V$ remain open.
