# Inequality cost at a prescribed radius

**Both answers are yes.** This CHECK covers [the construction and lower bound in sections 1–2](https://github.com/amcnamara/research-complexity/blob/2ba02db72840b61a076af41f1c56e122cc0a9350/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-active-radius/alternating.md) of `mf-active-radius`, pinned at `2ba02db72840b61a076af41f1c56e122cc0a9350`. Set $`P=pm^2`$ and $`M=pm`$. For $`p=m\ge2`$, $`1\le c\le2`$, the minimum count in the question satisfies the stronger finite bounds

```math
 \max\left\{2P+2M,\ \left(3-\frac{2c}{3}\right)P+\frac{M+4p}{3}\right\}
 \ \le\ b_{\min}\ \le\ \max\{2,5-2c\}P+12M .
```

Thus the leading constant is two throughout $`3/2\le c\le2`$, with an additive cost of order $M$. At $c=1$ the leading bounds are $`7/3`$ and $3$. The optimal constant below $`3/2`$ and a cubic lower bound without the section premise remain open.

I froze the tests for signed perturbations, reuse across labels and concentrated loss before reading the parent. My previous CHECK assignments in this session covered banks, stability, slots, paid cells, sharp sampling, motion and fibers. They exposed the mixed readings, rank, survival and common-section arguments and the separate product construction. The [review record](../../results/mf-check-radius.json) contains the prior exposure, first test, assignment and source hashes. The signed change overlaps the [parent's earlier line argument, section 3.1](https://github.com/amcnamara/research-complexity/blob/2ba02db72840b61a076af41f1c56e122cc0a9350/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-active-radius/lines.md#31-perturbing-one-prescribed-line-in-a-signed-mixture). I use signed coefficient kernels, positive spanning and a cancellation between bank choices to check the lower bound.

## Precisely what is counted

An atom at label $j$ with binary words $`x,y`$ of length $m$ has $`s=e_j`$, $`X_{ia}=s_i x_a`$, $`Y_{ib}=s_i y_b`$ and $`V=xy^\top`$. One projected polytope contains all atoms and has nonnegative selector weights summing to one and both arrays between zero and the corresponding weight. A test prescribes one bank and one word $`q_j`$ per label. If $u$ is a selected scaled entry at label $j$, add $u$ to the loss $L$ for a prescribed zero and $`s_j-u`$ for a prescribed one. Writing $`X_j,Y_j`$ as column vectors, the reading is

```math
 A=V-\sum_{j:B_j=X} q_jY_j^\top-\sum_{j:B_j=Y} X_j q_j^\top .
```

Require $`\sum_{a,b}|A_{ab}|\le cm L`$ throughout for every test, with the entire minimizing face equal to the winning atom hull. A real affine lift pays for its $b$ inequalities. Equations are free and fibers may be unbounded. Fix **one common preimage of each atom** such that at each label every individual slack is separately affine in the two words. On that label such a slack is

```math
 F(x,y)=f+u^\top x+v^\top y+x^\top D y .
```

Indeed its constant and linear coefficients in the first word come from evaluations at zero and unit words, hence are affine in the second. No condition is placed on how certificates for different tests are chosen.

## Lower bound

### The extra inequality from each dimension test

Fix a test and average the chosen lifts of all winners with strictly positive weights. Call a physical row available if tight there, equivalently zero at every chosen winner. A signed change of atom coefficients of sum zero preserves the equations. If every available slack has nonnegative change, a sufficiently small **positive** multiple is feasible since the other finitely many rows have strict slack.

Work at one label. For each cell take the alternating sum of the four chosen lifts at

```math
 (e_a,e_b),\quad (e_a,0),\quad (0,e_b),\quad(0,0)
```

with signs $`+,-,-,+`$. With coefficients $`U_{ab}`$ these directions keep all selectors and marginals fixed, change the reading by $U$, and change each slack by $`\sum_{a,b}D_{ab}U_{ab}`$. The radius at zero loss forbids any nonzero $U$ making all available changes nonnegative. This uses one label at a time, even when a row acts on several labels.

For any $n$-dimensional space of these changes, $`n\gt0`$, at least $`n+1`$ available rows act nontrivially. Otherwise their map has a kernel or is a square isomorphism through which the all-ones vector pulls back. Both alternatives give a forbidden change. Apply this to the full matrix and separately to each of its prescribed lines, meaning rows for bank $X$ and columns for bank $Y$.

For the test count the following incidences, with multiplicity over labels and only for available inequalities.

* $N$ counts nonzero mixed matrices $D$.
* $T$ counts lines of these matrices with some nonzero coefficient, and $R$ counts those lines prescribed one.
* $H$ sums over the lines the number of **strictly positive** entries in the line of $`(1-2q)D`$, capped at two separately for every row of the lift, label and line. Here $q$ is the prescribed bit on that line.

We have $`N\ge P+p`$ and $`T\ge P+M`$. Each prescribed-one line also receives at least $`m+1`$ incidences. For uniform independent sides and words, $`\mathbb E R\ge(P+M)/2`$.

### A signed direction with many coordinates at one

Fix one label and one prescribed line. Flip its bit. The slack after the flip for an available row is an affine function of the free word with coefficient vector $w$ given by the signed line above, since before flipping the slack vanishes identically. Use the transposed matrix for a column.

For **any** real vector $y$ of free means, take signed weights $`1-\sum_i y_i`$ at zero and $`y_i`$ at the units. At this label subtract the weighted combination of the original winners and add the same combination after the flip. A step of size $`\epsilon`$ changes the loss to $`\epsilon`$, and the only nonzero reading is $`\epsilon(1-2q)y`$ on this line. The change of each available slack per unit step is its post-flip affine function evaluated at $y$. Whenever these values are nonnegative the radius forces $`\sum_i|y_i|\le cm`$.

Let $u$ rows have exactly one positive coefficient in $w$ and $v$ rows at least two. Pin to one all locations of the singleton positives. Let $S$ be the remaining $`n\ge m-u`$ locations. On $S$ choose $`y_i\le1`$ with no lower bound. For the $v$ rows take the matrix $W$ of their **signed** coefficients on $S$, and require $`W y_S=0`$.

* For zero or one positive coefficient all unpinned coefficients are nonpositive. Moving from all ones to $y$ cannot decrease the value.
* For the other rows the value equals that at the binary word with ones on the pinned positions and zeros on $S$.

Both binary comparisons are feasible atoms. Thus every $`z\in\ker W`$ with $`z_i\le1`$ satisfies

```math
                 \sum_{i\in S}|z_i|\le cm-(m-n).
```

In this set take a vector with nonpositive sum having as many coordinates equal to one as possible. Zero is eligible. If more than $v$ coordinates are below one, there is a nonzero kernel vector on just those coordinates. Choose its sign to make the sum nonpositive. It must have a positive entry or it gives an unbounded feasible ray, contrary to the displayed bound. Move to the first new coordinate equal to one. This preserves the earlier ones and contradicts maximality. Therefore at least $`n-v`$ coordinates equal one. Summing $`|z_i|+z_i`$ and using the nonpositive sum yields

```math
                 cm\ge m-n+2(n-v)\ge 2m-u-2v .
```

This includes empty $S$. The line contributes $`u+2v\ge (2-c)m`$. Hence $`H\ge(2-c)P`$ on every test.

### Cancellation of the two bank charges

Fix one inequality and a label with $`D\ne0`$. For each bank the words at which it vanishes for **every** free word form either the empty set or a subcube. In fact averaging the nonnegative slack over the free bank gives a nonnegative affine function, whose binary zeros fix each bit with a nonzero coefficient to its minimizing value. If a bit remains free on this subcube, subtracting the two vanishing functions in the other bank gives a zero line of $D$. Thus a nonempty side fixes $`r\ge1`$ bits and contributes with probability $`2^{-r}`$ given this side.

On this side let $z$ be the number of fixed zeros capped at two. Use $z=2$ by convention on an empty side. Let $w$ be the corresponding cap on the opposite side. When both are nonempty take vanishing words on the two sides and flip one bit of each. Three corners have zero slack, so the fourth value is

```math
               (1-2q_a)(1-2q'_b)D_{ab}\ge0
```

for left and right vanishing words $`q,q'`$. A positive signed entry on a prescribed line therefore requires a **fixed zero** across the matrix. With an empty opposite side we still have the trivial cap of two. In particular the local count for $H$ is at most $`r w`$, and the one for $R$ at most $`r-z`$.

Use $`r\le2^{r-1}`$. On a nonempty side the local expectation for $T$ is at most $`r/2^r\le1/2`$. For $`2N+R+H`$ it is at most

```math
 \frac{2+r-z+r w}{2^r}
 \ \le\ \frac{r(3-z+w)}{2^r}
 \ \le\ \frac{3-z+w}{2} .
```

The first inequality is $`(r-1)(2-z)\ge0`$. The last bound also covers the zero contribution of an empty side. On the other side $z$ and $w$ interchange, so averaging cancels their difference and leaves at most $`3/2`$. This is why we can count **every** active one in $R$, even if several occur in the same matrix.

If this inequality has nonzero mixed matrices at $k$ labels, its contribution at any one of them also needs local vanishing at the other $`k-1`$ labels. Their independent probabilities are each at most half. Ignoring all other labels can only increase the estimate. For $`k\ge1`$, $`k/2^{k-1}\le1`$, and $k=0$ contributes nothing. Summing over actual inequalities gives

```math
 \begin{aligned}
 \frac b2 &\ge \mathbb E T \ge P+M,\\[0pt]
 \frac{3b}{2} &\ge \mathbb E(2N+R+H)
   \ge 2(P+p)+\frac{P+M}{2}+(2-c)P.
 \end{aligned}
```

This proves the two finite lower estimates. Only the radius, containment and common section were needed.

## Upper bound

I keep the parent's parity choice and use pairs plus one remainder. The extra pooled inequalities in the pinned construction are optional for this question. Introduce one private matrix $`Z^j`$ per label and project by $`V=\sum_j Z^j`$. Keep the selector sum equation and the four marginal bounds per label and bit. They imply selector nonnegativity. At weight $s$ write $u$ for a line's own scaled bit, $`v_i`$ for the opposite bits and $`z_i`$ for the private entries.

Use two inequalities per cell, **once**. On even $`a+b`$ impose $`z_i\ge0`$ and $`z_i\ge u+v_i-s`$. On odd $`a+b`$ impose $`z_i\le u`$ and $`z_i\le v_i`$. For the remaining rules process each color of every row and every column separately. For an even cell use $`U=u,\ Z_i=z_i`$. For an odd cell use $`U=s-u,\ Z_i=v_i-z_i`$. These are expressions in the same variables. In either case the two cell inequalities give $`Z_i\ge0`$ and $`Z_i\ge U+v_i-s`$.

Let $`E=(c-1)m`$. For a color of size $k$ set

```math
 t_k=\max\left(0,\left\lceil\frac{k-E-2}{2}\right\rceil\right).
```

Take $`t_k`$ disjoint pairs and one remaining group. The remainder has size between one and $`E+2`$ by rounding. Impose

```math
 \sum_{i\ \mathrm{in\ color}} Z_i\le kU,\qquad
 \sum_{i\in I} Z_i\le\sum_{i\in I}v_i
 \quad\text{for each group }I.
```

The first bound and nonnegativity bound every private entry and force zero at zero weight. At a true atom take its actual products and zeros at other labels. In the transformed variables this gives products with the possibly complemented line bit. All inequalities hold, and their slacks at this single choice are separately affine. Thus the projection is a polytope containing every atom.

### The error for a fractional point

For an even color let $Q$ be the prescribed bit $q$. For an odd color use $Q=1-q$. Complementation preserves the mismatch mass $d$ and negates the reading. In either case the absolute errors are $`|Z_i-Qv_i|`$. If $Q=0$, the whole-color bound pays $`kd`$. If $Q=1$, then $`d=s-U`$ and the errors $`e_i=Z_i-v_i`$ satisfy $`e_i\ge-d`$ and have nonpositive sum on each group.

On a group of size $l$, if no error is positive, the absolute sum is at most $`ld`$. Otherwise at most $`l-1`$ terms are negative, and they pay for all positive terms. Thus the absolute sum is at most $`2(l-1)d`$. A pair costs at most $`2d`$ and the remainder at most $`(l+E)d`$. Only one color uses this latter estimate for any prescribed bit. The line therefore costs at most $`(m+E)d=cm d`$. Sum over prescribed lines and use the triangle inequality across labels. This proves the radius including arbitrary fractional selector mixtures.

At zero loss all positive labels have their prescribed marginals fixed. The radius forces $A=0$. At each such label sample the other bank with independent bits having the normalized free marginals, and mix these winning atoms with weights $`s_j`$. This recovers every coordinate including $V$. Conversely every such winning mixture belongs by containment, giving the exact face.

### Counting both orientations

Every line has color sizes $`k,l`$ summing to $m$ and differing by at most one. If either pair count is positive, that size exceeds $`E+2`$, so both sizes exceed $E$. Each then satisfies $`2t_k\le k-E`$ or its counterpart. Consequently $`t_k+t_l\le\max(0,m/2-E)`$ also when both counts vanish. There are two whole sums and $`2+t_k+t_l`$ group bounds per line. The cost is at most

```math
 2P+4M+2M\big(4+\max(0,m/2-E)\big)
 =\max(2,5-2c)P+12M .
```

For comparison, the pinned construction uses balanced groups in number $`1+t_k`$. When their average size is at least two, summing the extra costs $`l-2`$ gives $`k-2(1+t_k)`$. Otherwise balanced groups have size at most two. Thus its excess is also at most $E$. Its four additional pooled bounds per cell are valid at atoms, are separately affine on that choice, and cost $`4m^2=4M`$ at balance.

## Checks and limits

**Coverage.** The [pinned proof](https://github.com/amcnamara/research-complexity/blob/2ba02db72840b61a076af41f1c56e122cc0a9350/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-active-radius/alternating.md) counts at most one prescribed-one occurrence per matrix. The charge inequality above covers that convention too. Its ordinary rank lower bounds follow by dropping the extra one in each positive spanning argument. Its alternative signed change uses the positive parts of the rows after deleting singleton locations. Restricting those positive parts to the remaining coordinates and preserving their sums suffices, since an uncovered coordinate gives a ray and decreasing a free mean from one can only increase the contribution of a negative coefficient. The signed-kernel proof above avoids the need for a nonnegative matrix.

Strict Lean 4.19.0 reported only `propext`, `Classical.choice` and `Quot.sound` for the printed declarations.

* [Capped.lean](Capped.lean) proves `positive` given exclusion of every nonzero nonnegative-image direction and `capped` for an arbitrary linear map under the stated absolute-sum bound.
* [Charge.lean](Charge.lean) proves `side`, `cancel`, the independent product sum `shared` and the final inequalities `counts` given the local estimates. Use `shared` on the labels with nonzero matrix, with each local indicator and score weighted by their local test probability.
* [Parts.lean](Parts.lean) verifies the group error, complement identities and both rounding estimates for real excess. The pinned `Lines.lean` and `Alternating.lean` also passed their declared checks.

The geometric applications, subcube and sign identification, and assembly and projection of the construction are by hand. There is no end-to-end formalization.

[stress.py](stress.py) checks all slack vectors on 1,008 single-label atom instances for two through four bits, with both choices of the varying bank. It verifies 4,116 concentrated single-bit examples over quarter-unit excesses through 22 bits. Of those, 3,510 exceed an individual product envelope. It also checks 12,480 full tests with unequal weights in dimensions two and three. In 1,458 exact signed variations it checks the post-flip atom combinations directly, including 910 rays. The signed examples test the line argument in isolation. The author's scripts passed, including 420 and 858 extremal matrices respectively and the two-bit enumeration in `alternating.py`.

Replay from the root with the sibling Mathlib build.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-radius
src=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-active-radius
rev=2ba02db72840b61a076af41f1c56e122cc0a9350
check_radius_lean() (
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$@"
)
python3 -B "$d/stress.py"
for file in Capped Charge Parts
do
  check_radius_lean "../$d/$file.lean" || exit 1
done
for file in Lines Alternating
do
  git show "$rev:$src/$file.lean" | check_radius_lean --stdin || exit 1
done
for file in lines alternating
do
  git show "$rev:$src/$file.py" | python3 -B - || exit 1
done
```

**Scope for the next decision.** This check covers the two requested prices. It excludes the sharpness examples, mask classes, replacement lower bounds and simultaneous violation densities elsewhere in the pin. This argument requires a common separately affine section. With nonlinear slacks, zero sets of fiber averages can cease to be subcubes and signed free means need not determine slack changes. A separate test would allow one quadratic term within the left bank in each slack. Check whether the altered zero sets still support the same average charge when tests prescribe either side. No conclusion on cancellation with moving optimizers follows here.

## Prior work

[Gupte, Kalinowski, Rigterink and Waterer, v3, (2)](https://arxiv.org/pdf/1702.04813v3#page=2) give the four usual McCormick inequalities. [Punnen and Kaur, v1, (54) and Theorems 9–10](https://arxiv.org/pdf/2404.09437v1#page=12) aggregate product bounds for binary quadratic optimization. [Mallach, Theorem 4](https://link.springer.com/article/10.1007/s10288-020-00460-z) characterizes consistency for a family of linearizations at integer solutions. Here both banks can be prescribed and the absolute error must be controlled throughout the fractional projection. The proof uses no external theorem from these comparisons.

I searched the program and historical indexes for separately affine slacks and quadratic linearization and ran academic, semantic and external searches on aggregation, compact linearization, bilinear products and positive spanning. I sampled references and citations for arXiv `1702.04813` and `2404.09437` and publication DOIs `10.1016/j.disopt.2020.100569` and `10.1016/j.disopt.2024.100858`. I checked the related `1808.08806` and `10.1007/s10288-020-00460-z` separately. Coverage includes arXiv 316 through 29 December 2026, S2AG CS of 10 November with citing years from 2020, July Crossref links and selected updates. Some reference and citation lists are empty. Later editions and the precise correspondence of preprints to journal results remain incompletely checked. **Priority open.**
