# Compatible output changes can be forced to be constant

**CODE · adverse case for the global test.** On **any** sufficiently large exact grid design, change the decoder on at most $`L+u`$ words and keep the readings. The only simultaneous output changes left to a new dictionary are then constant across requests. The worst list size at most doubles. On signs a factor of three suffices. A stronger grid statement below tolerates erasing whole requests, even when the new dictionary is chosen **after** erasure.

Thus the [high dimension premise](sharing.md) fails on some marked decoder of the same order of cost whenever any such scheme exists. This includes a hypothetical cheaper sequence. It leaves open reasoning about the **best** possible decoder for that premise.

## What is fixed

Let $`\Omega`$ be the integer grid of width $u$ and alphabet size $`K=u^4`$, or the full sign cube of width $u$. Put $`N=|\Omega|`$. Give the zero request, when present, zero coefficients and an empty list. This normalization is free. Write $`D_0`$ for a single original dictionary and $`C_x`$ for the [coefficient map](joint.md) at $x$, with worst common list size $T$ and mean $s$. Thus for every output test $v$,

```math
        D_0 C_x v=xv^\top.
```

For another family of coefficient maps $`C'_x`$ on these same labels a replacement linear map $D$ is **compatible** on $`F\subseteq\Omega`$ if

```math
   \forall x\in F\quad \exists M_x:\mathbb R^u\to\mathbb R^u
   \text{ linear}\quad \forall v\quad D C'_x v=x(M_xv)^\top.       \qquad (14)
```

At nonzero $x$ the matrix $`M_x`$ is unique. It may be singular or zero. The scalar multipliers of (5) are the special case $`M_x=\lambda(x)I`$. We ask when every compatible $D$ has the form

```math
       D h=(D_0 h) M^\top\quad
       \text{on } H'=\sum_{x\in\Omega}\mathrm{im}\,C'_x               \qquad (15)
```

for one $M$. This includes the erased words. Outside this span the requirements see nothing. There are always all $`u^2`$ constant output parameters, by applying one linear output change to $`D_0`$. Under (15) the scalar space has dimension one. These statements are invariant under simultaneous transport by any invertible label change. All costs below use the actual label coordinates, taking unions before charging. All random choices in the proof are fixed before use and independent of data.

## A small change for exact compatibility

Keep a set of at most $L$ nonzero words whose coefficient images span the original total image, adding one word whenever it enlarges the span. Reserve these pivots and the anchors below. Keep the original decoders on the pivots and anchors. Join each pivot to the anchors so that (14) on the full set forces their matrices to agree.

**Grid.** Keep the unit words as anchors. Join every anchor other than the first to the first, and each remaining pivot $x$ to some anchor $`e_i`$ independent of it. For each such pair use a fresh word $`z=x+k e_i`$ and replace its map by $`C_x+k C_{e_i}`$. The varied coordinate has $K$ choices, more than all reserved and previously used words together. Comparing the two independent row directions in (14) forces

```math
                      M_x=M_{e_i}=M_z.
```

**Signs.** Take two anchors at Hamming distance $`\lfloor u/2\rfloor`$. Join them, and each remaining pivot to an anchor at distance between $`u/5`$ and $`4u/5`$. If a pivot is closer than $`u/5`$ to the first anchor or its negative, the triangle inequalities put it in range of the second for large $u$. For each pair $`x,y`$, form complementary recombinations $`z,t`$ on the differing coordinates, with $`x+y=z+t`$. There are at least $`2^{u/5}`$ ordered choices. Each previously used or reserved word spoils at most two choices. Reserve both fresh words for this pair alone. Keep the old map at $t$ and use

```math
                    C'_z=C_x+C_y-C_t .
```

There is an agreeing coordinate, and both ways of splitting the differing coordinates occur since neither new word equals either old one. Thus $`x,y,t`$ are independent, by a three-row minor of absolute determinant four. Comparing those directions in (14) gives $`M_x=M_y=M_t=M_z`$.

Now all pivots have the same $M$. They still span the old total image and every changed map lands there. Linearity gives (15). At most $`L+u`$ decoders change on the grid, or $`L+1`$ on signs. Their union lists give worst cost at most $`2T`$ or $`3T`$ respectively, adding only $`O(L^2/N)`$ to either mean.

## Exact extension after erasures on the grid

Let $`r=\dim\sum_x\mathrm{im}\,C_x`$ on the full grid, so $`u^2\le r\le L\le u^3`$. There is a decoder on the **same dictionary**, with worst list size at most $`48s`$, such that for every $F$ missing at most $`N/(128r)`$ words, (14) implies (15). Alternatively one can ensure worst cost $`12T`$. This version may change every decoder. In particular every surviving family of coefficient images spans $`H'`$. Indeed, if a map kills that family, (15) makes its $M$ zero by evaluating on one surviving nonzero word, so it kills $`H'`$.

### First keep a large stable span

Put $`\delta=1/(128r)`$, $`w=\lceil16\delta N\rceil`$. Keep the words $G$ of cost at most $`4s`$, at least three quarters by averaging. For the $`12T`$ version keep all words. Let $`H_A=\sum_{x\in A}\mathrm{im}\,C_x`$. Choose $`A\subseteq G`$ minimizing

```math
                    |G|-|A|+w\dim H_A.
```

Comparison with $G$ gives $`|G|-|A|\le wr\le N/8+r`$, hence $`|A|\gt 3N/5`$ at large sizes. Deleting fewer than $w$ members of $A$ leaves $`H_A`$ unchanged, since a rank drop would strictly improve the objective.

Extend these maps to maps $`P_x`$ on every word with images in $`H_A`$ and satisfying the original identity with $`D_0`$. Keep $`P_x=C_x`$ on $A$. Write any other word as $`x=d+u^2 e`$ with both digit vectors in $`\{0,\ldots,u^2-1\}^u`$. For each such digit vector $d$ there are more than $`4N/5`$ words $a$ for which $`a+d`$ stays in the grid, by the product bound $`(K-u^2)^u`$. At most $`2(N-|A|)`$ of those pairs have an endpoint outside $A$. Use the difference $`C_{a+d}-C_a`$ for that digit. Add the two digit maps with the radix coefficient. Thus $`P_x`$ costs at most $`16s`$, or $`4T`$ in the second version. Take $`P_0=0`$.

### Next compare independent words

Split the coordinates into two halves of sizes differing by at most one. Independently at each word $z$, with probability one half keep $`P_z`$. Otherwise draw a uniform word $t$, set $`x=(z_L,t_R)`$, $`y=(t_L,z_R)`$ using the left and right halves, and take

```math
                   C'_z=P_x+P_y-P_t .
```

Since $`z=x+y-t`$, this decoder still works with $`D_0`$ and costs at most three times the previous cap. At the very end reset the decoder on zero to zero.

Fix any $D$ first. Let $`\alpha`$ be its fraction of failures of (14) on the maps $P$ and $`\beta`$ its failure probability in the second choice, over independent uniform $`z,t`$. Before the reset, the expected fraction of failures is $`\mu=(\alpha+\beta)/2`$. We claim

```math
 \text{if } D\text{ has no common } M\text{ on }H_A,
              \qquad \mu\ge 15\delta/8 .                              \qquad (16)
```

Here $`x,y`$ are themselves independent uniform words, since the transformation of $`z,t`$ is a permutation of coordinates of the pair. Except with probability at most

```math
           \epsilon=2(K+1)K^{-\lfloor u/2\rfloor}\le \delta
```

the triple $`x,y,t`$ is independent. Indeed, on a half of length $b$ the first half-word is zero with probability $`K^{-b}`$ and otherwise its line contains at most $K$ half-words. If both pairs on the halves are independent, the left half of a relation forces the coefficient of $x$ to vanish and the right half forces that of $y$ to vanish. Then the coefficient of $t$ vanishes too.

Assign to a word its unique $`M_x`$ for $P$ where valid and nonzero, and the symbol given by the zero matrix elsewhere. Except with probability at most $`\epsilon+3\alpha+\beta`$, the three words are independent, their $P$ maps are valid and the mixed map is valid. The same three-direction comparison as for signs implies equality of the symbols for $x$ and $y$. These are independent samples from one distribution. Its largest atom dominates the sum of squared masses, so some $M$ gives

```math
 \Pr_x[D P_x\ne (D_0 P_x)M^\top]
       \le\epsilon+4\alpha+\beta\le\epsilon+8\mu .
```

The right multiplication here acts on every value of a map. If the last expression is below $`16\delta`$, fewer than $w$ words disagree, so the remaining words of $A$ span $`H_A`$. This proves (16).

### One set of choices works against all replacements

For any $D$ failing the conclusion on $`H_A`$, let $Z$ count failures before the reset. The trials are independent over words. By multiplying the expectations of the factors $`\exp(-1)`$ on failures and one otherwise, we get

```math
 \begin{aligned}
 \Pr[Z\le \delta N+1]
 &\le \exp(\delta N+1)\mathbb E\exp(-Z)\\[0pt]
 &\le \exp\big(1+\delta N-(1-\exp(-1))\mu N\big)\\[0pt]
 &\le \exp(1-\delta N/8).
 \end{aligned}
```

The last inequality uses (16) and $`1-\exp(-1)\gt3/5`$. This accounts for the possible reset.

For all possible random choices at all words, membership in (14) is tested by at most $`u^3 N(N+1)`$ fixed linear forms in the at most $`u^5`$ entries of $D$. Indeed maps from tests to matrices have dimension $`u^3`$ and those with values of the required form constitute a fixed linear subspace at each word. A basis among the forms vanishing at $D$ determines exactly which vanish, since every form in their span vanishes. Allowing blank slots, the number of different zero patterns is at most

```math
                   \big(1+u^3 N(N+1)\big)^{u^5}.
```

Take one violating $D$ per pattern admitting such a violation. The union bound tends to zero since the log of this count is polynomial in $u$ and $`\delta N\ge N/(128u^3)`$. Fix successful choices. Every $D$ compatible outside at most $`\delta N`$ words now agrees with a single output change on $`H_A`$, which contains $`H'`$. This proves (15) with all quantifiers simultaneous.

## Consequence for a proposed lower bound

In the [checked grid construction](https://github.com/amcnamara/research-complexity/blob/abd149c26812e2b05651285c69e6307c2260ebcd/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) even the unpadded label count is $`O(u^3/\log u)`$, so eventually $`r\le u^3/256`$. The robust version then tolerates the entire $`2N/u^3`$ deletion allowance of (6). It allows a new dictionary to obey (14) only on the surviving words. Restricting already global scalar functions would be weaker.

For a hypothetical cheaper grid sequence with no rank saving one can recover this tolerance at a constant change of size. Use width $`n=256u`$, split rows and outputs into groups of size $u$ and put one copy of the original design on each matrix block. The larger alphabet fits two base-$`u^4`$ digits for $`u\ge256`$. Read both digit lists on every block and add their contributions with the radix weights. Storage and rank are at most $`256^2 u^3=n^3/256`$. Worst cost before the robust change is at most $`2\cdot256^2 T`$. Therefore even at the **full** deletion allowance there are schemes of the same asymptotic order along the enlarged sequence with only constant output changes. A cost of For a hypothetical cheaper grid sequence with no rank saving one can recover this tolerance at a constant change of size. Use width $`n=256u`$, split rows and outputs into groups of size $u$ and put one copy of the original design on each matrix block. The larger alphabet fits two base-$`u^4`$ digits for $`u\ge256`$. Read both digit lists on every block and add their contributions with the radix weights. Storage and rank are at most $`256^2 u^3=n^3/256`$. Worst cost before the robust change is at most $`2\cdot256^2 T`$. Therefore even at the **full** deletion allowance there are schemes of the same asymptotic order along the enlarged sequence with only constant output changes. o(u^2/\log u)`$ or For a hypothetical cheaper grid sequence with no rank saving one can recover this tolerance at a constant change of size. Use width $`n=256u`$, split rows and outputs into groups of size $u$ and put one copy of the original design on each matrix block. The larger alphabet fits two base-$`u^4`$ digits for $`u\ge256`$. Read both digit lists on every block and add their contributions with the radix weights. Storage and rank are at most $`256^2 u^3=n^3/256`$. Worst cost before the robust change is at most $`2\cdot256^2 T`$. Therefore even at the **full** deletion allowance there are schemes of the same asymptotic order along the enlarged sequence with only constant output changes. o(u^{3/2})`$ remains of that order as a function of $n$.

For [sign blocks](https://github.com/amcnamara/research-complexity/blob/08fb2772a08f448efcea1af6ab6fe8ecd769cd3e/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/TRANSFER.md) only the small exact change is asserted. The grid argument uses its large alphabet in extending from $A$. The scalar space on ordinary sign blocks with at least three blocks was already minimal. The argument above applies to every output matrix entry at once, with the full vector charged once. No restriction on real cancellations is used.

The conclusion concerns **marked coefficients**. Choosing other coefficients on the resulting lists, picking different lists, or starting again with another dictionary and decoder need not preserve (14). The original policy remains available in this same store. To use (6) one would need to **produce** a high-dimensional compatible space on some suitably cheap marked policy from the hypothesized strict improvement. Rigidity of other choices gives no contradiction.

## Attribution and verification

[EXTRACT's four-word test](https://github.com/amcnamara/research-complexity/blob/627c22bfd2acdf5a916b4af15c01d01a1e511a76/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-extract/four.md) detects defects from affine behavior modulo a space. [Its mixing example](https://github.com/amcnamara/research-complexity/blob/6ccb706af4ab8a3f433c5603610828082efe7f62/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-extract/mixing.md) prices extra dimensions beyond translated lists. [RIGIDITY's output control](https://github.com/amcnamara/research-complexity/blob/0aa5a7324bf9c1d6443379bca5abbb3d95cfc428/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-metric/outputs.md) permits coordinate erasures on an output subspace. Here four-word equalities are deliberately inserted in the decoder. The erasures are requests, and the extension applies to every linear map on the original label space preserving their target subspaces. Priority is unresolved.

[Rectangle.lean](Rectangle.lean) proves the line and four-word comparisons for all matrix entries and the rank minimization lemma for any monotone family of subspaces. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound`. The word choices, probability argument, extension and rate consequences are hand proofs. No independent verification is claimed.

[check_recoding.py](check_recoding.py) uses [the earlier rank routine](check_sharing.py) on all 255 nonzero words at $`u=2`$. Three changes take the cubic example's scalar dimension from three to one, also under dense mixing. It checks a small span minimization, 145 grid budgets, 691,826 sign distance cases and all 16,384 and 59,049 ordered word pairs in two small rectangle tests. The sufficient sign supply count $`2^{\lceil u/5\rceil}\gt 2(3u^3+4)`$ last fails at 115 within the tested range through 200. These are finite controls only.

```sh
t=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-code
.research-cache/venv/bin/python -B "$t/check_recoding.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Rectangle.lean"
)
```
