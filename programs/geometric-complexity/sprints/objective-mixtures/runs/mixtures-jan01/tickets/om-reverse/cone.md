# Even every nonzero mixture face can miss a strictly larger body

**REVERSE · structural audit of [transfer](../../../../../../OBLIGATIONS.md).** Fix any nonempty polytope $Q$ and let $`R=C_n+Q`$. A point outside $R$ can have exactly the same loss as a genuine losing column at **every** mixture. Complete knowledge of the tested nonzero exposed faces fails to exclude it. This refutes the inference about a supplied body. The implication between minimum costs under unrestricted redesign remains open.

## What the table guarantees

Use [MODEL](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1` throughout. Write $`K=\mathrm{cone}\{u_A\}`$. The coefficient on $`y_t`$ is always $`-1`$ before scaling, so each nonzero member is a positive multiple of a mixture. With $`j=\lvert A\cap V\rvert`$ the four losses at a moment word are

```math
-u_A(p(x))=t(1-s)+(s-t)j+\binom j2=g(s+1-t+j),\qquad g(a)=(a-1)(a-2)/2 .
```

For $`(s,t)=(0,1)`$ the loss is $`g(j)`$. For equal bits it is $`\binom j2`$ and for $`(1,0)`$ it is $`j+\binom j2`$. Thus the zero-word factors plus at most $`k+\binom k2`$ singleton and pair membership factors handle all columns outside the special slice, with the membership factors switched off on that slice.

All losses are nonnegative and the zero word is tight. Thus $`h_{C_n}=0`$ everywhere on $K$. At a mixture, a winning target word must win for every mask of positive mass. The negative optimizer may change. The pairs of zero deficit are precisely the pairs of winning words and winning negative vertices, regardless of coincidences. Their sums have convex hull $`R^{u_\lambda}=C_n^{u_\lambda}+Q^{u_\lambda}`$. Every other column retains its actual loss. Convex combinations with fixed weights in a negative column give the claims for nonvertices too.

For any real lift of $R$ with $b$ inequalities choose one feasible preimage per sum for **all** rows together. Finite attained support gives a supporting identity by linear programming duality, with nonnegative inequality multipliers, vanishing equation residuals and no additive slack at an optimum. Evaluating it on the chosen preimages gives (1) with width at most $b$. A bounded image suffices even with lines or rays in the fibers. Paying also for the same $Q$ and then minimizing proves $`B(n)\le V(C_n)`$. No lower bound on $B$ follows from a lower bound on $V$.

For the fixed column dictionary $F$, the average pure slack exceeds the mixed slack by $`\Delta_\lambda`$ in every column by cancellation of linear evaluations. The zero word and any negative winner attain the minimum average. At positive $`\Delta_\lambda`$, the difference between the average and mixed row coefficients divided by $`\Delta_\lambda`$ therefore satisfies (3), and subtraction gives the converse. At zero use the average itself. This permits any signed kernel correction consistent with nonnegative final coefficients. No width, cell count, choice of section or continuity assumption enters.

## Two points with identical readings to old columns

Write $`e_i`$ for a single-coordinate unit vector. Both displayed points have **all** pair entries zero.

| Extra target point | Genuine word with identical readings | Target loss at every normalized mixture |
|---|---|---|
| $`z_0=e_s+e_{v_1}`$ | Zero | $0$ |
| $`z_1=e_s+e_t`$ | Only $t$ set | $1$ |

In each case the singles $`i,j`$ set to one violate $`y_i+y_j-y_{ij}\le 1`$, valid at every moment word. For either point $z$,

```math
 R_z=\mathrm{conv}(R\cup(z+Q))\supsetneq R .
```

Indeed, containment of $`z+Q`$ in $R$ would imply $`z\in C_n`$ by cancelling $`h_Q`$ in the separating inequality. At each vertex $q$ of $Q$, the loss on the extra sum is exactly the loss in the table above plus $`T_\lambda(q)`$. Duplicate the column of $F$ for the indicated genuine word at the same $q$. Every factorization extends at **zero additional width**, with the original row vectors, including their corrections and all boundary ties. Restriction gives equality of the two table ranks. This duplicates readings only. The visible points are different.

* For $`z_0`$, supports agree, yet for every nonzero $`u\in K`$ the face gains an extra optimizer. Otherwise $`z_0+Q^u\subseteq C_n^u+Q^u`$ would imply $`z_0\in C_n^u`$ by the same cancellation.
* For $`z_1`$, every added point loses strictly for every nonzero $`u\in K`$. The entire exposed face agrees, even when $`Q^u`$ has positive dimension. At zero the support and every slack vanish. Requiring equality of the *whole face at zero* already requires the desired equality of bodies.

There is also a test on the negative side. Replacing $Q$ by $`Q+[0,e_s]`$ costs at most two extra inequalities. Every new vertex is a sum of an old vertex and an endpoint. Their deficits are duplicates since $`u(e_s)=0`$ on $K$. Every old deficit is also represented by convex interpolation. Keeping the original $R$ would preserve tested support but miss some required sums, as the largest $s$ coordinate of the required body increases by one. A common factorization tested only by numerical losses cannot certify containment in a proposed image.

For the positive examples, one extra point $`z+q`$ outside $R$ suffices to disprove equality. If $R$ has a lift of size $b$, the hull with this point costs at most $`b+2`$. Use a scale $`0\le\theta\le1`$ on the old system, multiplying its constant terms (including those in the equations and output) by $`\theta`$, and give the extra point weight $`1-\theta`$. At zero scale any recession direction has zero visible linear image by boundedness. For the whole $`z+Q`$ use its lift at complementary scale, at cost at most $`b+\mathrm{xc}(Q)+2`$ for the positive image. Charge the negative side separately. These costs of false positives are relative to a supplied lift. They yield no cheap exact pair.

## Limits of the source comparisons

All checkout references here are pinned to the revision above.

* The [two-part face](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests) has second loss twice the normalized one. With the specified [padded extensions](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices) and **one** order array, mask dependence of ambient readings is at most quadratic. A common exposing penalty leaves this true. Differences on the second part from a fixed zero-loss word realize the direct readings because the active singleton and doubleton words span their moment coordinates. The direct $`t,tv_i,v_i v_j`$ readings span the constant, singleton and pair functions restricted to the mask slice, even if dependent. Thus the two reading images coincide. A linear lift of a basis of the common image maps either negative body to the other layout without increasing lift size. This preserves deficits at all mixtures. Retain a preimage of each image vertex. The second part duplicates all direct columns, and for the first part the zero word pays the deficit and one extra coordinate pays the fixed normalized loss. Hence $`B\le\widetilde B\le B+1`$ in this scope. Neither a particular body nor a simultaneous set of order arrays is preserved.
* [Convolution review A–C](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check/review.md) uses equality at every real parameter for the same presentation. Its two-inequality cap comparison concerns full images. Inside incidences alone already fail there. Here the new losing columns remain undetectable even with all mixture contacts and their losses.
* [CONTROL](../../../../../../CONTROL.md#the-exact-implication) requires one pair with exact images. Real inequality counts alone give no uniform encoding or bit guarantee. No class or shared maximum claim enters this audit. For context, [Braun, Fiorini, Pokutta and Steurer, Theorem 1](https://arxiv.org/pdf/1204.0957#page=7) relates pair slack to an intermediate polyhedron for finite presentations. The inner endpoint need not be that intermediate polyhedron. The examples here are direct and use the entire simplex.

**Checks.** [Exact arithmetic](mixture.py) covers all active words and pure masks for $`r=1,2,3`$ (175,968 entries), both duplicates and the segment tie at equal weights. Other bits have zero price. Run `python3 -B mixture.py` in this directory. The continuum, lift and fixed-order arguments are by hand. No independent review or priority claim.
