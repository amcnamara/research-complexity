# Recovering the mixed faces from two translations

**SWITCH · author result for [slack](../../../../../../OBLIGATIONS.md).** [Brief](../../../../SPRINT.md) · Entry `e16dfe27e4381caf7f2288874369fc4edd03fa10`. The reduction is independent of any numerical lower bound. I use the [one-block candidate, §§1–4](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) at `8e7b3be30e7f21f022d82383f89a891b633d44c5` only to spell out a consequence.

Let $b_0$ be the minimum real inequality count for an admissible outer body in the brief. Free equations, affine output and unbounded lift fibers are allowed throughout. Fix the actual addition $H$ after all redesigns. Here is a sufficient condition for a cost on the **positive** side, with no charge for describing $H$.

## 1. A face of the sum

Use the displayed coordinates of the brief, writing $V$ for the mixed matrix. Write $w_t$ for the linear part of the negative penalty at test $t$, so the maximum is one. Let $K$ be admissible. Suppose some price $g$, possibly zero, satisfies both conditions.

* $`A=F_K(g)`$ contains every prescribed winning face.
* $`B=F_H(g)`$ varies only on $V$. All its other coordinates are constant.

If $`K+H`$ has a lift of size $b$, there is a polytope $Y$ with a lift of size $2b$ containing $A$ and having **exactly** the prescribed faces. If $`A=K`$ this gives $`b_0\le 2b`$. In general

```math
 b_0\le 2b+2d+2pm+3,\qquad
 d=p+2m+\binom p2+2pm+m^2 .                                      \qquad (1)
```

The additive term only restores the words with zero or multiple selectors. At balance the [one-block candidate](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) would therefore give $`\Omega(D^{5/4}/\sqrt{\log D})`$ here. When $B$ is a point, use $b$ in place of $2b$.

**Proof.** The face $`F_{K+H}(g)=A+B`$ costs at most $b$ because one may impose its support equation. Choose a single matrix $T$ strictly ordering the distinct vertices of $B$ by their mixed coordinates. A finite union of proper hyperplanes can be avoided. Denote the extreme vertices in the two orders by $`u_+,u_-`$. For each test define

```math
 R_t(T)=\sum_{a,b} T_{ab}\left(
 V_{ab}-\sum_{j:B_j=X}q_{ja}s_jY_b-\sum_{j:B_j=Y}q_{jb}s_jX_a\right).
```

The products with selectors are displayed coordinates. This linear form vanishes on the entire prescribed face by checking the generating words. Choose $`\epsilon\gt0`$ sufficiently small. For both signs $`w_t\pm\epsilon R_t(T)`$ still attains one on $A$ with exactly that face, by the strict gaps at the other vertices and finiteness. On $B$ these prices select $`u_\pm`$ uniquely, **independently of the label choices, words and test**. No genericity of the given lift is needed.

```math
 Y=(A+B-u_+)\cap(A+B-u_-).                                          \qquad (2)
```

Use two copies of the same lift and equate the translated outputs. Both copies contain $A$. For $`x\in Y`$ the two shifted scores on $x$ are at most one, using the corresponding copy. Their average is $`w_t\cdot x`$. If it equals one both bounds are tight. In the plus copy, write $`x+u_+=a+b'`$ with $`a\in A,b'\in B`$. Each term must maximize its own score, so $`b'=u_+`$ and $x=a$ is an actual winner. This proof allows distinct decompositions for the competing copies, including coincidences and fractional sums. In particular it uses neither a choice of one payment per split nor an equality about absolute payment movement.

For (1) take the convex hull with the guard $G$ of [§6 of Two banks](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md). In the unit coordinate cube require $`1-\sum_j s_j+2\sum_{i\lt j}s_i s_j\ge1`$ and each selector-bank entry at most its selector. This costs $`2d+1+2pm`$ inequalities. It contains every missing binary word and scores at most zero at every test. Use two nonnegative mixing weights summing to one and scale the descriptions by them. At weight zero the lift recession directions project to zero by boundedness of the image. At positive weight divide by the weight. This proves the cost, containment and exact face assertion.

One can also use an all-price nonnegative table on **distinct sums** of width $b$. Equate the facet slacks of the positive body to the corresponding rows applied to one nonnegative vector. Every vertex has a column, and the equations keep the image inside. Conversely any lift gives such a table by one fixed preimage per sum and optimal multipliers for each price. This equivalence uses every facet price or an equivalent description. Equality of tested rows only is weaker.

## 2. When the four-vertex addition is paid

Let $`K_*=\mathrm{conv}(G\cup A_*)`$ use the following $`A_*`$. For each label $j$ set the selector vector to $`e_j`$, the selector pairs to zero, and selector-bank entries to the copies of bank singles at $j$ and zero elsewhere. Take each bank in the unit cube with

```math
 0\le V_{ab},\qquad V_{ab}\le X_a,\qquad V_{ab}\le Y_b,\qquad
 V_{ab}\ge X_a+Y_b-1 .
```

Take the convex hull over labels. This is the [upper construction of Two banks, §6](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md). At a test, equality on a positive-weight label forces its designated bank exactly. Each entry of $V$ then equals the true product. A fractional opposite bank comes from mixing its binary words. Thus the whole face is correct. The same argument for the actual binary hull gives the one-selector face of $P$.

On either $`K_*`$ or $P$ maximize first $`g_0=\sum_j s_j-2\sum_{i\lt j}s_i s_j`$. It selects just the one-selector piece. On that piece the following price is identically zero.

```math
 g_1=\sum_{j,a}(2s_j X_a+s_j Y_a)-\sum_a(2X_a+Y_a).
```

For sufficiently small positive $`\delta`$, $`g=g_0+\delta g_1`$ still exposes the whole piece. Add, on any selection of pairs $`(j,a)`$, any positive multiples of

```math
 H_{ja}=\mathrm{conv}\{\pm e_{s_jX_a},\pm e_{s_jY_a}\}.
```

At $w_t$ the winning vertex records the chosen bank and bit. At $g$ it is **always** $`e_{s_j X_a}`$ before scaling. Therefore (1) applies to the original first-bit addition, its extension to all positions, and even after adding an arbitrary further polytope on the mixed coordinates. The same conclusion holds for any other terms each with a unique optimizer at this $g$. Projection gives the same cost on $`C_n+Q`$ whenever its projected addition meets the stated condition. This last observation does not compete with stronger bounds on the full hull for special additions such as [low-dimensional images](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/image.md).

**Two prices on the original body.** One may use $`g+\eta(w_t\pm\epsilon R_t(T))`$ directly, for sufficiently small positive $`\eta`$. The first priority exposes $`A+B`$, and strict gaps at the other vertices prevent any new maximizers. For any old translate $`v\in H`$ and any winning word $c$ the slack at $`c+v`$ is exactly the loss of $v$ on $H$. At $`c+u_\pm`$ it vanishes. At $`c+u_\mp`$ it is $`\eta\epsilon\langle T,V(u_+)-V(u_-)\rangle`$ on either respective row. Original ties at $g$ are all included in the face before shifting. If an old translate outside $B$ is used, its full loss includes the loss at $g$. It cannot be omitted from the required table.

**Boundary.** A general outer body need not expose all winners at this $g$. A segment in direction $`e_{s_1 X_1}-e_{s_2 X_1}`$ ties at both priorities for $`p\ge2`$ and can move at the original tests. This breaks the second hypothesis for that choice of $g$. More generally an addition whose exposed face still varies in selector-bank contrasts needs a different argument. A pure mixed addition works even for arbitrary admissible $K$ by taking $`g=0`$. The deduction is about removing a particular kind of motion, with no bound on the minimum over arbitrary $K,H$ beyond what was already known.

## 3. Evidence

[Switch.lean](Switch.lean) checks splitting equality, recovering the point after a unique translation, the opposite-price intersection and the four endpoint bounds. [faces.py](faces.py) replays the one-bit tie, old and new optimizers, complete generating sums, mixed perturbations, and two-copy inequalities with exact rational examples. Geometric existence and general cost are hand arguments. No independent review or priority verdict.

The ingredients of exposed sum faces and nested slack lifts are classical. See Hertrich and Loho [v4, Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=14) and Braun, Fiorini, Pokutta and Steurer [v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7). The [previous repair review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-repair/review.md) at `35eee18e0d32c7a92fa00fa2791ce2462f291a23` verifies a payment rule for a specified list. The argument here uses two exposed translations and the whole positive face, even when all descriptions and all preimages change.

The [opening independent review](../mf-check-banks/review.md) at `e88d46b42c17f94dfaf95b866ca3c144477e4e36` confirms the outer bound used in (1), excluding this reduction. The low-dimensional image comparison above is pinned at `d7cb3d6e531cc8a5446fe14d4a2821b5473c1153`. The replay used 10,736 presentations of 10,512 distinct sums and checked 336,384 shifted slacks, 376 changes from an old optimizer and 36 samples of the intersection. Lean 4.19 at trust zero reported only `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-switch
python3 -B "$d/faces.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Switch.lean")
node graph/github_math.cjs "$d/cost.md"
node --test graph/test_markdown_math.cjs
```
