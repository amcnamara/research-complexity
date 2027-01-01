# One dictionary for all mixtures of bounded moment rank

**GLUE · [slack](../../../../../../OBLIGATIONS.md) · structural control, author proof.** Write $a$ for the incidence vector of a mask drawn from the [direct mixture](../../../../MODEL.md) and $`M=\mathbb E_\lambda aa^\top`$. Fix $`1\le d\le k=3r`$ before choosing the added body. There is one polytope $Q$ with one set of joint columns on **every** mixture with $`\mathrm{rank}\,M\le d`$, at cost

```math
             \mathrm{xc}(Q)\le k\,2^{O(d^2)},\qquad b\le D\,2^{O(d^2)} .    \qquad (1)
```

Here $`r=\lfloor n/12\rfloor`$, $`D=n(n+1)/2`$. In particular, all simplices supported on at most $d$ masks have a **polynomial** joint price through $`d=O(\sqrt{\log n})`$. This holds on their union, with arbitrary real weights and no positive lower bound on a nonzero weight. Rank is a property of the price itself. A distribution on all choices of one member of each of $r$ disjoint pairs, for example, can have $`2^r`$ atoms at rank $`r+1`$.

The previous [profile bound](../om-descent/profiles.md) at `82679b11ed95c501163d89990f42e3d558935f40` gives $`D\,2^{O(m)}`$ for at most $m$ different membership patterns among labels. Rank $d$ permits $`2^d`$ such patterns. The main change here is to represent a list by at most $d$ independent patterns. The proof uses the terminal penalties of that work and [DENSE's replacement identity](../om-dense/segments.md#one-set-of-factors-including-inconsistent-columns) at `ba570853c34418fbcf763174913c108e2cc76a42`. It keeps the fixed zero winner, all words and every actual negative vertex. No other price family is used.

## Quantitative projection of the label readings

All entries of $M$ are readings of the prescribed price, including the diagonal by the singleton coordinates. On a fixed row let $`p=\mathrm{rank}\,M`$. The image of $M$ is the span $U$ of the positive-weight masks, since $`z^\top M z=\mathbb E(a^\top z)^2`$. Fix $p$ independent masks in the support for the proof at this row. A label $i$ now has a code $`b_i\in\{0,1\}^p`$ giving its bits at these masks. The codes span $`\mathbb R^p`$. A linear relation among the codes holds at every positive-weight mask.

For any independent list $B$ of $j$ codes at labels $`i_1,\ldots,i_j`$, and **every** binary vector $b$ in their span, use its unique coefficient list $`c(B,b)`$ in that basis. Include the empty basis with just the zero vector. By a nonsingular $j$-column minor and the determinant expansion, all coefficients have absolute value at most $`d!`$. We will use

```math
 v=e_i-\sum_{l=1}^j c_l(B,b)e_{i_l},\qquad
 C=1+d\,d!,\qquad \|v\|_1\le C .                                      \qquad (2)
```

Here $`e_i`$ is the label unit vector. If $`b=b_i`$ then $`Mv=0`$. Otherwise $`a^\top v`$ is nonzero on at least one of the chosen masks, hence $`Mv\ne0`$. Distinct labels with the same code have identical columns of $M$.

There are at most $`R=(d+1)2^{d(d+2)}`$ different vectors $`Mv`$ on this row, by counting the length, ordered list of basis codes and two other binary vectors. Take $`P=1+(d-1)R`$ fixed projection vectors $`w^s\in\mathbb R^k`$. They can be chosen so any $p$ distinct projections separate all vectors of every possible $p$-space $U$ above, jointly. Each required determinant on a basis is a nonzero polynomial in the projection entries. There are finitely many such spaces and choices. Consequently for some fixed $`\xi\gt0`$, any such group of $p$ projections has maximum absolute reading at least $`\xi\|z\|_\infty`$ on each $`z\in U`$, by compactness. For a nonzero vector fewer than $p$ projections can fail this bound. The union bound over (2) gives **one** projection at this row with

```math
      x_i=(Mw^s)_i,\qquad
      \left|x_i-\sum_l c_l(B,b)x_{i_l}\right|\ge \xi\|Mv\|_\infty        \qquad (3)
```

for all the listed choices, including every partial basis. This avoids any uniform lower bound on the distance between two different labels.

## A list of tests of size exponential in the square of the rank

Include tests for all $`p\le d`$, all $P$ projections and all ordered invertible $`p\times p`$ binary matrices. The rows of the matrix prescribe the prospective basis codes in order. A test does **not** name the labels attaining them. At step $j$, starting from zero, the first $j$ basis readings $`y_1,\ldots,y_j`$ have been specified. With $`B_j`$ the first $j$ prescribed codes and $`\mathcal C_j`$ the set of binary vectors in their span, form

```math
 L_j(b)=\sum_{l=1}^j c_l(B_j,b)y_l,\qquad
 G_j=\max_i\min_{b\in\mathcal C_j}|x_i-L_j(b)| .
```

For $`0\le j\lt p`$ a test also specifies one $`b^*_j\in\mathcal C_j`$ and a sign $`\sigma_j\in\{-1,1\}`$. Put $`y_{j+1}=L_j(b^*_j)+\sigma_j G_j`$. At the end the penalties at each label are

```math
                      P_{ib}=|x_i-L_p(b)|,\qquad b\in\{0,1\}^p .          \qquad (4)
```

This list has at most $`H=dP\,2^{2d^2+d}`$ tests. Each expression uses only linear combinations of the specified readings and finite maxima, writing minima by negation. Each test uses at most $`(4d+3)k2^d`$ alternatives including the $k$ terminal maxima of $`-P_{ib}`$. Indeed a step takes at most $`2k2^d`$ alternatives for absolute values, $`k2^d`$ for the minima and $k$ for the maximum. The final penalties and terminals require at most $`3k2^d`$ more.

**A successful test exists for every row.** Use the projection in (3). Suppose the chosen basis codes so far are at labels $`i_1,\ldots,i_j`$, with $`y_l=x_{i_l}`$. The current minimum distance is zero precisely on labels whose codes are in their span, by (2)–(3). Until $`j=p`$, some code is outside the span. The farthest distance is positive. Choose any attaining label as the next basis label and any nearest vector as $`b^*_j`$. One sign makes $`y_{j+1}`$ the new label's actual reading. The resulting sequence is one of the tests already included. At the end every label has a zero penalty, at exactly its code. Other tests may have strictly positive **minimum** penalties. Their negative deficits must keep the corresponding minimum subtracted.

## Why wrong choices are affordable

For this successful test and any mask $a$ in the support define

```math
     \tau_a(b)=\mathbf1_{\sum_l c_l(B_p,b)a_{i_l}\ge1/2},\qquad
     E_{ib}=\mathbb E_a|a_i-\tau_a(b)| .
```

The linear expression can be nonbinary on unused codes. Rounding as indicated is essential. A wrong bit implies squared error at least $`1/4`$. Equations (2)–(4) give

```math
 E_{ib}\le 4\,\mathbb E_a(a^\top v)^2=4v^\top Mv
 \le4C\|Mv\|_\infty\le 4C P_{ib}/\xi .                               \qquad (5)
```

Moreover there are at most $`2^p`$ possible maps $`\tau_a`$ **per test**, since the bits on its $p$ basis labels determine the entire map. Enumerating all assignments to the $`2^p`$ possible codes would lose (1).

## Realizing the negative losses

For specificity we spell out the [terminal lift](../om-descent/profiles.md#3-one-lifted-body-pays-for-all-the-tests) with the penalties (4). In order of dependence write the listed maxima, including the terminals, as

```math
 W_j=\max_h\left(u_\lambda(q_{jh})+\sum_{i\lt j}\alpha_{jhi}W_i\right).
```

Each direct linear part is realized by one fixed ambient vector $`q_{jh}`$ because $M$ is read from the direct prices. A terminal is the maximum of the negatives of (4) at one label of one test. It has no successors. Use $`B_i=U_i=K=4Ck/\xi`$ at terminals. At other positions take, in reverse order,

```math
 R_i=\sum_{j\gt i}U_j\max_h|\alpha_{jhi}|,\qquad
 B_i=1+R_i,\qquad U_i=1+2R_i .
```

Here $`B_i`$ denotes a mass constant, separate from the lists of basis codes. The lift and its affine image are

```math
 z_{ih}\ge0,\qquad
 \sum_h z_{ih}=B_i+\sum_{j\gt i,h}\alpha_{jhi}z_{jh},\qquad
 q(z)=\sum_{i,h}z_{ih}q_{ih},\qquad Q=\{q(z):z\text{ feasible}\}.
```

Totals are positive and at most $`U_i`$ by reverse induction. The lift is bounded and nonempty. At a lift vertex each terminal puts all its mass at one code. Otherwise perturb two positive entries oppositely, propagating to earlier positions using their original fractions of the changing totals. This gives a nontrivial segment through that vertex. Choose one lift vertex above every image vertex once for all rows. Even repeated images only need one fixed choice.

Define $`D_{jh}=W_j-u_\lambda(q_{jh})-\sum_{i\lt j}\alpha_{jhi}W_i\ge0`$. Then

```math
        \sum_{j,h}D_{jh}z_{jh}=\sum_i B_iW_i-u_\lambda(q(z)).
```

The left side can attain zero by placing each prescribed total on any attaining alternative in reverse order. Hence it gives the actual negative deficit, even at ties. The terminal factor is the penalty **minus its minimum**, which equals the penalty itself on the successful test.

## A single joint dictionary

Keep the negative slots just given. For the selected successful test only, lower each terminal coefficient $`P_{ib}`$ to $`P_{ib}-kE_{ib}/K`$, which is nonnegative by (5). The terminal at a column has mass $K$ at a code $`b(i)`$. Thus we still owe

```math
                \mathbb E_a H_x(a)+k\sum_i E_{i,b(i)} .                \qquad (6)
```

For a word with special bits $`s,t`$ and label bits $`v_i`$, set $`b'_i=\tau_a(b(i))`$ and $`e_i=|a_i-b'_i|`$. The [replacement identity](../om-dense/segments.md#one-set-of-factors-including-inconsistent-columns) reads

```math
\begin{aligned}
 H_x(a)+k\sum_i e_i
  &= H_x(b')+\sum_i\left(e_i+(s-t)(a_i-b'_i)v_i\right)\\[0pt]
  &\quad+\sum_{i\lt j}\left(e_i+e_j+(a_i a_j-b'_i b'_j)v_iv_j\right).
\end{aligned}
```

All brackets are nonnegative by bit differences. The first term is nonnegative for **any** provisional bit vector by the hit identity, regardless of its weight. For each test and each possible map $`\tau_a`$ take a fixed column function for that term, two per single bracket indexed by the true bit, and four per pair indexed by the true bits. Their row coefficients are the masses inducing that map and the indicated bits on the successful test. Use zero on other tests in this part. Averaging proves (6) on every column, including those choosing incompatible codes across terminals.

Counting the entire union, put $`A=H(4d+3)k2^d`$. The lift uses at most $A$ inequalities. The width is at most

```math
                    A+H2^d\left(1+2k+4\binom k2\right).
```

This proves (1). A cell of the negative body may meet the restricted union in a nonconvex set. Interpolate on its intersection with each mask simplex whose masks span at most $d$ dimensions. Each such intersection is a polytope. Take the above coefficients at every vertex and extend within it, with the **same** columns across all pieces. These simplices cover the entire rank restriction. Any interpolant at a common boundary works because the losses there are identical. The zero word, every other word, and every losing vertex have all been retained.

## Coverage and limit

[Lean](Patterns.lean) checks the extremal offset, rounding including the tie, the weighted square expansion, its averaged bound, the margin and terminal accounting. All six axiom reports use only standard axioms. [Exact examples](patterns.py) checked 461 rows including six with dependent mask supports, 1,389 basis stages, 22,992 terminal comparisons with 20,208 wrong predictions and 696 involving nonbinary provisional readings, and 2,304 replacement identities. The examples use a scalar projection for those fixtures. The simultaneous choice of projections, counting, lift geometry and existence of the successful test are hand arguments. Compare the [profile verification](../om-descent/profile-checks.md), the [earlier index coverage](cells.md#verification-and-attribution) and the cited source proofs. Internal comparisons also used low rank, label patterns and disagreement projections. Priority and independent review are open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue
python3 -B "$d/patterns.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Patterns.lean")
```

**Open.** The full mixture simplex allows rank $k$. The enumeration of independent binary codes and the separate coordinates for their branches do not give economical sharing at that rank. This result limits lower bounds based on bounded-rank tests. It gives no extension to arbitrary signed prices, no coefficient-size guarantee and no improvement of the unrestricted lower bound.
