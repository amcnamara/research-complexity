# Removing an unknown core at quadratic overhead

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author proof on the [direct display](../../../../MODEL.md) at `59e4ddeeeb447349ca89422588d5c36cc0111000`.

**The unknown core costs at most a constant factor and an additive $`O(D)`$.** Even in the presence of ties, vanishing pair weights and arbitrary projected fibers, the counting-order question reduces exactly to one on the edges of a complete graph. The size of this graph changes by a constant factor. The edge problem still requires a body with a charged lift and fixed nonnegative columns.

## Statement

Put $`D=n(n+1)/2`$, $`r=\lfloor n/12\rfloor\ge3`$ and $`k=3r`$. Let $`U(n)`$ be the minimum of lift cost plus joint width in the direct display, restricted to the union over all $`(r-3)`$-sets $C$ of all distributions on $`C\cup e`$ for triples $e$ outside $C$. One body and one dictionary must work across the union.

Write $`P(m)`$ for the analogous minimum with rows the edge frequencies $`w_{ij}=\Pr(i,j\in e)`$ of **any** law on triples of $m$ labels. Take ordinary edge vectors as the space of the added polytope $R$, reading $`w\cdot z`$ at its points $z$. The target columns are all binary colorings $x$ of the labels with loss

```math
 M_w(x)=\Pr(x\text{ is constant on }e)
       =1-\tfrac12\sum_{i\lt j}w_{ij}|x_i-x_j| .                     \qquad (1)
```

Charge one nonnegative dictionary on $`M_w(x)+h_R(w)-w\cdot z`$ at all vertex columns. This is exactly the indicated set of direct test words, with the same negative support convention. In both prices count inequalities of real lifts, with free equations and no precision or fiber bound. Then

```math
             P(2r+3)\ \le\ U(n)\ \le\ O\big(P(k+3)+k^2\big).          \qquad (2)
```

Thus $`U(n)=O(D\log D)`$ for all large sizes if and only if $`P(m)=O(m^2\log m)`$. Restricting to fewer labels cannot raise $P$, by projecting the body and fixing column preimages. The same equivalence holds at quadratic cost. Neither estimate on $P$ is assumed.

### Checks before reduction

For any direct mask, with $j$ hits on the word labels and modes $s,t$, substitution gives
$`f(j)=t(1-s)+(s-t)j+\binom j2=g(s+1-t+j)`$, where $`g(l)=(l-1)(l-2)/2`$. This is nonnegative for integer counts. The zero word wins on all mixtures. Fixing a preimage of each sum of a word and negative vertex and using supporting dual multipliers proves $`B(n)\le V(C_n)`$ also with unbounded fibers, since the optimum is finite and attained and equation slacks vanish. No lower bound is imported in this direction. The [specified padded prices](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices) at one fixed order give the same space of quadratic mask readings. Quadratic dependence gives containment and differences of second-part words from a common winner give the reverse span by singles and doubletons. A linear section preserves readings, and fixed interpolation preserves columns. Going back adds at most one factor for the first-part loss. This compares only that order.

For a fixed core, keep mode $`(0,1)`$ and turn its bits off. The loss is (1) because a nonconstant coloring cuts two edges. Every price reading is a pair reading on the remaining labels, since the total edge mass is three and each singleton probability is half its incident sum. Project the added body to these coefficients. Every image vertex has a preimage and fixed interpolation supplies all columns. This proves the left inequality, including the use of distinct prices in $P$. The uniform even and odd selections from three disjoint pairs have the same singleton probabilities $`1/2`$, within-pair weights zero and cross weights $`1/4`$. Consequently the two supports give exactly the same prices, winning faces and losses at **every** fixed column.

## 1. Compress only the omissions

Let $`p_i,p_{ij}`$ be direct singleton and pair probabilities, with $`p_{ii}=p_i`$. We use lists of scalar maxima of linear combinations of these readings, one and earlier maxima. Minima and positive parts cost at most two alternatives for a binary comparison. Put $`c=r-3`$. Sort the probabilities in decreasing order $`M_1,\ldots,M_k`$ by insertion, using $`O(k^2)`$ alternatives, and put $`M_0=1`$.

For each $`d=0,1,2,3`$ allow a branch with

```math
 b_i=\min(1,16(p_i-M_{c+d+1})_+).
```

Some gap $`M_{c+d}-M_{c+d+1}`$ is at least $`1/16`$, since the outside frequencies sum to three, $`M_c=1`$ and $`M_{c+4}\le3/4`$. On that branch $b$ is exactly the indicator of a set $H$ of size $`c+d`$ containing the whole core. In $H$ at most $d$ labels ever go missing. The omission weights $`q_i=\min(b_i,1-p_i)`$ therefore have at most $d$ positive entries.

We will place the omissions in $d$ numbered positions, allowing a position to have zero mass. Here is a simpler version of the [clipping argument](../om-dense-pools/pools.md#combining-repeated-copies-without-a-factor-of-k) at `ab75eb34960cfc6992f7499042085ec3e2478f01`. With $m$ positions left put $`L=\max_i q_i`$. For every $`j=0,\ldots,m-1`$ include a branch

```math
 l_i=\min(L,(m q_i-jL)_+),\qquad
 A_{ai}=\min(q_i,l_i,L-\max_{h\lt i}l_h),\qquad q'_i=q_i-A_{ai}.    \qquad (3)
```

Use zero for the empty maximum, and continue from $q'$ at the next position. Here $a$ is the current position. If $`L\gt0`$, one open bin $`(jL/m,(j+1)L/m)`$ contains no weight, since one weight is $L$ and at most $`m-1`$ others are positive. On that branch every $`l_i`$ is zero or $L$ and at least one is $L$. So (3) takes exactly the first surviving weight. Zero lists stay zero. At least one of the $`\sum_{d=0}^3 d!=10`$ complete branches is correct, even at ties. All ten are built before any mixture.
On a correct branch let $`i_a`$ be the label taken at position $a$, or zero for an empty position. Put $`v_0=0`$ for all words. Make a triple of the light labels present outside $H$ together with each position $a$ whose label is **present**, counting an empty position as always present. The size is exactly three since the remaining $c$ labels of $H$ are certain. Use $k$ light coordinates and three additional coordinates, leaving those beyond $d$ empty. Denote light indicators by $`Y_j`$ and the indicators of **absence** at positions by $`Z_a`$. All required pair readings for this new law have the promised form. Indeed

```math
 \begin{aligned}
 \mathbb E Y_iY_j &=\min(1-b_i,1-b_j,p_{ij}),\\[0pt]
 \mathbb E Z_a &=\sum_i A_{ai},\\[0pt]
 \mathbb E Z_a Y_j &=\sum_i\min(A_{ai},1-b_j,p_j-p_{ij}),\\[0pt]
 \mathbb E Z_a Z_l &=\sum_{i,j}\min(A_{ai},A_{lj},1-p_i-p_j+p_{ij}).
 \end{aligned}                                                        \qquad (4)
```

In each sum only the selected labels can contribute. The value being clipped is a joint event dominated by the corresponding marginal masses. Complement $Z$ for the active position bits. The total cost of these expressions over ten branches is $`O(k^2)`$. Denote the resulting edge vectors by $`w^\sigma`$ even for incorrect branches, where they need not be laws.

## 2. One physical body for all branches

Take an arbitrary edge body $R$ and its dictionary for $`P(k+3)`$ with respective costs $A,B$. Include an independent copy $`z_\sigma\in R`$ with its lift for each branch. To see how to use the nonlinear readings (4), write the preceding scalar maxima in order as

```math
 F_j=\max_h \left(u_\lambda(q_{jh})+\sum_{i\lt j}c_{jhi}F_i\right).
```

All linear terms have this form by the direct readings $`-e_t,e_{tv_i},-e_{v_iv_j}`$ for one, singletons and distinct pairs. Append separate terminal maxima on each branch. Use alternatives $`1-b_i,b_i`$ for each label, and a maximum with alternatives $`0,A_{a1},\ldots,A_{ak}`$ for each position. No terminal feeds any later expression.

By linearity in the projected variables write

```math
 \sum_\sigma w^\sigma\cdot z_\sigma
   =u_\lambda(q_*(z))+\sum_i c_i(z)F_i
```

with linear maps $`q_*,c_i`$ and zero terminal coefficients. In the [triangular equations](../om-descent/profiles.md#3-one-lifted-body-pays-for-all-the-tests) at `82679b11ed95c501163d89990f42e3d558935f40` use terminal totals $`B_i=U_i=K=k+8`$. Else work backwards with

```math
 S_i=\max_{z\in R^{10}} |c_i(z)|+\sum_{j\gt i}U_j\max_h|c_{jhi}|,\qquad
 B_i=1+S_i,\qquad U_i=1+2S_i .
```

These are finite constants since $R$ is a polytope. In addition to the ten lifts impose

```math
 x_{ih}\ge0,\qquad
 \sum_h x_{ih}=B_i+c_i(z)+\sum_{j\gt i,h}c_{jhi}x_{jh},\qquad
 q=q_*(z)+\sum_{i,h}x_{ih}q_{ih}.                                     \qquad (5)
```

Each total lies in $`[1,U_i]`$ by backward induction and can be split arbitrarily given the later masses. This gives a nonempty polytope image $Q$. For $`D_{jh}=F_j-u_\lambda(q_{jh})-\sum_{i\lt j}c_{jhi}F_i`$, telescoping gives

```math
 \sum_i B_iF_i+\sum_\sigma h_R(w^\sigma)-u_\lambda(q)
   =\sum_{j,h}x_{jh}D_{jh}
     +\sum_\sigma \left(h_R(w^\sigma)-w^\sigma\cdot z_\sigma\right). \qquad (6)
```

All terms on the right are nonnegative. Maximize on each copy separately and place every total on a maximizing alternative, backwards. This attains zero, so (6) gives the actual loss at every point. Only the bounded image coordinates of each copy enter (5). The fibers of its original lift may be unbounded.

For each projected vertex fix any preimage. The $x$ coordinates supply the first factors of (6). Each copy's deficit uses $A$ factors by duality, including on incorrect branches. At each terminal interpret $`x_{ih}/K`$ as the fractions of the indicated choices, and fix a convex expression for each $`z_\sigma`$ in the vertices of $R$. Take their product to average the column formulas below. These fractions are fixed before the row. This averages (6) exactly since the terms being replaced are linear in the individual fractions. No rounded tuple is required to be a preimage in (5).
## 3. Wrong predictions, including repeated labels

Use one correct branch for the row. Let the terminal choices of a column on it be bits $`y_i`$ and indices $`j_a\in\{0,\ldots,k\}`$. They may repeat, disagree with all the $`y_i`$ or refer to light labels. The true and predicted numbers of hits are

```math
 J=\sum_i b_i v_i+\sum_i Y_i v_i-\sum_a Z_a v_{i_a},\qquad
 \widehat J=\sum_i y_i v_i+\sum_i Y_i v_i-\sum_a Z_a v_{j_a}.
```

For the predicted loss put $`l=s+1-t+\sum_i y_i v_i-\sum_a v_{j_a}`$. If $N$ counts hits on the transformed triple with light bits $`v_i`$ and position bits $`v_{j_a}`$, then
$`f(\widehat J)=g(N+l)`$. If $`l\lt0`$ complement the whole coloring and use $`g(N+l)=g(3-N-l)`$. Thus the shift can be taken nonnegative. At shift zero pay the predicted expectation **together with** the corresponding copy's deficit by its $B$ given factors. At shift $`l\ge1`$ pay that deficit separately and use

```math
 g(N+l)=g(l)+(l-1)N+\binom N2 .
```

These are $`O(k^2)`$ nonnegative terms using mass, singleton and pair frequencies. The shift, complementation, coloring and choice of the two cases here are all column data for this branch. Include the indicated factor lists on every branch, turning off the unused target lists by row coefficients. The ordinary deficit columns for a chosen copy are switched off at shift zero only on its selected list, so a separate ordinary list pays the deficit unconditionally on unused branches.

It remains to pay the difference $`\mathbb E(f(J)-f(\widehat J))`$. Use a disjoint index set $I$ of $k$ labels and $d$ positions. For $`u\in I`$ write $`X_u`$ for the constant one at a label and $`Z_a`$ at a position. Write $`a_u,\widehat a_u`$ for the corresponding signed coefficients in $`J,\widehat J`$, namely $`b_i v_i,y_i v_i`$ or $`-v_{i_a},-v_{j_a}`$. Let $`e_u`$ indicate any mismatch of terminal choices from the true bit or index. At an empty position choose true index zero. With $`p_u^*=\mathbb E X_u`$, the terminal expense in (6) for this list is $`K\sum_u p_u^*e_u`$, even when a position is empty.

Put $`\phi(z)=(s-t)z+z(z-1)/2`$, $`p_{uw}^*=\mathbb E X_u X_w`$ and $`p_{ui}'=\mathbb E X_u Y_i`$. Expand the quadratic and pay the following nonnegative terms.

```math
 \begin{aligned}
 &\sum_u p_u^*\big(2e_u+\phi(a_u)-\phi(\widehat a_u)\big),\\[0pt]
 &\sum_{u\lt w}p_{uw}^*\big(e_u+e_w+a_u a_w-\widehat a_u\widehat a_w\big),\\[0pt]
 &\sum_{u,i}p_{ui}'\big(e_u+v_i(a_u-\widehat a_u)\big),\\[0pt]
 &\sum_u e_u\left((K-2)p_u^*-\sum_{w\ne u}p_{uw}^*-\sum_i p_{ui}'\right).
 \end{aligned}                                                        \qquad (7)
```

Indeed each coefficient changes by at most its mismatch and is always zero or of one fixed sign, of magnitude at most one. This bounds the single change of $`\phi`$ by $`2e_u`$ and the product change by $`e_u+e_w`$. In the last line use $`p_{uw}^*\le p_u^*`$, $`|I|\le k+3`$ and $`\sum_i Y_i\le3`$. The four lines give **exactly** the expected difference plus the full terminal expense. Replace the corresponding terminal terms of (6) by this payment. All other terminal and nonterminal terms are kept.

To separate the brackets into row and column factors, stock two versions per label and $`k+1`$ per position according to the true bit or index. Activate only the true version in each row with the displayed probability or last-line coefficient. For products take both versions jointly. There are $`2k+d(k+1)`$ single versions, so even the full second and third lines cost only $`O(k^2)`$. This is the incidence correction of [pools, equation (8)](../om-dense-pools/pools.md#5-paying-the-whole-table) applied to the omissions. Multiple predicted assignments of the same label cause no extra charge.

Finally average these columns with the fixed fractions of section 2. The resulting joint entries equal the actual losses for every word and vertex, including ties. The inequalities cost $`10A+O(k^2)`$ and joint width costs $`O(A+B+k^2)`$. This proves (2) without any restriction on signed changes of factors. Using a point for $R$ and all $`\binom{k+3}3`$ monochromatic tests gives an unconditional cubic upper bound on the **entire** union.

The unresolved issue in (2) is a near-quadratic pair for (1). The same edge probabilities determine all its entries. That observation does not by itself give a nonnegative factorization of the claimed size. There is no extra exceptional mask here and no inference to the full mixture simplex.
