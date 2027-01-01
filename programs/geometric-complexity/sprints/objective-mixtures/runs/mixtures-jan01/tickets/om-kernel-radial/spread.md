# Both signs must span the active patterns many times

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · strengthening of [the support bound (98)](residual.md#3-dispersion-on-the-strict-losers).** Work on that very same finite test. In particular $`\lambda`$ is a signed mass of total one satisfying (92) after the indicated additions, $`\mu_l=\lambda_l(c_l(w)-\phi(w))`$, and $S$ is the support of $\mu$. Every label in $S$ is a strict loser with a larger normalized loss. Use any fixed $a$-term nonnegative factorization of the actual deficit, with column factors $V_i$, supports $B_i$ and active indicator span $H_w$ as before.

For an integer $`m\ge1`$, append the rows described below to **any** nonnegative dictionary on the retained labels. Every surviving witness must satisfy these bounds simultaneously for every subspace $U$ of $H_w$ restricted to $S$. Write $t$ for its positive dimension and $Y$ for the union of its supports on $S$.

| Additional rows sufficient | Necessary size on $Y$ |
|---|---|
| $`O((d+1)am)`$ | $`|Y|\ge mt+1`$ |
| $`O((d+1)a^2m^2)`$ | $`|\{l\in Y:\lambda_l\gt0\}|\ge mt`$ and $`|\{l\in Y:\lambda_l\lt0\}|\ge mt`$ |

Thus one can impose both restrictions with any polynomial $m$ while retaining the polynomial decision of [(91)–(93)](residual.md). In the second line, **each sign separately** spans all $mt$ coordinates in the proof for the maximal subspace supported on $Y$, taking its actual dimension in place of $t$. This is a statement about the remaining signed masses after the paid additions. It places no regularity assumption on the original factors.

## One choice of vectors

For the proof take the maximal subspace of the restriction of $H_w$ to $S$ supported on $Y$, which includes $U$. Use $t$ for its possibly larger dimension. Let $P$ be a basis matrix with those $t$ rows on $Y$. Each column $p_l$ is nonzero there. The lists of active indices, $S$ and $Y$ have finitely many possibilities, so only finitely many such basis matrices need be fixed. No list of arbitrary real subspaces is needed.

There are real vectors $`b_l\in\mathbb R^m`$, one per retained label, such that for **each** of the matrices $P$, the array of columns
```math
                       v_l=p_l\otimes b_l\quad(l\in Y)                \qquad (99)
```
has its maximum possible rank over choices of those vectors. For each matrix take any nonzero minor polynomial of its largest attainable order. The product is a nonzero polynomial, so some real assignment avoids all the zeros, by induction on the number of variables. This uses arbitrary real factors, with no precision claim.

At such an assignment, suppose that for each $l$ the other columns still span $v_l$. Their span must then contain $`p_l\otimes\mathbb R^m`$. Otherwise changing only $b_l$ increases the rank in this particular matrix, contradicting maximality. Since the $p_l$ span $`\mathbb R^t`$, the full rank is $mt$. This observation uses only replacements in (99) to prove a dimension equality. It does not replace a price or physical vertex.

## Two cancellations

Append $V_i$ and use [the paired inequalities (97)](residual.md#3-dispersion-on-the-strict-losers) with all $d$ coefficient coordinates of the normalized forms and the constant one. In the first line use the $m$ coordinates of $b_l$ in place of the sign coordinates. All entries on the finite list are bounded, so the same positive allowance argument works. For every active $i$ these constraints force
```math
                  \sum_l\mu_l\mathbf1_{B_i}(l)b_l=0.
```
By linear combinations giving the rows of $P$ on $S$, this is $`\sum_{l\in Y}\mu_l v_l=0`$. All displayed weights are nonzero. Each column therefore lies in the span of the others. The rank is $mt$ and the displayed dependence gives the first line.

For the second line use instead the functions
```math
        \mathbf1_{B_j}(l)b_{l,\alpha}b_{l,\beta}
        \quad(1\le j\le a,\ 1\le\alpha,\beta\le m)
```
in place of each sign coordinate in (97). These are multiplied there by the first indicator $`\mathbf1_{B_i}`$, so the two nonnegative vectors can again be paid with one sufficiently small allowance. For active $i,j$ we now have zero weighted sums with both indicators. Taking the two linear combinations corresponding to any pair of rows of $P$ gives
```math
        \sum_{l\in Y:\mu_l\gt0}\mu_l v_l v_l^\top
          =\sum_{l\in Y:\mu_l\lt0}(-\mu_l) v_l v_l^\top .            \qquad (100)
```
A vector orthogonal to every column on one side is orthogonal to every column on the other by the nonnegative weighted squares. The two spans agree. In particular every column lies in the span of the others, so each span has dimension $mt$ by (99). Each side thus needs at least $mt$ labels. The signs equal those of $\lambda$ on $Y$ because the loss differences are strictly positive there.

This argument strengthens the size requirement in (98) and keeps its separate bound on concentration available by appending both lists. A large span and two large supports remain compatible with a larger polynomial dictionary. The first missing implication is still the exclusion of **all** (92) by some polynomial dictionary, or the existence of one such witness against every polynomial width bound along unbounded sizes. No estimate on a freely redesigned physical body follows.

## Verification

[Spread.lean](Spread.lean) verifies transfer of an annihilating functional by equality of the weighted squares, the corresponding single-column implication from the first moment, and the passage to pairs of linear combinations of active rows. All three declarations passed Lean 4.19.0 at trust zero with warnings as errors and only `propext`, `Classical.choice` and `Quot.sound`. The simultaneous minors, maximal rank, scope and dictionary size arguments are by hand. Compare the [earlier crossed support bound](interior.md#changes-on-two-paid-sets), which concerns rank of corrections in a given factorization. Here (99)–(100) address a single signed obstruction after the dictionary has been enlarged. Independent review and priority remain open.
