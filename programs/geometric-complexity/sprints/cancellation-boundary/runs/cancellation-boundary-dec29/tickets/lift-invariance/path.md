# A relation that no proper sublist detects

Here is the algebraic test for the torsion obligation. The **order of one weighted sum** of $k$ labeled elements can be $1$, $11$ or $121$. The ambient group with pairing, the entire matrix of pairings of the elements, and even the isometry class of every proper labeled sublist in that group agree. The isometry may depend on the omitted label. This distinction between one isometry and many is essential.

## Three lists in one paired module

Use $`R=\mathbb Z/121`$ and $`k\ge2`$. Work in $`R^{k+2}`$ with the dot product. Multiplying that product by a fixed unit and dividing by $121$ to get values in $`\mathbb Q/\mathbb Z`$ gives the same isometries. Use the first $`k-1`$ coordinate vectors $`e_0,\ldots,e_{k-2}`$. In the last three coordinates let $`t=(2,6,9)`$, zero elsewhere. It is primitive and isotropic since $`4+36+81=121`$. For $`d\in\{0,11,1\}`$ take the columns

```math
\begin{aligned}
c_0 &= e_0,\\[0pt]
c_i &= 17e_i-14e_{i-1} &&(0\lt i\lt k-1),\\[0pt]
c_{k-1} &= -e_{k-2}+d t .
\end{aligned}
```

Every column has norm squared one in $R$, since $`17^2+14^2=485`$. All pairings agree across the three settings. A single column is isometric to an ordinary coordinate vector. For a unit vector $v$ and a coordinate vector $e$, at least one of $`1\pm v\cdot e`$ is a unit since their sum is two. Reflection in the corresponding $`v\pm e`$ sends $v$ to $`\mp e`$. Change sign if necessary. This only needs inversion of units. The full Gram matrix here differs from the identity of the separated construction.

Scale column $i$ by a unit $`\lambda_i`$. Take $`\lambda_{k-1}=1`$, and work backwards so that at row $j$ the scaled entries in columns $j$ and $`j+1`$ are opposite, say $`w_j,-w_j`$. All ordinary nonzero entries are units. The scaled combination with coefficients $`x_0,\ldots,x_{k-1}`$ vanishes exactly when

```math
w_j(x_j-x_{j+1})=0\quad(0\le j\lt k-1),
\qquad d x_{k-1}t=0.
```

The coefficients must be constant, annihilated by $d$. In particular $`\sum_i\lambda_i c_i=d t`$. The first $`k-1`$ columns are a triangular basis on the ordinary coordinates. Every proper sublist is free and spans a direct summand, since deleting any column gives an invertible projection onto those coordinates by the same difference test over the finite ring. For the complete list the following are the exact results.

| $d$ | Span as a group | Order of weighted sum | Rank in ambient reduction modulo $11$ |
|---|---|---:|---:|
| $0$ | $`R^{k-1}`$ | $1$ | $`k-1`$ |
| $11$ | $`R^{k-1}\oplus\mathbb Z/11`$ | $11$ | $`k-1`$ |
| $1$ | $`R^k`$ | $121$ | $k$ |

The last column in the table concerns reduction **in the ambient group**. The element $`11t`$ is nonzero and maps to zero there. In fact the first two lists agree element by element after reduction. Multiplication by the Gram matrix has kernel $`R\lambda`$ at every setting, since the ordinary columns span all ordinary coordinates and $t$ is isotropic. The actual relation module may be any of the three submodules of this kernel.

## The isometry for a missing label

For settings $d,d'$ put $`\Delta=d'-d`$. If column $r$ is omitted, let $z$ have only ordinary entries, with $`z_j=0`$ for $`j\lt r`$ and $`z_j=-\Delta/w_j`$ for $`j\ge r`$. Write $`q=z\cdot z/2`$. Use the elementary orthogonal transvection

```math
T(v)=v-(t\cdot v)z+\big(z\cdot v-q(t\cdot v)\big)t .
```

Because $`t\cdot t=t\cdot z=0`$, expansion gives $`T(u)\cdot T(v)=u\cdot v`$ and negating $z$ gives the inverse. This works over $R$ even for a degenerate restriction to the sublist. Each column is perpendicular to $t$. On scaled columns the functional given by $z$ takes the successive differences of the step $`0,-\Delta`$, with zero on both outside ends. It vanishes except possibly at $r$ and the last column. If the last column is retained it gives $`\Delta`$ there. Thus $T$ takes every retained labeled column to the corresponding column at the new setting. One choice works for all sublists omitting $r$, including any pattern of columns replaced by zero. There is no such simultaneous isometry for the complete list at distinct settings by the order test.

On an orthogonal sum take the product of the isometries and the identity on the untouched part. The same proof applies to two copies with opposite generators within each pair. The costs are $`O(k)`$ ring operations and entries to describe or apply a change for a given omission. There is no need to list the subsets. This is an algebraic comparison, with no assertion that the isometries arise from homeomorphisms.

## Checks

[Switch.lean](Switch.lean) checks the constants, normalized kernel for arbitrary length, vanishing with an omitted coefficient, the step functional, and the isometry, inverse and action in hyperbolic coordinates. For the latter, take a companion $u$ with $`t\cdot u=1`$ and adjust it by $`-(u\cdot u)t/2`$ to make it isotropic. The two vectors split a hyperbolic plane by their invertible Gram matrix. In coordinates $`(x,r,s)`$ on its orthogonal complement and the $t,u$ coordinates, the formula is $`(x-sz,r+z\cdot x-sq,s)`$. The choice of basis, normalization by units, group interpretations and topology are hand arguments. Lean 4.19.0 reported only `propext` and `Quot.sound` for all seven declarations.

[switch.py](switch.py) tests $`2\le k\le11`$. It reduces each of $12276$ sublists with settings by unit pivots followed by division of the residual by $11$ and field elimination. It also tests $585$ isometries in the original coordinates on every basis pairing, their inverses and the labeled images. These are author tests.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/lift-invariance
python3 -B "$d/switch.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Switch.lean"
)
```
