# Both tests inside the original direct table

Use [the real section](../cc-parabola-section/transfer.md#the-local-price) at `61f5a64c04869fa19a8d228bf81601e7e651d110` together with [padding and the triple identification](../cc-parabola-defect/heights.md#exact-price) at `11092bb5714a9af66cdc59d9941c3f18783b3b80`. We use its lower transfer on the combined cost of a witness, and give an upper refit on **the full direct price**, with its own incoming witness. In both directions keep the original all-zero word for the common star. A compulsory zero requires its entry to be positive at some winning vertex.

Write $`R=\lfloor n/12\rfloor`$. Take large $`m=3r+2`$ with $`2m\le R`$, keeping $`m=\Theta(n)`$ for the rate. Use the first $`6m`$ labels, always putting the same $`R-2m`$ additional labels into the masks of the section. Here $Y$ is a direct reading, $W$ an ordinary triple reading. At mass one these genuine direct prices have their old-label part of the form
```math
              Y_{\rm old}=Z+\eta T(U_W),\qquad 0\le\eta\le\eta_0 .
```
Use the section's fixed small radius, shrinking it by a constant if needed to box the finitely many triple generators. At the center all transversals in mode $`01`$ have zero loss and all other cuts in that mode on the old labels have strictly positive loss. On the transversals the new loss is $`\eta U_W(x)`$. Padding bits are off for these words. Old pair readings determine the new ones affinely, since they give the mass and old singletons. In particular the padded price is affine in $W$ at any fixed $`\eta`$. The pair readings and original direct score slots are interchangeable by linear maps on the genuine domain, with every pair functional represented by the negatives of the label-pair slots.

## Lower transfer

Start with **any** direct witness. Take the face maximizing at the padded center and choose a single sufficiently small positive $`\eta`$ so all winners on the embedded triple hull lie in this face. This uses the finite vertex set and compactness of the copy. Restrict the lift by an equation. In the adjoint image for the variable part of the embedding, keep a fixed original face vertex above each image vertex, by exposing the latter. All retained deficits and interpolation drops in the direct table equal $`\eta`$ times their triple values. Restrict to the transversal words and the star at those vertices and divide the payments by $`\eta`$. The result is a triple witness costing no more than the original one. Distinct losses, strict signs and a negative contrast on a retained column transfer back directly with the same factor $`\eta`$ on payment amounts. A chord giving an increase between two compulsory zeros in this copy has exactly that property for the original entries.

For example assume a direct witness has no word-varying compulsory increases and satisfies [the comparison condition](returns.md#an-alternative-with-a-quantitative-cost) on the direct domain with $M$ polynomial signs of degree at most $D$ on the observed readings. Pull back the signs at the fixed $`\eta`$. No active star paying a negative word difference can have an entry paid at a second point with the same signs. Otherwise the condition would force a direct chord, even if its endpoints were outside the copy. Thus
```math
            b\ge k\ge\tfrac85\binom u3
         \quad\text{if}\quad 2s^D u\le m,\quad M\lt u^{s-1},
                        \quad s\ge2,\quad u\ge3,                    \qquad (1)
```
where $k$ counts entries varying with the word in the restriction. For polynomial $M$ and constant $D$ this is cubic, and for $`D=O(\log\log m)`$ it gives the requested rate up to logarithms. With the condition and $`k=o(u^3)`$, (3) of [the same proof](returns.md#a-common-target-with-many-ordinary-words) forces a single original increase bearing contrasts against exponentially many different positive word losses. The chord is then in the full domain. Without the condition only the contrasts and the first compulsory zero follow from that argument. These statements apply to the exact continuous price. They require tests on observations, with no claim of preserving their degree when given only as functions of an unspecified representing law.

## Upper refit with unrestricted endpoints

Let $`a,b`$ be the costs of **any** incoming witness on all direct mixtures. Target the section above with $W$ in any of [the signed construction's families](bits.md#a-sufficient-condition-on-the-target-family), in particular [the spans](spans.md#statement) including positive sums of doubled tests. Target every indicated scale, and all nonnegative multiples and zero. In (1) of that span bound the same costs work for a whole direct refit after adding just
```math
             1+2\binom m2+6m+\binom{6m}2                              \qquad (2)
```
to the width. At every target, any entry paid positively with compulsory zeros at every endpoint of some positive mixture is constant over **all direct words at every vertex**. Endpoints can be arbitrary direct mixtures, and may vary with the entry. This includes the case of a positive common drop at any scale.

Indeed let $J$ extract the pair coefficients of the transversal losses in sign variables, multiplied by four. This is linear on direct readings by the hit formula. On the section $`JY=\eta W`$, since
```math
                U_W(x)=\tfrac14\left(M_W+\sum_{i\lt j}W_{ij}x_i x_j\right),
                     \qquad x_i\in\{-1,1\}.
```
Use **all** the bit score segments on these linear readings in the direct ambient space, including where $`JY`$ is no longer an ordinary triple law. Take their Minkowski sum with the original body. At any price outside the target pay with the original list and the ordinary sign indicators paying each bit deficit, exactly as in [the bit proof](bits.md#the-products). On target prices use the old list's star duplicate for the original deficit. For the transversals in mode $`01`$ with padding off, use the full bit construction on $`JY`$. On every other word use its star columns at the same vertex. This pays the bit deficits exactly at all columns. All its word-dependent products having any positive star value are the wrong-bit corrections. Compulsory zeros for one such paid entry still require the same linear sign at **every** endpoint, contradicting the strict margin at the target. This uses no information about the endpoints' membership in the section.

There remain the word losses away from the tested transversals. Use the following additional products, all zero at the common star and switched off outside the targets. Bits outside the old and padding labels never hit a mask on the section.

1. Let $j$ be the number of old hits and $d$ the number of padding hits plus the first mode bit and one minus the second mode bit. If $`d\ge1`$, the loss on an atom is
```math
              \tfrac12(d-1)(d-2)+(d-1)j+\binom j2 .
```
All coefficients are nonnegative. Use the mass, $`6m`$ old singletons and their pair probabilities. At the common star $`d=1`$ and $`j=0`$, so all column values can be zero there.
2. If $`d=0`$ and the old cut is nontransversal, at mass one its loss has the form $`c_x+L_x(JY)`$ with $`c_x\gt0`$ by strictness at $Z$. Shrink $`\eta_0`$ once so that $`c_x\ge\eta_0\sum_e |L_{xe}|`$ for every such cut, where $e$ indexes pairs of triple labels. This is possible independently of the incoming witness. Since $`0\le W_e\le1`$, take the mass and the $`2\binom m2`$ products with payments $`\eta_0\pm(JY)_e`$ at unit mass. Use $`|L_{xe}|`$ on the appropriate sign and the nonnegative remainder on the mass. Continue homogeneously.

This proves (2). No direct word has been removed from the payment. At $`\eta=0`$ use zero triple payments, and at zero direct mass take every payment zero. On overlaps choose the target prescription with any one valid decomposition before any columns are inspected. Every incoming support-only addition is permitted with its own costs.

### Several target families

The same rule also combines arbitrary full-table refits with costs $`a_j,b_j`$ controlling respective sets of targets in the **same** domain. Use the Minkowski sum of their bodies and one decomposition per vertex, fixed over words. Keep each list and an extra copy with only star columns repeated over all words. At each target choose one applicable list to pay its whole table there and pay every other component only through its duplicate. Elsewhere use any component as the first. This pays each deficit once and the word losses once. An entry of a used list forced by a winning star at an endpoint is forced in its own body there, since every component of an optimal sum is optimal. The claimed property therefore holds on the union, at costs at most $`\sum_j a_j,2\sum_j b_j`$. This is a union rule. The positive sums in [the span result](spans.md) require the stronger argument there.

The comparison imposes nothing on the [registered signed promise](../../../../MODEL.md#the-registered-test), including every encoding, cancellation, representation of zero, strict forbidden signs, boundary equality and the free gap. It fixes no reflected shift and makes no grid conversion. All size claims count real inequalities and products with equations free, including for lifts with unbounded fibers. No uniform precision or generation bound is claimed. The geometric extensions here are hand arguments, with the padding identity checked in [Spans.lean](Spans.lean) and [spans.py](spans.py).
