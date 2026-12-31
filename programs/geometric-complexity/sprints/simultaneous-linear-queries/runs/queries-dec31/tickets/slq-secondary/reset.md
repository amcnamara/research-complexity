# Separating the primary active count from total storage

**TRANSFER · conditional construction for every simultaneous secondary price.** Let $`N_+,N_-`$ be the printed costs of **any one fixed pair passing (1) for Boolean queries**, with [all the tests and conventions here](slices.md#the-price-test). It suffices that it pass at the canonical prices below. We use the pair once. We construct another fixed pair passing (1) for all Boolean queries, all primary ties, every retained price and either sign on any one register-retained pair. The new costs are

```math
 \begin{aligned}\space
  \text{printed per side}&\le N_\pm+O(u^{5/2}/\log u+u^2),\\[0pt]
  \text{active at any primary on both sides combined}&=O(u^2/\log u).\space
 \end{aligned}                                                   \qquad (12)
```

The second line counts rows tight throughout each entire optimizer preimage. Even if both original descriptions were almost entirely active, their rows need contribute **zero** to that line. There is no assumption on how many different negative optimizers occur or what their values are. All systems use ordinary linear inequalities and equations. There is no optimization oracle in the lift.

In particular, one may start with **any supplied pair** for $`C_{d+h}`$, $`h=1+\lceil\log_2(u+2)\rceil`$, by [the single-image construction](slices.md#a-price-family-with-an-exact-copy-count-up-to-constants) repeating the top guard bit. Or start with a physical pair for $`C_m`$. The resulting test pair fits the cubic cap whenever the input leaves the room in (12), in particular at any fixed fraction below the cap for large sizes. It need not realize $`C_m`$ on other prices. The first input is an **augmented** child. The theorem does not assume or prove a cheap way of augmenting an arbitrary supplied $`C_d`$ pair.

## Canonical prices and a bounded linear system

Write $`R_0,Q_0`$ for the input polytopes. Use the following finite list of primary prices $`w_a(\tau,z)`$.

* The origin has all completions.
* The ordinary price $`(1,0)`$ has just the exact completions.
* For a sign $`\sigma=\pm1`$ and a nonempty set of output indices $S$, take $`(|S|,\sigma\mathbf 1_S)`$. Besides the exact completions this gives discrepancy $`\delta=\sigma`$ when all corresponding $`y_j`$ are one and the register is in range.

These represent every **true** primary face. For a nonzero price, the third case applies if $`\tau=\|z\|_1`$ and all nonzero coordinates have the same sign. Otherwise use the second. Indeed equality in $`|z^\top y|\le\|z\|_1`$ for nonzero $z$ requires just that sign condition and the specified ones. We do not require the input pair to have constant faces within any such class.

Use one copy of the given lift on each side, reading $p$ in its full native display. We construct an auxiliary system on each side with these additional variables.

1. Take $`\alpha\in[0,1]^u`$ for the marker of [the common block and box construction](shared.md#selecting-an-entire-graph-inside-one-primary-face). Take nonnegative masses $`m_0,m_+,m_-,m_*`$ summing to one, and vectors $`0\le r^\sigma_j\le m_\sigma`$. Use
   $`L=m_++m_-+m_*`$, $`f=r^+-r^-`$. Thus $`-\tau L+z^\top f\le0`$. The ordinary mass alone always realizes equality.
2. Make a scalar $c$ which equals the score of $p$ at the selected canonical price when all parameters are binary and the branch is as specified below. To do this substitute
   $`\widehat\tau=m_0+\sum_j(r^+_j+r^-_j)`$, $`\widehat z=f`$, $`\widehat a=\alpha`$ in the expanded price and pair with $p$. The ordinary branch gives $`w_\alpha(1,0)`$, a signed branch with indicator set $S$ gives $`w_\alpha(|S|,\sigma\mathbf1_S)`$, and the guard gives zero. Only exact values on binary choices are needed. For example form the two scalars $`\sum_{i,j}\alpha_i\alpha_j p_{x_i x_j}`$ and $`\sum_i\alpha_i\sum_k2^k p_{x_i U_k}`$, and the vector $`\sum_i\alpha_i p_{x_i y_j}-\sum_k2^k p_{U_k y_j}`$. Use the register square explicitly, with diagonal reduction. Gate the square discrepancy score by $`m_0`$ and the individual $`r^\sigma_j`$ and the vector terms by those same signed-branch entries. Every multiplication by a parameter $`s\in[0,1]`$ of a bounded scalar $x$ uses $`|y|\le C s`$, $`|y-x|\le C(1-s)`$ for output $y$ and a bound $`|x|\le C`$. This forces the product at the endpoints, is feasible for every $s$ by taking $y=sx$, and inductively bounds all intermediates. It takes $`O(u^2+ur+r^2)`$ rows. No products of unconstrained lift variables are used.
3. Define the reward
   $`\rho=(u+2)(m_++m_-)-\sum_j(r^+_j+r^-_j)+(u+3)m_*`$.
   With positive constants to be chosen, make
   $`D_*=D_0+M_1\rho+M_2 c`$.
   Give every retained entry $T$ and every register product proposal $Z$ an **independent** additive interval of radius $`D_*`$ around the corresponding entry of $p$. Choose $`D_0`$ last among these three constants to keep the radius strictly positive everywhere.

The system projected to these bounded data before adding intervals is a polytope by polyhedral projection, even when the input lift has unbounded fibers. It is independent of the primary price and the constants in the radius. All binary choices permit every original point $p$.

Now use $`T,Z,L,f,\alpha`$ as the inputs of [the marker and interval readout](shared.md#a-box-with-an-aggregate-constraint). In particular the **actual** coordinates are $T$ on retained entries and $`Y_{kb}`$ from (7) with the prescribed marker on the low register-input products. The low register single absorbs the block scalar, $L$ and the marker sum. Choose all block tolerances, widths and marker magnitude after bounding the expanded $T,Z$, common across sides. This order matters. The extra price on a single product can always use either full endpoint in (7), regardless of the chosen entries in the new intervals. The other register products absorb the discrepancy.

## Two exact preferences at the secondary price

At any nonzero primary the marker fixes $`\alpha=a`$ and residual zero. The primary values on both sides are $`\tau M|a|`$ for marker magnitude $M$. At the origin all choices remain. Within a nonzero primary face these are precisely the following possibilities.

* $`m_*=0`$ and the ordinary branch is always available.
* A signed branch can have positive mass only at the same-sign boundary described above. The sign is then prescribed. Its $`r^\sigma_j`$ must equal the branch mass for every nonzero $`z_j`$. Entries at zeros can range from zero to that mass.

Indeed each signed branch incurs nonpositive residual separately and the guard loses strictly. This characterizes the zero set, since the score gates have feasible witnesses at all parameters.

Let $`w_*`$ be the corresponding canonical price. Maximizing $`\rho`$ on these choices picks the canonical data uniquely for nonzero primary. At the same-sign boundary the signed mass one with exactly the nonzero support has reward $`u+2-|S|\ge2`$. Reducing that mass or adding any extra indicator strictly worsens it. Otherwise only the ordinary branch remains. At zero primary the guard has strictly largest reward. There $`c=0`$ even with fractional $`\alpha`$ since every final gating parameter is zero. No other data of $p$ are restricted by this choice.

Fix a secondary price with norm $`\nu=\|v\|_1+|t|\gt0`$. Optimizing the independent intervals and (7) adds $`\nu D_*+|t|H2^{-k}`$ to the original secondary score of $p$, plus the marker contribution. At nonzero primary the latter is fixed. At zero primary it can be maximized separately on the guard since every $p$ and every binary address are available there. On all other choices it is bounded above by that same maximum, independent of the size of $M$. Thus it suffices to control, after normalization by $`\nu`$,

```math
           M_1\rho+M_2 c+\langle y,p\rangle                      \qquad (13)
```

where $y$ is the normalized native secondary price before the added intervals. The constant terms dropped here are common.

One choice of $`M_2`$, then $`M_1`$, implements the displayed order of preferences, first $`\rho`$, then $c$, then the original score. Indeed the bounded projected systems before adding intervals have only finitely many primary restrictions above, including the unrestricted origin. Each is polyhedral and bounded. On the face of best $`\rho`$ take the smallest positive loss in $c$ among its vertices across both sides and all restrictions, ignoring empty lists of losses. Choose $`M_2`$ to make any such loss exceed twice a uniform bound for $`|\langle y,p\rangle|`$ for $`\|y\|_1=1`$. Next use the smallest positive vertex loss in $`\rho`$ and a bound for $`|M_2 c+\langle y,p\rangle|`$ to choose $`M_1`$ in the same way. An absent loss needs no preference. A maximizing face is the convex hull of maximizing vertices. Thus **fractional choices arbitrarily close to a binary address do not require a positive distance assumption**. This also handles ties in the last score. At zero primary the omitted marker upper bound is attained on optimal guard data, so the earlier comparison is valid without a circular choice of constants.

At the best $`\rho`$, the whole input polytope is still available for $p$ and $`c=\langle w_*,p\rangle`$. The next best values agree between sides since $`h_{R_0}(w_*)=h_{Q_0}(w_*)`$. Thus the two radius contributions cancel. What remains after subtraction is exactly the original difference on the **full** canonical optimizer faces at the given unnormalized secondary price. This equals the required true support by hypothesis and equality of the true faces. No relationship between the two sets of winners was assumed. For zero secondary price the result is immediate. Equality of supports on each full price subspace gives the corresponding Minkowski identity and subsequent ties there as well.

## Rows and scope

Apply [the common outer intersection](stars.md#keeping-the-unused-branches-off-the-active-list) to the two systems just obtained. All hypotheses hold. The residual satisfies $`0\le L\le1`$, $`|f_j|\le L`$ even on fractional parameters. The same finite boxes can enclose all bounded $T,Z$. The ordinary branch, any input point, the prescribed address and strict intervals always provide a primary witness slack off the stated block, residual and address rows in the outer system. At the origin take any such witness. The intersection uses one copy of the auxiliary system and two of the common outer system on each side. It adds the same polytope to both sides so changes neither tested difference. This proves (12). It preserves the input costs separately, including a possibly very expensive negative side.

At secondary prices the full printed bound always applies. More finely, for nonzero secondary price replace each $`N_\pm`$ there by the active count of its original optimizer preimage at $`w_*`$ followed by the same secondary price. All such original optimizers remain available in (13), and using the midpoint witness at mixing parameter zero as in [the outer construction](stars.md#keeping-the-unused-branches-off-the-active-list) preserves any slack in their rows. There is no promise these secondary counts are small.

This proves a limitation on inferring a **primary** cost merely by enforcing all the Boolean secondary identities. Even on the entire simultaneous test, optimizing over a virtual pair can place the substantial computation inside the primary face. In particular if there are passing pairs of total cost $`o(u^3)`$ on any unbounded sequence, there are passing pairs within the same cubic cap on that sequence with $`O(u^2/\log u)`$ active rows at *every* primary. The construction preserves neither the unused prices of a physical pair nor a chosen signed graph. It does not establish existence of subcubic passing pairs.
