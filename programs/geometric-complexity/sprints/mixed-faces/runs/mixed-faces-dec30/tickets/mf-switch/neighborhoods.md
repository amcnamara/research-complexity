# The same positive body has cheaper payments near every prescribed price

**SWITCH · author result for [slack](../../../../../../OBLIGATIONS.md).** [Two translated copies](cost.md) at `851d18613438e6e65667d2704ecea340d1fba92c` · [Common experiment](../../../../SPRINT.md)

## 1. Separation of costs

Use exactly $`K_*`$ of [Cost, §2](cost.md#2-when-the-four-vertex-addition-is-paid). At every selector and **every** bit use the four-vertex diamond of that section. For a polynomially bounded scale $L\ge1$ specified below, choose

```math
 H=L\sum_{j,a}H_{ja}+[-1,1]^{m^2}_V,\qquad R=K_*+H .                 \qquad (1)
```

The box acts only on the mixed coordinates. This is the original first-bit addition plus further terms, costing $`4pm+2m^2`$ inequalities in total. One may omit the box. It makes the optimizing translation switch even under opposite mixed perturbations of a **single** test, and gives ties on every unpriced entry.

For each center $`w_t`$ take the entire closed ball $`\|w-w_t\|_1\le1/8`$ in displayed prices. Use one common exact factorization

```math
 h_R(w)-w\cdot S=\sum_i f_i(w)Z_i(S),\qquad f_i,Z_i\ge0              \qquad (2)
```

on the union of all balls and **every distinct point** $`S\in R`$. There is such a table of width $`O_\tau(n^\tau)`$ for every fixed $`\tau\gt\omega_{\mathbb Q}`$ (rational matrix multiplication exponent), with $L$ depending on the recursion. In particular use $`\tau=2.38`$. The same statement holds for the restriction to $`P+H`$ with its own support, which agrees there. No averaging error, randomness or bit charging. The inequality counts are real and nonuniform.

Yet on the same $R$, at $p=m$, a table on **all prices** requires $`\Omega(n^{5/2}/\sqrt{\log n})`$ by [Cost, (1)](cost.md) and the [reviewed outer bound](../mf-check-banks/review.md) at `e88d46b42c17f94dfaf95b866ca3c144477e4e36`. This separates two tests even with all new sums included. The smaller count is also achievable as the number of inequalities used by chosen optimal multipliers on the balls inside a common true lift, with the additional global cost charged in §5. It is no upper bound of that order on the total size of that lift.

## 2. Slack on a label

A row knows its unique test (different centers differ by at least one on a selector-bank entry). Write $`T=(w_{V_{ab}})`$, $`\rho=\|T\|_1`$. On label $j$ let $`A,B`$ denote the two bank price vectors after adding the respective single and selector-bank prices. Write $`P_{ja}`$ for the row state, one of $X0,X1,Y0,Y1$ indicating the chosen side and prescribed bit, using strings here. For a state array $Z$, put $`Z^X_{ja}=[Z_{ja}=X1]`$ and $`Z^Y_{ja}=[Z_{ja}=Y1]`$. Array $`P_{ja}`$ is distinct from the polytope notation $P$. For a point $`(x,y,V)`$ in the label piece set

```math
 M_Z(a,b)=V_{ab}-Z^X_{ja}y_b-Z^Y_{jb}x_a .
```

Let $`\ell_{Z,a}`$ be the distance of the bank bit indicated by $`Z_{ja}`$ to its indicated value. Let $`\ell_Z=\sum_a\ell_{Z,a}`$. Each entry of $`M_P`$ has absolute value at most $`\ell_P`$ by the four product bounds. When $X$ is fixed, the exact label support and loss are

```math
 \begin{aligned}
 B'&=B+T^\top q_j,\qquad
 h_j=w_{s_j}+A\cdot q_j+\sum_b [B'_b]_+,\\[0pt]
 h_j-w\cdot c&=\sum_b([B'_b]_+-B'_b y_b)
 +\sum_a |A_a|\ell_{P,a}-\langle T,M_P\rangle .
 \end{aligned}                                                       \qquad (3)
```

Indeed the fixed-side fields have the prescribed signs and magnitude at least $7/8$, so the right side is nonnegative and is attained at zero loss by fixing $x=q_j$ and maximizing over binary $y$. For $Y$ fixed exchange the sides and transpose $T$. The guard scores at most $1/8$, below the $7/8$ guaranteed by a winning binary word. Thus $`h=\max_j h_j=h_{K_*}(w)=h_P(w)`$. The term $`h-h_j`$, the first sum, and the fixed-side losses with coefficients reduced by $\rho$ use $`O(pm)`$ nonnegative products. For example each free bit contributes $`[B'_b]_+(1-y_b)+[-B'_b]_+y_b`$ with the column masked by the label, and the two orientations have separate row indicators. The only part still needed from the original loss is

```math
 \rho\ell_P-\langle T,M_P\rangle .                                  \qquad (4)
```

## 3. Every new corner, including inconsistent choices

First use a corner $U$ of the diamonds, independently one of the four states at every site, and a point of a single label piece. All the following column functions are fixed before looking at the price. Let $`E_{ia}=[P_{ia}\ne U_{ia}]`$ and write $`E=\sum_{i,a}E_{ia}`$. At a site the winning diamond vertex has state $`P_{ia}`$ and the loss $`g_{ia}`$ at $`U_{ia}`$ is at least $`(3/4)L E_{ia}`$ by the unit center gap. Losses here include the scale $L$.

Let $`d_U=\ell_U+\sum_{a=2}^m [\mathrm{side}(U_{ja})\ne\mathrm{side}(U_{j1})]`$. Then $`|M_U(a,b)|\le d_U`$. For uniform side this is the product bound. Otherwise the sum adds at least one and $`V_{ab}-x_a-y_b\ge-1`$ while $`V_{ab}\le1`$. Ignoring this case would drop columns created by the repair.

Add $`m\rho E`$ to (4). The exact split is

```math
 \begin{aligned}
 &\rho d_U-\langle T,M_U\rangle\\[0pt]
 &\quad+\rho(mE+\ell_P-d_U)\\[0pt]
 &\quad+\langle(P^X-U^X)T,e_j y^\top\rangle
       +\langle(P^Y-U^Y)T^\top,e_j x^\top\rangle .
 \end{aligned}                                                       \qquad (5)
```

* First line. For each entry use $`[T_{ab}]_+(d_U-M_U(a,b))+[-T_{ab}]_+(d_U+M_U(a,b))`$. Only $`2m^2`$ products in total, shared across all labels.
* Second line. At the active label spend one copy of each $`E_{ja}`$ to form $`E_{ja}+\ell_{P,a}-\ell_{U,a}\ge0`$. Spend one copy of each of $`E_{j1},E_{ja}`$ for $`a\ge2`$ to cover the side discrepancy in $d_U$, since the row sides agree. At most $m$ copies per site are spent, including when $m=1$. These differences use constantly many products each by conditioning on the row state or state pair. For each site the unspent multiplicity, including all $m$ copies when its label is inactive, depends only on the column label and site. Multiply it by the state-disagreement table and $\rho$. Total width $`O(pm)`$.
* Last line. Section 4 supplies each product with an additive payment $`C\rho\|P^S-U^S\|_F^2`$ for $`S=X,Y`$ respectively. At a site the sum of the two squared differences is at most $`2E_{ia}`$. Take $`L=m+2C`$ or larger. After spending $`m\rho E`$ and the two square payments, every remaining site loss is nonnegative since $`\rho\le1/8`$. Use one product per column state at that site with the remainder on the row. Nothing is subtracted from a table without factoring the remainder.

## 4. Paying a signed matrix product by squared disagreements

Here is the general form of the calculation. Let the row know a binary matrix $W$ and a real matrix $T$ of sum norm $\rho$. The column knows a binary matrix $U$ and a real matrix $Z$ with entries bounded by one in magnitude. The dimensions fit into square order $n$ by padding. For each fixed $`\tau\gt\omega_{\mathbb Q}`$ some polynomially bounded $C$ gives width $`O_\tau(n^\tau)`$ for

```math
 C\rho\|W-U\|_F^2+\langle (W-U)T,Z\rangle .                         \qquad (6)
```

The same row and column dimensions may be rectangular. The proof adapts the [sign-cell completion, (3)–(9)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/sign-cell-control/proof.md) at `bd1bd4a02e622d70f1cfa200eddbc886edd15cab`. To go below the mixed-face bound one needs faster identities than seven products. The following completion applies to **any** fixed rational bilinear identity.

Pick a fixed order $`k\ge2`$ and a rank $`r\lt k^\tau`$ rational identity

```math
 \langle DT,Z\rangle =\sum_{\nu=1}^r
 (a_\nu\cdot D)(b_\nu\cdot T)(c_\nu\cdot Z),
```

flattening matrices inside linear forms. This is the bilinear definition of the exponent. Equivalently, taking bidegree $`(1,1)`$ of a division-free arithmetic computation introduces at most two products of linear forms per multiplication, so a strict exponent allowance absorbs the constant. Clear denominators in each $`a_\nu`$ and compensate in $`b_\nu`$. Put $`c=\sum_\nu\|a_\nu\|_2^2`$ and choose integer $`M\ge2`$ bounding the absolute coefficient sums of all forms and the extra forms below.

Pad to $`k^s`$ with $`s=\lceil\log_k n\rceil`$, then recurse on blocks. At each scalar position of the first-input blocks, let $z$ list its $`k^2`$ entries. For each $`a=a_\nu`$ append, **without recursing on them**, all the extra squares from

```math
 (a\cdot z)^2+\sum_{i\lt j}(a_i z_j-a_j z_i)^2=\|a\|_2^2\|z\|_2^2 .
```

This identity follows by expansion. At a node with $h$ levels left, weight its extra squares by $`c^{h-1}`$. Recurse on the original $r$ products only. By induction the sum of leaf first-input squares and all weighted extra squares is exactly $`c^s\|W-U\|_F^2`$ for $D=W-U$. As $`r\ge k^2`$ by the output span, at most $`O_k((s+1)r^s)`$ scalar readings are needed, summing $`O_k(r^i k^{2(s-i-1)})`$ at depths $`0\le i\lt s`$ plus the leaves. Each first reading is a difference $d=u-v$ of integers known on the two sides, bounded individually by $`M^s`$. The other two leaf forms $f,g$ have bounds $`F=M^s\rho,G=M^s`$.

For completeness $`FGd^2+fgd`$ costs $`O_k(s+1)`$ products. Sum over signs $`\alpha,\beta=\pm1`$ the products of row weight $`(F+\alpha f)/2`$, column weight $`(G+\beta g)/2`$ and $`d^2+\alpha\beta d`$. For the last factor start with $`l=2u+\alpha\beta,r'=2v`$ and fold both scalars about zero by absolute value, then about descending powers of two down to two by distance from the center. Choose the first positive center so twice it bounds both absolute values. The decrease of $`((l-r')^2-1)/4`$ at center $b$ is

```math
 [l-b]_+[b-r']_+ + [b-l]_+[r'-b]_+ .
```

The inputs remain of opposite parities and end in $[0,2]$, so the final value is zero. These separated products also handle each extra square with $f=g=0$ and its nonnegative weight. Thus $`C=M^{2s}c^s`$ works. The total $`O_k((s+1)^2 r^s)`$ fits the strict exponent allowance. There is no premise of a grid for $T$ or $Z$.

For the numerical comparison I use the established bound $`\omega_{\mathbb Q}\lt2.38`$ only. See Le Gall, [v1, §2 and Table 1](https://arxiv.org/pdf/1401.7714v1#page=2), 30 January 2014, [ISSAC record](https://doi.org/10.1145/2608628.2627493). The field is arbitrary in §2. The finer optimizations in §6 are unnecessary. The calculation here uses a fixed exact identity over the rationals with slack in the exponent, with no practical crossover or small-coefficient claim. As a separate derivation, the seven products suffice for a weaker subcubic width in (6).

## 5. From the factors to actual sums and lifts

For the guard $G$ use the given $`O(D)`$ inequalities. The gap to $h$ is the optimal gap on $G$ represented by nonnegative dual multipliers plus the nonnegative constant $`h-h_G(w)`$. On these columns add the whole diamond loss by state indicators. Mask the guard and active groups of columns separately. Everywhere add the mixed box by its two interval slacks per entry with positive and negative price parts. This allows every tie of the box. For example $`w_t\pm\epsilon R_t(T)`$ from [Cost](cost.md) inside the ball flips every nonzero mixed box entry, keeps all diamond choices, and keeps the target face. Starting at the opposite box winner costs $`2\epsilon\|T\|_1`$ at a winning word. Changing $t$ can also move every diamond and all the terms in (5).

Every point of $R$ is a convex combination of the treated sums. For each distinct point choose **one** such combination once and take that combination of the column vectors. Affinity of the original slack in the point proves (2) regardless of other presentations. One must do this before using any row. The squared disagreement argument applies at corners only. All losing and fractional points are included, and zero slack forces every payment at that row to be zero.

Introduce nonnegative variables for these slots and equate their row readings to the affine slacks in (2). Only a basis of these affine equations is needed, even for the continuum. Every point of $R$ has a feasible vector. The resulting outer set has the exact supports on the balls, hence the full faces at the centers by testing arbitrarily small perturbations. It can be bounded by a coordinate box with $`O(D)`$ more inequalities. Alternatively append the new variables and equations to **any actual lift** of $R$. The output then remains exactly $R$, and (2) gives valid optimal multipliers on the entire lift using only the new inequalities on the tested rows. Other prices may use the original inequalities. Thus with an initial cost $b$ the total is at most $`b+O_\tau(n^\tau)`$. An initial $`O(D+pm^2)`$ lift follows by the label construction. Charging only its smaller set of tested multipliers misses the all-price lower bound even for this fixed body.

**Scale variation.** One can retain $L=1$ by also requiring $`\rho\le1/(2(m+2C))`$. This is still a full neighborhood of each center for every size. The unit version with the unshrunk balls is not asserted. The construction concerns numerical support slack. It imposes no isometry on changes of the individual products in (2).

## 6. Comparisons and verification

* The [opening spread calculation, §4](../../reports/2026-12-30-210651-spread.md) at `884173aa601f8e9d7105db725aa3c4e5aab850dc` gives $`2m^2+1`$ terms on matching optimizer entries of a partial table. Here the off-diagonal costs, inconsistent translations and arbitrary perturbations of every displayed coefficient are included at higher width. The [reviewed repair](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-repair/review.md) at `35eee18e0d32c7a92fa00fa2791ce2462f291a23` covers actual all-price payments with an additional equality on a specified list. The equality and the all-price quantifier are separate. Section 5 keeps all sums, without that equality.
* The [integer fold and seven-product completion](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/sign-cell-control/proof.md) are prior steps. [Repeated assignments](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/dense-mixtures/repeated.md) at `045ae13d5bd828b1c537374acf54b7b4b91db15c` and [translation arrays](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/translation-arrays/box.md) at `0d185a02c25f5c76fb1e4532b2e423cd972013df` handle different price families. Here the auxiliary square identity is the classical Lagrange identity. Applying it entrywise to an arbitrary fixed rational recursion and stopping on the extra readings removes the dependence on finding a special completion for each faster product. The two flag matrices and the payment for inconsistent corners are specific to this display.
* Hrubeš [Theorem 1 and §4](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf) ([journal](https://doi.org/10.1016/j.ipl.2012.02.009)) gives a logarithmic bound for integer squared distances. Bogomolov et al. [v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) ([journal](https://doi.org/10.1007/s00454-015-9682-1)) treat the consecutive parabola. The polyhedral sandwich comparison is Braun et al. [v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) ([journal](https://doi.org/10.1287/moor.2014.0694)). Hertrich and Loho [v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) ([journal](https://doi.org/10.1137/25M180130X)) use a support network valid on all prices. A product of a binary matrix with a real matrix on separated test neighborhoods does not provide that input. In particular naive continuous clipping in an attempted support circuit can leave fractional rows at weak fields. Mixing those rows into a bilinear recursion invalidates the integer premise even for outputs at strong fields.
* I searched the local program and history indexes by changing optimizers, translated sums, paired slack and Minkowski summands, used semantic and lexical search, and compared primary statements and the [parent survey](../../../../../cost-of-cancellation/PRIOR-ART.md). Offline academic searches included virtual extension complexity, integer parabola and matrix multiplication. I checked both citation directions for the preprint and journal identifiers above where available, including Le Gall. Sources included the S2AG CS v2 slice of 10 November 2026 (both endpoints in CS, citing year from 2020, abstracts from 2018), arXiv 316 with changes through 29 December, Crossref links of July 2026 and selected 30 December updates. S2AG showed 169 incoming and no outgoing for Le Gall, 17 and zero for the sandwich paper, and 12 and 45 for Hertrich and Loho. Older outgoing coverage is sparse. I did not identify a separate Hrubeš preprint ID, reconcile every edition or exhaust subsequent exponent work. No priority finding.

[Balance.lean](Balance.lean) checks Lagrange completion over a finite index set, stopping the recursion, the mixed correction identity, the inconsistent bound and the remaining site budget. All five declarations passed with Lean 4.19, warnings fatal and trust zero, axioms contained in `propext`, `Classical.choice` and `Quot.sound`. [payments.py](payments.py) uses exact integer units on two labels, two bits per bank, all 64 tests, four perturbations including the center, and all 256 diamond corners. It checks every binary label point and a fractional table with three equal pairs and one opposite pair at half marginals. Such a table cannot come from jointly binary banks, since three equalities imply the fourth. It verifies 2,228,224 entries, including 1,671,168 inconsistent choices and 1,671 zeros, and 9,216 distinct paid product inputs. It uses the seven-product instance for arithmetic, excluding the optional independent box and guard. [faces.py](faces.py) covers a mixed segment, repeated presentations and the two-priority switch separately. The general recursion, lift extension, convex combinations and asymptotic comparison are hand proofs. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-switch
python3 -B "$d/payments.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Balance.lean")
node graph/github_math.cjs "$d/neighborhoods.md"
node --test graph/test_markdown_math.cjs
```
