# Both face inclusions can fail on selected closed normal cones

**EXCHANGE · Stronger adverse test.** Consider the [same fixed pair and price restriction](limits.md#setting-and-notation) with real lift sizes $a,b$ on $Q,R$. After seeing it, select $s$ prices with **more** than $k$ winning words each. Write $`A_i=R^{p_i}`$. One redesign costing at most

```math
a+b+2s(3b+2)
```

has the following properties simultaneously.

* At **every** price with exactly $k$ winners, the two old maximizing faces acquire the same Minkowski addition. In particular both inclusions in (1) hold.
* At **every** price $`u\in\bigcup_i N_R(A_i)`$, where $`N_R(A)=\{u:A\subseteq R^u\}`$ is closed, the new positive face and the expected sum of winning faces have equal objective value and **neither contains the other**.

This strengthens [the selected-cell failure](limits.md#4-all-exchanges-and-many-selected-limits). It needs no initial separation, no simplicity assumption on the enlarged face and no hypothesis that the original identity fails anywhere. It changes the negative faces at the selected prices. The [fixed-negative-face criterion](limits.md#3-one-extra-winner) is a separate statement. The test is structural and depends on the original lifts. It gives no starting pair or computational procedure.

## 1. An inclusion antichain suffices

Discard duplicates among the $`A_i`$ and keep only inclusion-minimal faces. This preserves the union of closed cones by reverse inclusion. In particular distinct retained faces are incomparable, even if their lists agree.

Fix a retained face $A$ and its chosen price $p$. By [the order and affine-hull argument](limits.md#1-the-nearby-tests-and-their-order) every price whose positive face contains $A$ has more than $k$ winners. Also $`d=\dim A\ge2`$ since its direction space $L$ contains the differences of the tied word vectors, which include three affinely independent points. At an eligible price $w$, $`R^w`$ has positive dimension by (1), even when the negative face is a singleton.

## 2. A pair of pyramids

Inside $L$ choose an orthonormal basis $`e_1,\ldots,e_d`$ such that $`e_1`$ exposes a unique vertex of $A$. This is possible by avoiding finitely many pairwise ties. All directions sufficiently close to $`e_1`$ share this property. Let

```math
D^\pm=\mathrm{conv}\left(\{\pm e_j:2\le j\le d\}\cup
 \{\epsilon(e_1\pm e_2)\}\right)
```

where the sign at the apex distinguishes the two polytopes. Write $`w_j=w\cdot e_j`$ and $`q=\max_{j\ge2}|w_j|`$. The common base has support $q$. If one apex wins, even in a tie, then

```math
q\le\epsilon(w_1\pm w_2),\qquad (1/\epsilon-1)q\le w_1 .
```

For a nonzero restriction to $L$ and $`0\lt\epsilon\lt1`$ this requires $`w_1\gt0`$. Choose $`\epsilon`$ small enough that all such normalized restrictions expose a unique vertex of $A$. Indeed after division by $`w_1`$ every transverse coordinate has magnitude at most $`\epsilon/(1-\epsilon)`$. Thus if $`A^w`$ is proper and positive dimensional, **only the common base can win**. The entire exposed faces of $`D^+,D^-`$ agree there.

In contrast at the two test directions

```math
v_\pm=e_1\pm(\epsilon/4)e_2
```

both apices beat the base strictly on their respective bodies. The difference $`h_{D^+}-h_{D^-}`$ takes values $`+\epsilon^2/2`$ and $`-\epsilon^2/2`$, respectively.

## 3. Restricting the changes to the required faces

For $`A\ne R`$ use the [cut from the replacement proof](limits.md#2-why-2-is-the-full-local-requirement-under-redesign). Take $`r\in\mathrm{relint}\,A`$ and let $F$ be $R$ cut by $`p\cdot x\le h_R(p)-\delta`$ with $`\delta\gt0`$ small enough to retain every vertex outside $A$. Choose $`M\gt c\gt0`$ with $`D^\pm\subseteq c(A-r)`$, possible by a relative ball around $r$. Set

```math
V=M(F-r),\qquad H_A^\pm=\mathrm{conv}(D^\pm\cup V).
```

For $A=R$ take $`H_A^\pm=D^\pm`$ directly.

* For $`R^w=A`$, all points of $`D^\pm`$ have value zero and $V$, if present, has strictly negative support. Thus the two exposed faces are precisely $`D^\pm`$.
* For $`R^w`$ incomparable with $A$, some winning vertex lies in $F$. The gap $`g=h_R(w)-w\cdot r`$ is positive, since equality would put $`A\subseteq R^w`$. Hence $`h_V(w)=Mg\gt cg\ge h_{D^\pm}(w)`$. The common term alone wins.
* If $w$ is eligible the only remaining case is $`R^w\subsetneq A`$. Then $`A^w=R^w`$ is proper and positive dimensional. Section 2 gives equal winning faces for the two pyramids. Joining each with the same $V$ retains equality, even at a tie of both terms.

No choice of preimages or compatibility of witnesses was used. For each retained face make these choices separately. Denote the family by $`\mathcal A`$. Take one pair

```math
R'=R+\lambda\sum_{A\in\mathcal A}H_A^+,\qquad
Q'=Q+\lambda\sum_{A\in\mathcal A}H_A^- .
```

At an eligible price all added faces match. At the representative $p$ for $A$, every other retained face is incomparable, so all other contributions match there too. The original scalar identity holds by continuity, the two new contributions for $A$ have support zero at $p$, and hence $`h_{R'}(p)=h_{U+Q'}(p)`$. On the two faces at $p$, the support difference at the test directions is

```math
h_{(R')^p}(v_\pm)-h_{U^p+(Q')^p}(v_\pm)
 =
 h_{R^p}(v_\pm)-h_{U^p+Q^p}(v_\pm)\ \pm\lambda\epsilon^2/2.
```

Choose one sufficiently large positive $`\lambda`$ to dominate both original absolute differences for every retained representative. There are only finitely many. This proves the two failures at each $p$ and throughout its original cell, where $`R^w=A`$ determines $`U^w,Q^w`$ and the same three cases apply.

## 4. The boundary and the charge

Let $`A\subseteq R^u`$. For all $`t\gt0`$, $`R^{u+tp}=A`$ by common maximization. Thus the new supports agree at $u+tp$ and the exposed faces there are incomparable. The new supports agree at $u$ by continuity. If one of the two faces at $u$ were contained in the other, the inclusion would persist at $u+tp$ for all sufficiently small positive $t$. Indeed the perturbed winning points of the first body still win at $u$ by finiteness of the vertex set. They would belong to the second body and attain its support at the perturbed price. This contradicts incomparability. The proof works in either direction, including at $u=0$. It never applies (1) at a larger tie.

The dimension $d$ is at most $b$. On the direction space of the original lift's affine hull, the common kernel of its $b$ inequality rows maps to zero under the linear part of the output by boundedness of $R$. Thus the output rank is at most $b$. Each pyramid uses $2d-1$ generators, the cut uses at most $b+1$ inequalities, and taking the convex hull of the two terms uses at most two more by [homogenization](limits.md#2-why-2-is-the-full-local-requirement-under-redesign). This totals at most $`b+2d+2\le3b+2`$ per sign. Products, equations and output scaling give the stated total, counting each physical row once.

## 5. Scope and attempts to falsify it

* A polynomial family of original cells can be selected after both original lifts. The new pair is fixed before **all** eligible retests. The attacked cones refer to the original positive body. This does not assert that polynomially many original cones cover all limits or that one final pair defeats every subsequent selection. It preserves hypothetical polynomial size, without preserving a fixed numerical budget or any uniformity guarantee. The disagreement at zero rules out a full sum for this changed pair.
* [cones.py](cones.py) tests $n=k=2$ with the positive prism $`U_2+[0,z]`$, where $z$ is one unused tag axis and the negative body is the segment. The chosen triangles include opposite ends over the same triple and a different triple. Use the rational axes $`e_a-(e_b+e_c)/2`$ and $`e_b-e_c`$ in word-coefficient coordinates on a triple $a,b,c$, apex scale $`1/4`$ and dilation four. For a two-word tie within the triple, the first axial price is at most half the absolute lateral price. If the lateral price is zero, the first is strictly negative. Thus this unnormalized version also excludes both apices. Cutting at gap one retains exactly the hull of the outside vertices, since the scores at adjacent prism vertices differ by at most one. The exact replay checks 150 eligible prices with all generating ties and 54 incidences with closed cones, including nested boundary faces. It finds gaps of both signs at magnitude $`1/16`$ there by a further price of 100 times the representative plus a test tilt.
* [Guard.lean](Guard.lean) checks the apex restriction inequality and both magnitudes by sign exchange in `cap` and `tilt`. These use only `propext`, `Classical.choice`, `Quot.sound`. The choice of basis, cuts, antichain, scaling, propagation to the boundary and resource accounting are hand proofs. See [the additional checks and sources](checks.md) for the other declarations and the finite example. Run `python3 -B cones.py` from this directory and `node graph/github_math.cjs "$d/closed.md"` from the root with the same ticket path as in that replay.
* **Reopening test.** A lower argument would have to charge what happens across more than any polynomial family of these changes or identify a necessary property of cheap representatives after further redesign. No such charge follows from either inclusion at a chosen exchange limit.
