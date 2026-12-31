# Which changes to a shared cut can the scalar detect?

**[Signed obligation](../../../../../../OBLIGATIONS.md) · conditional deletion rule.** At each fixed price let the suffix see arbitrary values on the changed wires. A new linear interface can give the correct scalar even when none of the old readings can be recovered. The price determines which linear tests matter. Keep the *same* new coefficients for all prices.

This extends [the earlier cut rule, (12)–(13)](../ir-redesign/readout.md) at `59b922a8000842df1834ec8af3b8b3c74e4e6f9f`. Below, an obstruction rules out a specified certificate. The scalar can still be correct without that certificate.

## One child and its cut

Use the [brief](../../../../SPRINT.md). The parent computes the support $`h_m`$ of the convex hull of binary singles and all distinct unordered products on all real prices. Count physical binary maxima once, with free signed real affine operations, arbitrary depth, sharing and bypasses. Bounded error on the whole space permits exact homogenization by scaling prices to infinity and dividing by the scale. Each bias disappears. Work homogeneously, including in the repairs.

Choose one price $q$ exposing $F$ and one linear $P$ carrying $F$ onto $`C_{m-k}`$. Differentiate at $q$ in all directions $`P^\top u`$. The support derivative is $`h_{m-k}(u)`$ since the original set of words is finite and only maximizing words survive. Keep one derivative of each strict winner and one shared maximum at each tie. Start the test with a graph of cost $`M-s`$, where $M$ is parent size and $s$ is already net of any other certified changes to this child. For the parent test use the original graph and zero initial savings.

* Keep an initial core and a final suffix in topological order. Between them take a prefix of paid gates $`\mathcal G`$. Collect readings $`v(u)\in\mathbb R^l`$ accounting for **all** uses of this prefix by the suffix or output. Write the old scalar as $`S(u,v(u))`$. In $`S(u,z)`$ retain all raw and core bypasses with their actual values at $u$. Count the direct path into the final linear output, too.
* Supply features $`a(u)\in\mathbb R^d`$ consisting of raw prices, core readings and any extra signals computed from those by a new circuit of cost $r$. Pay for every new maximum, once for all consumers. A retained reading needed by a repair can instead be reserved in advance, with its entire ancestral computation kept and charged.
* Partition the $l$ old readings into bundles indexed by $I$. For each physical $`g\in\mathcal G`$ let $`T_g\subseteq I`$ contain all bundles it reaches by a directed path, including length zero. For a set $`D\subseteq I`$ of discarded bundles let $R$ be the **coordinate indices** of all retained readings. A bundle can have arbitrarily many uses.

Seek one signed real matrix $L$ with

```math
\binom{z'(u)}{c(u)}=L\binom{a(u)}{v_R(u)},\qquad
S(u,z'(u))+c(u)=S(u,v(u))\quad\text{for every }u . \qquad (1)
```

The correction $c$ uses a free linear bypass from the same features. Even the retained coordinates may be remixed. Discard precisely the prefix work whose entire set of users is discarded, retaining unused work elsewhere if necessary. The retained computation has no dependency on any erased gate. The suffix, its nonlinearities and all other bypasses stay paid. This yields

```math
 M'\le M-s+r-W(D),\qquad
 W(D)=\sum_{g\in\mathcal G}\mathbf1\{T_g\subseteq D\}.                 \qquad (2)
```

A gate with users on both sides of the deletion stays paid. This is a simultaneous change to a whole cut. There is no choice of circuit based on the observed price.

## Switching after the change

A test using only the original active forms fails even on a legal child. Add $`[b-z]_+`$ to any supplied parent through a separate branch, with $`z=2[b]_+`$ and $b$ a retained single price. Here $`[x]_+=\max(0,x)`$. Expose another label fixed to zero by price $-1$ on that single and zero elsewhere. Keep the ordinary projection. The branch differentiates to itself. Where $`b\ne0`$ the old suffix has zero slope in $z$. Where $b=0$ the change to $`z'=0`$ is zero, even if both incident forms are tested. Yet the new scalar is too large for $`b\gt0`$.

For each $u$ **separately** let $`B(u)`$ consist of the slopes of the scalar map $`z\mapsto S(u,z)`$ on its open full-dimensional affine pieces in $`\mathbb R^l`$. Include pieces reached only after changing the input. Use actual slopes in this fiber, even at a price where raw or core comparisons tie identically. The map is continuous piecewise affine with finitely many pieces by induction through the suffix. It selects one of these affine formulas at every point by continuity. Put $`\beta=(b,1)`$ for $`b\in B(u)`$. Require

```math
 \beta^\top L\binom{a(u)}{v_R(u)}=b^\top v(u)
       \qquad(u\ \text{arbitrary},\ b\in B(u)).                    \qquad (3)
```

**Proof of sufficiency.** Fix $u$, let $`d=z'-v`$, and vary $z$ along $`z_0+t d`$ from *any* starting point. For each possible affine formula the slope of $`S(u,z_0+t d)+t c`$ is zero by (3). Thus this continuous scalar takes only finitely many values and is constant, even on walls and through switches. Take $`z_0=v`$ and $t=1$. Conversely, constancy for every starting point and all $t$ implies (3) by testing small motions inside each open piece. This gives an exact test for invariance along all parallel lines at each price. Endpoint equality in (1) alone is weaker.

Reproducing every $`v_i`$ passes (3) with $c=0$. Using the span of the union of the $`B(u)`$ at *every* price can be much too demanding. For example, a whole fiber may be constant wherever the expensive part of a reading is nonzero. A known cheap signal for the rest can then replace that reading everywhere.

## Exact obstructions to the linear test

Form the row space $`\mathcal W`$ spanned over the reals by

```math
 \left(b^\top v(u),\ \beta a(u)^\top,\ \beta v(u)^\top\right)
       \qquad (u,\ b\in B(u)).                                    \qquad (4)
```

Use all prices $u$. Flatten the two matrices by columns. Call $`(1,0,H)\in\mathcal W`$ an obstruction. Its support consists of the bundles of all nonzero columns of $H$. In particular the support cannot be empty, since the trace of the first $l$ rows of $H$ is one. Let $`\mathcal E`$ be the inclusion-minimal supports. These form a finite family even with arbitrary real coefficients.

**Alternative.** Equation (3) has one common solution if and only if no $`E\in\mathcal E`$ is contained in $D$. Project (4) onto its first coordinate, the feature matrix and the retained columns. The unit vector on the first axis is in this projected span exactly when there is an obstruction supported inside $D$. Otherwise a linear functional killing the span and normalized to one on that axis exists by extending a basis. Its other coefficients, negated and reshaped, give $L$. Conversely such a functional rules out that vector. Every obstruction has a finite signed witness using at most $`1+(l+1)(d+l)`$ rows by choosing a basis. No statistical or generic-price assumption enters this equivalence.

Thus the largest guaranteed loss for this cut, feature list and test is

```math
 s-r+\max_{D:\ \forall E\in\mathcal E,\ E\not\subseteq D} W(D).       \qquad (5)
```

The maximum refers to the explicit charge in (2). Further independent work on the suffix can improve it. In particular two individually erasable bundles can form an obstructing pair. Testing each in isolation cannot certify their joint erasure.

## What a minimum forces, and what survives an exposure

In an exact minimum parent, apply (5) **before** exposure. For every cut and repair of cost $r$,

```math
 W_{\rm par}(D)\gt r \quad\Longrightarrow\quad
 \exists E\in\mathcal E_{\rm par},\ E\subseteq D .                 \qquad (6)
```

Otherwise (1)–(2) compute the same parent more cheaply. For example, each bundle with more than $r$ private ancestors has its own singleton obstruction, even when all other readings may be remixed and the output corrected. Multiple consumers can be grouped into a single such bundle. A large span of readings by itself gives no such statement.

There is an exact comparison with the child before any further redesign. Use the same cut and coordinate labels, retaining linear placeholders for strict choices. Differentiate the whole parent including any chosen feature circuit. Its replacement cost can fall. Retain all differentiated features in the list, including the projected raw coordinates, which span the child prices since $P$ is onto. Indeed $`C_{m-k}`$ is full dimensional by evaluating a vanishing affine form at zero, singletons and pairs. Denote the parents of these data by $`v,a,S`$. Define

```math
 S_q(u,z)=D S\big((q,v(q)),\ (P^\top u,z)\big).
```

Here $D S$ is the one-sided directional derivative including the true core bypasses. The new variables $z$ are independent derivative inputs to the suffix. With the same feature and reading coordinates in both spaces,

```math
            \mathcal W_q\subseteq\mathcal W_{\rm par}.              \qquad (7)
```

**Proof.** Near the anchor a finite piecewise linear circuit agrees exactly with its value plus its directional derivative on the displacement. Indeed every strict comparison stays strict in a common neighborhood, and each tie takes the maximum of the two displacements. Induct in topological order. This holds for the suffix with independent inputs as well as for the true prefix and feature circuits.

Fix a child row with price $u$ and slope $b$. On a bounded open ball of $z$ inside that piece the child suffix is affine of slope $b$. For every sufficiently small $`t\gt0`$, at $`w_t=q+tP^\top u`$ the parent fiber has slope $b$ on the ball translated and scaled to $`v(q)+t z`$. Indeed

```math
 S(w_t,v(q)+t z)=S(q,v(q))+tS_q(u,z).
```

Conversely a slope realized on open patches arbitrarily near that anchor at these prices for arbitrarily small positive $t$ occurs in the child by the same identity on a smaller patch, rescaling its displacement by $`1/t`$. This converse uses the neighborhood in **displacement** space and needs no uniform bound on the rescaled $z$.

For the forward implication the true readings satisfy $`v(w_t)=v(q)+t v_q(u)`$, and likewise for $a$. The parent row (4) at $`(w_t,b)`$ therefore has the form $`A_b+t X`$ where $X$ is the entire child row. Subtract this row from its counterpart at $`2t`$ and divide by $t$. Both use the same $b$. This proves (7), preserving every column of any resulting obstruction. In particular every child obstruction contains a minimal parent support, while parent witnesses away from the face need not survive. For an independently chosen repair or later redesigned graph one can still apply (1)–(5) directly, with no claim of (7).

## One quantitative test beyond individual obstructions

At **one** child independently mark each bundle for deletion with probability $p$. For each minimal obstruction $E$ contained in the marks, restore one preselected $`i_E\in E`$. The final deletion is legal by (5). A previously counted gate is lost to this restoration only if $`i_E\in T_g`$ and all of $`T_g\cup E`$ were marked. Union bounding the lost savings and choosing the cheapest representative separately for each $E$ gives one deterministic child with

```math
\begin{aligned}
 \Delta &\ge s-r+\sum_g p^{|T_g|}-B(p),\\[0pt]
 B(p)&=\sum_{E\in\mathcal E}\min_{i\in E}
              \sum_{g:\ i\in T_g}p^{|E\cup T_g|}.
\end{aligned}                                                     \qquad (8)
```

This proof by averaging gives no randomized circuit. The exponent for a gate concerns its **complete set of users**. With $p=1$ the test just charges the full price of one restoration per obstruction, and it can overcharge overlapping restorations. Formula (5) avoids that overcharge.

For example, take $J$ bundles with at least $w$ private physical gates each, leaving everything else paid. Restrict attention to obstructions contained in the $J$ bundles. If there are no singletons, each bundle occurs in at most $d_0$ of these minimal supports, and we count just $w$ gates per bundle, then marking with $`p=1/(1+d_0)`$ gives

```math
 \Delta\ge s-r+wJ\left(p-\tfrac12 d_0 p^2\right)
        \ge s-r+\frac{wJ}{2(1+d_0)}.                               \qquad (9)
```

Indeed there are at most $`Jd_0/2`$ supports, each fully marked with probability at most $`p^2`$. The private gates may be shared among arbitrarily many readings *within* their bundle. Neither a bound on all obstructions nor bounded bundle size is required.

For $`M=G(m)`$ compare the right side of (5), (8) or (9) directly to $`M(1-f(m-k)/f(m))`$ in [the record test](../../../../SPRINT.md#the-test-at-a-hard-length). At a strict record all three must be strictly below it for every legal choice. For $`k=O(\log m)`$, a fixed positive net fraction at all large minima gives $`2^{\Omega(n/\log n)}`$. A net fraction exceeding $`Ak/m`$ for each fixed unbounded choice of integer $`A\ge4`$ at the respective large putative records suffices against every polynomial. For cubic use $`3k/m`$. For $`f(m)=m^3/\log_2^2(2m)`$ use the exact ratio. All comparisons concern one child at a time.

**Missing implication.** Can one select a minimum, one short exposure and bundles with enough private cost surviving strict substitutions, such that the entire child row space loses their singleton obstructions and the residual incidence $`d_0`$ in (9) is small enough after the shared repair? For example, with $`s\ge r`$, a ratio $`wJ/((1+d_0)M)`$ growing faster than $`k/m`$ at the power records suffices. In a minimum with $`w\gt r_{\rm par}`$ and inherited private paths, (6) forces all those singletons in the parent.

**Correction to the scope of equality in (7).** At `8c28c03debcefd20730ec81e6ddf85ced2e4c992` the preceding discussion allowed equality of the full row spaces. In fact the inclusion is always strict when the projected raw coordinates are kept as specified. The last row of the raw feature block ranges over the entire price space in the parent and only over $`\mathrm{im}(P^\top)`$ in the child. Obstructions already vanish on that block. Their slice can remain unchanged. Losing a particular witness fails to exclude another signed combination with the same support.

## Formal coverage

[Lean](Fiber.lean) checks `preserveScalar` for the continuous scalar on a line selecting from finitely many affine pieces with the same compensated slope, `scalarAlternative` for the normalized functional on projected rows, and `liftProbes` for the two-scale inclusion given the local rows. Each uses only `propext`, `Classical.choice` and `Quot.sound`. The circuit interpretation, piecewise linear local identities, path accounting, example and growth estimates are hand arguments.
