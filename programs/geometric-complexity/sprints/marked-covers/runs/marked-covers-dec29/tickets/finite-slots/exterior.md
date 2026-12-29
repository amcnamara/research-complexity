# The common drilled exterior can require the larger period

For a change of $60s$ half-twists the [common upper coordinates](upper.md) already identify first homology modulo $r$ if $`r\mid30s`$. Suppose instead that we require equality of the two quotients **induced by inclusion from the covered drilled exterior**, with the crossing circle at the slot. Then the exact universal condition is $`r\mid15s`$. This is also the condition for [entrywise equality](period.md), though these are different requirements on a given diagram.

## Sufficient condition

Use the [drilled model](../cover-products/application.md#a-common-link-exterior-including-the-surgery-core) and [lifted cycle argument](../ring-period/upper.md#the-meridian-calculation-on-a-cycle) at `9b8e796d04fff4a70aee806d6f8d74b2f134db36`. Drill the original knot $K$ and its slot circle $U$. On $U$ let $`\alpha=\mu_U,\ \beta=\lambda_U`$ be its meridian and zero-framed longitude. On $K$ take $`\alpha=\mu_K+15\lambda_K,\ \beta=\lambda_K`$. The same top tuple gives the common cover of the link exterior. Let $`d=\pm30s`$ be the signed change of circle slope and $`B=d\,\mathrm{lk}(K,U)^2`$. The new slopes expressed on this exterior are

```math
\alpha+d\beta\quad\text{on }U,\qquad
(1+15B)\alpha-225B\beta\quad\text{on }K.
```

In particular the preferred longitude shear is included. The old slope acts trivially. Over a sheet cycle of $\beta$ of length $j$ the lattice basis is the lift $a$ of $\alpha$ and the lift $b$ of $j\beta$. The new slopes lift once, with the coefficient of $b$ divided by $j$. Indeed $j$ divides the original coefficient of $\beta$, so the primitive downstairs vector already lies in this lattice.

Assume $`r\mid d/2`$. At $K$ we have $`j=1,2`$ and the two lifted slopes agree modulo $r$. At $U$ this holds too unless $j=3,5$. In those cases the cycle is unique of its length. The two signed meridians $x,y$ piercing the crossing disk invert the product on permutations, so both preserve the sheet set of that cycle. Lifting $(xy)^j$ around it adds the two sums of signed meridian lifts on that set. Conjugating paths cancel in each sum. Each meridional cycle of length $i$ contributes a signed lift of $`\mu_K^i`$, equal after the old knot relations to $-15$ times the corresponding signed lift of $`\lambda_K^i`$ because both powers lift closed. Hence $b$ is a multiple of $15$ in that quotient. The difference $`(d/j)b`$ vanishes modulo $r$. This proves equality of the slope submodules in the common exterior, hence equality of the two quotients. The single-cycle calculation uses no regularity.

## The missing binary factor is necessary

By [abstract necessity](period.md), it remains only to rule out the case $`r\mid30s`$ but $`r\nmid15s`$. Then $`r=2^e u`$ with $u$ odd and $e\ge1$, and $`v_2(d/2)=e-1`$. Take the negative prefix in [the witness family](period.md#a-fixed-tuple-and-two-signs), choosing $k$ with

```math
122299k-2968\equiv0\pmod{2^e}.
```

Use the covered crossing circle just before the variable letter. Its linking with $K$ is zero here. Its permutation $42513$ has two length-two cycles. On the lift beginning at sheet one the old longitude traversed twice has edge row, in the old contracted coordinates,

```math
z=(-2,4,-1,0,2,2,-6,6,7,-6,1).
```

Indeed the disk reads the two incoming geometric labels in order up to direction and basing. Their product squared starting on the indicated cycle gives this row. Inverting the loop only changes its sign, and conjugating only reindexes the starts. The entering word is independent of $k$.

Write $`A=A_-(k)`$ for the retained square matrix. Let $v$ be the third column of $`\mathrm{adj}(A)`$ divided by two. This is integral because all the order-ten minors are even. Then $`Av=(\det A/2)e_3`$, with $e_3$ the third standard basis vector. Our choice of $k$ makes the right side zero modulo $`2^e`$. All the omitted rows are integral combinations of the retained ones, so $v$ gives an old filled class in degree one. Moreover

```math
2zv=\det(A\text{ with row three replaced by }z)\equiv2\pmod4.
```

The last congruence is a four-residue test on the affine matrix. Both the row and the test are verified by `circle_row` and `detects` in [SlotTest.lean](SlotTest.lean).

Thus the restriction of this class kills $a$ on that lifted torus but takes the new slope $`a+(d/2)b`$ to the nonzero residue $`2^{e-1}`$ modulo $`2^e`$. Extend the coefficient choice by zero on the odd component via the Chinese remainder theorem. This class on the common exterior extends across the old filling and fails to extend across the new one. The example separates the two quotient identifications at every even coefficient modulus, even though the top-coordinate quotient survives.
