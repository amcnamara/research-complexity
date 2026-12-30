# Numerical cost of subdividing a continuous contact

Use [the contact setup](contact.md). This result concerns arbitrary subdivisions in the **positive** lift. It uses no size, winning-vertex or diameter bound on the addition. All logs and entropies are in nats. It depends on the author estimate [equations (21)–(24) of the contrast argument](../dense-mixtures/contrast.md) at `663628d156324a360a8616f0441af114a80999f9`.

## What one patch can certify

Fix a parent contact $F$ and let $J_F$ count its distinct projected patches. A patch $f$ can serve every tested price in $N_T(f)$, including boundary ties. These closed cones cover $F$, by approaching any price from a generic region. Use nonnegative dual multipliers $\alpha(w)$ for the lift, chosen once at each tested price. Whenever $w\in N_T(f)$, they vanish outside $I_f$ by optimality on the entire preimage. For the common table they can be the given row functions.

Call $B$ the domain of homogeneous box and scale inequalities in $U$, with slack vector $\beta(w)$ of length $2pq+1$. Then

```math
 N_T(f)=\{w\in U:\pi^*w=\sum_{\ell\in I_f}\alpha_\ell a_\ell,\space
                      \alpha\ge0\},\qquad N_T(f)\cap B\subseteq K .   \qquad (26)
```

The first equality is the optimality condition at a relative interior point of the whole lifted face. For the inclusion, take a price exposing exactly $f$ and a second price in the intersection. Up to the second endpoint the segment exposes exactly $f$, by convex combination of the optimality comparisons. At a first exit from $K$ some cut about to become negative is zero. Its direction lies in $f$ by the closed wall argument, so that cut vanishes at the second price too, impossible. This includes immediate exit from a boundary price. With containment of the actual sum and exact supports one can even drop $B$ **for the validity of each cut**. One winner at the exposing price is the common empty-payload word plus a winning translation. Comparison at every price of $N_T(f)$ with every other word at that same translation suffices.

By polyhedral duality on the homogeneous system on the right of (26) intersected with $B$, for **each** comparison $L$ there is a fixed nonnegative vector $G_f(L)$ with

```math
 L(w)=G_f(L)^\top(\alpha(w),\beta(w))
       \qquad(w\in N_T(f)\cap K).                                    \qquad (27)
```

Indeed use the nonnegative coordinates of the system and its equalities, eliminating the latter when evaluating. Extend multiplier coefficients by zero off $I_f$. Write $r=b+2pq+1$, or $r=b$ dropping all box entries in the containment case. One common row vector of length $r$ works for every patch using that price. Equation (27) is a necessary consequence of a lift. These are test certificates derived from it. They do not allow the columns in a proposed numerical table to change from row to row.

There is flexibility in this test. One may label each price by **any** group $\Gamma$ admitting (27) with one common nonnegative dictionary $G_\Gamma$ for the comparisons used below. This can merge many artificial subdivisions. For example one can take the union of their tight row sets if the resulting system in (26) still implies the comparisons in the domain. With the table itself another option is a common winning translation within the group and its given fixed columns. Singleton groups are allowed. The lower bound will charge how much the group or its patterns reveal. Choosing a patch label always suffices.

## A fractional family inside each parent

Suppose $F$ leaves the same mixed block available at $t_0$ selectors. In the block take $p_0\ge2$ ordinary left labels, $q_0\ge2$ ordinary right labels, an extra left label $x$ and two extra right labels $y,z$. Use the whole block, writing $R$ for the ordinary right set and $M=p_0+q_0+3$. Assume the weights at ordinary pairs contain a common interval $v[1-\delta,1+\delta]$ in their respective boxes, $v\gt0$ and $0\lt\delta\lt1$. Fix other weights in the interior and draw all $p_0q_0$ signs independently and uniformly, setting the ordinary weights to $`v(1+\delta\sigma_{aj})`$. Other internal payments outside the indicated blocks can be any feasible choices. Keep all prescribed crossings.

Independently of the signs, choose $A_i$ independently for the indicated selectors. With probability $1/2$ take a symbol $\star$. Otherwise take a uniform subset of the ordinary left labels, allowing the empty subset. For a subset $S$ and $j\in R$ use the comparison $`L_{i,S,j}`$ at the union of all preceding blocks with

```math
                  S\cup\{y\}\cup(R\setminus\{j\}).
```

* At $A_i\ne\star$ refine into $`A_i\cup\{y\}`$, then all the ordinary right singletons in fixed order, then the remaining left labels including $x$ together with $z$. Pay later blocks on crossings and allow arbitrary strictly fractional payments inside the two end blocks. Then $`L_{i,A_i,j}=0`$ for **all** $j$. There are no edges among the right singletons.
* At $\star$ use strictly fractional payments **on every internal edge**. Prefer the left endpoint, except on edges meeting $z$ where the right is preferred. Give the other endpoint an arbitrary positive amount below both half its least possible weight and $v(1-\delta)/(2M^2)$, chosen independently of the signs. For each $S,j$ the preferred assignment has crossing loss only on the edges from $S$ to $j$. Indeed $x$ is outside, $y$ is inside and $z$ is outside. Thus
```math
 \frac{L_{i,S,j}}{vp_0}
  =\frac1{p_0}\left(\sum_{a\in S}(1+\delta\sigma_{aj})+c_{i,S,j}\right)
  \in[0,2],\qquad |c_{i,S,j}|\le(1-\delta)/2 .                        \qquad (28)
```
Here the offset is constant in the signs for fixed $A$. The loss is nonnegative by actual payments. This gives open choices at interior selectors and simultaneous lower-dimensional contacts at the others. In particular every assignment can use genuinely fractional edges. All samples can be fixed before seeing the lift.

## The information bound

Choose any deterministic admissible label $\Gamma$ at every sample, with any dictionaries as in (27). For row $\ell$ set

```math
 B_\ell(i,S)={\bf1}\{\exists j:\ G_\Gamma(L_{i,S,j})_\ell\gt0\},\qquad
 K_0=\ln(4096rp_0/\delta).
```

Thus $B_\ell$ is the **whole** support array for that row as a function of the chosen label. Write $\mathcal H$ for entropy and $\mathcal I$ for mutual information. At least one of the following holds, with an absolute constant $c\gt0$.

```math
 \begin{aligned}
 \mathcal H(\Gamma\mid A)&\ge 10^{-3}p_0q_0,\\[0pt]
 \sum_{\ell=1}^r\big(1+\mathcal I(A;B_\ell\mid\sigma)\big)
      &\ge c\,\delta^2t_0p_0q_0/K_0^3 .
 \end{aligned}                                                       \qquad (29)
```

In the second line the weights are already disclosed. Irrelevant subdivisions depending only on the weights supply no selector information. The first line leaves genuine fragmentation in the weights as an escape. Neither alternative counts winner multiplicities on ties.

**Proof.** Fix $A$ and partition its signs by the label. The cell at a sampled pair has surprise $-\log\Pr[\Gamma\mid A]$, meaning minus the log of its conditional probability. Its expectation is $\mathcal H(\Gamma\mid A)$. If the first line fails, the probability of a cell of size below $`2^{0.99p_0q_0}`$ is at most $`10^{-3}/(0.01\ln2)\lt1/4`$. Thus the expected number of $\star$ selectors times the indicator of a large cell is at least $t_0/4$.

Within any large cell call a row active if it is positive **somewhere** on that cell. For each $\star$ selector the per-cell estimate (22) of [the contrast proof](../dense-mixtures/contrast.md) gives
```math
 \sum_{\ell\ \mathrm{active}}\Pr_S[B_\ell(i,S)=1]
           \ge c_1\delta^2p_0q_0/K_0^3,                              \qquad (30)
```
where the subset is uniform. To specify the transfer precisely, the probability on the cell is uniform. Divide (27) by $vp_0$, and normalize active row functions to have maximum one there. All rescaled coefficients are at most two by (28) and nonnegativity. The only change from (21) of that proof is the constant offset. It vanishes on taking expectations against each conditional sign innovation $`\sigma_{aj}-\mathbb E[\sigma_{aj}\mid\text{earlier signs}]`$. The bound of two on the sum of coefficients weighted by the means of their row functions also survives (28). Hence the triangular correlation matrix, norm bound (23), representation (24) and subset estimate there apply unchanged. This uses the same real dictionary throughout a cell. It imposes no size bound on its entries before normalization.

Put $u(B)=\sum_i\Pr_S[B(i,S)=1]$. Replace $B_\ell$ by the zero array when $\ell$ is inactive on the cell, leaving it otherwise unchanged. Call the result $B'_\ell$. Then whenever $A_i\ne\star$ the bit $B'_\ell(i,A_i)$ vanishes, since all the corresponding losses are zero on the cell. For a fixed array $B$, the prior probability of these required zeros under $A$ is at most
```math
       \prod_i (1-\Pr_S[B(i,S)=1]/2)\le e^{-u(B)/2}.
```
This prior is unchanged on conditioning on the signs alone. Conditional on the signs and $B'_\ell=B$, the distribution of $A$ is supported on that event. Its relative entropy from the prior is at least $u(B)/2$, by conditioning the prior on the event and using nonnegativity of the remaining relative entropy. Average and use that the replacement costs at most one bit to obtain
```math
 \tfrac12\mathbb E u(B'_\ell)
 \le\mathcal I(A;B'_\ell\mid\sigma)
 \le\mathcal I(A;B_\ell\mid\sigma)+\ln2 .
```
Sum over physical rows and use (30) on the large cells. This proves (29). No independence of the selected labels, support arrays or choices of multipliers is used.

## Consequences

Conditioning on $\sigma$ gives $\mathcal I(A;B_\ell\mid\sigma)\le\mathcal H(\Gamma\mid\sigma)$. In particular use patch labels. Since $r\ge p_0q_0$ in this setting, (29) gives
```math
 r(1+\log J_F)\ \ge\ c'\delta^2t_0p_0q_0/K_0^3                     \qquad (31)
```
for balanced sizes, where in the first alternative $p_0q_0\ge t_0$ suffices. The bound on $r$ also follows from the pair test, or from the rank of the projection since the cut forms span all weight coordinates. A polynomial number of patches over even one such parent forces $\Omega(n^3/\log^4 n)$ at fixed contrast. At $b=O(D\log D)$ each such parent must have $\exp(\Omega(\delta^2 n/\log^4 n))$ patches whenever $\delta$ is inverse polynomial and $\delta^2 n/\log^4 n$ diverges. The conclusion for a polynomial patch count gives a strict gain over counting when $\delta^2 n/\log^5 n$ diverges.

There is also a direct statement about **different physical rows** in the second alternative at fixed contrast and counting size. In the proof the total expected load is $\Omega(n^3/\log^3 n)$ and each row has load at most $t_0$. Discard rows below half the required average. There remain $\Omega(n^2/\log^3 n)$ distinct rows each satisfying $\mathcal I(A;B_\ell\mid\sigma)=\Omega(n/\log^4 n)$. This applies with $r=b$ to actual sums and to the common table. For bare wall bending the auxiliary box rows are included in $r$. Their contribution cannot simply be omitted from that version.

A large number of patches can be irrelevant. For instance the sum of segments with evaluations $`\pm(X_{aj}-v\lambda)`$ has $O(pq)$ lift cost and distinguishes the full sign cube. Adding it can introduce this distinction in the fan while leaving an old valid grouped certificate available by ignoring the extra rows. Thus patch count alone is a necessary condition in (31). [A finer weight test](levels.md) raises the fragmentation threshold and gives information bounds on individual slices.
