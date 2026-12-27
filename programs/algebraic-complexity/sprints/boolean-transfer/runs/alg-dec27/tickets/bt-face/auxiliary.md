# Removing exact face images without increasing the number of auxiliary variables

FACE · `alg-dec27/bt-face` · [ordinary face test](faces.md) · candidate derivation

**Claim.** For a nonconstant Boolean predicate, start with an ordinary real separator in $N$ input coordinates $z$ and at most $d$ auxiliary coordinates $u$, with $s$ inequalities and free affine equations. Its projection, intersected with $B=[0,1]^N$, has Hamming margin at least $t\gt0$ against every rejected vertex. For any $0\lt t'\lt t$, there is a separator with at most $d$ auxiliaries, at most $s+3N+1$ inequalities and boxed margin at least $t'$ with this property.

> For **every** nonempty face of the new extended system, if its image in the original input coordinates is a 0/1 polytope, the image is a coordinate face of $B$ entirely made of accepted corners. Every such coordinate face occurs.

This excludes even exact 0/1 images of faces that need not project to faces of the output. It allows unbounded lifts. It does not rule out fractional face images with complicated Boolean traces, or a different choice of projection after the construction. Only ordinary separation is asserted.

## Eliminating equations and controlling the margin

The supervisor suggested eliminating auxiliary pivots and relaxing both signs of the remaining equations, at an overhead of $4N$. Here is a variant with one joint lower bound.

Use the auxiliary columns of the equations to solve for as many auxiliary variables as possible. Substitute the affine expressions into all remaining rows. The remaining equations involve only $z$. Feasibility allows removal of dependent rows, leaving $m\le N$ independent equations $g_i(z)=0$. When $m\gt0$ replace them by the equivalent inequalities

```math
g_i(z)\le0\quad(1\le i\le m),\qquad -\sum_i g_i(z)\le0 .
```

We have $r\le s+N+1$ rows $a_i z+b_i u\le c_i$ where $u$ now denotes just the unsolved coordinates. Add the $2N$ box rows. Give the first $r$ rows separate positive right hand side increments $\eta_i\lt\delta$ and keep the added box rows exact. Every old feasible point in reduced coordinates is now strict in the first $r$ rows. In particular a fixed old reduced witness still works on a neighborhood of its projected input before reboxing. This already proves the ordinary conclusion about output faces in [the subunit result](faces.md#all-separators-and-any-fixed-subunit-margin).

For each reject $y$ the affine function $d_y(z)-t$ is nonnegative on the old boxed system, where $d_y$ denotes ordinary Hamming distance extended affinely. By the valid inequality form of Farkas's lemma it is a nonnegative combination of the old slacks plus a nonnegative constant. Write $\lambda_{yi}$ for the coefficients of the first $r$ slacks. The relaxed system therefore satisfies

```math
d_y(z)\ge t-\delta L,\qquad L=\max_y\sum_{i=1}^{r}\lambda_{yi}.
```

The finite maximum uses one certificate per reject and needs no bound on the hidden coordinates. Take $\delta\lt(t-t')/(1+L)$. In particular all Boolean answers are unchanged. One can use a common increment for this part.

## Why the increments should differ

On two bits let the nonbox inequalities be $u+(z_1-z_2)\le0$, $u-(z_1-z_2)\le0$ and $-u\le0$. The original projection is the diagonal. A common increment $0\lt h\lt1/2$ gives a band of half-width $2h$ in the difference coordinate and margin $1-2h$. The diagonal ceases to be a face of the output but is still **exactly** the image of the lifted face $u=h$. Appending an unused nonnegative variable makes the lift unbounded without changing the example.

Choose increments so that over **every Boolean input and every feasible witness**, the auxiliary parts $b_i$ of all tight nonbox rows are linearly independent. For a dependent set $I$ fix one nonzero dependence $\sum_{i\in I}\alpha_i b_i=0$. Simultaneous tightness at a Boolean point $w$ would force

```math
\sum_{i\in I}\alpha_i\eta_i=\sum_{i\in I}\alpha_i(a_i w-c_i).
```

For the finitely many pairs $(I,w)$ avoid these proper hyperplanes in the open increment box. In the diagonal example unequal increments on the first two rows move the top face to a nonzero difference.

Let $G$ be a nonempty lifted face projecting onto the hull of a set $W$ of Boolean points. Pin the coordinates whose box rows are tight everywhere on $G$, obtaining a cube face $C$. Fix $w\in W$ and **any** lift of it in $G$. For every sufficiently small move of $w$ inside $C$, keep all currently tight nonbox rows tight by adjusting the auxiliary variables. Indeed the matrix of their auxiliary parts has a right inverse, so the adjustment can be chosen linear in the move. All other nonbox rows stay feasible by strictness. All box rows remain feasible, and those defining $G$ stay tight. The point remains in $G$ because a polyhedral face is specified by its common tight rows.

Thus a short segment along each unpinned cube edge from $w$ lies in $\mathrm{conv}(W)$. Any convex representation on that edge uses only its two endpoints. The other endpoint must belong to $W$. Apply this at every $w\in W$. Connectivity gives all corners of $C$, proving the claim. Conversely the inverse image of an all-yes coordinate slice is a face with exactly that image, by the box and convexity.

## Rational realization

For rational data, clear denominators row by row before perturbing, and let $H\ge1$ bound the absolute integral coefficients including constants. Write $q$ for the remaining auxiliary dimension and $D=N+q$. Choose an integer $b$ with

```math
b\gt\max\left\{1,\ q!H^q,\ \frac{1+D\,D!\,H^{D-1}}{t-t'}\right\},
\qquad \eta_i=b^{-i}\quad(1\le i\le r).
```

For the margin, use an optimal basic dual certificate for minimizing each distance. The primal is feasible with finite minimum and the dual is a nonnegative equality system with $D$ equations. A basic solution has at most $D$ nonzeros. An invertible minor and Cramer's rule bound each by $D!H^{D-1}$ since the objective coefficients have absolute value at most one and the nonzero integer determinant has magnitude at least one. Thus the loss is less than $t-t'$.

A minimally dependent subset of the $b_i$ has at most $q+1$ rows. Signed maximal minors on independent columns give a nonzero integer dependence with absolute entries at most $q!H^q$ (use coefficient one for a zero row). Extend by zeros. The right side of the forbidden equality is integral. Multiplying by $b^r$ and reducing modulo $b$ would force the last coefficient to vanish. Repeating forces all coefficients to vanish, a contradiction. This gives polynomial description length in the normalized input size and the positive gap's logarithmic precision, without listing the Boolean fibers. Rational Gaussian elimination and clearing denominators also have polynomial bit cost by the minor bounds.

[Lean](Perturb.lean) checks the signed digit argument only. Run `(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true ../programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-face/Perturb.lean)` from the root. Lean 4.19.0 reports only `propext` and `Quot.sound` for both declarations. The geometry and dual certificates are hand arguments.

**Attribution.** The independent perturbations use the classical [lexicographic perturbation method](https://people.math.carleton.ca/~kcheung/math/notes/MATH5801/05/5_3_perturb.html). The extra step here enforces independence in the hidden coordinates simultaneously over every Boolean fiber and propagates that through the projected edges. [Pashkovich and Weltge, v2](https://arxiv.org/abs/1404.2752v2) study vertices of minimum extensions for a prescribed projection polytope. Here the projected polytope can change, preserving the answers and a smaller margin. Independent verification of the full claim and priority remain open.
