# Grouped sums improve the full active radius

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Author result.** At $p=m$ the geometric endpoint $`\rho=1/m`$ admits $`3pm^2+O(pm)`$ real inequalities. More generally, for fixed $`1\le c\le 2`$ the upper bound at radius $1/(cm)$ is

```math
                  (4-c)pm^2+O(pm).                                     \qquad (1)
```

This improves the [earlier interpolation](../mf-red/radius.md) at `a43f110fe3779b652994747a04c86a705a589c6f` from leading coefficient $6-2c$ for $`c\lt2`$. It matches the paired cost at $c=2$. The new count is optimal to leading order under **two additional hypotheses** in §3. The geometric condition alone does not supply those hypotheses.

## 1. Construction on the active piece

Use the [common test](../../../../SPRINT.md#the-common-experiment) with one selector, $`p\ge1`$ labels and $`m\ge1`$ bits per bank. Let $`C=1/\rho`$ lie in $[m,2m]$. Take

```math
 h=\max(1,\lceil m-C/2\rceil),\qquad C_h=\max(m,2m-2h).
```

Thus $`h\le\lceil m/2\rceil`$ and $`C_h\le C`$. Partition the $m$ opposite positions on each line into $h$ parts with sizes differing by at most one. A line is a row or column. Use the same construction in both directions.

Selector weights $`\lambda_j`$ sum to one. Selector pairs are zero. Use scaled means $`X_{ja},Y_{jb}`$ between zero and $`\lambda_j`$ and output their label sums as bank singles. Give every label a private matrix $`Z^j`$, summed for the displayed mixed matrix $Z$. For each entry require

```math
             Z^j_{ab}\ge0,\qquad Z^j_{ab}\ge X_{ja}+Y_{jb}-\lambda_j.    \qquad (2)
```

For a line at label $j$ abbreviate its own scaled mean by $u$, the opposite means by $`v_i`$ and the entries by $`z_i`$. Impose

```math
       \sum_i z_i\le m u,\qquad
       \sum_{i\in I} z_i\le\sum_{i\in I}v_i
                    \quad\text{for each part } I .                       \qquad (3)
```

This costs $`2pm^2+2pmh+6pm`$ inequalities including all marginal bounds. If desired impose all four ordinary product bounds on the displayed $Z$ against the pooled means, including the implied unit bounds, at another $`4m^2`$ inequalities. We include these in (1) at balance. The scaled means imply nonnegative weights. The whole-line bounds ensure boundedness and zero entries at zero weight. True products satisfy the inequalities at every one-selector atom. They give one choice of lifted atoms separately affine in each of the two bank words.

For a test with prescribed bit $q$ on a line write $d$ for its mismatch mass. When $q=0$ the reading on this line is $z$ and (2)–(3) give absolute sum at most $m u=md$. When $q=1$ put $`d=\lambda_j-u`$ and $`g_i=z_i-v_i+d`$. On a part of size $t$,

```math
          g_i\ge0,\qquad \sum_{i\in I}g_i\le td,\qquad
          z_i-v_i=g_i-d .
```

The simplex vertices are zero and $td$ times a coordinate vector. The corresponding absolute sums are $td$ and $(2t-2)d$. Thus the worst cost is $`\max(t,2t-2)d`$, equal to $2d$ for a pair. Summing over the parts gives $`C_h d`$ since a singleton occurs only when $m$ is odd and $`h=(m+1)/2`$, with one leftover position. Summing over prescribed lines, then applying the triangle inequality across labels, proves

```math
                        \sum_{a,b}|A_{ab}|\le C_h L .                    \qquad (4)
```

Different labels can fix different banks. At zero loss every positive label has the prescribed bank fixed, (4) forces all mixed readings, and taking independent bits of the free means at each label realizes the point on winning atoms. Conversely all those winning mixtures occur by containment. The radius and complete winning faces hold on the entire projected body.

**Sharpness for these projections.** At one positive label of weight one let the first left mean be $1-d$ and the others zero, all right means $1/2$, with $d=1/(2m)$. Prescribe the first unit vector on the left. Set all rows other than the first to zero. On each part of the first row take $`z_i=1/2-d+g_i`$ with all $td$ of slack on one position if $`t\ge2`$ and **zero** slack on a singleton. This obeys both lower bounds. The row sum is at most $m/2$, and each first-row entry is at most $1-d$ since $`td\le1/2`$. The column part containing the first row therefore respects its opposite sum. Each column also respects its whole-line cap $m/2$ (for $m=1$ its entry is zero). This point has loss $d$ and absolute sum $`C_h d`$. Thus $`1/C_h`$ is exact. The sharp point already has entries between zero and one. To keep all four pooled bounds as well, for $`p\ge2`$ mix it equally with a second label with all left bits zero, all right bits one and zero mixed entries, prescribing its left zeros. The pooled right means become $3/4$, and each first-row entry lies between $1/4-d/2$ and $(1-d)/2$. These are exactly its pooled lower and upper bounds. All other rows have left mean zero and mixed entries zero. Error and loss both halve. For $p=m=1$ the original sharp point obeys all four bounds.

Even the atoms forbid any radius above $1/m$ by a single mismatch facing an all-one bank.

## 2. Multipliers as a separate check

The geometry proof in §1 suffices for this ticket. The lift also permits an affine choice of actual multipliers at radius $`1/C_h`$. This observation is specific to the displayed construction. Write the target as $`C_h L+\langle H,A\rangle`$ for $`|H_{ab}|\le1`$, ultimately dividing by $`C_h`$ and substituting $`H=C_h\theta`$.

* At a prescribed zero, pay the whole-line cap slack with coefficient one and each $`z_i`$ with coefficient $`1+H_i`$. Pay the remaining $`(C_h-m)d`$ by the marginal inequality.
* At a prescribed one, on a part of size $t$ use $`B_t=\max(t,2t-2)`$, $`T=\sum_{i\in I}H_i`$ and $`R=td-\sum_{i\in I}g_i`$. The latter is exactly the part slack in (3). Pay $R$ with coefficient $`(B_t-T)/t`$ and each $`g_i`$ with coefficient $`(B_t+tH_i-T)/t`$. These are nonnegative since $`|T|\le t`$ and $`|tH_i-T|\le2t-2`$. The sum is $`B_t d+\sum_{i\in I}H_i(g_i-d)`$.

On the true atom lifts the [PAYMENT norm](../mf-payment/cells.md#1-experiment-and-conclusions) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1` is at most $`m^2`$ for every label and test. For a zero the norm charge is $1/2$ per entry. For a one the $t$ cell slacks have atom norm $1/2$ each and slope length $`\sqrt{1-1/t}`$. The part slack has atom norm $`\sqrt{t(t+1)/8}`$ from a mismatch bit times a sum of $t$ independent fair bits, and slope length $`1/\sqrt t`$. The total $`t\sqrt{1-1/t}/2+\sqrt{(t+1)/8}`$ is at most $t$. Neither the lower bound below nor (4) requires any affine payment or norm premise.

## 3. A matching lower bound in a restricted model

Allow arbitrary real inequalities, free equations, affine output and unbounded fibers. Assume the body contains all one-selector atoms and satisfies the geometric bound $`\|A\|_1\le CL`$ for all admissible tests. For the leading lower bound impose these additional hypotheses.

1. **Section.** There is one choice of atom preimages such that at each label all slack functions are separately affine in the two binary bank words. Equivalently each has a representation by a constant, left and right singles and products between the banks. This concerns the atom section only.
2. **Lower bounds on the projection.** For every entry and every subset $S$ of labels the visible inequality $`Z_{ab}\ge\sum_{j\in S}(X_{ja}+Y_{jb}-\lambda_j)`$ is valid. This holds for (2) by summing. It also holds for the paired construction.

Then the cost satisfies

```math
            B\ge 2pm^2+2pm\lceil m-C/2\rceil .                           \qquad (5)
```

In fact the section alone forces the second term as a count of inequalities with a **negative** coefficient on some mixed product at some label. The lower masks force the first term on a disjoint set. At $C=m$ the combined leading coefficient is three. At $C=2m$ this recovers two, consistent with [the earlier support argument](../mf-red/paired.md#3-a-matching-leading-constant-under-a-support-condition) at `8d6aef0cda9519b38b63a5a01118a93526c5f044`.

### 3.1. Perturbing one prescribed line in a signed mixture

Fix a test with arbitrary choices of sides and words. Start at the uniform mixture of labels and free words on the winning fibers, using the common atom lifts. Call an inequality tight here if its slack vanishes at this mixture, equivalently on every such winning atom lift. Fix one label and one prescribed-one line, say row $a$ with prescribed left word $q$. At that label write an inequality slack on atom preimages as

```math
        F(x,y)=b+u\cdot x+v\cdot y+\sum_{r,s} M_{rs}x_r y_s .
```

For every tight inequality with a negative coefficient on this line form the nonnegative row $`W_i=((-M_{ab'})_+)_{b'}`$. Stack these rows as $W$. We show that their number is at least $`\lceil m-C/2\rceil`$.

Choose a nonnegative vector $z$. Let $q'$ flip just the chosen bit to zero. Within this label replace a small mass $d$ of the local mixture by changing the fixed word from $q$ to $q'$ with opposite means $`\mathbf1-z`$. This is a **signed** change. Take any signed weights on free binary words of sum one and means $`\mathbf1-z`$, for instance using zero and the unit vectors. Subtract $d$ times these weights at $q$ and add them at $q'$. All lifted equations still hold. At other labels change nothing. Inactive inequalities remain feasible for sufficiently small positive $d$, by finiteness.

At a tight inequality the change divided by $d$ and the label weight is the signed average of $F(q',y)$, since $F(q,y)=0$ for all $y$. By separate affinity $`F(q',y)=b'-\sum_i M_{ai} y_i`$ for some constant $b'$. Its minimum on the binary cube is nonnegative. Relative to that minimum, evaluating at $`\mathbf1-z`$ gives

```math
      \sum_{i:M_{ai}\lt0}(-M_{ai})(1-z_i)
                  +\sum_{i:M_{ai}\gt0} M_{ai}z_i .
```

Consequently $`Wz\le W\mathbf1`$ suffices for all tight inequalities, including those with no negative coefficient. The signed mixture is then a feasible lifted point for small enough $d$. Its loss is $d/p$ and its only nonzero readings are the selected line, with vector $`-(d/p)(\mathbf1-z)`$. In particular

```math
          z\ge0,\quad Wz\le W\mathbf1
              \quad\Longrightarrow\quad \sum_i |z_i-1|\le C.            \qquad (6)
```

If a column is uncovered, (6) fails by scaling that coordinate alone. Otherwise maximize $`\sum_i z_i`$ over $`z\ge0`$, $`Wz=W\mathbf1`$. This set contains $`\mathbf1`$ and is bounded by coverage and nonnegativity. At an extreme maximizer the positive coordinates index linearly independent columns, since a dependence allows opposite small moves. Thus the support size is at most $`\mathrm{rank}(W)`$. At this point

```math
 C\ge\sum_i|z_i-1|
    \ge m+\sum_i z_i-2|\mathrm{supp}(z)|
    \ge 2m-2\,\mathrm{rank}(W).
```

This proves the required line count, equally for a prescribed-one column. In particular the lower bound uses a single common preimage per atom even when no affine rule for dual solutions exists.

### 3.2. Expected number of lines served by one inequality

Draw the prescribed side and word independently and uniformly at every label. Count an incidence when the inequality is tight on the whole mixture and has a negative mixed coefficient on a prescribed-one line. We need at least $`pm\lceil m-C/2\rceil/2`$ incidences in expectation by §3.1.

Consider one inequality at a single label with some negative mixed coefficient. First fix the left side. The set of words $q$ with $F(q,y)=0$ for every $y$ is the zero set of $`F(q,\mathbf1/2)`$ on the binary cube, by nonnegativity. This is empty or a subcube with some bits fixed, since the average is affine in $q$. Every row with a nonzero mixed coefficient is fixed on any such nonempty subcube. Otherwise varying that bit between two vanishing fibers forces its entire row of mixed coefficients to be zero. The same statements hold for the right side.

Let $`a_X`$ be the number of rows with a negative coefficient and fixed value one on the left zero subcube, or zero if it is empty. Define $`a_Y`$ correspondingly. If only one contributes, its expected count under that orientation is at most $`a_X2^{-a_X}\le1/2`$ or the transposed bound. If both contribute, pick vanishing words $q$ and $r$ on the two sides. At an entry $(i,j)$ evaluate the slack after flipping the two indicated bits of $(q,r)$. The other three corners vanish, so

```math
                      (1-2q_i)(1-2r_j)M_{ij}\ge0 .
```

Thus every counted prescribed one requires a fixed **zero** somewhere on the opposite subcube. Both orientations now have expectation at most $`a_X2^{-(a_X+1)}\le1/4`$ and $`a_Y2^{-(a_Y+1)}\le1/4`$ respectively. In either case averaging the orientation gives at most $1/4$ per label before considering the other labels.

If the inequality has some negative coefficient at $`k\ge1`$ labels, each of these labels has local tightness probability at most $1/2$ since any nonempty zero subcube fixes at least one bit. The choices at other labels are independent. The expected number of incidences on the whole mixture is at most $`k2^{-(k-1)}/4\le1/4`$. Dividing the required count by this bound gives at least $`2pm\lceil m-C/2\rceil`$ inequalities with a negative coefficient.

### 3.3. Disjoint cost of the visible lower masks

Use the second hypothesis. LP duality factors the atom values of every parity-zero lower mask through the same preimage slacks, since each mask has minimum zero. A slack with positive multiplier must vanish at every atom missing that mask. At a fixed label its support therefore lies in a single two-bit cell, either $00$ or $11$. Separate affinity forces it to be a nonnegative constant times that cell indicator. Indeed for each free opposite word an affine function vanishing when the specified left bit is wrong is a multiple of the correct bit indicator, and the other side then has the same property. In particular every mixed coefficient of the slack is nonnegative, at every label. These inequalities are disjoint from those charged in §3.2.

For completeness, count their rectangles as in [PAYMENT, §2](../mf-payment/cells.md#2-exact-rectangle-count-after-projection). Write $`W_0=2^p`$ and $`V_0=4^m`$. There are $`pm^2W_0V_0/4`$ hits. On an all-hit rectangle representing $r$ left lines, $s$ right lines and $k$ labels, each pair fixes the mask bits at those $k$ labels, and at each label the represented positions fix $r+s$ bank bits. Its area is at most $`rskW_0V_0/2^{r+s+k}\le W_0V_0/8`$. Each nonnegative rank-one term has such a support, so at least $`2pm^2`$ are needed. Adding §3.2 proves (5).

The upper construction has both hypotheses. In contrast, the [joint examples](joint.md#4-a-quadratic-addition-that-admits-whole-squares-at-either-radius) at `ffeb18e388dbf2c78afc50893ad1b13542cf5432` defeat the second even at $C=m$, with unchanged leading cost. Arbitrary lifts need not come with the section used in §3.1. Without it the evaluation at $`\mathbf1-z`$ need not be affine in the individual free means. The argument does not force cubic cost for all bodies or improve the leading two at $C=2m$.

## 4. Verification and attribution

* [Integer and rational replay](lines.py) checks 420 sharp examples through $m=40$, including singleton parts, and 98,304 simplex vertex and sign combinations through $t=12$. It checks the incidence estimate on 6,561 separately affine slacks with two bits per bank and all nonconstant coefficients in $`\{-1,0,1\}`$ using the smallest valid intercept. Of these, 84 attain the single-label bound. It also checks 136 pairs of binary weight rows on four coordinates including uncovered columns.
* [Lean](Lines.lean) checks the entrywise interpolation and summed budget, scalar allocation identity, sparse-vector inequality and the two incidence discounts. Lean 4.19.0 at trust zero with warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. The lift, signed change, extreme point and support counts are hand proofs. No independent verdict.
* [Gupte, Kalinowski, Rigterink and Waterer, v3, (2)](https://arxiv.org/pdf/1702.04813v3#page=2) give the ordinary product envelopes. [Punnen and Kaur, v1, (54), Theorems 9–10](https://arxiv.org/pdf/2404.09437v1#page=12) aggregate upper inequalities in integer quadratic linearization. Here both banks can expose lines, fractional points must respect an absolute budget, and the grouping on opposite sums determines its exact radius. The [earlier RED search](../mf-red/paired.md#4-comparison-and-replay) gives the reference and citation queries for the preprint and journal identifiers and the [index snapshots](saturation.md#6-verification-and-attribution). The mask and support comparisons are pinned above. No journal equivalence or priority is claimed.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-active-radius
python3 -B "$d/lines.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Lines.lean")
```
