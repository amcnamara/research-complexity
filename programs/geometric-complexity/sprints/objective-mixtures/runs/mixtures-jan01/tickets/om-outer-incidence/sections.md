# Exact local slack sections in one translated lift

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** Use the [common refinement at pure pairs](ridges.md#3-one-linear-cost-summand-for-all-pure-pairs). At a pure facet every other pure price now supplies an actual ridge whose open winners span it. A small solution of the local indicator problem must realize the following sections simultaneously, for arbitrary lifts, without imposing any rule for choosing preimages.

* On the forced outer and inner zero coordinates of each ridge, the joint lift near zero consists of two independently scaled polytope sections with **one relation**. The two scales differ by the word loss times one common step.
* For a positive loss, the permissible sets of simultaneous outer zeros on those coordinates are **exactly** the sets which do not already force the ridge in the original outer lift. For zero loss all of them are permitted.
* For almost every second mask, even with the mask fixed, no set of fewer than $`(\log_2(27/4)-o(1))r/\log_2 r`$ coordinates forces the ridge in either lift at counting-order budgets. Thus the different zero patterns for tight and positive losses are indistinguishable on all smaller tests. Every pair of minimal supporting certificates gives a support-minimal signed dependence of the coupled slacks before the step.

## 1. Which two lifts

Use $`F=P^{w_A}`$ with all open winners on $F$ retained, as in [anchor](anchor.md). Given any successful local indicator lift of size $h$, couple its indicators $t$ to the outer preimages by $`\delta t_i\le s_i\le M t_i`$ as in [conditional](conditional.md#1-fixed-choices-and-the-quantitative-statement). Write $Q$ for the physical image of the coupling. With $p$ live outer inequalities on $F$, it has a lift of size $`h+3p`$. It contains every required winner and avoids all designated marked ridges. Thus for the convex hull $`\mathcal B`$ of the pinned slopes in the local question and zero, there is a common $`\epsilon_0\gt0`$ with

```math
                   Q-\epsilon_0 b\subseteq F
                         \qquad (b\in\mathcal B).                     \qquad (1)
```

The strict margins hold on the compact physical projection even for unbounded lifts. With a full physical pair one can instead use its inner face over $`w_A`$ and include **all** word slopes tight there. This uses support agreement on the full mixture simplex and the [one-way comparison](incidence.md#1-which-supports-are-charged). Adding the common summand to such a pair preserves translations and support agreement at additive cost $`O(d)`$. Thus a lower bound after this refinement would suffice for the uniform order question.

For $`B\ne A`$ put $`R=F^{w_B}`$ and $`\rho(z)=h_F(w_B)-w_B^\top z`$. The required winners span $R$, so $`R'=Q\cap R`$ spans $R$ too. Two distinct such facets imply that $Q$ is full dimensional in the affine hull of $F$. Thus $`R'`$ is a facet of $Q$ and a relative-interior point of $`R'`$ is relative-interior in $R$. The same hypotheses hold for the [children of a fixed private prefix](ridges.md#4-all-children-of-one-private-prefix) when using a full physical pair after that refinement. Use just the translations tight throughout the prefix. We prove the result for these geometric hypotheses.

Use **any** lifts of $F,Q$ with slack vectors $s,x$ and affine maps $`\pi,\psi`$ respectively. As before, each slack domain is a linear or affine space intersected with its nonnegative orthant. Indeed impose the original equations before taking the image in all slacks. Equal slacks imply equal physical points by boundedness of the projected body. Replace identically zero coordinates by equations. Write $I,J$ for the coordinates identically zero over $`R,R'`$, respectively. These are maximal sets, defined using every preimage, independently of any choices of supporting certificates.

## 2. The unit section

On the outer side define

```math
             D_I=\left\{s_I/\rho(\pi s):
                     s\text{ feasible},\ \rho(\pi s)\gt0\right\} .      \qquad (2)
```

Use the same definition for $`D_J`$ on the inner side. Each is a compact polytope. Moreover its entire scaled copy is available over prescribed small changes at a relative-interior point, as follows.

Take $`z_0\in\mathrm{relint}(R')`$. Over $`z_0`$ take an outer preimage $`s^0`$ positive at every coordinate outside $I$. To do so, first average finitely many preimages on the ridge witnessing these positive entries. Mix a small fraction of that average with a preimage over another point of $R$ to reach $`z_0`$, using its relative interior. The inner side permits the same choice $`x^0`$.

Let $T$ be the direction space of the outer slack domain. A supporting certificate $y$ gives $`\rho(\pi s)=y^\top s_I`$ with $`y\ge0`$, by attainment. Every coordinate in $I$ is bounded by a finite multiple of this slack. One direct proof is to use a finite point and recession representation of the slack polyhedron. Each recession direction fixes the physical point, so its entries in $I$ vanish by adding it at the ridge. At a point with zero denominator the numerator vanishes, and the remaining finitely many points give the bound. We now have

```math
             D_I=\{u\ge0:u\in T|_I,\ y^\top u=1\}.                    \qquad (3)
```

To check the reverse inclusion lift $u$ to a vector of $T$ and take a small positive step from $`s^0`$. It is feasible since the other coordinates are positive. The preceding bounds give compactness. The section description works with any supporting certificate.

One can prescribe the physical change as well. The directions in $T$ vanishing on $I$ project onto the full direction space of $R$ by taking differences of preimages on $R$. Consequently, for a physical change $a$ parallel to the affine hull of $F$ with $`-w_B^\top a=t\ge0`$, every $`u\in D_I`$ permits a direction with physical change $a$ and restriction $`t u`$ on $I$. Lift $`t u`$ first, then correct the tangent change. A fixed linear section of the map onto the combined data gives norm $`O(\|a\|+t)`$ uniformly in $u$ by compactness. Thus all sufficiently small such changes are feasible at $`s^0`$. The inner proof is identical, using the same normal and physical hyperplane.

## 3. Joint sections with no lift choices fixed

Use the domain $`Y_{\epsilon,b}`$ of all feasible outer and inner slack pairs satisfying the one coupling equation in physical space

```math
                         \pi s=\psi x-\epsilon b .
```

The inequality list is the same for all these domains. Only the constant in the equations changes. Put $`L_B(b)=w_B^\top b\ge0`$. There exist $`\eta,\epsilon_1\gt0`$, common to every second mask and every $`b\in\mathcal B`$, such that for $`0\le\epsilon\le\epsilon_1`$,

```math
 \begin{aligned}
 &\{(s_I,x_J):(s,x)\in Y_{\epsilon,b},\ \rho(\pi s)\le\eta\}\\[0pt]
 &\qquad=\{((t+\epsilon L_B(b))u,\ t v):\space
        0\le t\le\eta-\epsilon L_B(b),\ u\in D_I,\ v\in D_J\} .         \qquad (4)
 \end{aligned}
```

For inclusion to the right take $`t=\rho(\psi x)`$. At zero slack all forced coordinates vanish by definition. For the reverse choose one point $`z_+`$ of $Q$ with $`\rho(z_+)\gt0`$. Use inner physical change $`a=t(z_+-z_0)/\rho(z_+)`$ and outer change $`a-\epsilon b`$ in section 2. The chosen preimages are independent once these changes are prescribed. Both changes are uniformly small for small $`\eta,\epsilon_1`$, by boundedness of $`\mathcal B`$. Use finiteness of the second masks and take $`\epsilon_1\le\epsilon_0`$ also ensuring $`\epsilon_1 L_B(b)\lt\eta`$ for all tests. This proves (4). The assertion specifies each projection of **the same domain**. It does not claim simultaneous, independent prescriptions at different ridges.

**Coordinate faces.** Say that $`S\subseteq I`$ forces the ridge if $`s_S=0`$ in the original lift implies $`\pi s\in R`$. This is equivalent to $`D_I`$ having no point zero on $S$, by (2). Thus for positive $`\epsilon\le\epsilon_1`$,

```math
 \exists(s,x)\in Y_{\epsilon,b}:\ s_S=0
    \quad\Longleftrightarrow\quad
    L_B(b)=0\ \text{or }S\text{ does not force }R .                    \qquad (5)
```

For a positive loss every feasible outer point has positive ridge slack, giving necessity even beyond the cutoff $`\eta`$. For sufficiency use $`t=0`$ in (4). This describes all such coordinate faces at once. The signs are independent of the size of the positive step.

**Signed dependence.** Choose any inclusion-minimal support representing $`\rho`$ by nonnegative slacks on each side. Denote the two multiplier vectors by $`y,a`$. Their supports lie in $I,J$ by complementary slackness. Then $`(y,-a)`$ is a circuit, meaning a nonzero linear relation of minimal support among the slack coordinate functions on $`Y_{0,0}`$. Indeed a relation supported there must by (4) be constant on $`D_I`$ in the first block and the negative constant on $`D_J`$ in the second. Subtract the constant times $`(y,-a)`$. The remaining vectors vanish identically on the respective unit sections, hence on all feasible slacks by (2). No nonzero such vector can be supported on a chosen minimal support. One could perturb the positive coefficients along it, with a suitable sign, until a first coefficient vanishes. This proves uniqueness up to scaling. On the translated domain the same combination reads exactly $`\epsilon L_B(b)`$. The argument permits the entire kernel of each original lift.

## 4. How many coordinates force a ridge

Fix the first mask $A$. In a lift with $p$ inequalities let the least size of a set forcing a given ridge be the minimum over subsets of its own $I$. A forcing set defines the **entire** inverse image of that ridge. Hence no one set can serve two different ridges. Among $`N=\binom{3r}r-1`$ second masks at most

```math
                        \sum_{j=0}^q\binom pj                              \qquad (6)
```

have a forcing set of size at most $q$. This proof holds even on the outer lift before refinement. On the inner lift after refinement the count applies to its facets $`R'`$ as well. Each supporting certificate support is a forcing set, so both parts of the signed dependence inherit the bound.

For $`p=O(D\log D)`$ with $`D=n(n+1)/2`$, $`r=\lfloor n/12\rfloor`$, take $`q=\lfloor(\log_2(27/4)-\delta)r/\log_2 r\rfloor`$ at any fixed small $`\delta\gt0`$. The log of (6) is at most $`q\log_2(ep/q)\le(\log_2(27/4)-\delta+o(1))r`$. Meanwhile $`\log_2 N=r\log_2(27/4)+O(\log r)`$ by the factorial estimate. Thus the exceptional fraction on either side is exponentially small. A slowly decreasing $`\delta`$, for example $`1/\sqrt{\log_2 r}`$, gives the opening asymptotic with vanishing exceptional fraction. The same reasoning after the private prefix gives coefficient at least two from $`\binom{2r}r`$. No probabilities on lift choices enter.

**First missing implication.** Equations (4)–(5) use actual translated domains, all lift fibers, a common system and one scale. They give no addition rule for the sizes of different ridge sections. The lower on forcing sets counts only distinguishing indices. A proof above counting order needs to price compatibility of these restrictions across different $`I,J`$ in one projection. The claim is in the [original direct scope](incidence.md#scope-and-comparison), with no independent review or external comparison premise.
