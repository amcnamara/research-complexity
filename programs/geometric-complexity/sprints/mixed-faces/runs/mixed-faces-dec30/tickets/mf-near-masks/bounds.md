# Near mask rows on a sum with mixed motion

**SWITCH · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** [Brief](../../../../SPRINT.md). Entry main `9f61593325b5f53a6be56c7f2e41a632cf913b88`.

## 1. The active model

Take the one-selector atoms $`c(j,x,y)`$ with bit words $`x,y\in\{0,1\}^m`$. The active polytope $A$ contains all of them. The selector weights $`s_j`$ are nonnegative with sum one. Selector pairs vanish. The bank singles are sums of the respective selector-bank entries $`X_{ja},Y_{jb}`$ over labels, with $`0\le X_{ja},Y_{jb}\le s_j`$. Write $V$ for the mixed matrix. For each test $t$ in the brief we require the entire prescribed winning face, including mixtures across labels. Write $`L_t`$ for the loss. On this display its square term is identically zero. Also assume that at every position $`e=(a,b)`$ and mask $`u\in\{0,1\}^p`$ we have

```math
 f_{e,u}=V_{ab}-\sum_{j:u_j=0}(X_{ja}+Y_{jb}-s_j)\ge-\eta,\qquad \eta\ge0.       \qquad (1)
```

The target $`M_{e,u}(j,x,y)=[x_a=y_b=u_j]`$ is the exact value on each atom. Add any nonempty polytope $H$ varying only on $V$, subtracting common constants outside $V$. Count $B$ inequalities of any lift of $`R=A+H`$, with real coefficients, free equations, affine output, arbitrary fibers, full replacement, and no cost for $H$. Equivalently one can factor the exact support slacks on all prices and all points with one nonnegative column per distinct sum. Indeed a lift supplies the factors by LP duality and fixed preimages, and for the converse it suffices to use the facet prices and impose the affine hull. The tolerance in (1) applies to the outer body only. All support payments are exact.

## 2. An unconditional bound in this model

For $`m\ge128`$, set
```math
 \rho=\frac{\ln 2}{m},\qquad
 U=\frac{(m-1)\ln 2}{2\exp((\rho-1)/2)\sqrt{\rho}}.
```
Then, for every $`0\le w\le1`$,

```math
 B\left(\frac{p+w}{p+1}\right)^{p+1}\ \ge\ w(m^2+pm)+pU .               \qquad (2)
```

In particular $`B\ge (1+1/p)^{p+1}pU`$. This exceeds the counting order at $p=m$, giving $`\Omega(D^{5/4})`$ even **without** (1). The exact winning faces suffice. Compared with the [two-translate reduction](../mf-switch/cost.md#1-a-face-of-the-sum) at `851d18613438e6e65667d2704ecea340d1fba92c`, this uses just **one** copy of the positive lift and no guard.

**One fixed translate.** Take a mixed matrix $T$ strictly ordering the distinct vertices of $H$, and let $v$ be its unique minimizer. The finite set of pairwise ties can be avoided, including vacuously for a point. For every test $t$ use the matrix reading

```math
 C_t(z)_{ab}=V_{ab}-\sum_{j:B_j=X}q_{ja}Y_{jb}
                         -\sum_{j:B_j=Y}q_{jb}X_{ja}.
```

It vanishes on the complete winning face $`F_t`$ by evaluation on its generators. For small enough positive $\epsilon$, the minimum face of $`L_t+\epsilon\langle T,C_t\rangle`$ on $A$ is still $`F_t`$ by the strict vertex gaps. On $H$ the variable part is exactly the positive multiple of the chosen price. Thus $`F_t+v`$ is the complete exposed face on $R$. The choice of $v$ preceded every test. No lower bound on $\epsilon$ is used.

Choose one preimage per $`c(j,x,y)+v`$ across all tests. Let $I$ be the inequalities whose slacks vanish at every selected winner for the current test. At their average preimage, all the other inequalities are strict. Within the equations, a direction annihilating the linear parts of the tight rows allows sufficiently short moves in both signs. Both images must stay on $`F_t+v`$ by linearity and optimality. Hence the pullback of any affine reading vanishing on this face lies in the span of the tight slacks, by kernel inclusion and comparison of constants at the average. This holds for unbounded fibers too.

The atoms span an affine space of dimension $`p-1+2pm+m^2`$. Use a selector origin at each label, the two banks of singleton differences at each label, and the mixed second differences at any one label. All other coordinates are fixed by the active equations. These equations remain true on $R$ and the face has dimension $`p-1+pm`$ by the free bank at each label. Therefore $`|I|\ge m^2+pm`$. The readings $`C_t(z)-V(v)`$ give common linear combinations of the available slacks reading either $`(x-q_j)y^\top`$ or $`x(y-q_j)^\top`$ on each translated atom.

**Counting.** These are exactly the active-word hypotheses of the [independent sharp estimate, from “Counting products” through “One average”](../mf-check-sharp/review.md#counting-products-in-a-subspace) at `6dd708330572f4ef982f24e467cb1251dfa4b244`. To specify the substitution, for fixed label $j$ let $`c_i`$ be the fraction of binary word pairs where available slack $i$ is positive. The slice count and enlargement argument there use only the common readings on those words. They give $`\sum_{i\in I}\sqrt{c_i}\ge U`$. Complementing fixed bits and changing signs of rows or columns preserves the uniform product law used there. Let $`h_{ij}`$ be the probability of a positive slack somewhere on a fresh uniform winning fiber of label $j$, using the same preimages. This is the mean of the two projection densities of the positive set, hence at least $`\sqrt{c_i}`$. Summing over labels gives $`\sum_{i\in I}\sum_j h_{ij}\ge pU`$. Independent uniform tests now yield
```math
 w(m^2+pm)+pU\le\sum_{i=1}^{B}\left(w+\sum_j h_{ij}\right)
                    \prod_j(1-h_{ij})
 \le B\left(\frac{p+w}{p+1}\right)^{p+1}.
```
The last step uses the arithmetic-geometric mean on $`p+1`$ nonnegative factors. This proves (2). The independent verdict is for the source estimate. Its application to the translated face here is a separate author deduction.

## 3. A cubic bound at positive tolerance for controlled prices

Use the [prefix experiment](../mf-mixed-motion/prefix.md#2-one-translate-and-a-family-of-faces) at `81c6d816d11722ce51576c148fd810c5cf6df6aa` on a nonempty set $E$ of positions ordered by row and then column. Write $`N=p|E|`$. At target $(a,b)$ choose separate earlier bit prefixes $`\alpha_j,\beta_j`$ and target bits $`u_j`$ for each label. Earlier positions $(r,s)$ take the mask $`1-\alpha_{jr}`$ if $`r\lt a`$ and $`1-\beta_{js}`$ otherwise. A column is eligible when its two words agree with these prefixes at its label. Every earlier payment on the eligible atom vanishes.

The price is a nonnegative combination of the **forms** (1) through the target, normalized to coefficient one at the target. Let $K$ bound the total coefficient in every row. At one fixed $`v\in H`$ suppose the loss on $H$ is at most $\zeta$ on each of these mixed prices. This allows adaptive choices of coefficients per row. Put
```math
 \Delta=K\eta+\zeta,\qquad L=K+\Delta .
```

The exact slack on $`c(j,x,y)+v`$ at an eligible column is $`M_{e,u}+\delta`$, with a row-dependent $`0\le\delta\le\Delta`$. Indeed the minimum on $A$ is in $`[-K\eta,0]`$ by (1) and an eligible missing atom. The two minima add. At **every** atom translated by $v$, including ineligible ones, the slack is at most $L$. Exact support contact can disappear at any positive allowance. These are numerical bounds.

For any real $`s\gt1`$ and positive integer $h$ satisfying

```math
        sN\Delta \lt 1,\qquad s^h\ge NL ,
```

one has
```math
                 B\ \ge\ \frac{2N}{9\sqrt{\mathrm e}\,h}.              \qquad (3)
```

**Proof.** If $`B\ge N`$ there is nothing to prove. Otherwise factor these rows with one column vector per translated atom. Normalize each nonzero column function $g$ of a term to have maximum one over *all* these atoms. Its row multiplier $f$ is at most $L$ by nonnegativity, even if its maximizing column is ineligible. At each eligible hit some term satisfies $`fg\ge1/N`$, so $`g\ge1/(NL)`$. For this term take the first threshold $`s^{-i}\le g`$ from $`i=1,\ldots,h`$. Then $`g\le s\,s^{-i}`$ and the multiplier times the threshold is at least $`1/(Ns)\gt\Delta`$. Thus the fixed support $`\{g\ge s^{-i}\}`$ covers this hit without covering **any** eligible zero for that row, at any label.

At most $`hB`$ fixed sets therefore solve the exact eligible cover problem. Sections [3–4 of the prefix proof](../mf-mixed-motion/prefix.md#3-a-binary-prefix-estimate) count this cover directly. They do not require zeros on ineligible columns. Their lower bound $`2N/(9\sqrt{\mathrm e})`$ gives (3).

**Ordinary mixed permutahedron.** A vertex with increasing values in the chosen coordinate order minimizes the sum on every prefix by putting the smallest entries there. For a subset $E$, order the unused positions last. Use unit coefficients throughout. With $p=m$, $`E=[m]\times[m]`$ and $`m\ge2`$ we have $`K=m^2,\ \zeta=0`$. Taking $`s=m,\ h=6`$ proves cubic order for $`\eta\le1/(2m^6)`$. More generally every fixed $`\gamma\gt0`$ permits $`\eta\le 1/(2m^{5+\gamma})`$ with $`s=m^\gamma`$ and $`h=\lceil6/\gamma\rceil`$. In both cases $`NL\le m^6`$. The same argument applies whenever the coefficients have comparable total size. It bounds all-price cost by using a subset of the required rows.

A different transfer is available if a fixed $v$ minimizes every individual position at once. On the same columns the actual masks are then shifted by at most $\eta$ alone, and [RED, Masks (2)](../mf-red/masks.md#1-the-test-and-bounds) at `7a727ed4a36aaa6705ef7c572cacb35fd9669ea1` gives cubic order for every fixed $`\eta\lt1/2`$ on the full grid. A permutahedron with distinct coordinates fails that simultaneous-minima premise. The coefficient condition in (3) will matter even for some inexpensive additions.

## 4. Local proof checks

[Near.lean](Near.lean) checks splitting equality, aggregation of weighted errors, existence of a large term, the geometric grid and exclusion of every miss for a selected factor. In `recover` use $`t=1/N`$ and $`\delta=\Delta`$. All five declarations passed under Lean 4.19 with warnings fatal and trust zero, using only `propext`, `Classical.choice` and `Quot.sound`. The geometric exposure, applications of the source counts and asymptotic statements are hand arguments. This is author evidence, with independent review and priority open.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-near-masks
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Near.lean")
node graph/github_math.cjs "$d/bounds.md"
node --test graph/test_markdown_math.cjs
```
