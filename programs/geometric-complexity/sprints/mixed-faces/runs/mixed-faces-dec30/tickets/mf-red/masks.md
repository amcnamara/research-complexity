# How far must a smaller outer body move the product bounds?

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Author candidate.** [Paired matrices](paired.md) at `8d6aef0cda9519b38b63a5a01118a93526c5f044` use $`2pm^2+O((p+m)^2)`$ inequalities. Their projected body costs at least $`2pm^2`$ under **arbitrary** replacement of the lift. This follows by taking one parity in the [PAYMENT rectangle count, §2](../mf-payment/cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. Here we allow the projected bounds themselves to fail. A fixed gap below half a unit of violation on a fixed fraction of masks still costs order $`pm^2`$. At half a unit the shifted table alone costs $`O(pm+m^2)`$. One admissible body attains the half-unit violation at separate points for all nonconstant masks.

## 1. The test and bounds

Use the [sprint coordinates](../../../../SPRINT.md) and write $`d=m^2`$. All inequalities are real, with equations and affine output free and arbitrary fibers. Consider any polytope $A$ containing every one-selector atom $(j,x,y)$, where $j$ names the selector and $x,y$ are the two binary bank words. For a full outer body take its section $`1-\sum_j s_j+2\sum_{i\lt j}s_{ij}=0`$, which costs no inequalities. Write $`X_{ja},Y_{jb}`$ for the selector-bank coordinates and $`Z_{ab}`$ for the mixed coordinate. For $`u\in\{0,1\}^p`$ define two rows per pair,

```math
 \begin{aligned}
 h_{ab0u}&=Z_{ab}-\sum_{j:u_j=0}(X_{ja}+Y_{jb}-s_j),\\[0pt]
 h_{ab1u}&=\sum_{j:u_j=1}X_{ja}+\sum_{j:u_j=0}Y_{jb}-Z_{ab}.
 \end{aligned}                                                        \qquad (1)
```

At a one-selector atom the row $r=(a,b,e,u)$ reads the bit $`M_{r,jxy}`$ indicating $`(x_a,y_b)=(u_j,u_j\mathbin{\mathrm{xor}}e)`$. Write $`\delta_r=-\min_A h_r\ge0`$ for the separate worst violation and $`t_+=\max(0,t)`$. Any lift of $A$ of size $B$ satisfies

```math
 B\ \ge\ p\sum_{a,b,e}\mathbb E_u
       \frac{(1-2\delta_r)_+^2}{4(1+2\delta_r+4\delta_r^2)} .             \qquad (2)
```

A complementary estimate, sharp at zero, is

```math
 B\ \ge\ 2p\sum_{a,b,e}\mathbb E_u
       \frac{(1-764\delta_r)_+}{1+\delta_r}.                            \qquad (3)
```

All mask averages are uniform. Thus even allowing $o(1)$ violations on one full parity costs $`(2-o(1))pm^2`$. The paired body has zero violations for parity zero by summing its group inequalities for the subsets where $`u_j=0`$. Its section in this test is exactly its active piece since the inactive contribution to the square is at least its weight. It can violate parity one. For $`m\ge2`$ take a single positive label of weight one, all its bank means $1/2$, and a mixed matrix with a single one and all else zero. Give its corresponding row and column sums value one and all other sums zero. This passes the paired constraints but exceeds the upper bound $1/2$ there.

**A necessary condition for improving the order.** Starting with any admissible outer lift of size $b$, also impose the one-selector equations (weights summing to one, zero selector pairs, bank singles equal to sums of their corresponding selector-bank entries), $`0\le X_{ja},Y_{jb}\le s_j`$ and the four ordinary product bounds on $`Z_{ab}`$ with the pooled singles $`X_a,Y_b`$. The new section contains every one-selector atom and costs at most $b+4pm+4d$. All violations are now at most $1/2$. Indeed the strongest lower mask is at most $`\min(X_a,Y_b)`$ and the strongest upper mask is at least $`\max(0,X_a+Y_b-1)`$ as a bound on $`Z_{ab}`$. The width of that interval is at most $1/2$. From (2),

```math
 \mathbb E_{a,b,e,u}(1/2-\delta_r)^2
      \ \le\ \frac{3(b+4pm+4d)}{2pd}.                                  \qquad (4)
```

Consequently at balance any $`o(m^3)`$ construction must admit violations tending to $1/2$ in mean square, even after these extra checks. This is a statement about points away from the winning faces. Section 4 shows why it alone cannot prove the cubic bound.

## 2. A rank-one inequality for the half-unit threshold

The nonnegative table $`S_{r,jxy}=M_{r,jxy}+\delta_r`$ is a sum of at most $B$ nonnegative rank-one tables. Indeed minimize each row on the lift and use LP duality with one fixed preimage for each atom. The shift to the actual optimum leaves no constant remainder. This uses only the one-selector atoms for columns and works with unbounded lift fibers.

Use counting measure on $a,b,e,j$ and probability measure on the independent uniform words $u,x,y$. All inner products and norms below use this product measure. For a nonnegative rank-one table $`R_{r,jxy}=f_{abe}(u)g_j(x,y)`$ we claim

```math
             \langle 2M-1,R\rangle\le \|R\|_2.                         \qquad (5)
```

Fix $a,b,e,j$. Denote the masses of $f$ on $`u_j=0,1`$ by $P,N$ respectively, using unconditioned expectations with the corresponding indicators. For $g$ let $`A_0,A_1`$ be its masses on the two bit configurations selected by these choices. Let $C$ be its remaining mass. The contribution is

```math
 \begin{aligned}
 2(PA_0+NA_1)-(P+N)(A_0+A_1+C)
    &=(P-N)(A_0-A_1)-(P+N)C\\[0pt]
    &\le |P-N|(A_0+A_1-C)_+ .
 \end{aligned}
```

Here $`P-N=\mathbb E f_{abe}(-1)^{u_j}`$ and $`A_0+A_1-C=(-1)^e\mathbb E g_j(-1)^{x_a+y_b}`$. Apply Cauchy–Schwarz over the four indices. For each $a,b,e$ the squared first factors sum over $j$ to at most $`\mathbb E f_{abe}^2`$ by orthonormality of the mask signs. The two squared positive parts for opposite parities add to the square of the mixed coefficient. For each $j$ their sum over $a,b$ is at most $`\mathbb E g_j^2`$ by orthonormality of the mixed signs. This proves (5) with constant one.

Multiply each row of $S$ by any nonnegative weight $`w_r`$ and call the result $T$. This scales the same rank-one decomposition. By (5), Cauchy–Schwarz and nonnegative cross terms in the squared norm,

```math
 \langle 2M-1,T\rangle\le\sum_i\|R_i\|_2
               \le\sqrt B\,\|T\|_2,\qquad T=\sum_i R_i.
```

For each row and label the unweighted mean signed contribution is $`\mu_r=(1-2\delta_r)/4`$ and the second moment is $`\nu_r=(1+2\delta_r+4\delta_r^2)/4`$, since exactly one quarter of word pairs hit. Take $`w_r=(\mu_r)_+/\nu_r`$. Both the inner product and the squared norm become $`p\sum_{a,b,e}\mathbb E_u (\mu_r)_+^2/\nu_r`$, giving (2), including the zero case.

## 3. Keeping the leading constant for small violations

Write $`W=2^p`$ and $`V=4^m`$. In this section count without normalization. Give every hit of $M$ score one and every miss score $-255$. We show that **every rectangle has score at most $WV/8$**. The penalty is chosen for convenience.

Take a maximum-score rectangle $`U\times J`$. It is nonempty with positive score. Each included row and column individually misses at most a $1/256$ fraction of its partners, since otherwise deletion helps. A pair $(a,b)$ occurs with at most one parity since opposite parities have disjoint hit sets. Let $r,s$ count the represented left and right positions and $t$ count the represented labels.

Put $z=1/256$ and $`\alpha=(1+z)z^{-1/256}/2`$. Choose one column per represented label. A uniform row of $U$ misses on average at most $t/256$ of these columns. Count just the mistakes predicting $`u_j`$ by the chosen column's $`x_a`$, which are a subset of the misses. For each possible pair the sum of $`z^{\#\text{ mistakes}}`$ over the entire mask cube is $`W((1+z)/2)^t`$, since the predictions fix one bit per represented label. Convexity gives $`|U|\le rsW\alpha^t`$.

Conversely choose one row for each represented left position and one for each represented right position. Predict the corresponding column bit by the row's prescribed bit at that column label. A row used twice is counted twice. The mean number of mistakes under a uniform column of $J$ is at most $(r+s)/256$. At each label these are predictions of distinct bank bits. The same calculation gives $`|J|\le tV\alpha^{r+s}`$.

Now $`\alpha\lt 33/64`$ since $`(264/257)^{32}\gt2`$. For integers $`k\ge1`$, $`k(33/64)^k`$ is largest at two and decreases thereafter by the consecutive ratio. If any of $r,s,t$ is at least three, the area divided by $WV$ is at most $`12(33/64)^7\lt1/8`$. Otherwise $U$ consists of at most $`rs2^t\le16`$ equal-sized classes, one per included pair and mask restricted to the represented labels. Indeed identical rows on $J$ have the same score there, and an included class of score zero can be filled by all its copies without decreasing the maximum. Take a largest-area maximizer to ensure this. A column with a miss would then miss at least $1/16$ of its rows, impossible. All entries hit. Each pair fixes the $t$ mask bits and each label fixes the $r+s$ position bits. The area is at most $`rs t WV/2^{r+s+t}\le WV/8`$, as required.

Multiply each row of $S$ by $`1/(1+\delta_r)`$ if $`1-764\delta_r\gt0`$, zero otherwise. Each resulting nonnegative rank-one term has maximum at most one. Normalize each nonzero term's factors to have maxima at most one. Independent uniform thresholds on them express the term as an average of rectangle indicators. Its score is therefore at most $WV/8$. Each retained row contributes $`pV(1-764\delta_r)/(4(1+\delta_r))`$ since $`1-3\cdot255=-764`$. Summing proves (3).

## 4. What happens at half a unit

On atom columns, the shifted matrix $M+1/2$ has nonnegative rank at most $4pm+2d$. Indeed $2M+1$ is the sum of three indicators,

```math
 [x_a=u_j]+[y_b=u_j\mathbin{\mathrm{xor}}e]+[x_a\mathbin{\mathrm{xor}}y_b=e].
```

The first splits by label, left position and requested bit, the second by label, right position and requested bit. The last splits by the two positions and parity alone. This computes this table only.

**An admissible example.** For $`m,p\ge2`$ start with the paired active lift, keeping its old mixed matrix $`Z^0`$. Introduce nonnegative $`l_{ja},k_{jb}`$ bounded above by both the corresponding selector-bank value and its complement relative to $`s_j`$. Give each label a nonnegative $`v_j`$ bounded above by both $`\sum_a l_{ja}`$ and $`\sum_b k_{jb}`$. Let the new mixed output satisfy

```math
        |Z_{ab}-Z^0_{ab}|\le\sum_j v_j
```

and the ordinary four product bounds with pooled singles. Take the same convex hull with the inactive piece as before. These additions cost $O(pm+d)$ inequalities. Every original atom still occurs with zero allowances, and every prescribed winner has all $`v_j=0`$ because one full bank at each label is fixed. Hence the complete faces survive.

Fix any pair, parity and nonconstant mask. Give weight $1/2$ to a label of each mask value and zero to the others. At the label with mask bit $t$ give the two target bits unscaled values $1-t$ and $`(1-t)\mathbin{\mathrm{xor}}e`$. Give every other bit mean $1/2$. Take independent bank bits per label to produce a feasible old point by mixing atoms. At each occupied label a spare bit in each bank permits $`v_j=1/4`$. Both target pooled singles equal $1/2$ and the original mixed reading is $(1-e)/2$. Change it to $e/2$ and leave all others unchanged. This respects every pooled bound and gives $`h_{abeu}=-1/2`$ since the original selected cells had mass zero. Every nonconstant mask therefore attains the threshold in this one body. The cost of this example is still cubic at balance. Even adding this freedom to any candidate outer construction after the cheap section checks works by the same argument.

## 5. Checks and provenance

* The exact parity count and visible mask idea are from PAYMENT above. The signed sum over factors is related to [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4 and Theorem 5](https://arxiv.org/pdf/1204.0957v3#page=16), which address shifts of unique disjointness. Their predicate and scale differ. Here (5) uses orthogonal coordinates of three independent cubes, and (3) is a separate elementary rectangle argument. No external quantitative result is assumed. Semantic and program searches for smooth rectangle bounds, rank-one corruption and shifted nonnegative rank supplement [the earlier search](paired.md#4-comparison-and-replay). Local reference and citation checks on arXiv 1204.0957 and [the journal DOI](https://doi.org/10.1287/moor.2014.0694) used the same snapshots with selected OpenAlex updates dated 30 December 2026. Journal differences and priority remain unresolved.
* [Exact replay](masks.py) checks the endpoint identity and both rectangle inequalities for 131,325 nonempty row subsets at $(p,m)=(1,2),(2,1),(3,1)$, maximizing over columns at each size. It checks 364 half-unit examples. [Lean](Masks.lean) proves the three-mass bound, the parity square identity, the Cauchy step given the Bessel estimates, the scalar comparison in (4) and two rational constants in §3. At trust zero Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound`. The reductions, orthogonality, rectangle argument and general construction are hand proofs. No independent review claimed.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-red
python3 -B "$d/masks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Masks.lean")
```
