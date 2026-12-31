# Moving covariances, masks and the limit of the rank obstruction

[Equation (2)](covariance.md) uses a fixed covariance. In [the older fixed point (17)–(19)](../slq-rigidity/hierarchy.md#simultaneous-choice-of-metrics) the maps change as the diagonal ridge vanishes. They can have arbitrarily large norm. This note treats the full moving metric on the forced scalar subsystem, a comparison on the repeated example, and the different effect of SPAN's graph. No moving metric is assumed to have a positive limiting least eigenvalue.

## A transfer by restriction of functions

Let $L$ be a linear map from label directions into a Euclidean space. For example, for query probabilities $`\pi_a`$ and maps $`U_a`$ on those directions, use

```math
                  Lh=\left((\sqrt{\pi_a} U_a h)_a,\sqrt\rho\,h\right).
```

Thus $`L^\top L=M+\rho I`$ for $`M=\mathbb E U_a^\top U_a`$. By polar decomposition, for $`D=\sum_i h_i h_i^\top`$ the spectrum of $`L D L^\top`$ on $`\mathrm{im}(L)`$ is exactly that of $`(M+\rho I)^{1/2}D(M+\rho I)^{1/2}`$ on its ambient covariance image. This holds for $`\rho=0`$ too. In the latter case remove only the exact common nulls.

Let $P$ on $`\mathrm{im}(L)`$ have norm at most $C$ and let $V$ be a $k$-dimensional space of restricted functions. Suppose every unit vector $v$ in $V$ has a preimage under $P$ of norm at most $A$. Then a floor $b$ for $`L D L^\top`$ off $r$ modes on $`\mathrm{im}(L)`$ implies

```math
          \sum_i\|\Pi_V P Lh_i\|^2 \ge b(k/A^2-r C^2).               \qquad (16)
```

Indeed $`\|P^\top v\|\ge1/A`$ by testing the preimage. Sum over an orthonormal basis of $V$ and subtract the projected contributions of at most $r$ orthonormal bad eigenvectors, each at most $`C^2`$. This prices the exceptional directions even if the ridge dominates them.

## The actual normalized scalar decoder

Use [the first forced example](forced.md), any shortest policy and its fixed good-event law, denoted by $`\mu`$. Let $`b_a`$ be the entire vector of coefficients at the special standard test, **including** all bin sums. Its unit normalization $`q_a=b_a/\|b_a\|`$ is a basis for the corresponding one-dimensional decoder space. Consider

```math
 Z_a=w_a q_a q_a^\top,\qquad
 0\le w_a\le1,\qquad \mathbb E_\mu(1-w_a)\le\beta,\qquad
 M=\mathbb E_\mu Z_a .                                              \qquad (17)
```

Here $`\beta`$ is a sufficiently small absolute constant. A metric $`G\succeq I`$ from (18) of the old hierarchy has precisely this form on the scalar decoder, with $`w_a=1/(q_a^\top Gq_a)`$. The weights need not be of that form and may depend on the ridge and all the lists.

Use $`U_a h=\sqrt{w_a}q_a^\top h`$ and $`p_i=\Pr_\mu[U_a h_i\ne0]`$. For **all** sufficiently small $`\rho\ge0`$ at each size, uniformly in (17), a floor of $`1/2`$ off at most $`c u^3`$ modes in (16) implies

```math
       \sum_i\psi(p_i) h_i^\top M h_i=\Omega_\nu(u^{3-\nu}\log u).     \qquad (18)
```

This charges just the real responses, with no ridge on the left. In particular it applies if activations are overcounted. It is a statement for an actual subsystem. In the whole scheme one can give up this single output. A global trace bound with loss of order $u$ need not imply (17) on it.

### Proof

Keep only $`w_a\ge1/2`$ and discard rows $y$ with less than half of the original conditional mass of $`\mathcal A_y`$ still present, as in [the law argument](forced.md#which-law-and-which-alternative-decoders). At most $`\delta n`$ rows need removal by choosing $`\beta`$ small. Indeed before this weight test at least three quarters of each such event survives, and the weight test deletes at most $`2\beta`$ probability under $`\mu`$. Denote the final event by $Q$. Its $`\mu`$ mass is bounded below by a constant.

All special components are bounded in magnitude by $`2K`$ for large enough odd denominator. There are $`O_\nu(N)`$ nonzero components. Thus $`\|b_a\|\le C_\nu K\sqrt N`$. On $Q$ restrict the function part of $Lh$, unweight it and multiply by $`\|b_a\|/(K\sqrt N)`$. Drop the ridge component. With the conditional probability norm this defines a linear map $P$ of bounded norm and gives

```math
                         P Lh= b_a^\top h/(K\sqrt N).
```

Each restricted activation has probability at most a constant times $`p_i`$, and its squared norm is bounded by a constant times $`h_i^\top M h_i`$, **even when the latter is zero**. For any fixed $`C\ge1`$, $`\psi(\min(1,Cp))\le C\psi(p)`$. Hence this new frame costs at most a constant multiple of the left side of (18).

In the [price proof](forced.md#why-actual-directions-are-expensive) one may take the expensive space $V$ inside the following smaller main span. Use $c$ supported on labels with **all three** incident rows retained, and satisfying $`Hc=0`$ on all rows. These restrictions lose at most $`d\delta n+n`$ dimensions of the $m$ main coefficients. The same orthogonality conditions as there lose at most $`n+4\delta n+O_\nu(u^\nu)`$ more, leaving $`k=\Omega(u^3)`$. Scaling all functions by a common nonzero number does not change their spans. Thus the cheap-function trace upper estimate applies to $V$ for the restricted functions.

It remains to lift that span with bounded norm. Take $h$ equal to $c$ on the main labels and zero elsewhere. On every original good query,

```math
          b_a^\top h=\varepsilon\sum_g a_g c_{i(y,g)} .
```

The lower bound from independent uniform variation of the $`a_g`$ is

```math
             \|P Lh\|^2\ \ge\ c'\varepsilon^2\|c\|^2/(nN).
```

Indeed, on each retained row condition on all but the variable with largest coefficient in magnitude. The probability before the good-event and weight tests of being within $`K/16`$ times that coefficient of zero is at most $`1/8+1/K`$. At least half the original conditional mass survives and the sum of the squared coefficients is at most $d$ times the largest square. Every contributing label touches three retained rows.

For the upper bound, fix three distinct raw carry anchors $`A_1,A_2,A_3`$. On good queries $`\|b_a\|^2\ge N\sum_j A_j^2`$ since every used carry has its $N$ bin copies. Given $`\mathcal A_y`$ before the restrictions these anchors are independent uniform. With the all-zero point omitted,

```math
              \mathbb E\left[\frac{K^2}{\sum_j A_j^2}
                      \mathbf1_{\{\max A_j\gt0\}}\right]\le 7 ,
```

taking the summand as zero at the origin. Indeed $`(l+1)^3-l^3\le 7l^2`$ triples have maximum $`l\ge1`$. Bound each $`a_g`$ by $K$, use the upper row probabilities and divide by the constant good-event probability. Summing over rows gives

```math
        \|Lh\|^2\le \left(C'\varepsilon^2/(nN)+\rho\right)\|c\|^2 .
```

For $`0\le\rho\le\varepsilon^2/(nN)`$ the preimages in (16) thus have bounded relative norm independently of the weights. Taking $r$ a sufficiently small fraction of $k$ proves (18) by the restricted trace estimate. For an active ridge proportional to $M$ the same conclusion follows by rescaling, for any bounded proportionality factor.

In particular a simultaneous choice $`G=I+\sum_i\alpha_i h_i h_i^\top`$ with $`\alpha_i\ge c'\psi(p_i)/u`$ and $`w_a=1/(q_a^\top Gq_a)`$ would have

```math
              \sum_i\alpha_i h_i^\top M h_i
                 =\mathbb E_\mu(1-w_a)\le1 .
```

By (18) it cannot also keep the stated floor and the small loss in (17). The squared normalization of the overlap maps has been fully charged. This contradiction is to the proposed metric properties for the scalar subsystem, not to the existence of its exact decoder.

## Repeated outputs and changes of metric

Here is a related test on [the repeated example](outputs.md). It uses the **canonical** decoder, without normalizing each list to an orthogonal basis. In its conditional law let

```math
 U_a h=W_a^{1/2} B_a^\top h,\qquad
         R^\top D_a R\preceq C W_a,\qquad 0\preceq W_a\preceq I ,
```

where $R$ has orthonormal rows, the erasures are as in the example and $C$ is a constant. This includes arbitrary diagonal weights close enough to one on average in a common basis, by erasing the coordinates with weight below $`1/2`$. The norm bounds on $W_a$ allow zero eigenvalues. Then (14) holds with the moving covariance $`M=\mathbb E U_a^\top U_a`$, using the actual nonzero probabilities of $`U_a h_i`$ and the ridge as in (18) above.

Indeed send $`W_a^{1/2} z`$ to $`D_a R z`$ on each query, a well-defined map of norm at most $`\sqrt C`$, and drop the ridge. For the lift choose independently in every nonbad channel the same smaller main span as in the scalar proof, using the retained row set of that channel. Pass to label coordinates by $`R^\top`$ on the output factor. The main spans in (15) lose at most $n$ further dimensions per channel by the kernel condition. Their intersections with the orthogonal complement of the ordinary subspace and the exceptional space require care. Orthogonality to all ordinary functions need not hold after erasure. We therefore use the following form of (16).

Let $V$ be the expensive space of [the erasure proof](outputs.md#projection-and-deletion-test), specifically the complement **inside** $`\mathcal B`$ of the indicated ordinary and exceptional directions. For a vector $v$ in the smaller main span, the distance to the ordinary subspace is bounded below by a constant times $`\|v\|`$. To see this, use the largest-coefficient variation in the preceding scalar proof on every retained row with an arbitrary shift depending on the ordinary inputs. The squared lower bound is a constant times $`\varepsilon^2 K^2/n`$ times the sum of the squared coefficient lengths. The upper bound without erasures follows from $`a_g\le K`$ with the same scale. These estimates also give bounded lift norm for $`0\le\rho\le\varepsilon^2 K^2/n`$, since $R$ has orthonormal rows and $`W_a\preceq I`$.

Inside the smaller main span impose orthogonality to the exceptional directions **after** those directions have been projected off the ordinary space, using their projections into $`\mathcal B`$ first. This costs at most the dimension budget following (15). For surviving vectors, projection to $V$ is now simply projection off the ordinary subspace. Its least stretch is bounded below by the distance estimate. Consequently $`\Pi_V P`$ has bounded preimages on a subspace of $V$ of dimension $`\Omega(u^3)`$. Use (16) for this composite map and that subspace. Its left side is bounded by the original trace upper estimate on $V$. This proves the claimed transfer.

The Loewner assumption here cannot be inferred just from small trace loss. For example take a family of rank-one losses $`I-W_a=v_a v_a^\top`$ with the $`v_a`$ in general linear position, one per query. A fixed unit row of $R$ is orthogonal to at most $`u-1`$ of them. It must be erased elsewhere by testing the Loewner inequality on $`v_a`$. This is an algebraic warning about that inference. It is not a claim about weights forced by the original fixed point.

## The graph overlay behaves differently

SPAN's [forced-color graph](../slq-span/forced.md) at `fbabf8f995f94346adb168f64d8a20a6f10745a6` and [relative version](../slq-span/relative.md) at `fc17e630007d3b02b2ddd15f354a90dc2cc1dda2` admit a direct escape in (2). Their special column count is $`O(\log^{14}u)`$ in the first case and $`O(n/u+1)=o(u)`$ in the second, where $n$ is SPAN's graph size. Take the fixed projector onto all remaining outputs. On any successful list of size at most $`u^2/8`$ the graph masks cancel separately by SPAN's independence modulo the selected ordinary and special spans and the target. Even twice the list size counts at most $`u^2/4`$ masks. Hence the graph part now contributes exactly zero as a target matrix, since the remaining demand is entirely ordinary. On an independent list its coefficients are zero. On any dependent list they may be set to zero without changing any retained answer. For mean length $`o(u^2)`$, set the projector to zero on longer lists, losing $`o(u)`$ dimensions in expectation.

Thus the graph's compulsory target overlap before projection supplies no obstruction to choosing the retained **coefficient** space in (2). This observation leaves the ordinary part completely unpriced. Conversely (8) concerns spectral floors even after exact nulls are removed. Its obstruction too can be separated from the target, by the choices noted in the two examples.
