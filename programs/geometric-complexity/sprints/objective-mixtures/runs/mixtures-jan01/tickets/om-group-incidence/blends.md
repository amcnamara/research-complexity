# One pair of lifts for three masks over the retained hull

**GROUP · [slack](../../../../../../OBLIGATIONS.md) · author proof.** Use the [direct mixtures](../../../../MODEL.md) and the published run at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. Fix a positive stage count $L$ and the anchor $F$. Use **all** the retained arrays of [OUTER, blocks section 1](../om-outer/blocks.md#1-a-large-family-of-orders), without changing their block lengths or color requirements. For all sufficiently large $n$, one pair of polytopes in pair space satisfies

```math
\begin{aligned}
 \mathrm{xc}(P)+\mathrm{xc}(Q)&=O_L(D\log D),\\[0pt]
 Q-a_x&\subseteq P \quad\text{for every word }x,\\[0pt]
 h_P(w)&=h_Q(w)
 \quad\text{on the entire union below}.                            \qquad (1)
\end{aligned}
```

The union consists of the pair frequencies $w$ of

```math
 \sum_{\ell=1}^L\delta_\ell\rho_\ell+\beta e_F+
       \sum_{h=1}^3\alpha_h e_{A_h},\qquad
 \delta_\ell,\beta,\alpha_h\ge0,\qquad
 \sum_\ell\delta_\ell+\beta+\sum_h\alpha_h=1 .                         \qquad (2)
```

Each $`\rho_\ell`$ is **any** convex combination of that stage's retained arrays. Each added mask $`A_h`$ is an arbitrary $r$-subset. All choices can change together. The zero word implies $`Q\subseteq P`$. The proof also gives one joint factorization of the same order for every word paired with every vertex of $Q$ on (2).

## 1. Price and scope

Write $`r=\lfloor n/12\rfloor\ge2`$, $k=3r$, $`d=\binom k2`$ and $`D=n(n+1)/2`$. For mask bits $a$ and word bits $`s,t,v_i`$ set $`J=\sum_i a_i v_i`$. The direct price on a moment point is

```math
 -y_t+y_{st}+\sum_i a_i(y_{tv_i}-y_{sv_i})
              -\sum_{i\lt j}a_i a_j y_{v_iv_j}.
```

At a word its negative is the loss

```math
 G_a(x)=t(1-s)+(s-t)J+\binom J2
       =\tfrac12(J+s-t)(J+s-t-1)\ge0 .
```

The final inequality holds even for substituted binary lists of arbitrary size because the two factors are consecutive integers. Zero wins. On **every** mixture with $`w_{ij}=\mathbb E[a_i a_j]`$, incident sums divided by $r-1$ give singles and the total divided by $`\binom r2`$ gives mass one. The average loss is $`w^\top a_x`$ for

```math
 r(r-1)a_{x,ij}=2t(1-s)+r(s-t)(v_i+v_j)+r(r-1)v_iv_j .
```

The words in mode $00$ selecting two labels give the coordinate vectors. Pair-space points have a linear section by negating the label-pair slots. A word contributes $`-a_x`$ in these readings.

On the whole simplex the original sum lift gives $`B(n)\le V(C_n)`$. Fix a preimage for every word plus negative vertex. Dual support multipliers on the sum lift pay the joint deficits on these columns because the target support is zero. Finite attained values suffice with unbounded fibers. This yields no lower bound on $B$ from one on $V$. For the [specified old prices at one fixed order](../../../../MODEL.md#comparing-the-two-layouts), both reading images are exactly the mask quadratics. The direct slots for the constant, singles and pairs supply one image. Old readings are quadratic and differences of second-part words from a common zero-loss word span the direct readings, using the weight-one and weight-two moments. Linear sections in either direction preserve deficits under projection, with fixed convex interpolation of preimages for each image vertex. Second-part columns give the direct table. In reverse one extra factor pays the fixed first-part target losses beyond the zero-loss word's deficits. Hence $`B\le\widetilde B\le B+1`$ only at that fixed order. These checks allow arbitrary real lifts, free equations, high width, ties, varying optimizers and signed corrections anywhere in the full kernel. The upper bound (1) uses only (2).

## 2. First failure and replacement readings

Write $`t_0=\lfloor r/3\rfloor`$, $`s_0=\lfloor\sqrt r\rfloor`$, $`g=\lfloor r/(3Ls_0)\rfloor`$, $`m=gs_0`$. The shared selector labels form $S$, consisting of $`t_0`$ real/dummy pairs. All other labels form $N$, including the anchor fillers and each stage's private $m$ positive and $m$ negative positions. The [stage experiment](../om-outer/flags.md#1-several-tests-on-the-same-selectors) takes a uniform group and a uniform distinct ordered pair of positions in that group. One positive and one negative position occur. Fillers are fixed for the stage. Each selector uses its order to choose one of its labels, exchanged by reversing the pair.

**Equal additions at the anchor.** On three of one stage's positive probes let the three restrictions be the coordinate vectors. Complete each mask with one label in each selector and $`r-t_0-1`$ common fillers, including a pin. The restrictions have full rank. With equal positive masses $a$ and the rest at $F$, every unit vector on these probes gives the same spurious stage reading $ma$ in the [two-mask test](../om-outer-blends/blend.md#sufficient-conditions), even as $a$ tends to zero. At $F$ all $`2^{t_0}`$ mode $01$ words using the pin and one label per selector tie. If $`Y_h`$ selectors agree with addition $h$, the perturbed loss is $`a\sum_h\binom{Y_h}2`$. Thus the old annihilation argument fails already at these ties.

**Four probes.** For each stage fix four of its private positive labels, possible for large sizes. For every choice of the three restrictions to those four labels fix a unit vector $z$ orthogonal to them. Take all joint choices over stages, at most $`2^{12L}`$. At a matching choice

```math
                  m\,\mathbb E[(z^\top a_{\rm four})^2]=\delta_\ell .
```

Only this stage contributes, with second-moment matrix $`I_4/m`$. No coefficients require a division by any mixture weight.

Put $`\epsilon=2^{-20}`$ and $`\delta=\sum_\ell\delta_\ell`$. For each choice subtract, from the observed within-part disagreement readings on $`\xi_i(a)=|a_i-F_i|`$, the indicated masses times the corresponding readings of fixed retained stage templates. These are linear forms in $w$, since bit disagreement is the sum of the two bits minus twice their product. The anchor contributes zero. Every stage has fixed statistics within $N$. In $S$, between two retained arrays the true orientation at one selector can change only within a short block, of probability at most $`\epsilon`$. The two-bit disagreement therefore changes by at most $`2\epsilon`$ by a union bound. This also covers complements and repeated selectors. The correct choice satisfies the [list lemma](levels.md) on the flipped additions with masses $`\alpha_h`$ and errors

```math
               u_N=0,\qquad u_S=4\epsilon\delta .                       \qquad (3)
```

Thus all positive additions have assigned lists in $N$. In $S$ the unassigned mass $H$ satisfies $`H\le104u_S=416\epsilon\delta`$. Use separate copies for each addition. Different parts may use different thresholds and class names. A row with multiple representations needs only one of them.

## 3. Paying for the unassigned mass

For each word let $b$ count the selector pairs it touches. As in [the two-mask proof](../om-outer-blends/blend.md#sufficient-conditions), set $W=2b-1$ for mode $01$ and $`b\ge3`$, and zero otherwise. We need the stage loss **minus** $`\gamma W`$ with $`\gamma=512\epsilon\delta`$ to have nonnegative factors of width $`O_L(D\log D)`$.

Use the [permutation products and intervals](../om-outer/blocks.md#2-information-needed-for-the-outer-lift), one product per stage. Within each color the short blocks have size at most $`\lfloor s_0/2^{20}\rfloor`$. Use the permutation hull of consecutive ranks in each block of each selector and group. Position-selector moments are affine in ranks by counting preceding or following positions. For distinct selectors take the probability of a real-real pair in a template interval of radius $`2\epsilon`$ clipped to $`[0,1/2]`$. Reversal and complementation give the other probabilities. Every true point belongs. At a rank vertex, each pair probability changes from its true value by at most $`4\epsilon`$, with zero total change against a doubly selected pair. For $W=0$ the [all-word check in blocks section 3](../om-outer/blocks.md#3-why-all-word-inequalities-survive) applies verbatim, including the two-selector case with arbitrary selected positions.

For $`W\gt0`$ choose just one selected label on each touched pair. Orient its four colors to make the chosen label the backward comparison. For any three such selectors there are **eight** disjoint triples of colors with each color in the upper half, and eight in the lower half. Each triple occurs on at least $`s_0/128`$ positions per group. Taking the first position high in all three and the second low in all three thus hits every chosen literal with probability at least

```math
              \frac{(8s_0/128)^2}{s_0(s_0-1)}
                     \ge 1/256=4096\epsilon .
```

If $Y$ chosen literals hit, the true mode loss is at least $`(3/b)\binom Y3`$. For $`Y\ge3`$ this follows from $`J\ge Y`$ and $`G(Y)=(3/Y)\binom Y3`$, and otherwise from nonnegativity. Averaging over triples, then paying for the independent intervals, leaves at least

```math
 \epsilon\left(2048(b-1)(b-2)-4\binom b2\right)
                    \ge 512\epsilon(2b-1)
```

per unit of stage mass. In units of $`\epsilon`$ the difference is $`2046(b-3)^2+5110(b-3)+1524`$. This proves nonnegativity on the whole product by affinity.

By [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) with the [Ajtai–Komlós–Szemerédi size bound](https://doi.org/10.1145/800061.808726), a block of length $j$ costs $`O(j\log(2j))`$ inequalities. The total is $`O_L(t_0m\log(2s_0)+t_0^2)`$. Each reduced word loss is an affine function nonnegative on its product. Lift duality expresses it in the paid slacks and a nonnegative constant. Take fixed preimages of the retained arrays, use one constant slot per stage, and mix the resulting slack vectors with their actual masses. This gives the required common factors. Only the existence of the retained colorings uses randomness in the earlier argument.

## 4. One body for all trials and all choices

Use the [terminal lift](../om-descent/profiles.md#3-one-lifted-body-pays-for-all-the-tests) from the two-mask argument. Include **every** probe choice, score and copy, successful or otherwise. For each label $i$ of each list $f$ include a final maximum

```math
                 \max(0,L_i),\qquad L_i=500k(1-2F_i) f_i .
```

The sign restores membership in the actual mask. On an assigned list the wrong bit has alternative gap at least $`k\alpha_h`$ by [the margin (1)](levels.md#a-finite-list-with-margins). Terminals have no dependents. Across the two parts, the number of lists and the number of ways to associate two lists to one mask are bounded solely in terms of $L$. The total number of alternatives, including all inner maxima and comparisons, is $`O_L(k^2)`$. In particular the assignments in the proof add no lift choices indexed by triples of labels.

Here are the lift equations to make the cost and the role of ties explicit. In dependency order write each maximum as

```math
 H_j=\max_l\left(w^\top q_{jl}+\sum_{i\lt j}c_{jli}H_i\right).
```

All linear readings, including the unit, use pair coordinates. In reverse order fix $`T_i=\sum_{j\gt i}(1+2T_j)\max_l |c_{jli}|`$ and $`B_i=1+T_i`$. Use $Q$ equal to the image

```math
 z_{il}\ge0,\qquad
 \sum_l z_{il}=B_i+\sum_{j\gt i,l}c_{jli} z_{jl},\qquad
 q=\sum_{j,l}z_{jl}q_{jl}.
```

Each total lies in $`[1,1+2T_i]`$ by reverse induction, so choices of a split always exist and the lift is bounded. Vertices of the image have preimages putting each total on one alternative. Indeed, given any feasible fractions, independently select according to them in reverse order, using the total then dictated by the later choices. The current total is independent of its own selection, hence each entry has the original expectation by induction. This is a finite convex decomposition. Fix one deterministic preimage per image vertex.

For each alternative let its gap be its maximum minus its value. Pairing the gap vector with $z$ gives $`\sum_i B_i H_i-w^\top q`$ by the equations. Maximizing alternatives attain zero simultaneously. Thus this expression is the actual support deficit of $Q$, even at ties. Each terminal has total one, with alternative labels zero and one. On an assigned terminal reduce the row coefficient for the wrong bit by $`k\alpha_h`$. It stays nonnegative. Terminals in the unused lists retain their full gaps, as do all internal alternatives.

## 5. A single table including the wrong choices

In a column given by word $x$ and a deterministic preimage, fix an addition of mass $`\alpha_h`$ with true bits $a$. Form $y$ using the terminal choices for its assigned parts and retaining true bits elsewhere. Let $`e_i=|a_i-y_i|`$. After taking out the mass, the loss plus the gap reduction is exactly

```math
\begin{aligned}
 G_a(x)+k\sum_i e_i
 &=G_y(x)+\sum_i\left(e_i+(s-t)(a_i-y_i)v_i\right)\\[0pt]
 &\quad+\sum_{i\lt j}\left(e_i+e_j+(a_i a_j-y_i y_j)v_i v_j\right).
\end{aligned}
```

The brackets are nonnegative since a product of binary entries changes by at most the number of changed entries. For each assignment of lists to parts, including a possible unassigned $S$, use two true-bit indicators per singleton and four per pair. The column bracket under that local bit pattern uses only the fixed terminal choices, that pattern and the word. This pays all brackets with $`O_L(k^2)`$ slots, including cross pairs. When both parts are assigned, $`G_y(x)`$ is a nonnegative column function regardless of how inconsistent the choices are.

When $S$ is unassigned, allocate $W$ per unit of this mass. If $`b\le2`$, use true patterns on each possible set of at most two touched selector pairs. Restrict the column to exactly that set. At most four bits are needed, so the number of slots is $`O(k^2)`$. If $`b\ge3`$, let $R$ count the column hits in $N$ and let $Y$ count true hits on the word's selected labels in $S$. Then

```math
            G_y(x)+W=G(R)+W+(R+s-t)Y+\binom Y2 .
```

Here $G(R)$ denotes the mode loss at $R$ hits. Only mode $01$ at $R=0$ gives a negative coefficient of $Y$. Writing $q$ for the number of selected selector labels, those terms sum to $`2b-Y=(2b-q)+(q-Y)`$, a nonnegative column term plus the number of selected misses. This is paid with nonnegative coefficients by a constant and complement indicators. In all cases the remaining terms require only constants, bit indicators and pair products.

Multiply by the masses and sum using row coefficients. Pay $`(\gamma-H)W`$ separately, which is nonnegative by (3), and use one anchor slot for $`\beta G_F(x)`$. With the reduced stage factors and gap terms this is one common nonnegative table of width $`O_L(D\log D)`$. Its entries are exactly

```math
          c_w^\top f(x,q)=w^\top a_x+h_Q(w)-w^\top q .
```

Any one successful representation per row suffices. No wrong list, losing vertex or nonwinning word has been removed.

**Outer lift.** Use the image in $p$ of

```math
 Z\ge0,\qquad w^\top p+c_w^\top Z=h_Q(w)
                  \quad\text{for all rows in (2)},\qquad |p_i|\le K .
```

Only a finite basis of the augmented equations is needed. Take a finite $K$ large enough for the finitely many vertex-word differences. Their vectors $`Z=f(x,q)`$ give preimages. The image is a bounded polyhedron, contains every translate in (1) by convexity and is full dimensional by the zero and unit losses. The support inequalities on (2) are attained by the zero word and a maximizing vertex. The box costs $2d$ additional inequalities. This proves (1).

## 6. Verification boundary

The two-mask result uses special formulas for two weights and a smaller reserve. The present proof changes the probes, the way the lists are built, and the triple count. Padding the old result would leave the rank-three example untreated. The [large drops along flags](../om-outer/flags.md) and [many orders in the retained family](../om-outer/blocks.md) survive in the included rows. The dimension of the positive-position moment matrix alone grows like $m$ at a stage. The proof uses no bound on the number of distinct full membership strings and no generic comparison body.

[Exact checks](checks.py) cover 175,872 pure word readings at $`r=2,3`$, 7,740 probe readings on full-rank restrictions and 65,536 actual ties at $r=48$ with equal additions of weight $`10^{-80}`$. The tie example uses only the anchor and three masks. It needs no small-size color assumption. The 1,516 deficient restrictions have zero signed minors and are left to the dimension argument. The 2,246 distance tables give 44,765 assigned margins, including repeats, boundary prefix charges and large weight ratios. Some tables deliberately use arbitrary bounded errors. A local test on three selectors uses each of the 64 joint color patterns once. The checks also include 33,147 triple estimates and 133,120 local substitution identities, including 162 negative-linear-coefficient cases. These are finite checks of parts of the proof. The complete factorization and all-size statements are by hand. See [levels](levels.md#verification-and-comparison) for the six Lean checks. Sorting size and the permutation lift are external inputs. Independent review and priority are open. Extension to the entire simplex is open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group-incidence
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d/levels.md" "$d/blends.md"
```
