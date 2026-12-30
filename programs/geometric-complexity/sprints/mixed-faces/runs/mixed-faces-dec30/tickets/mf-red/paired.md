# One mixed matrix for two selectors

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Author candidate.** Use the [common experiment](../../../../SPRINT.md) at `e16dfe27e4381caf7f2288874369fc4edd03fa10`. For every positive $p,m$ there is one outer lift preserving all prescribed faces with

```math
 b=2pm^2+8pm+2N+2pm+1,\qquad
 N=p+\binom p2+2m+2pm+m^2.                                      \qquad (1)
```

Here $N$ counts the retained coordinates. At $p=m$ this halves the leading term $`4m^3`$ of the [two-bank construction, §6](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) at `8e7b3be30e7f21f022d82383f89a891b633d44c5`. It still costs order $`D^{3/2}`$. Section 3 proves $`b\ge 2p(m^2+m)`$ for any design with a choice of atom preimages affine in one bank at each label, and more generally under a support condition. The unrestricted exponent gap remains open.

## 1. Two pieces, with independent choices of the fixed bank

Use selector coordinates $`s_j`$, pair coordinates $`s_{ij}`$, bank singles $X,Y$, selector-bank coordinates $`x_{ja},y_{jb}`$ and mixed matrix $Z$. Thus the square in the test loss is evaluated as $`1-\sum_j s_j+2\sum_{i\lt j}s_{ij}`$ and the bank part is a sum of terms $`x_{ja}`$ or $`s_j-x_{ja}`$ or their right-bank counterparts. All equations are free. Lowercase variables below belong to the indicated piece. Add the two pieces' outputs coordinatewise.

**Inactive piece.** Scale the earlier inactive piece by $t$. Bound each of its $N$ coordinates between zero and $t$, impose $`t-\sum_j s_j+2\sum_{i\lt j}s_{ij}\ge t`$ and bound each of its $2pm$ selector-bank coordinates above by its selector. This gives every binary atom with selector count other than one at $t=1$. Its contribution to the loss including its share $t$ of the constant is at least $t$. All its outputs vanish at $t=0$.

**Active piece.** Put $`\sum_j\lambda_j+t=1`$. Output $`s_j=\lambda_j`$, zero selector pairs, and the variables $`x_{ja},y_{jb}`$ subject to

```math
 0\le x_{ja}\le\lambda_j,\qquad 0\le y_{jb}\le\lambda_j.
```

Output their sums over labels for the bank singles. These and the inactive bounds already imply nonnegative weights. Partition the labels into pairs with at most one singleton. The following rules work for a group $G$ of any size. Use one matrix $`Z^G`$ per group, and output $`Z=\sum_G Z^G`$. For each entry impose

```math
 Z^G_{ab}\ \ge\ \sum_{j\in S}(x_{ja}+y_{jb}-\lambda_j)
                   \qquad(S\subseteq G).                              \qquad (2)
```

Each label supplies upper bounds on its total contribution via real row sums $`r_{ja}`$ and column sums $`c_{jb}`$. Require

```math
 \begin{aligned}
 r_{ja}&\le m x_{ja}, & r_{ja}&\le \sum_b y_{jb},\\[0pt]
 c_{jb}&\le m y_{jb}, & c_{jb}&\le \sum_a x_{ja},\\[0pt]
 \sum_a r_{ja}&=T_j=\sum_b c_{jb}, &
 \sum_{a,b}Z^G_{ab}&=\sum_{j\in G}T_j .
 \end{aligned}                                                        \qquad (3)
```

No individual matrix per label or nonnegativity on the private sums is required. At a one-selector atom choose weight one at its label and zero elsewhere. Take the actual row, column and group sums of the label products. All the inequalities hold, so convexity gives containment of $P$. The groups have bounded nonnegative entries by the empty subset in (2) and the bounded upper totals in (3). Even the private sums are bounded below, since their group total is nonnegative and every other term is bounded above. This is a polytope. The two banks and (3) cost $8pm$ inequalities. Each pair uses four inequalities per entry, a singleton two. Together with the inactive piece this gives (1). The arrays, coefficients and partition can be written by nested loops with integer coefficients of $`O(\log(2m))`$ bits.

**Why every tie is right.** The active square vanishes and every active bank penalty is nonnegative. Zero loss requires $t=0$ and at each label the specified bank equals its word times $`\lambda_j`$. For a given test define

```math
 M^j_{ab}=\begin{cases}  q_{ja}y_{jb}& B_j=X,\\[0pt]
 x_{ja}q_{jb}& B_j=Y.  \end{cases}
```

At zero loss this equals $`\max(0,x_{ja}+y_{jb}-\lambda_j)`$, including when the weight vanishes. Therefore (2) bounds each entry below by $`\sum_{j\in G}M^j_{ab}`$ by choosing its subset of positive terms. When the left bank is fixed, each row in (3) is bounded above by zero for fixed bit zero and by the sum of the right bank for fixed bit one. This gives $`T_j\le\sum_{a,b}M^j_{ab}`$. When the right bank is fixed, the columns give the very same bound. Add these inequalities within each group. The total of the lower bounds equals the upper bound, so every entry is forced to equality.

At each positive weight take independent free bits with means given by the corresponding scaled singles divided by the weight. Mixing these distributions over labels realizes every output coordinate, including all selector-bank products and every entry of $Z$, on winning atoms. Conversely containment gives all their mixtures. This proves complete face equality for all choices with a single lift.

## 2. A missing joint inequality admits a fractional winner

In the two-label one-bit test fixing $X=0$ first and $Y=1$ second, the four true winning atoms have mixed readings $0,0,0,1$. At the first label alone with $Y=1$, changing $Z$ to one violates (3). For a different failure take equal weights and scaled singles $`(x_1,y_1)=(0,1/4)`$ and $`(x_2,y_2)=(1/4,1/2)`$. The correct reading is $1/4$. Delete just $`S=\{2\}`$ in (2). Now $Z=0$ and zero private sums pass, even with all four ordinary product bounds on the pooled singles $(1/4,3/4)$. The penalty is zero. This rules out pooling just the ordinary bounds, even supplemented by (3).

In fact direct pooling of $k$ labels requires all $`2^k`$ subsets per entry in this system. To test a deleted subset $S$ at any one entry, give every label weight $1/k$, choose either orientation at each label and fix all its bits to $`1_{j\in S}`$. Use free means $1/2$. Each summand in (2) is $`\pm1/(2k)`$, positive precisely on $S$. Decrease the one entry by $1/(2k)$ from its true value. All other subset bounds hold there and all other entries stay exact. Decrease one label's total, one of its row sums and one of its column sums by the same amount. This preserves (3). The private sums may be negative as permitted above. Thus increasing group size past two loses even the leading constant in this particular system.

## 3. A matching leading constant under a support condition

Take **any** real lift of any admissible $K$, even with unbounded fibers. Fix one preimage for each one-selector binary atom before the test. Denote inequality $i$'s nonnegative slack there by $`h_i(j,x,y)`$, with unscaled bank words $x,y$. Say it occurs at label $j$ if this function is nonzero somewhere there. Suppose each label has a distribution on its choices of fixed bank and word such that **each occurring slack is positive somewhere on the winning fiber with probability at least one half**. Choose independently across labels.

This includes any section affine in $x$ for each fixed $y$ at a label, or vice versa, with the bank allowed to vary by label. Choose that bank and draw its prescribed word uniformly. For any occurring slack choose the opposite word witnessing nonzero values. At complementary affine-bank inputs its values sum to twice the value at the cube center, which is positive by nonnegativity and occurrence. The section used in §1 is separately affine in each bank. The same criterion covers arbitrary nonnegative aggregations of the usual per-label product slacks.

For one test, call an inequality available if it vanishes on all chosen winning preimages. The restrictions of the available slacks to **each** label span at least $`m^2+m`$ dimensions. Indeed the following readings vanish on the whole winning face,

```math
 Z_{ab}-\sum_j M^j_{ab},\qquad
 (s_j B_{ja})-q_{ja}s_j,                                               \qquad (4)
```

where $`s_j B_{ja}`$ denotes the retained selector-bank coordinate. At the average of all chosen winning preimages exactly the available inequalities are tight. Inside the direction space of the lift equations any direction killing those tight normals permits a sufficiently small step in both signs. By optimality both steps still project to the winning face. Thus the linear parts of (4) annihilate this kernel, so are in the span of the tight slack differentials modulo equations. Evaluation at the average fixes the constants. This proves the span assertion since at label $j$ the first readings have independent mixed differences on the two-bit squares, and the $m$ further readings for $j$ are independent affine functions of its fixed-side inputs.

Count incidences of available inequalities with labels at which they occur. There are at least $`p(m^2+m)`$ for every test. If an inequality occurs at $r$ labels, its expectation contributes at most $`r2^{-r}\le1/2`$. Summing proves

```math
 b\ \ge\ 2p(m^2+m).
```

An inequality occurring at three or more labels contributes at most $3/8$. With $H$ such inequalities the same argument gives $`b\ge 2p(m^2+m)+H/4`$. In particular, moving to broad sharing without changing the support hypothesis is costly. Arbitrary auxiliary coordinates need not satisfy the hypothesis. For example full pattern indicators can be hit with very small probability, as in [Available slots, §3](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-190002-available-slots.md) at `906ca09701e3abdc9e94008b06079043e27dddc1`. No claim here forces the existence of a suitable section for every lift.

## 4. Comparison and replay

* The four local envelopes are classical. See [Gupte, Kalinowski, Rigterink and Waterer, v3, (2)](https://arxiv.org/pdf/1702.04813v3#page=2). [Punnen and Kaur, v1, (54), (56)–(57), Theorems 9–10](https://arxiv.org/pdf/2404.09437v1#page=12) already aggregate upper bounds for binary quadratic linearizations. Their cited proofs use binary inputs. For our fractional mixtures one needs a cap in **both** directions for each line, a choice of orientation per label and simultaneous recovery of all entries from one shared total. For example, if only the caps $`m x_a,m y_b`$ and the bound one per entry were used for a single label, $x=(1,0)$, $y=(1/2,1/2)$ would allow first row $(1,1)$ and second row zero.
* The [one-bank deletion and degree argument, §§1–3](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-180002-bank-rows.md) at `63303b0d005cf0c4a10ddb36562960cb22c4cfb1` and the two-bank report supply the starting span argument. Here complementary fibers count occurrences in expectation, including repeated use across labels. The lower result leaves open sections with sparse support in both banks, and supplies no bound for an added polytope or signed computation.
* Attribution search on 30 December 2026 included the program and semantic paper indexes for McCormick bounds, bilinear hulls and aggregated quadratic linearization, `scholar find` on bilinear functions, and reference and citation lookups for arXiv 1702.04813 and 2404.09437 and the two journal DOIs [100569](https://doi.org/10.1016/j.disopt.2020.100569) and [100858](https://doi.org/10.1016/j.disopt.2024.100858). The local arXiv 316 supplement ends 29 December, S2AG CS is dated 10 November and Crossref links July 2026. Coverage outside CS and of recent citations is incomplete. Locators above are to the preprints, with journal revisions unresolved. Priority open.
* [Exact checks](paired.py) replay 17,920 paired configurations on scaled grids of one and two bits, 41,104 inactive atom and price combinations and 126 single deletions for group sizes through six. [Lean](Paired.lean) checks the scaled cell identity, line cap, subset maximum implication, entrywise equality from pooled totals and $`2r\le 2^r`$. Trust zero on Lean 4.19.0 reports only `propext`, `Quot.sound` and where needed `Classical.choice`. The geometric, span, probability and size arguments remain hand proofs. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-red
python3 -B "$d/paired.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Paired.lean")
```
