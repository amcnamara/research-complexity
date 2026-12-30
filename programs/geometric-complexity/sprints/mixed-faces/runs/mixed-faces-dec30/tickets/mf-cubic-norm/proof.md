# A cubic outer lift with unbounded mixed moment cost

**Negative answer to the typical bounded recovery question.** Author counterexample for [slack](../../../../../../OBLIGATIONS.md) in the [mixed-face experiment](../../../../SPRINT.md). Independent verification and priority open.

For integers $`k\to\infty`$ take

```math
        N=2^k,\qquad p=m=k^N,\qquad d=m^2 .
```

There is one real lift of an admissible outer polytope with $`b=(16+o(1))pd`$ inequalities such that for **every** choice of atom preimages, **every** test and **every** label, the jointly minimized normalized cost satisfies

```math
                         \Gamma=\Theta(\sqrt k)
                                  =\Theta(\sqrt{\ln\ln m}).             \qquad (1)
```

In particular $C=17$ suffices to refute the proposed universal statement. The large spacing of the bank lengths does not matter for this quantifier. The construction uses addresses of free-bank coordinates to share inequalities among many different fixed-bank patterns **within one label**. Each of two copies forces the product outside a different slice. Together they cover every column. We need no sharing across labels.

Use the full displayed space in the brief. At each of the one-selector atoms $`(e_j,x,y)`$ take any preimage before testing. A slot is one inequality slack. It is available if zero on all chosen winners at all labels. Write $`U_i,V_i`$ for the two projections of its nonzero support at the current label. With $`Z=(2x-1)\otimes(2y-1)`$ for independent uniform bank words, minimize

```math
 \Gamma=\frac1d\min\sum_i\|v_i\|_2\|f_i\|_{L^2},
 \qquad \sum_i v_i\mathbb E[f_i Z^\top]=I_d/4,\qquad
 \mathrm{supp}(f_i)\subseteq U_i\times V_i .                           \qquad (2)
```

Each available slot gets one signed function and one vector, freely chosen together per label and test. Even the lower bound in (1) allows use of **all** slots at that label apart from slack values constant and strictly positive there, which are necessarily unavailable. Rounding the budget up to one does not affect divergence. A minimum exists when feasible by normalizing nonzero functions to norm one and restricting the vectors to a bounded cost sublevel.

## 1. First test, concentrating ordinary blocks

The [previous block optimum](../mf-norm/endpoint.md#5-the-sign-block-control-after-both-minimizations) at `1c3a219bcde82f77c7d5a2e565f2458337efa790` does not give such an example. Even allow each label to partition the mixed entries into rectangular blocks with arbitrary side lengths $a,c$, paying for all $`2^{a+c}`$ pattern indicators on each. For one block the indicator has norm $`2^{-(a+c)/2}`$ and the vector of sign products divided by four has length $`\sqrt{ac}/4`$. Transfer the contribution of each unavailable pattern to the slot negating its fixed side. Its vector and its moment both change sign, so doubling the latter slot's vector preserves the matrix and total cost. Availability on other labels is automatic for private tables. Cauchy–Schwarz therefore gives, writing $`W_j`$ for the table count in inequalities,

```math
 \Gamma_j\le \frac1{4d}\sum_{\rm blocks}\sqrt{ac\,2^{a+c}}
          \le \frac14\sqrt{W_j/d}.
```

Thus $`\sum_j W_j\le Cpd`$ leaves at most $`Cp/(16t^2)`$ labels with cost above $t$ on any test. The same estimate applies if the designer installs extra unused slots and the original tables stay present with their forced atom values. The construction below uses different slacks.

## 2. A linear description for one block against the entire opposite bank

Let $`\mathcal U=\{0,1\}^k`$. Write $`\bar u=(1,u)`$. A label of mass $`s\ge0`$ has a table $`\lambda_u\ge0`$ of mass $s$ for one $k$-bit block. The block singles are $`\sum_u\lambda_u u`$. Let $y$ denote the $m$ scaled opposite-bank singles. The matrix $M$ has first row $y$ and the remaining $k$ rows are the proposed scaled mixed products for the block.

Index the $m$ columns by all addresses $`z\in\{0,\ldots,k-1\}^{\mathcal U}`$, in any fixed bijection. There is one digit $`z_u`$ for **each** pattern. Let $`z[u\leftarrow h]`$ mean that only digit $u$ is replaced by $h$. For each of $`c=0,1`$ separately introduce vectors $`A_z\in\mathbb R^{k+1}`$ and scalars $`T_{z,h}`$ for $`h\ne c`$. Both copies use the same $M,\lambda$. Impose

```math
 \begin{aligned}
 D_z&=(N+1)\sum_{u:z_u=c}\lambda_u ,\\[0pt]
 -D_z&\le A_{z,a}\le D_z \quad (0\le a\le k),\qquad
 -D_z\le T_{z,h}\le D_z \quad (h\ne c),\\[0pt]
 M_{:,w}&= A_w+\sum_{u:w_u\ne c}\bar u\,T_{w[u\leftarrow c],w_u}
                                  \quad\text{for every address }w .
 \end{aligned}                                                         \qquad (3)
```

Here $`D_z`$ is an expression. There are no other bounds on these variables and no separate bounds on the mixed matrix. A single scalar $`T_{z,h}`$ contributes to many columns, one for each $u$ with $`z_u=c`$.

### Deterministic block, arbitrary opposite means

Suppose the table is concentrated at $q$ with mass $s$. For $`w_q\ne c`$ we have $`A_w=0`$. Every term with $`u\ne q`$ vanishes, since replacing digit $u$ leaves digit $q$ unequal to $c$. Thus

```math
 M_{:,w}=\bar q\,T_{w[q\leftarrow c],w_q}=\bar q\, y_w .               \qquad (4)
```

The first row forces the scalar. For every $w$ at least one of the two copies applies, even when $k=2$. So the full matrix is forced.

Conversely take any $`0\le y_w\le s`$ and $`M_{:,w}=\bar q\,y_w`$. Necessarily and sufficiently, in each copy use

```math
 T_{z,h}=1_{z_q=c}\, y_{z[q\leftarrow h]},\qquad
 A_w=M_{:,w}-\sum_{u:w_u\ne c}\bar u\,T_{w[u\leftarrow c],w_u}.         \qquad (5)
```

Indeed (4) fixes every scalar with $`z_q=c`$ by choosing $`w=z[q\leftarrow h]`$, and the others have zero bound. The residual is zero if $`w_q\ne c`$. Otherwise each residual entry lies between $-Ns$ and $s$ because it subtracts at most $N$ numbers in $`[0,s]`$ from a number in the same interval. This proves feasibility, including at $s=0$. For $`s\gt0`$, every one of the two slacks of every bound at address $z$ is **strictly positive exactly when** $`z_q=c`$. This describes all preimages, irrespective of the opposite word. The first row and both signs of each bound matter.

## 3. The full lift

Use the two-piece device of [Two banks, §6](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md#6-upper-control-and-an-adverse-example) at `8e7b3be30e7f21f022d82383f89a891b633d44c5`. Here are the details to specify every slot.

* Give a guard weight $`g\ge0`$ and label weights $`s_j\ge0`$ with $`g+\sum_j s_j=1`$. In the guard put every displayed coordinate between zero and $g$. For its selector singles $`a_j`$ and pairs $a_{jl}$ require $`g-\sum_j a_j+2\sum_{j\lt l}a_{jl}\ge g`$. Bound each guard selector-bank coordinate above by the corresponding $`a_j`$. The guard contains all binary words with selector count different from one when $g=1$. Its loss is at least $g$ since all the mismatch terms are nonnegative there.
* At each label partition each bank into $`m/k`$ consecutive blocks and use nonnegative pattern masses summing to $`s_j`$ separately for every block. Take its scaled singles as the corresponding moments. Use one local $`m\times m`$ mixed matrix at each label. Apply (3) to every left block against the full right bank, then to every right block against the full left bank in transposed order, on that **same** matrix. Use separate auxiliary variables. The opposite singles in the first row come from the other bank's tables. No same-bank pair is output.
* Add the guard output to the sum over labels. Each label contributes $`s_j`$ to its selector, zero to other selectors and all selector pairs, its singles to the banks and to its own selector-bank products, zero to other selector-bank products and its local matrix to the mixed display. All output rules are equations.

The lift is bounded by (3) and the mass bounds. It contains preimages of every one-selector atom by (5) in both orientations. With the guard this gives $`K\supseteq P`$. The loss on a label is the sum of its scaled mismatch probabilities. Zero total loss therefore requires zero guard mass and deterministic prescribed blocks at each positive label. Equation (4) forces all mixed entries from the opposite singles, including when they are fractional. Draw the free bits independently with those means divided by the label mass and mix labels with their weights. This realizes the whole output as a mixture of winning atoms. The reverse inclusion follows from containment, so all required faces agree exactly.

At any one-selector atom a test making it win forces $g=0$. The selectors force its own label weight to be one and all others zero. All bank singles at that label are binary, forcing every table to the actual pattern. Thus (5) fixes **every** slack on the relevant atoms. Adding unrestricted equation variables would not change these values.

Per active block the table costs $N$ inequalities and the two copies together cost $`2\cdot 2m((k+1)+(k-1))=8km`$. There are $`2pm/k`$ blocks. Hence

```math
 b=16pm^2+2pmN/k+O((p+2m)^2)=(16+o(1))pm^2 .                         \qquad (6)
```

All digits specify fixed coefficients, with no change of lift at a test.

## 4. Most slots see little of every mixed direction

Fix a label, block and copy. Each of the $4k$ inequalities at an address $z$ has nonzero support exactly on

```math
           U_{z,c}=\{x:z_{x_{\rm block}}=c\}
```

times the whole other bank, exchanging sides if necessary. Empty support is allowed. Counting addresses uniformly, $`I_u=1_{z_u=c}`$ are independent Bernoulli variables of mean $1/k$. This randomness is only a counting device. Write $`r(u)=2u-1`$ for the block signs. Set

```math
 H_z=N^{-1}\sum_{u\in\mathcal U} I_u\,r(u)r(u)^\top,
 \qquad \mu_z=N^{-1}\sum_{u\in\mathcal U}I_u .
```

The full sign cube has second moment $`I_k`$, so $`\mathbb E_z H_z=I_k/k`$. Each of the $`k^2`$ entries has variance $`(1/k)(1-1/k)/N`$ by independence over patterns. Thus

```math
 \mathbb E_z\|H_z-I_k/k\|_F^2=(k-1)/N,\qquad
 \Pr_z\left[\|H_z-I_k/k\|_F\gt 1/(2k)\right]\le
                 \delta_k:=4k^2(k-1)/N=o(1).                           \qquad (7)
```

Call addresses outside this exception good. The diagonal of $`H_z`$ equals $`\mu_z`$. For **fixed** $z$ the unnormalized second moment on its support rectangle is, up to permutation,

```math
 S_z=\mathbb E_{x,y}[1_{U_{z,c}} ZZ^\top]
       =(H_z\oplus\mu_z I_{m-k})\otimes I_m .
```

Indeed all signs outside the block are independent of the mask. At good addresses every eigenvalue lies in $`[1/(2k),3/(2k)]`$. For every function $f$ supported on that rectangle, testing against each unit vector and applying Cauchy–Schwarz gives

```math
                      \|\mathbb E[fZ]\|_2
                   \le\sqrt{3/(2k)}\,\|f\|_{L^2}.                       \qquad (8)
```

At the label under consideration there are at most

```math
                       E_k=16d\delta_k+2mN/k=o(d)                      \qquad (9)
```

exceptional slots, counting **all** its pattern nonnegativities. All guard slacks and all slacks internal to inactive labels are zero there. The active mass inequality has constant slack one and is unavailable. Equations have no slots.

For any minimizing decomposition in (2), project orthogonally away from the span of the vectors $`v_i`$ on exceptional slots. The remaining projector $R$ has trace at least $`d-E_k`$. Multiply (2) on the left by $R$ and take traces. Only good terms can contribute, and (8) gives

```math
 \frac{d-E_k}{4}
 \le \sum_{\rm good} \langle Rv_i,\mathbb E[f_i Z]\rangle
 \le \sqrt{3/(2k)}\, d\Gamma .                                         \qquad (10)
```

This uses one vector per inequality and allows the exceptional vectors arbitrarily large norms.

For the matching upper bound use only the orientation with the prescribed bank as the block side, and only $c=0$. A slot at $z$ is available precisely if the prescribed block pattern $q$ has $`z_q\ne 0`$. These slots vanish on other labels automatically. At least $`4d(1-\delta_k-1/k)\ge d`$ slots are both good and available for large $k$. Assign a distinct such slot to each coordinate vector $`e_l`$ of the mixed space. For its mask $U$ and matrix $`S_z`$ use

```math
 f_i=1_U Z^\top S_z^{-1}e_l,\qquad v_i=e_l/4 .
```

This has $`\mathbb E[f_i Z]=e_l`$ and $`\mathbb E f_i^2=e_l^\top S_z^{-1}e_l\le 2k`$. Setting everything else to zero gives $`\Gamma\le\sqrt{2k}/4`$. Together with (10) and $`\ln\ln m=k\ln 2+\ln\ln k`$ this proves (1).

## 5. How many additional inequalities restore bounded recovery?

Retain all the old slots and allow $h$ new inequalities, arbitrary equations and additional real variables, including unused ones with unbounded fibers. Require each lifted atom to project to an old preimage with its old slacks. Fix **any** one section of the enlarged lift before testing. For fixed $`G\ge1`$, all sufficiently large $k$ and $`\tau=(16G)^{-4}/3`$, the uniform test satisfies

```math
 \Pr\!\left[\#\{j:\Gamma_j\le G\}\ge p/2\right]
                       \le \frac{8h}{e\tau pd} .                       \qquad (11)
```

For a new slot $i$ and label $j$, let $`\alpha,\beta`$ be the fractions of the respective banks in the two support projections, and put $`t_{ij}=\alpha+\beta`$. For an allowed $f$ at this label,

```math
                  \|\mathbb E[fZ]\|_2\le(3\alpha)^{1/4}\|f\|_{L^2}.
```

Indeed for a matrix $W$ of unit Frobenius norm, conditioning on the left signs $`\sigma`$ bounds the second moment of the associated bilinear form on the rectangle by $`\mathbb E[1_U\|W^\top\sigma\|_2^2]\le\sqrt{3\alpha}`$. To see this, expansion in signs gives $`\mathbb E(w^\top\sigma)^4\le 3\|w\|_2^4`$ for each column $w$. Cauchy–Schwarz between columns gives $`\mathbb E\|W^\top\sigma\|_2^4\le 3`$. Apply Cauchy–Schwarz once more against $f$.

Take $k$ large enough that $`E_k\le d/4`$ and $`\sqrt{3/(2k)}\le 1/(16G)`$. In (10) also project away from the vectors of all available new slots with $`t_{ij}\gt\tau`$. Every surviving term has moment norm at most $`1/(16G)`$ times its function norm. If $`\Gamma_j\le G`$, the remaining rank is at most $d/4$. Thus at least $d/2$ available new slots have $`t_{ij}\gt\tau`$ at this label.

For a new slot put $`T_i=\sum_j t_{ij}`$. Its probability of availability is exactly $`\prod_j(1-t_{ij}/2)\le e^{-T_i/2}`$, by the independent sides and words and the full opposite-bank ties. Its expected number of available incidences with $`t_{ij}\gt\tau`$ is at most $`T_i e^{-T_i/2}/\tau\le 2/(e\tau)`$. The event in (11) needs $`pd/4`$ such incidences. Summing expectations proves (11).

Conversely $4pd$ unused nonnegative coordinates suffice, one per label, mixed entry and binary pair. At every one-selector atom set them to the corresponding label and bit-pair indicators. Set them to zero on other atoms. This single section is feasible without changing the output. At each label and mixed entry take the indicator of mismatch on the prescribed bit and value one on the free bit. It is available, its norm is $1/2$ and its mixed moment is the corresponding basis vector times $`\pm1/4`$. Give it that signed unit vector. This achieves $`\Gamma\le1/2`$ simultaneously in the sense of (2).

Thus extra width of order $pd$ is necessary and sufficient for typical bounded recovery **with the old slots retained**. This last distinction matters even at cubic width. The same projected body admits an enlarged description of cubic order with bounded cost.


## 6. Scope and attribution

The [reviewed estimate for selection after the test](../mf-check-stability/review.md) at `4f83bc76d208561bae3ea59f1db0a410f50e2e95` remains conditional on its joint premises. Our slots have zero hits whenever available, yet even the relaxed moment bound diverges. Consequently that estimate cannot by itself force cubic width via a constant norm for **each** fixed cubic lift. The counterexample already pays cubic width. It leaves open a cubic lower bound, a theorem limited to subcubic descriptions, and selection among alternative lifts of a given body at comparable cost. We make no inference for changing the optimizing point after addition, actual nonnegative payments, signed graphs or the unconditional class problem.

* The concentration test uses [the earlier sign blocks](../mf-norm/endpoint.md) at the revision in §1. The incidence argument is related to [Paid cells, §2](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-191502-paid-cells.md) at `00e4f45e80b0b3a2ce6fb05445173586aa57780b` and [Available slots, sections 2–3](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-190002-available-slots.md) at `906ca09701e3abdc9e94008b06079043e27dddc1`. Here the old description has only cubic width and we quantify over all preimages and arbitrary signed replacements on rectangles. The derivation of (11) is included to keep the hypotheses explicit.
* A close precedent for the digit operation is Cadambe, Huang, Jafar and Li, [Optimal Repair of MDS Codes in Distributed Storage via Subspace Interference Alignment](https://arxiv.org/pdf/1106.1250v1#page=13), v1, 7 June 2011, §V.B, pp. 13–14, equation (17) and the following repair argument. Changing the distinguished digit reaches different slices while changing another digit preserves the distinguished slice. Their problem measures repair downloads. In (3) a digit is assigned to every binary pattern, its coefficient is $`\bar u`$, the mass bounds enforce a slice on **all** preimages, and the two first-row equations force the mixed display. The obstruction then uses the sign covariance across **patterns** for uniformly counted addresses. No coding theorem is assumed.
* I compared the program records and searched for mixed norms, linear queries on matrix products, optimal access, subspace alignment and functional repair using local academic and semantic search and external sources. The local index covers arXiv snapshot 316 through 29 December 2026, partial S2AG CS on 10 November 2026 and Crossref to arXiv in July 2026. Citation queries by `arxiv:1106.1250` and `doi:10.48550/arxiv.1106.1250` returned two S2AG and five Crossref citing records, with no linked references in that index. I checked the primary preprint. I have not established a separate publication identifier for it or ruled out related constructions under other terminology. Priority is open.
