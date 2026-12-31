# Dense minority effects can disappear from the whole derivative

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · author counterexample on supplied graphs**
[Brief](../../../../SPRINT.md) · [Opening disagreement test](../ir-restrict/disagreement.md) at `3016b1d64cdf9fea2d0de844fb994892b43bacc4`

## 1. Decision and cost relative to the minimum

For any exact homogeneous graph of size $M$ there is another exact graph of size $`M+N`$ with the properties below. It uses one unchanged copy of the original computation with a changed price input. Use the opening weighted register, $`k=\lceil2\log_2(m+1)\rceil`$, $`p=\lfloor(m-k)/2\rfloor`$, groups $`x,y`$ of $p$ retained bits and $`d=p^2`$ mixed prices $`x_i y_j`$. For $`2\le b=o(m)`$ put $`t=bp-1`$. All assertions are for sufficiently large $m$. We have $`N=\Theta(t)`$.

1. **Every** weighted probe sufficiently near its square price has $`\Omega(t)`$ actual strict minority gates whose effects in the majority resolution each require $`\Omega(t)`$ residual entries even after subtracting linear combinations of their predecessors in the list. This holds for every mixed observation basis allowed in the opening test, modulo **any** common space of dimension $`o(t)`$. The columns are actual signed path sums through the reference graph.
2. No nonempty simultaneous fixing of at most $t$ of the designated gates to either slot preserves the scalar near all the probes. This holds when the rest of the physical graph is left intact. The designated positive parts are linearly independent modulo raw forms and all other added positive parts. The price change is genuinely nonzero somewhere.
3. Nevertheless at **each** probe the whole input change vanishes on a neighborhood, by a joint identity. After eliminating the strict exceptions the full derivative can use the original derivative unchanged. If the original has $s$ strict comparisons there, a child of cost $`M-s`$ works at every child price. Exactly $`N+s`$ deletions from the supplied graph have been accounted for, including all new strict comparisons. Against the original graph this pays exactly $s$.

Take $`M=G(m)`$ and $`b=\lceil\log_2^{3/2} m\rceil`$. Then $`N=o(kG(m)/m)`$ by the [reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. This is smaller than even the scale of the required loss for any fixed degree with this $k$. It permits all common spaces of size $`O(m\log m)`$. To permit $`O(m\log^2 m)`$ take $`b=\lceil\log_2^3 m\rceil`$, still with $`N=o(m^2/\log m)`$. The first choice gives $`\Omega(t^2)`$ summed successive support, already larger than $`m^2`$.

The obstruction concerns attributing simplifications to the individual dense effects, including tests by small joint slot changes. It gives neither an upper bound on savings available by other means nor a counterexample **at** a minimum. The original copy might already allow a much better restriction. No second circuit solving the target is assumed, and no assertion concerns a minimum pair of lifts.

## 2. The two groups of comparison outputs

Use as protected labels $b$ of the $x$ bits, excluding $`x_1`$. Let $U$ be the space of mixed price changes supported in those rows and with sum of **all** entries zero. It has dimension $t$. Choose a rational linear identification $`\iota:\mathbb R^t\to U`$.

Partition $`\{0,\ldots,m\}`$ into three consecutive nonempty intervals of sizes differing by at most one. For each interval $`g=[l_g,h_g]`$ set

```math
 \alpha=w_{x_1 z_0},\qquad \beta=-w_{z_0},\qquad
 \mu_g=\min\{\alpha-(2l_g-1)\beta,(2h_g+1)\beta-\alpha\},
```

where $`z_0`$ is the lowest register bit. At price $`-(a\cdot x-U_{\rm reg})^2`$ these first two controls are $`2a_1,1`$ respectively. Exactly one $`\mu_g`$ is positive, with no zero. Each is positive on less than half the weights and at least a quarter of them.

Use $`K=2t`$ positions in each interval. Take $D$ of size $`t\times K`$ with its first $`K-1`$ columns algebraically independent entrywise over the rationals, and last column the negative sum. Every $t$ columns are independent, since each corresponding determinant is a nonzero polynomial in the free entries. Take a matrix $R$ with $`t-1`$ columns such that $`(\mathbf1,R)`$ is a basis of the kernel of $D$. Arrange $`|R_{ij}|\le1`$ and all rows of $R$ nonzero and distinct. Indeed any $t$ rows of the kernel basis are independent by the complementary column property. Adding multiples of $`\mathbf1`$ to the other basis vectors and scaling them suffices. Write $`B=\iota D`$ in price coordinates, with columns $`B_j`$, and $`C=\sum_j\|B_j\|_1`$.

For each $g$ take two blocks $`r_g,v_g`$ of $`t-1`$ raw prices on pairs **within** $y$, all disjoint across all blocks. There is room since $`t=o(p^2)`$. They are zero at the square prices. Define

```math
 S_g=\|r_g\|_1,\quad
 \theta_g=[|\mu_g|-2S_g]_+/2,\quad
 \widehat r_g=r_g+\frac{1}{t-1}\mathrm{clip}(v_g,-\theta_g,\theta_g),
```

where clipping is coordinatewise. The first designated positive parts and resulting price $z$ are

```math
 l_g^*=\mu_g\mathbf1+Rr_g,\qquad
 z=w+\sum_g B[l_g^*]_+ .
```

Below $z$ always denotes an entire price, distinct from the register bit $`z_0`$. Compute the following quantity using only $z$ and the nonmixed controls. For each protected label $i$ let

```math
 f_i(z)=z_i+\sum_{j\ne i}[z_{ij}]_+,\qquad
 \rho=\frac{[-\max_{i\ {\rm protected}} f_i(z)-C\sum_g S_g-|\beta|]_+}{1+3C}.
```

Use the second designated block and feed the original graph the price

```math
 \psi_g=\mu_g\mathbf1+R\widehat r_g+\rho\mathbf1,\qquad
 w'=z-\sum_g B[\psi_g]_+ .
```

Use a single physical hinge for each displayed designated coordinate. In particular the protected fields and the final input both read mixed prices through $z$. Compute absolute values by linear maps and one maximum, and use two comparisons per clipping. There are $`6K`$ designated maxima, $`O(t)`$ scalar controls and $`O(bm)=O(t)`$ comparisons for the fields and their maximum. All signed matrix operations are free. No fan-out cost or per-use copies of shared gates enter the count.

## 3. Correctness on all prices

Write $`\psi_g^0=\psi_g-\rho\mathbf1`$. We have identically

```math
 B[\psi_g^0]_+=B[l_g^*]_+ .
```

At zero clipping radius the inputs coincide. At positive radius both inputs have all coordinates of the sign of $`\mu_g`$ because the deviations from that scalar have absolute value at most $`S_g+\theta_g=|\mu_g|/2`$. Both products then vanish, using $`B\mathbf1=BR=0`$. Hence $`w'=w`$ whenever $`\rho=0`$. Also, by subtracting the common scalar positive part in the first block and using the unit Lipschitz bound in both blocks,

```math
 \|z-w\|_1\le C\sum_g S_g,\qquad
 \|w'-w\|_1\le 3C\rho .
```

If $`\rho\gt0`$, each $`f_i(w)`$ is at most $`-(1+3C)\rho`$ and $`f_i(w')\le-\rho`$, by the same Lipschitz estimate for fields. Changing any protected bit from one to zero strictly increases the score in either model, regardless of the other bits. This is the elementary one-label domination condition, compare [Lewis and Glover, Rule 2](https://arxiv.org/pdf/1705.09844#page=5) ([journal](https://doi.org/10.1002/net.21751)). Both optima use only words with protected labels off, and there the readings agree since every changed entry uses a protected label. This proves $`h_m(w')=h_m(w)`$ without any assumption about the old internal comparisons.

## 4. True minority signs with dense propagated effects

At the square prices $`r_g=v_g=0`$, so $`z=w`$. Each protected label occurs with value one in some maximizing word, hence $`f_i(z)\ge0`$. Since $`\beta=1`$, the margin giving $`\rho=0`$ is strict. On open neighborhoods, both designated blocks keep their respective signs and $`\rho=0`$. Choose any generic probes there as in [the weighted test](../ir-restrict/weighted.md#1-which-directions-have-to-vanish-together). Each block's positive signs are strict minorities. At each probe one whole interval has both its blocks positive.

Resolve to the majority signs of the probes, allowing any choices on equal counts. Every designated hinge then has reference bit zero. Consider a unit change just after one first-block hinge. All subsequent dependence on that coordinate is via the same changed price $z$. The earlier controls read no mixed coordinates. Thus if $X$ is **any** mixed-injective row selection of the reference gap matrix as in [the opening test](../ir-restrict/disagreement.md#1-a-finite-inequality-with-adaptive-exceptions), the exact summed column for this gate is

```math
 c_j=XB_j .
```

Indeed changing a raw mixed coordinate and changing the corresponding coordinate of $z$ have identical linear responses in this resolution. The guarded fields are included. This identity does not trace just one route to a later maximum.

For clarity, the same parameter check as in the [opening control](../ir-restrict/weighted.md#5-a-limitation-of-using-just-the-two-columns-in-4) verifies the adverse hypothesis. Select $t$ coordinates on which $`X\iota`$ gives an invertible matrix $J$. Modulo any space of dimension at most $`t/8`$, some one of the first $`2t-1`$ columns in this interval still needs more than $`t/8`$ entries. Otherwise on the selected coordinates the free part of $D$ is $`J^{-1}(VW+Z)`$ with inner dimension at most $`t/8`$ and at most $`t/8`$ entries per column of $Z$. The number of real generators is at most

```math
 t^2+(3t-1)t/8+(2t-1)t/8 \lt t(2t-1)
```

for large $t$, impossible. Starting with any $`o(t)`$ directions, add each selected column to the space. This works for at least $`\lfloor t/16\rfloor`$ steps. All are actual strict disagreements at this one probe. No sparsity of the old circuit is needed.

## 5. Why small simultaneous slot fixes fail

Fix any nonempty set of at most $t$ **designated** maxima, replacing each positive part globally by zero or its input, leaving all other physical slots as given. For each such gate some interval of weights makes the choice wrong. Choose one such square price, giving priority to a wrong second-block choice if the set contains any second-block gates.

Even after these fixes the guard stays off near this price. Changes to the intermediate price use only protected mixed rows. At the square, to witness $`f_i(z)\ge0`$ use a winning word with the protected bit on and $`y=0`$. Its conditional field is unchanged by any mixed modification. The term $`|\beta|=1`$ keeps the guard off in a neighborhood by continuity.

If the final price has a nonzero net change at the square, it is a mixed matrix of total sum zero. Some entry is positive. The word using exactly that mixed pair and its register completion was a winner and gains strictly. The altered scalar therefore fails at the square and sufficiently close probes.

Otherwise consider retained directions $u$ only, with zero register prices. Before the changes $`w'=w`$ locally. Near the square the clips pass the $v$ coordinates through, and every designated sign is stable. If a second-block choice is wrong in group $g$, vary only its $`v_g`$ for now. The derivative of the **net change** in mixed prices is, up to sign,

```math
 B_{:J} R_{J:}/(t-1),
```

where $J$ is the nonempty set of wrong second-block choices in that group. All errors in this group have the same sign. This map is nonzero by independence of those columns and nonzero rows of $R$. If there is no second-block fix, vary $`r_g`$ for a wrong first group instead, obtaining $`B_{:J}R_{J:}`$ up to sign. In both cases choose a direction giving a matrix with a positive entry. Add sufficiently large positive singles at the two indicated labels and sufficiently large negative singles at the other retained labels. This makes the indicated word win the original child problem, without changing the derivative of the mixed error. It strictly gains in the modified directional problem. For a small positive step the actual scalar fails.

This reasoning also works at the chosen generic probes. All $y$-pair controls vanish on the weighted normal space since at $`x=0,U_{\rm reg}=0`$ every $y$ wins. A witness with $`y=0`$ still protects every field. If a nonzero center error appears it already suffices, and otherwise the same directional proof applies. Thus the control resists tests of small simultaneous fixes on the **scalar**, even allowing all fixed slots to be chosen together.

## 6. Global linear dependencies and local cancellation

The designated positive parts are independent modulo raw forms and the other positive parts of the added prefix. To see this, first test the coefficients of the second blocks in any proposed linear relation. Choose $`\beta=1`$ and $`\alpha`$ greater than all upper endpoints in the formula for $`\mu_g`$. The three values are distinct and negative. Take $`r_g=0`$ and small generic $`v_g`$ so the $`6t`$ coordinates of $`\psi_g^0`$ over the three blocks are negative and mutually distinct. This is possible since the rows of $R$ are distinct. Decrease all protected singles together, keeping everything else fixed. For positive $`\rho`$ the guard is affine in this parameter, increasing without bound. The field comparisons have fixed differences, and all other added gates outside the second blocks have affine outputs there. Each second-block hinge has a separate change of slope, forcing its coefficient to vanish. At the first such crossing $`w'-w`$ also begins to vary by a nonzero column. Thus the change of input is not identically zero.

Now choose $`\mu_g\ne0`$ fixed. At a chosen first-block zero $`\mu_g+R_{j:} r_g=0`$ avoid all other zero hyperplanes in that group and all coordinate zeros of $`r_g`$. This is possible since the rows are distinct and nonzero. Here $`S_g\ge|\mu_g|`$ so the clipping radius is zero locally. Keep the other controls fixed and choose all protected mixed prices sufficiently negative that their positive parts after the first displacement stay zero nearby. Choose one protected single sufficiently positive that the guard is strictly off. Other fields, the clipping gates and absolute values are affine along a small transverse variation of $`r_g`$. Only the chosen first hinge has a kink among terms with coefficients still under test, forcing its coefficient to vanish. This argument uses the elementary slope test, compare [Dereich and Kassing, Lemma 3.1](https://arxiv.org/pdf/2108.05643#page=4). Independence modulo an arbitrary old suffix is not required.

In contrast, on each weighted probe neighborhood the guard is off and all designated signs are constant. Each whole active group gives $`B l_g^*=B\psi_g=0`$ there. Consequently the price supplied to the old graph is exactly $w$ on that open neighborhood. This is a local identity of functions, so it holds on **all** directions in the derivative, including ties. Delete the whole prefix and use the old derivative on the retained prices. The strict substitutions there are simultaneous, physical sharing is unchanged, and the output is $`h_{m-k}`$ at all prices. This is a single costed child. Across different probes the deletions are alternatives.

The dense effects can therefore be carried by a set smaller than the required net saving, and can cancel completely upon local simplification. A proof for minima needs a reason that the residual effects after these identities have additional cost, or a theorem charging the loss of those identities in a minimum representation. The display in Section 4 alone supplies neither.

## Verification

[Guard.lean](Guard.lean) proves the scalar Lipschitz estimate, the weighted displacement bound, joint cancellation with common signs, the domination margin inequality and the equality of maxima given improving flips and agreement. Lean 4.19.0 uses `propext`, `Classical.choice` and `Quot.sound`. [guard.py](guard.py) checks 12,150 rational fields on a protected row with three mixed entries, including 1,368 nonzero changes. All 128 specifications of one or two designated slots in that one-group example fail, eight requiring a direction. The construction, link to mixed observations, slope separation and asymptotics are hand proofs.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-minority
python3 -B "$d/guard.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Guard.lean")
node graph/github_math.cjs "$d/guard.md"
```
