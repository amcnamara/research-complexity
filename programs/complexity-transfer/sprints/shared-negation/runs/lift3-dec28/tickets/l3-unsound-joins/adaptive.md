# Splitting only the checks that carry substantial mass

**PRIOR · compare · candidate.** Start with [the arbitrary-law question](laws.md). For any fixed $`0\lt\epsilon\le1`$, at **some fixed** $`c_\epsilon\gt0`$ and every width $`1\le w\le c_\epsilon\ell`$, the price can be reduced to

```math
 O_\epsilon\left(P^{1+\epsilon}(S+P^2)\right).                    \qquad (1)
```

Here $G$ is an arbitrary monotone circuit of $S$ physical binary gates, the desired AND agrees with $G$ on **every** input in the band and each check dominates $G$ everywhere. Each check uses its own balanced cut of raw ports. Its complete crossing record in its physical cone has Shannon entropy at most $`1+o(1)`$ bits under any **one given** law in the band. The checks depend on the law. As before, designate any $d$ raw ports with $`d/\ell^2\to\infty`$. This includes all the designations of either hard law separately. The improvement uses constant-depth refinement of the profile lists. This depth can depend on $`\epsilon`$. It does not bound gate depth.

Let $`\rho=\epsilon/8`$, $`h=\lceil\rho\ell\rceil`$, $`m=\lceil2\rho\ell\rceil`$, $`K=\lceil4/\rho\rceil`$. Choose $`0\lt c_\epsilon\lt\rho/4`$ so that

```math
 K c_\epsilon\log_2(3e\rho/c_\epsilon)\lt\rho/4 .
```

Such a fixed constant exists since $`x\log(1/x)\to0`$. Use the same $A,X,Y,T$ as in [the first construction](laws.md#two-classes-of-left-inputs), in particular $`T=a+w-1`$. Set $`\theta=P^{-1-2\rho}`$ and $`\tau=P^{-1-\rho}`$.

## Remove dense balls

In the law of $`X_A`$, repeatedly choose any Hamming ball of radius $h$ containing more than $`\theta`$ **remaining** probability and delete that part of the law, without renormalizing. Its center can be any word on $A$. There are at most $`1/\theta`$ centers and every ball of radius $h$ has remaining mass at most $`\theta`$.

For each center $z$ handle every $Y$ with $`Y_A`$ at distance at most $`h+w`$ from $z$ by [block replacement](laws.md#two-classes-of-left-inputs). The same avoidance proof, using $`j\le h+w\le 2h`$, costs $`O(P^{2\rho}\ell^2)`$ balanced blocks. Thus $`O(P^{1+4\rho}\ell^2)`$ checks of size $`O(S+P)`$ and at most one bit of crossing information suffice here.

For the rest, start one tree for each $`0\le t\le |A|`$. The initial guard at its root is the OR of

* $`R=[|x_{\bar A}|\gt T-t]`$,
* $`[|x_A|\gt t]`$,
* for each center $z$, the positive threshold $`[2|x_A\cap z|\ge t-w+1+|z|-h]`$, writing words as their one-sets.

If the root guard is zero on the band then $`t-w+1\le |x_A|\le t`$. Every word of these weights within distance $h$ of a center trips its threshold. Thus the law surviving this guard is a submeasure of the remaining law. Conversely when $`t=|Y_A|`$, a tripped center threshold implies distance at most $`h+w-1`$. Any $Y$ outside the block coverage has its root guard zero for this value of $t$. This is why the construction paid for a neighborhood wider than the deleted ball.

## Refine high-mass nodes only

A node carries the disjunction of the root guard and all additional guards on its path. Its mass $M$ is the original full probability with this disjunction zero. A node with $`M\le\tau`$ is a leaf. Otherwise choose one map $f$ of $A$ to $m$ bins for this node. Give it one child for every $`q\in\{0,1\}^m`$, adding the positive guard that the sum of the counts rounded up to parities $q$ exceeds $t$, exactly as in [the profile test](laws.md#a-positive-test-for-a-parity-profile). Each $Y$ of left weight $t$ surviving the parent survives the child of its exact profile. It may survive others.

A map exists for which **all** children have mass at most $`M P^{-\rho/3}`$. To see this take two independent samples conditioned on surviving this node. Their left sides are within distance $h$ with probability at most $`\theta/M\le P^{-\rho}`$. This follows by fixing the first sample and using the final bound on every ball with the original unnormalized probabilities. For a more distant pair, by the [toggle estimate](laws.md#all-light-inputs-have-an-exact-retained-check) with $`\rho\ell`$ replacing $`\ell`$, a random map sends them to profiles within $2w$ with probability at most

```math
 P^{-\rho(1+\log_2 e)/2+2c_\epsilon\log_2(3e\rho/c_\epsilon)+o(1)}
 =o(P^{-\rho}).
```

In particular $`m\le3\rho\ell`$ eventually and the volume bound applies up to radius $2w$. Choose a map with total conditional probability of such close profiles at most $`2P^{-\rho}`$. Two samples both reaching a given child have profiles each within $`w-1`$ of its label, hence within $2w$ of each other. By independence the square of the relative child mass is at most $`2P^{-\rho}`$. Taking square roots proves the claim for sufficiently large orders. No pointwise estimate on every pair for the selected map is required.

## Count all checks, including zero-mass leaves

No path takes more than $K$ refinement steps since $`K\rho/3\ge4/3\gt 1+\rho`$. At a leaf implement the positive disjunction of its guard and $G$ by sending $R$ to the left and returning the combined guard and the masked left bits as in [the first construction](laws.md#a-positive-test-for-a-parity-profile). Its crossing entropy is at most $`1+h_2(\tau)+P\tau=1+o(1)`$. Each leaf dominates $G$. From every required $Y$ there is either an exact replacement or a path to a leaf with zero guard. In particular even a zero-mass leaf can be needed for a failure outside the law.

For a fixed input in the band there are at most $w$ compatible roots. For any map it reaches at most

```math
 B=\sum_{i=0}^{w}\binom mi
 \le P^{c_\epsilon\log_2(3e\rho/c_\epsilon)}
```

children of a reached node by the mismatch bound. Thus the **sum** of the masses at any depth, over all roots, is at most $`w B^K\le P^{\rho/2}`$ eventually. Each internal node has mass greater than $`\tau`$. This bounds the total number of internal nodes by $`K P^{1+3\rho/2}`$. Even charging all $`2^m`$ children to each of them gives $`O_\epsilon(P^{1+7\rho/2})`$ nodes including roots. All decisions of maps and refinements are hardwired before evaluating inputs.

Build the unary count of $`|x_A\cap z|`$ once on the left per center and share it across all the light-input checks. This costs $`O(P^2/\theta)`$. For each $t$ combine its center thresholds by an OR, using $`O(P/\theta)`$ gates in total. These producers are internal to $A$ in **every** light-input check. Compute the right threshold on the right. Each remaining leaf costs $`O_\epsilon(S+P^2)`$ even repeating all the other tests on its path, the masking gates and the copy of $G$. Block replacements are separately paid. Including the final AND yields (1) with no NOT. No free advice is sent across a cut during evaluation.

For $`S=O(P^{7-\sigma})`$, $`0\lt\sigma\le1`$, take $`\epsilon=\sigma/2`$. This preserves a strict exponent below eight. It therefore preserves the [full return](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#one-price-for-the-pair-and-both-closures) for both target width scales if such a supplier exists. Truncating a logarithmic interval by a fixed factor can accommodate $`c_\epsilon`$. This result limits the use of a preselected entropy test against the construction. It gives no general way to find $G$ and does not protect the eighth-power budget for an arbitrary supplier just below that degree.
