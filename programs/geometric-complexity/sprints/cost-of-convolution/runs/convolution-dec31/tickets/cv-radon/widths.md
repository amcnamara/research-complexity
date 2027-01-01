# What exact lengths alone force

**Author candidate for the pin question.** Keep one pair of polytopes $R,Q$ with real lifts of $b,a$ inequalities. Affine equations are free. The fibers can be unbounded. The pair is fixed before all real directions and must be exact, with all ties. Allow both bodies and both presentations to change when taking a minimum. Write $`p_x`$ for the singles and distinct pair products of a binary word $x$ of length $n$, $`C_n=\mathrm{conv}\{p_x\}`$, $`D=n(n+1)/2`$, and $`V(C)`$ for the original minimum total row count at $R=C+Q$. Assume $`n\ge2`$.

The [interval audit](audit.md) shows which information is supplied if both ends are given. Keep **only the length**, at the correct scale of the normal. Write $`w_K(v)=h_K(v)+h_K(-v)`$ for this width. We study the weaker requirement

```math
 w_R(v)-w_Q(v)=w_{C_n}(v). \qquad (1)
```

Three conclusions have different hypotheses.

* Even on one small patch, (1) forces $`2(a+b)\ge V(C_{n-1})`$ and $`b=\Omega(D\log D)`$. This uses no premise that $`h_R-h_Q`$ is convex. The bound charges specific surviving rows on both sides.
* If the difference of supports is the support of a convex polytope $K$ and (1) holds everywhere, then $`K=t+\alpha C_n+\beta(-C_n)`$ with $`\alpha,\beta\ge0`$ and $`\alpha+\beta=1`$. In this case $`a+b\ge V(C_{n-1})`$. Keeping singleton versus nonsingleton at one specified type of tie even forces $`\beta=0`$.
* The convexity premise can fail on inexpensive examples even with exact widths and closed projected intervals in **every** direction. The information loss in (1) concerns the midpoint, which can vary nonlinearly in the direction.

These are lower requirements for weaker observations. They do not increase the known order of growth on the original problem.

## A patch and two actual faces of each lift

Fix a direction $u$ whose value on $`p_x`$ is

```math
 -x_n-\sum_{i\lt n}x_i x_n=-x_n\Big(1+\sum_{i\lt n}x_i\Big).
```

The whole zero face has $`x_n=0`$. Its opposite is the single all-ones word of value $-n$. Let $L$ drop all coordinates involving the last bit, let $`p_*`$ be the remaining all-ones vertex, and put

```math
 K_+=F_K(u),\qquad K_-=F_K(-u),\qquad H_K=L(K_+)+(-L(K_-)).
```

It suffices to require (1) at $u$ and at $`u+sL^\top v`$ for each real $v$ in the smaller space and arbitrarily small positive $s$ for that $v$. Normalizing these directions to unit length gives the same premise by homogeneity. Even an arbitrarily small relatively open neighborhood of $u$ in this affine slice suffices.

For each fixed perturbation, on a sufficiently short positive ray the support of a polytope equals its initial value plus $s$ times the support of the exposed face in the perturbation direction. There are finitely many vertices and each strict loser has a positive gap at the base. This argument retains every tie. Apply it simultaneously to both signs and all three bodies. Subtract (1) at $u$. The slope of the width is $`h_{H_K}(v)`$ because the second sign reverses the perturbation as well as the base. Equality for every $v$ and separation imply

```math
 H_R=(C_{n-1}-p_*)+H_Q. \qquad (2)
```

Here and below a minus before a point denotes translation. For a lift of $K$ denote by $`r_K^+,r_K^-`$ the numbers of rows **not identically tight** on the two preimage faces. Each preimage face is given within the feasible set by setting its identically tight rows to equality. Indeed a point strict on every remaining row exists by averaging. Extending a short segment through it away from any feasible point satisfying those equalities would improve the exposing functional if that point were outside the face. This proof does not require a lift vertex or a known support value.

The cost upper bound for each $`H_K`$ in (2) is $`r_K^++r_K^-`$ by the product of the two preimage faces and an affine image. Charge even a shared row twice if it survives twice. Translation costs no inequalities. Thus **for every original pair meeting the patch test**, after any redesign,

```math
 \begin{aligned}
 2(a+b)&\ge r_R^++r_R^-+r_Q^++r_Q^-\ge V(C_{n-1}),\\[0pt]
 2b&\ge r_R^++r_R^-\ge
 \lfloor (n-1)/2\rfloor\log_2\big(\lceil (n-1)/2\rceil!\big).
 \end{aligned} \qquad (3)
```

The last inequality uses the [independently checked positive face bound, parts 1–2](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` for $`n\ge3`$, and is trivial for $n=2$. It grows as $`\Omega(D\log D)`$. Relabeling gives the requirement for every last bit in the **same** pair under full (1). Summing these requirements as if their rows were disjoint has no justification. At a single direction without perturbations only a scalar equality would be available.

## Why an actual convex body with these widths is rigid

Here $`K+(-K)=C_n+(-C_n)=W`$ by equality of all widths. We prove the stronger statement that each polytope summand of $W$ is a translate of $`\alpha C_n+\beta(-C_n)`$, with both scales in $[0,1]$. The general edge-dependence method is classical. Compare [Padrol and Poullot v5, Lemmas 2.1.2 and 2.1.4](https://arxiv.org/pdf/2512.05307v5#page=6) for closure along cycles. The argument below checks which cycles actually exist here.

**Three prescribed labels.** For any distinct words $i,k,j$ there is an exposed segment $`[p_i,p_k]`$ with opposite face exactly $`\{p_j\}`$. To see this, two bit positions distinguish the three words. Pick a nonconstant bit and separate the two words agreeing there by a second bit. Let the three occupied corners of the resulting square be $A,B,C$ in word order. Functions on these four corners are spanned by a constant, the two bits and their product. Give $A,B$ value zero, $C$ value $-2$, and the unused corner value $-1$.

On the three occupied corners consider respectively minus the Hamming distance from $i$, minus the distance from $k$ and plus the distance from $j$, using **only the remaining bits**. Each is affine in those bits. The three corners are affinely independent, so their coefficient lists, including the constants, are the restrictions of an affine list in the selected two bits. Its evaluation is quadratic at most, hence affine in the displayed coordinates. Adding a sufficiently small positive multiple preserves the strict gaps between corner levels on the finite cube. On the two top corners only $i,k$ retain zero and on the bottom corner only $j$ retains $-2$. The constant in the exposing score is immaterial. This proves the stated face pair, including $n=2$.

Consequently all $`p_i-p_j`$ for $`i\ne j`$ are vertices of $W$, and for each fixed second index every two of them are joined by an edge. Negation proves the same for each fixed first index. There are no other vertices since zero is a midpoint of opposite nonzero differences. Distinct unoriented pairs give nonparallel chords. Indeed a nonzero scalar ratio between two binary differences must be $`\pm1`$. Orient them equally. The single differences fix both values of every changed bit. A product with one changed bit then fixes each unchanged bit. Compare the [earlier direct-image observation](../../../../LITERATURE.md#geometric-satake-and-its-moment-polytopes).

**A shared splitting.** In any decomposition $W=K+J$ let $`x_{ij}`$ be the $K$ part of $`p_i-p_j`$. This part is unique, since exposure of a vertex forces both summand faces to be singletons. Each edge splits into parallel segments or points. More explicitly, fixing a point in the other summand face puts a translate of the first face in the edge. The two endpoint splits occur at the same respective ends of both segments. Hence, for distinct indices,

```math
 x_{ij}-x_{kj}\in[0,1]\,(p_i-p_k),\qquad
 x_{ij}-x_{il}\in[0,1]\,(p_l-p_j).
```

Here $`[0,1]\,v`$ denotes a segment of multiples. Within each fixed column the three edge differences of any triangle sum to zero. Nonparallel consecutive chords force all three fractions to coincide. All edges in the column therefore have the same fraction $`\alpha_j`$. The same argument gives a fraction $`\beta_i`$ in each row. On four distinct labels, comparing the two differences of differences gives

```math
 (\alpha_j-\alpha_l)(p_i-p_k)
   =(\beta_i-\beta_k)(p_l-p_j).
```

Both sides vanish by nonparallelism. There are at least four labels, so for any two columns one can take two other rows, and conversely. Thus the scales are global. The residual $`x_{ij}-\alpha p_i+\beta p_j`$ is constant in each row and each column, hence constant on the connected array with its diagonal removed.

Every vertex of $K$ occurs in these splits, by taking a uniquely exposing direction avoiding the finitely many tie hyperplanes of $J$. Finally, the hull of $`\alpha p_i-\beta p_j`$ for $`i\ne j`$ equals $`\alpha C_n+\beta(-C_n)`$. For each nonconstant price the top and bottom labels are distinct, so both hulls have equal support, also when one scale vanishes. Constant prices have the same value on both hulls. This proves the summand assertion. For a body of the specified widths, $`w_K=(\alpha+\beta)w_{C_n}`$ gives $`\alpha+\beta=1`$.

**Price consequences.** If $`R=K+Q`$, then for at least one of $`u,-u`$ the $K$ face projects, up to translation and nonzero scalar, to $`C_{n-1}`$. Use $u$ when $`\alpha\gt0`$ and $-u$ otherwise. Its two preimage faces in the lifts thus force $`r_R^\pm+r_Q^\pm\ge V(C_{n-1})`$ for the chosen sign. One sign works for every relabeling of the selector. If $K$ is also required to have a singleton face at $-u$ as $`C_n`$ does, the term $`\beta(-F_{C_n}(u))`$ in that face forces $`\beta=0`$. Translation remains free for this cost. A scalar incidence value of one at an endpoint does not itself certify a singleton face.

## Where the stronger inference fails

Take the square $`S=[-1,1]^2`$, $`T=\mathrm{conv}\{0,e_1,e_2\}`$, $R=S+T$ and $Q=-T$. Separate product lifts cost at most $`4+3+3=10`$ rows altogether. The triangles have identical widths in every direction, so (1) with target $S$ holds everywhere and the projected answers are closed intervals of the right lengths. Yet $`h_R-h_Q`$ is zero at both negative unit axes and one at their sum. It violates subadditivity and cannot be the support of any convex body. Thus the summand assertion cannot be imposed on arbitrary virtual width data. The full located interval test rules this example out.

This distinction leaves the unrestricted gap precise. For arbitrary additions, one would have to charge the rows surviving simultaneously in (3), or give another lower requirement on the shared pair that exceeds the known order. No premise supplies new rows just because another pin or another real normal is tested.

## Verification boundary

[Lean](Rigidity.lean) checks nonparallelism from separating binary literals whose products have linear difference readouts, the full common-scales argument from the two segment premises, and scalar slope cancellation. The literals are bits and complements, so each product is affine in singles and pair products, including repeated indices. The correspondence with the geometric labels, the exposure and splitting arguments, equality of supports, all row counts and application of the prior result are hand proofs.

[Finite tests](checks.py) check $935$ closed, $605$ singleton and $935$ reversed interval samples with sign reversal, $384$ remaining-bit tests at the four corners, $4158$ last-bit and count cases through $n=64$, and six supplied square and triangle rows. These checks concern only the displayed identities and finite examples. The [sprint controls](../../../../controls.py) separately returned $2166$ planar, $1125$ interval and hidden-cube comparisons and the reported distinct chord counts through $n=7$.

From the repository root, using the pinned Lean 4.19.0 and adjacent Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
t=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-radon
python3 -B "$t/checks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Rigidity.lean")
```

Each of `literalChords`, `commonScales` and `slopeBalance` printed only `propext`, `Classical.choice` and `Quot.sound`. The result has no independent verdict or priority claim.
