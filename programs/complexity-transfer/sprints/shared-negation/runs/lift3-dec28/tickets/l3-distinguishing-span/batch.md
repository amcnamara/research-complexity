# Can a batch of partial answers replace the changing prefix data?

**PRODUCT · circuit · candidate obstruction.** Yes for some workloads, but a common way of batching the [positive prefix algorithm](../l3-joined-weights/packing.md) at `adc74c64a55af2b82e0eced3c945867b1d66b938` encounters an exponential loss in the surplus. We test reusable updates which are algebraic identities for all named right sides. The test separates a scalar which is unambiguous across the partial solutions from one which says something new. It covers arbitrary linear combinations across names, including high-rank mixtures from fast multiplication.

Use the [prefix law and notation](shells.md#a-prefix-law). Here $s$ is the actual high prefix count near $`N/2`$, $`k=g-1`$, $`w=s-k`$, and $D$ consists of the $w$ projected rows in the prefix. Condition on $`D_T`$ having row rank $w$, losing only $`O(2^{-k/2})`$ probability by [the rank estimate](shells.md#the-estimate). Use any fixed $`b\ge1`$ simultaneous right sides assembled as a variable matrix $R$ of shape $`w\times b`$. The partial solutions are all $X$ supported on the rows in $T$ with $`DX=R`$. Choose any fixed bank of $h$ linear measurements with coefficient matrices $`W_i`$ of shape $`N\times b`$. Even exponentially complicated selection of the bank after seeing $D$ and the laws is allowed, before seeing $`T,R`$. A determined measurement has value $`\langle L_{i,T},R\rangle`$. Write $`L_{i,*}`$ for its public prediction from (9).

Call its correction $`\langle L_{i,T}-L_{i,*},R\rangle`$ if determined, zero otherwise. Regard the prefix pattern and every determinacy flag as known for the following **lower bounds**. No implementation is given these for free in an upper bound. In particular all circuitry to make the two polarities from genuine available data would have to be charged. Write

```math
             Z(T)=\sum_{i\ \mathrm{determined}}\mathrm{rank}(L_{i,T}-L_{i,*}),
       \qquad \mathbb E Z(T)\le C h\,2^{-c k}.                       \qquad (12)
```

This is [the simultaneous estimate (9)](shells.md#the-estimate), with an absolute constant adjustment for the conditioning. Independent $`T,T'`$ on this same law satisfy $`|T\cap T'|\le .35N`$ except with probability $`2^{-\Omega(N)}`$. Use ordinary uniform subsets, the exponential total variation estimate, then condition on the two ranks. We use this one pair of prefixes for all channels at once.

## Updating a whole matrix of solutions

Fix any prediction $`F(R)`$, possibly nonlinear and arbitrarily expensive. On a prefix $T$ allow **any** adjustment to $`F(R)`$ determined by $T$ and the vector of corrections alone. Thus the produced matrix is $`F(R)+G_T(\text{corrections})`$ over the binary field. All choices of $`G_T`$ are free in the bound. All $h$ responses can be used jointly. The requirement tested is recovery of even **one** solution matrix. Take $R$ uniform independently for testing this identity. If the success probability is $p$, then

```math
            p\le O\left(\frac{h\,2^{-c k}}{bN}\right)+2^{-\Omega(N)} .   \qquad (13)
```

Indeed remove $T$ for which $`Z(T)\gt .04 bN`$, at the first cost in (13) by Markov. For any two remaining prefixes with the displayed intersection bound, suppose both outputs are valid for the same $R$. The difference of the outputs has at most $`2^{.08 bN}`$ possibilities, since each correction that is ever nonzero contributes at least one unit of rank. This is true even for arbitrary nonlinear adjustments. Fix one such difference. Relative to any one right side realizing that difference with both solutions valid, every other such right side differs by an image of a matrix supported on $`T\cap T'`$. Subtract the two solution pairs to see this. Thus there are at most $`2^{.35 bN}`$ possibilities for that right side. Since $`w\ge .49N`$, the probability of simultaneous success on these remaining prefixes is exponentially small. For common uniform $R$, drawing $`T,T'`$ independently makes this probability at least the square of the retained success probability by Cauchy-Schwarz. This proves (13).

The result still holds with an additional $`.01 bN`$ bits of arbitrary right-side information in each adjustment. The exponent $`.08`$ merely increases to $`.10`$. In particular, paying for $`O(bN)`$ selected scalar updates, even globally coordinated, cannot preserve constant success as $g$ grows. If $`b=\Theta(N)`$ and one attempts this with fresh banks separately at linearly many middle prefixes, the needed sum of the bank lengths is $`\Omega(N^3 2^{c k})`$. This last sum charges distinct banks separately. Shared producers would need a separate argument. The half-prefix proof works unchanged when the prefix length is within $`.001M`$ of $M$ on the **shorter** side, taking $N$ to be that length. For these nested prefixes ordinary-column independence follows from the same independent half. The margins in the hypergeometric, entropy and rank estimates allow that perturbation, and one may impose their typical properties by polynomial union bounds.

## One batch of many row evaluations

A separate bound charges physical scalar products even at **one** prefix, without summing over prefixes. Consider applying an $`a\times N`$ matrix $A$ to the solution matrix, on those row forms that give a unique answer. That is, every row of $A$ must kill $`K_T=\ker D\cap\mathbb F_2^T`$. Require $`AX`$ for all such $A$ and all $R$. This is a symbolic batch update. A fixed numerical $A$ can be easier.

Allow an arbitrary common term $`F(A,R)`$ independent of $T$, and a sum of $h$ terms

```math
  U_{i,T}\, f_{i,T}(A)\ \langle L_{i,T}-L_{i,*},R\rangle                 \qquad (14)
```

at determined measurements. The output coefficient matrix $`U_{i,T}`$ and the linear form $`f_{i,T}`$ can be chosen arbitrarily for each $T$. Zeroing a term is allowed. Count one physical product for each slot with its fixed $`W_i`$, regardless of fan-out. A product of two binary values used in many outputs incurs just one slot, with all uses collected in $`U_{i,T}`$. Allowing different choices of $`f_{i,T}`$ even with the same $`W_i`$ costs separate slots when both are multiplied. This permits a single bank with mask-dependent selection, and requires no fixed inner partition or direction of elimination.

If correct as a batch identity for a fraction $p$ of prefixes, then

```math
              p\le O\left(\frac{h\,2^{-c k}}{abN}\right)+2^{-\Omega(N)}.
                                                                     \qquad (15)
```

For the proof remove prefixes with $`Z(T)\gt .04 abN`$ as before. If the remaining correct set has larger than exponentially small probability, take two such prefixes with $`|T\cap T'|\le .35N`$. Choose arbitrary right inverses $`C_T,C_{T'}`$ of $D$ supported there. Let $Q$ be a matrix with kernel $`K_T+K_{T'}`$ and independent rows. Restrict $A$ to $`A_0 Q`$ with arbitrary $`A_0`$. Subtract the two batch identities. The common term cancels. The difference required is

```math
        A_0 E R,\qquad E=Q(C_T-C_{T'}),\qquad
        \mathrm{rank}(E)\ge w-|T\cap T'| .
```

Indeed if $`E y=0`$, the two preimages of $y$ can be shifted by their respective supported kernel vectors to agree. Their common value is supported on the intersection, proving the rank claim.

Flatten the coefficients of this bilinear map into an ordinary matrix. The coefficient of $`(A_0)_{uv} R_{hl}`$ in output $`(i,j)`$ is $`[u=i][l=j]E_{vh}`$. Use rows $`(u,v,l)`$ and columns $`(i,h,j)`$. There are $`ab`$ disjoint blocks $E$, so rank at least $`.14 abN`$. Each term (14) has rank at most $`\mathrm{rank}(L_{i,T}-L_{i,*})`$ in this flattening. Indeed a rank-one factor of the latter splits between $l$ and $h$, and the other factors use just $`(u,v)`$ and $`(i,j)`$. Thus both lists together have rank at most $`.08 abN`$, a contradiction. This proves (15).

For $`a,b=\Theta(N)`$ constant success requires $`\Omega(N^3 2^{c k})`$ scalar products in this model. At $`g=\Theta(\sqrt\ell)`$ this exceeds cubic by $`2^{\Omega(\sqrt\ell)}`$, and at $`g=\Theta(\ell)`$ by a fixed polynomial factor. Every slower divergence still incurs an unbounded factor. Gates for forming the measurements, mask-dependent choices, shared input producers and output combinations can only add to this slot price in implementations with these physical products. This gives a restriction on batching, independent of whether the sender of a particular table is cheap.

### An explicit alternative for arbitrary bilinear use of determined values

Suppose the products instead use the **uncentered** measured values. On every determinate slot split $`L_{i,T}`$ into $`L_{i,T}-L_{i,*}`$ and $`L_{i,*}`$. Keep the same $`U_{i,T},f_{i,T}`$ and activation in both pieces. Include in the second piece any other bilinear term depending on $T$ and the already known $R$. On any two correct prefixes remaining in the proof of (15), the **difference between these second pieces** must have flattened rank at least $`.06 abN`$ after restriction to the common $`A_0Q`$. In particular, (15) still holds if their difference always has rank at most $`.05abN`$. With cubic slots and constant success, the large difference is needed on almost every pair conditional on success. The excluded class therefore includes recombination of the predictions with a common expensive baseline and some changing corrections from those predictions. Arbitrary reprocessing of $R$ as a function of the mask could encode the solution by itself. No lower bound on such reprocessing follows just from counting changed measurements.

## Scope against a full supplier

The estimates concern algebraic reuse of many simultaneously possible partial answers. The proof permits all relationships between the measured scalars, with no independence assumption about changes, but the chosen bank of coefficient matrices must precede the actual prefix. It applies also to measurements of solutions with auxiliary coordinates when they must be determined on the full fiber. Restrict to auxiliary value zero for the argument, which can realize every $R$ here. A determined measurement still has exactly the indicated real-column restriction and value.

In contrast, [the actual label tables](../l3-joined-weights/supplier.md#a-positive-table-with-two-distinct-guarantees) can have several labels within a fiber. They preserve alternatives and only use injectivity **within** each label of a good map. Moreover, at a high mask and low anchor they may return strict subfamilies including no solutions. And the numerical row data and final mark can be fixed at design time. Thus (13) and (15) explain why one tempting fast replacement for the real producers fails. They leave open acceleration retaining partial answers across labels. Similarly [the affine projection sum](../l3-nullity-guards/labels.md#affine-addition-by-linear-projections) at `e2488cde874f5f95b55186d63201a9a51e646cd2` propagates **sets** of possible values of each linear form. It need not retain a scalar only when it is already determined. The earlier [common-base obstruction](dispersion.md) applies directly to binary outputs of the indicated kinds without requiring a symbolic right-side identity.

Most importantly, constant correctness of these rich prefix updates is stronger than the requested mean advantage $`1/(M g^{1/3})`$ for one fixed marked answer. The factor $`2^{-c k}`$ alone would not contradict that advantage. Passing to such a weak answer and simultaneously pricing its positive input computation is an additional step.
