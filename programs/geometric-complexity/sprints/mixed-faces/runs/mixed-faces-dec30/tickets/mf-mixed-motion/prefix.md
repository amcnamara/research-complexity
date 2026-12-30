# A cubic lower bound under arbitrary mixed additions

**SWITCH · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** [Common experiment](../../../../SPRINT.md) · Starting revision `8fe07c16c5203e572210159bdb762edbc49b1ff4`. No independent review.

## 1. Statement

Let $`K_2`$ be [RED's paired outer body, §1](../mf-red/paired.md#1-two-pieces-with-independent-choices-of-the-fixed-bank) at `8d6aef0cda9519b38b63a5a01118a93526c5f044`. Take **any** nonempty polytope $H$ varying only in the $`m^2`$ mixed entries. For $`p,m\ge1`$,

```math
 \boxed{\displaystyle
 \mathrm{xc}(K_2+H)\ \ge\ \frac{2}{9\sqrt{\mathrm e}}\,p m^2 .}       \qquad (1)
```

The inequality count is for the positive body alone. Replace its entire lift arbitrarily, with real coefficients, free equations, affine output and possibly unbounded fibers. Equivalently one can count common nonnegative products paying support slacks at all prices on all distinct sums. A column at a point is fixed across prices. The proof uses only zero versus positive, so the same lower bound holds for covering the positive entries by rectangles containing no zeros. Randomness below only counts entries in a deterministic, exact test.

At $p=m$ this gives $`\Omega(D^{3/2})`$ in the brief's scale. Taking $`H=\{0\}`$ and the paired lift gives a matching order for the **minimum** over these additions. No uniform upper bound for individual $H$ is claimed.

### The hypotheses actually used

It is enough that a face $A$ of the outer body contains all one-selector atoms $`c(j,x,y)`$ and satisfies the even mask inequalities of [PAYMENT, §2](../mf-payment/cells.md#2-exact-rectangle-count-after-projection) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. Its exposing price must leave the whole addition tied, or more generally leave an added face varying only in the mixed entries. Indeed the same price exposes the sum of these two faces. Subtract any common nonmixed coordinates of that added face. Below write $H$ for the remaining mixed polytope.

Write $`s_j`$ for selectors, $`X_{ja},Y_{jb}`$ for selector-bank products and $`V_{ab}`$ for mixed entries. At atom $`c(j,x,y)`$ only label $j$ has weight one, its bank entries are the binary words $x,y$, and $`V_{ab}=x_a y_b`$. For $`u\in\{0,1\}^p`$ the required inequalities are

```math
 f_{ab,u}=V_{ab}-\sum_{j:u_j=0}(X_{ja}+Y_{jb}-s_j)\ \ge\ 0 .         \qquad (2)
```

The value at an atom is $`[x_a=y_b=u_j]`$. For $`K_2`$ maximize $`\sum_j s_j-2\sum_{i\lt j}s_{ij}`$ to expose its active piece. It scores one there and at most zero on the inactive guard. Summing RED (2) over groups $G$ with $`S=\{j\in G:u_j=0\}`$ proves (2), including fractional mixtures. Each atom belongs by taking its true products and line sums. These facts also follow from [RED, Masks](../mf-red/masks.md) at `7a727ed4a36aaa6705ef7c572cacb35fd9669ea1`. There is no assumption on how any of these facts are certified in the lift under test.

## 2. One translate and a family of faces

Order the pairs $(a,b)$ by increasing $a$, then increasing $b$. Successively minimize the corresponding entries of $H$, each time on the preceding minimizing face. Fix **one** survivor $v$ of the entire list. It survives every prefix. Fix the same columns $`c(j,x,y)+v`$ from now on, with one preimage per point. They are distinct since the labels and bank words are visible.

A test chooses a target $(a,b)$, and at each label $j$ it chooses two binary prefixes $`\alpha_j,\beta_j`$ of lengths $`a-1,b-1`$ and a bit $`u_j`$. Call a column eligible if $`x_{\lt a}=\alpha_j`$ and $`y_{\lt b}=\beta_j`$. Construct a nested sequence of minimizing faces of $`A+H`$. Use (2) in the same order as on $H$, but stop just after the target.

* At an earlier pair $(r,s)$ with $`r\lt a`$ choose mask $`1-\alpha_{jr}`$ at label $j$.
* At $`r=a,\ s\lt b`$ choose $`1-\beta_{js}`$ there.
* At $(a,b)$ choose $`u_j`$ there.

All eligible atoms attain zero on every earlier outer row. At the target there is still an eligible atom attaining zero, since the two new bits are free. Each step minimizes separately on the two current summands, by additivity of the objective. On $H$ the row reads just the corresponding entry. Consequently the final face excludes an eligible column **exactly when**

```math
 x_a=y_b=u_j .                                                     \qquad (3)
```

The earlier restrictions can discard ineligible columns. Their eventual status will not enter the count. Each resulting face is exposed by a single price on the original sum. One can give each subsequent priority a sufficiently small positive coefficient, preserving all earlier strict comparisons at the finitely many vertices. The translate $v$ is unchanged over all priorities and masks. All optimizer ties on the nested faces are retained.

**From faces to slots.** For each of the $B$ lift inequalities record the set of fixed columns where its slack is positive. For each test the excluded columns are a union of these sets. Indeed use the inequality multipliers for a price exposing its final face. LP duality applies since the objective has a finite attained optimum. The gap is a sum of nonnegative multiples of slacks on the feasible set, including when fibers are unbounded. Equivalently use the column supports in a rectangle cover of the positive table. In particular every eligible positive (3) belongs to a set that contains **no** eligible zero at **any** label. We allow the choice of sets to depend arbitrarily on the test. It is the sets themselves that are fixed.

## 3. A binary prefix estimate

Consider any one set from §2. Its support at label $j$ is some $`S_j\subseteq\{0,1\}^m\times\{0,1\}^m`$. Probabilities on words in this proof always use independent fair bits, without conditioning on the support unless specified.

For $`1\le a,b\le m+1`$ put
```math
 q^j_{ab}=\Pr_{x,y}[\text{some member of }S_j\text{ agrees on }x_{\lt a},y_{\lt b}],
 \qquad Q_{ab}=\sum_j q^j_{ab}.
```
These are nonincreasing in both indices. At a member $(x,y)$ of $`S_j`$ say the left bit at $a$ is forced if every member with the same **entire** $y$ and prefix $`x_{\lt a}`$ has the same $`x_a`$. Let $`I_a`$ denote its indicator. Define $`J_b`$ symmetrically with the entire $x$. Set both indicators to zero outside $`S_j`$. Their label argument is suppressed.

For $`A_0\in\{1,\ldots,m+1\}`$ put $`N_X=\sum_{a\ge A_0} I_a`$. Then

```math
 \sum_j \mathbb E_{x,y} N_X^2\ \le\ \frac98 Q_{A_0,m+1}.              \qquad (4)
```

Fix $j$, $y$ and $`x_{\lt A_0}`$. A prefix that cannot be extended contributes zero. For a live prefix, draw the remaining bits by selecting uniformly among the children admitting an extension in $`S_j`$. Each supported leaf has probability $`2^{N_X}/2^{m-A_0+1}`$ under this rule, since exactly $`N_X`$ steps have only one choice. These probabilities sum to one. Under the original fair bits, the conditional expectation of $`{\bf1}_{S_j}2^{N_X}`$ is therefore exactly the live-prefix indicator. Use $`k^2\le(9/8)2^k`$ for every nonnegative integer $k$, with the maximum ratio at three, and average. This proves (4), and the right-bit version follows by exchanging the banks.

Let $`M_{ab}=\sum_j\mathbb E_{x,y} I_a J_b`$ for actual bit positions. For all $`t\ge0`$,

```math
 \sum_{a,b:\ Q_{ab}\le t} M_{ab}\ \le\ \frac98 t .                    \qquad (5)
```

If the sum has any indices, take $`A_0`$ least with $`Q_{A_0,m+1}\le t`$ and $`B_0`$ least with $`Q_{m+1,B_0}\le t`$. Every counted pair lies in $`a\ge A_0,\ b\ge B_0`$ by monotonicity. On this whole rectangle the sum of products at each word is $`N_X N_Y`$, with $`N_Y=\sum_{b\ge B_0}J_b`$. Bound this by $`(N_X^2+N_Y^2)/2`$ and apply (4) twice. The use of the full opposite word in (4) lets the two thresholds be chosen independently.

## 4. One inequality covers constant mass across all labels and positions

At fixed $(a,b)$ choose independently at each label a uniform pair of words $(x,y)$ and a fair target bit $`u_j`$. The prefixes of the words and the target bits specify a test in §2. At each label count the sampled column if it satisfies (3). The expected count is $p/4$. Every counted column must be covered by a set with no eligible zero at any label.

For the fixed set in §3, bound its expected contribution even if used whenever allowed. To contribute at label $j$, the sampled word must belong to $`S_j`$ and every member there with the same two prefixes must satisfy (3). This forces both bits in the sense of §3, since keeping an entire opposite word only restricts the candidates further. Given these words the target bit has probability at most $1/2$ of working.

At another label $k$, with probability $`q^k_{ab}`$ there is a member of $`S_k`$ at the chosen prefixes. Take any such witness before looking at $`u_k`$. The witness is an eligible zero with probability at least $1/2$. All other labels are independent of label $j$ and of each other. Thus the probability of surviving the other labels is at most

```math
 \prod_{k\ne j}(1-q^k_{ab}/2)
 \ \le\ \exp\big(-(Q_{ab}-q^j_{ab})/2\big)
 \ \le\ \sqrt{\mathrm e}\exp(-Q_{ab}/2).
```

Summing the bound on the expected contribution over positions and labels gives at most

```math
 \begin{aligned}
 \frac{\sqrt{\mathrm e}}2\sum_{a,b} M_{ab}\exp(-Q_{ab}/2)
 &=\frac{\sqrt{\mathrm e}}2
    \int_0^\infty \frac{\exp(-t/2)}2\sum_{Q_{ab}\le t}M_{ab}\,dt\\[0pt]
 &\le\frac{\sqrt{\mathrm e}}2\cdot\frac98\cdot 2
 =\frac{9\sqrt{\mathrm e}}8 .
 \end{aligned}
```

The equality integrates one exponential tail per pair. The inequality uses (5). The required total is $`pm^2/4`$. Summing over all $B$ sets proves (1). This also works for fractional covers by weighting each set's bound by its cover weight.

## 5. What changed

For a cross-polytope $`\mathrm{conv}\{\pm e_{ab}\}`$ with $`m\ge2`$, minimizing $`V_{11}`$ on the addition first leaves a point. Restrict the atoms to $`x_1=0`$ and use the empty-subset inequality $`V_{11}\ge0`$ on the active body. The other $`(m-1)m`$ positions have independent bank bits. The [one-parity count](../mf-switch/result.md#a-count-after-changing-optimizers) at `8fe07c16c5203e572210159bdb762edbc49b1ff4` then already gives $`2p(m-1)m`$. A permutahedron on the $`m^2`$ mixed entries, permuting $`1,\ldots,m^2`$, retains a permutahedron on all remaining entries after that step. At each stage only one remaining coordinate can be minimized at any one point. The survivor in §2 has values $`1,\ldots,m^2`$ in order. It need never minimize a later coordinate on the **original** permutahedron.

The earlier common-translate count requires many coordinate minima simultaneously. Here the last minimum is only on the face left by earlier ones. To recover (3) we choose earlier masks separately for each pair of prefixes, and charge a fixed support over **all** such choices. No bound on the number of vertices of $H$, widths of its normal cones or motion of its optimizer is needed.

The first obstacle for selector-bank motion is in §2. The restriction of (2) to the added face could depend on the mask, so the same $v$ need not survive. The first obstacle for an arbitrary outer redesign is (2) itself, as in [the earlier boundary](../mf-switch/result.md#boundaries-and-next-decision). The result concerns the prescribed paired body and the stated face hypotheses. It leaves the unrestricted positive and signed costs open.

## 6. Checks and sources

[replay.py](replay.py) uses $`p=m=2`$ and tests all 100 choices of target, prefixes and bits on each of three mixed additions. The cross-polytope, permutahedron and an asymmetric coupled example have successive survivor counts $`(8,1,1,1,1)`$, $`(24,6,2,1,1)`$ and $`(4,3,2,1,1)`$, including the initial sets. All 115,200 atom and vertex tests passed. Of 1,152 eligible columns at the fixed survivor per example, 288 are excluded.

The same script enumerates all 65,536 single-label supports and checks the exponential identity and the moment bound at every threshold. For each pair of supports the two-label expected payment depends only on the four pairs of survival and payment probabilities per label, giving 116 different records. For (5) the needed data are the four projection and simultaneous forcing counts per label, giving 451 records. Taking all ordered pairs of records separately for each statistic covers all $`2^{32}`$ two-label supports exactly. The maximum expected coverage summed over targets is $7/32$ for one support. All threshold inequalities passed. These checks concern the finite table. The general geometric, combinatorial and counting proofs above are by hand.

The rectangle principle is classical, see Fiorini, Kaibel, Pashkovich and Theis [v2, §2, (3) and Theorem 2.12](https://arxiv.org/pdf/1111.0444v2#page=9) ([journal](https://doi.org/10.1016/j.disc.2012.09.015)). The [earlier dense test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/dense-mixtures/contrast.md) at `25079de5effcb086fa39e8cff71314ca447e56bd` uses independent labels to attenuate shared supports with a fixed translation on a large set of signs. Here the tests use nested priorities that can stop at any mixed coordinate, and (5) uses both prefix lengths to bound the joint coverage. A single fixed matrix of positive prices would give a different test. See [the continuous comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/continuous-walls/contact.md) at `f18f0a0935f035dfb5eb7fb167458b0a09fea114` and Brugger [v2, Theorem 3](https://arxiv.org/pdf/1911.01541v2#page=7) ([journal](https://doi.org/10.1016/j.orl.2021.11.006)) on the limitation of hyperplane separation for canonical graphic zonotope matrices. No priority claim.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-mixed-motion
python3 -B "$d/replay.py"
node graph/github_math.cjs "$d/prefix.md"
node --test graph/test_markdown_math.cjs
```
