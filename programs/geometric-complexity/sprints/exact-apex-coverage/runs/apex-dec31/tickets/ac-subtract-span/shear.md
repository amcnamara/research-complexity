# Two copies force large loss throughout the convex wire span

**Negative answer for [faces](../../../../../../OBLIGATIONS.md).** Starting from **any** exact cover of size $s$, a change of size $`O(s+\log k+j)`$ produces an exact cover on which even a separate globally convex linear combination with arbitrary real coefficients for each word cannot give the proposed small loss. Here convexity is a condition on the resulting function. Coefficients need not be nonnegative, and their number and magnitudes are unrestricted. The parameter $`j\ge0`$ is an integer controlling the loss. No lift assumption is used.

This is a structural obstruction for the **supplied graph**. No small exact cover is presumed. The transformation also applies to covers of exponential size, which suffice to refute the universal statement. It leaves open the cost of finding a different presentation with the desired geometry.

## 1. Prices, faces and the test

Use the [fixed graph model](../../../../SPRINT.md). For a binary word on $k$ bits write $`c_X=(0,p(X))`$, where $p$ lists the bits and the distinct pair products, $`e=(1,0)`$, and $`H_X=e-c_X`$. Each graph starts from the real coordinates $`(a,y)`$ and zero, and uses binary additions and maxima with arbitrary sharing. Count every physical gate once, including unused gates. Support functions are those of the wire slope polytopes. Denote their real linear span, including the raw inputs, by $`V(G)`$. A globally convex element is the support of a polytope since it is homogeneous and piecewise linear with finitely many parts.

Take $`n=4\lfloor k/4\rfloor=4r\ge4`$. Use $`2r`$-sets $X,B$ on the first $n$ bits, extended by zeros. Write $`c=2r-1`$. The [balanced rows](../ac-subtract/layers.md#2-directional-width-and-the-jensen-gap) $`w_B`$ have height $`r^2`$, singles $c$ on $B$, pairs $-2$ within $B$, spare singles $-1$ and all other entries zero. A mark for $X$ has $`|B\cap X|=r`$. Let $`z_X`$ be the uniform mean of its marks. For any polytope $M$ put

```math
 J_X(M)=\mathbb E_{B\mid X} h_M(w_B)-h_M(z_X),\qquad
 W_X(M)=h_{M^{z_X}}(e)+h_{M^{z_X}}(-e).                                  \qquad (1)
```

Superscripts denote complete maximizing faces. The width $`W_X(M)`$ dominates $`\lambda`$ for any segment of difference $`\lambda H_X`$ in that face, $`\lambda\gt0`$.

**Theorem.** For any graph $G$ of size $s$ with $g$ physical maxima, put

```math
       m=s+j+5+2\lceil\log_2 n\rceil,\qquad A=2^m.
```

There is a graph $`G'`$ of size at most $`8s+2m+2`$, with $`2g+1`$ physical maxima, preserving exact coverage in the forward direction. Simultaneously for every balanced $X$ and **every** support function $`h_M\in V(G')`$,

```math
                        J_X(M)\ \ge\ \frac{Ac}{8}\,W_X(M).              \qquad (2)
```

In particular, $`Ac/8\gt n^2`$. No eligible body in this span works for **any** balanced word at the proposed threshold $`n^{2-2\delta}\lambda`$ for any $`\delta\gt0`$. This applies with unlimited lists and lifts. If polynomial covers exist, the obstruction already occurs in polynomial covers by setting $`j=0`$.

## 2. The graph and every intermediate wire

Write $`T(w)=y_1-y_2`$ on two free singles. Use two maps of prices

```math
      S_\pm(w)=w+A(\pm T(w))_+e,\qquad u_+=\max(u,0).
```

Use one copy of the old graph on each map. The maps describe the functions mathematically. To stay within the gate model, form $`Ay_1,Ay_2`$ by $`2m`$ doublings, take $`R=\max(Ay_1,Ay_2)`$ and form $`a+R`$ once. Represent a value by the difference of a pair of wires. For the shifted heights the two pairs are

```math
                         (a+R,Ay_2),\qquad(a+R,Ay_1).
```

For every other input use itself and zero. Add pairs componentwise. For a maximum of $`(x,f),(y',g')`$, use

```math
                     \big(\max(x+g',y'+f),\,f+g'\big).
```

All second components are linear. A first component is the old support evaluated at the corresponding shifted price plus that linear second component. The two sums before a maximum are also a pulled-back input plus a linear form. Thus every intermediate wire, including shared doublings and all unused gates, is accounted for. There are at most four gates per old gate in each copy, and only one maximum per old maximum in each copy.

In particular if $`F_i`$ are the old wire supports, every $`h\in V(G')`$ has a representation

```math
 h(w)=L(w)+b(T(w))_+
       +\sum_i\big(\alpha_i F_i(S_+(w))+\beta_i F_i(S_-(w))\big)         \qquad (3)
```

with $L$ linear and arbitrary real coefficients. This includes $R$ because $`R=Ay_2+A(T(w))_+`$. In fact all the terms belong to the span. Nothing in (3) permits an independent change of coefficients on the two sides of $`T=0`$.

On each open side of $`T=0`$ one copy agrees with the old graph up to linear shifts in a neighborhood. Hence every old nonpoint maximum face there still gives a nonpoint maximum face. Simultaneous old and new generic prices with $`T\ne0`$ are dense on each simple wall. Only finitely many proper hyperplanes in it are excluded, and $T$ is horizontal whereas the wall normal has height one. The union of nonpoint maximum loci is closed, by finiteness of the graph and of the vertex sets. This proves preservation on every required price. It uses no positive lower bound on any margin and no rule for choosing among several witnesses.

## 3. Proof of the loss bound

Fix $X$, abbreviate $`z=z_X`$, and put $`P=M^z`$. A marked row selects independent uniform $r$-sets from $X$ and its complement in $`[n]`$. Thus $`T(z)=0`$, and $`T(w_B)`$ equals $c$ and $`-c`$ with the same probability $p$ for each sign. We have $`p=1/4`$ if the two positions lie in different halves and $`p=r/(2(2r-1))`$ otherwise. In particular $`p\ge1/4`$.

For any polytope $K$ and fixed direction $v$,

```math
                h_K(z+\epsilon v)=h_K(z)+\epsilon h_{K^z}(v)
```

for all sufficiently small positive $`\epsilon`$. Strict gaps to excluded vertices persist. Also $`S_\pm(z+\epsilon v)=z+\epsilon S_\pm(v)`$. Taking the one-sided directional derivative of (3) gives

```math
 h_P(v)=L(v)+b(T(v))_+
       +\sum_i\big(\alpha_i f_i(S_+(v))+\beta_i f_i(S_-(v))\big),         \qquad (4)
```

where $`f_i`$ is the support of the old wire face at $z$. No interchange with a uniform limit over graphs or prices is needed.

Write $`l_i,u_i`$ for the smallest and largest heights in that old face, and $l$ for the smallest height of $P$. Define

```math
 \begin{aligned}
   \Delta_+ &=\sum_i\alpha_i(u_i-l_i),\qquad
   \Delta_- =\sum_i\beta_i(u_i-l_i),\\[0pt]
   l &= L(e)+\sum_i(\alpha_i+\beta_i)l_i,\qquad
   W_X(M)=\Delta_++\Delta_- .
 \end{aligned}                                                         \qquad (5)
```

The second line follows by evaluating (4) at $`\pm e`$. The two signed sums in the first line need no individual sign assumptions.

**A secant on a marked row.** Every old vertex has nonnegative integer entries and sum at most $`2^s`$ by induction, including repeated inputs. For $`C_0=2^s n^2`$ the absolute value of its pairing with $`w_B`$ is at most $`C_0`$. Consequently the function $`v\mapsto f_i(w_B+v e)`$ is affine of slope $`u_i`$ for $`v\gt2C_0`$, and of slope $`l_i`$ for $`v\lt-2C_0`$. Distinct heights differ by at least one, so a competing height cannot offset the difference by its intercept. This bound is applied **before** any signed summation.

Put $`D=Ac/2\gt4C_0`$. For a row with $`T(w_B)=\sigma c`$, $`\sigma\in\{+1,-1\}`$, write $`Y(v)=h_P(w_B+ve)`$. On $`[-D,-D/2]`$ the copy indexed by $`\sigma`$ sees the height parameter $`v+2D\ge D`$ and the other sees $`v\le-D/2`$. The transverse hinge stays constant. By (4) and (5),

```math
               Y(-D/2)-Y(-D)=\tfrac D2(l+\Delta_\sigma).                 \qquad (6)
```

Choose a single point $`p_0\in P`$ of height $l$, common to all rows. Convexity and (6) imply

```math
 \begin{aligned}
 h_M(w_B) &\ge Y(0)\ge 2Y(-D/2)-Y(-D)\\[0pt]
          &= Y(-D)+D(l+\Delta_\sigma)\\[0pt]
          &\ge p_0\cdot w_B+D\Delta_\sigma .
 \end{aligned}                                                         \qquad (7)
```

On the remaining rows use $`h_M(w_B)\ge p_0\cdot w_B`$. The mean of these linear values is $`p_0\cdot z=h_M(z)`$. Hence

```math
              J_X(M)\ge pD(\Delta_++\Delta_-)
                         \ge (Ac/8)W_X(M).
```

The equality of the two sign probabilities is what permits completely arbitrary signed coefficients. In particular making one of the signed jumps negative cannot lower this bound.

## 4. A true wall at the mean and all nearby contacts

For a word $Z$ with spare bits allowed, a direct count gives

```math
 H_Z\cdot w_B=(|B\cap Z|-r)^2+|Z\setminus[n]|.
```

Thus $z$ lies in the **closure** of the simple contact wall for $X$. Exactly $X$ and $`[n]\setminus X`$ tie the apex there. Indeed each half must have constant membership of $Z$ or an exchange of one selected position within the half changes the intersection size. The spare positions are absent and precisely one entire half must be present. The mean is not a simple wall price.

To see the nearby contacts, take a second price assigning single coefficients $+1$ on $X$ and $-1$ elsewhere, pair coefficients zero and height $`|X|`$. It ties only $X$ with the apex. Small positive mixtures with $z$ remain on that simple wall with strict positive margins tending to zero. Arbitrarily small relative perturbations there can avoid every proper exceptional hyperplane and can use either sign of $T$ near $z$. On the plane $`H_X^\perp`$ the two linear forms $T$ and $`H_{[n]\setminus X}`$ are independent because the difference of the two balanced displays has a nonzero pair entry. Choose either sign of $T$ with the complementary gap positive, and perturb $z$ in that direction. All other gaps are already strict.

For an exact cover, on approach to $z$ a subsequence has one fixed maximum and one fixed nonpoint exposed face with tied differences parallel to $`H_X`$. That entire face lies in its face at $z$. Its endpoints are lattice points, with height difference at least one. The estimate (2) thus applies to actual exposed segments. It bounds a real cost of their presence, even when the sharing pattern, last comparison and simultaneous witnesses could all vary on approach.

**Full family versus a restricted test.** A single hinge $`\max(a,p(X)^\top y)`$ covers the contact for that word at every transverse price and has unit length and zero Jensen gap there. Taking this one hinge alone is only a proper-wall control. The family consisting of one such separate comparison for **every** word, with their input linear forms made by additions, is a full exact cover of finite size at most $`O(2^k k^2)`$. It has no operation combining the comparison outputs. Applying the theorem to that family gives unconditional examples. Applying it just to the single hinge exhibits the two complementary pieces directly. Modulo linear functions they are $`\max(0,\pm AT,H_X\cdot(-w))`$ since it suffices to subtract the unshifted height from each shifted support. The unshifted hinge can no longer lie in the span, by (2).

## 5. What the obstruction permits

The [physical slot example](../../reports/mask-loss.md) at `10b6e25713cf6b11665415368f78b72c6abbd4c2` uses pairs to preserve **each** old function as a difference. Its identity (3) therefore preserves the old span. Here only the two pullbacks are supplied. Each agrees with the original on one side, and no fixed global linear readout can reverse this change for the unsplit example.

The chamber fan of this particular construction still refines that of the original graph. On either open side one copy realizes the old functions up to linear terms. The transverse comparison separates the sides. Thus the old unsplit hinge may remain linear on each new chamber even though it is absent from the new span. The conclusion in (2) is for the question's wire span. A proof for **all** convex functions linear on the chambers requires a separate argument.

Exact coverage still gives the [exact subtraction identity](../ac-subtract/flags.md#budget-and-identity) for the sum of all new physical maximum polytopes once each. No cost for the residual intersection is assumed. The [arbitrarily precise failures](../ac-subtract/caps.md#2-a-simultaneous-adverse-test) cannot replace the exact coverage premise in the argument producing a segment at $z$. The geometric inequality itself holds even for graphs that miss contacts. Every gate of the supplied graph is transformed, so one may also include the [exponential irrelevant bends](../../../../TRANSFER.md#failure-test-for-b) before transformation. On a fixed horizontal price one copy stays unchanged up to linear terms along the entire height line. The construction adds no restriction on old fan-out, number of witnesses or depth.

The [layer transfer](../ac-subtract/layers.md#2-directional-width-and-the-jensen-gap) still applies if a small list with cheap lifts and small loss can be supplied by a different presentation. Neither a claim about minimum graphs nor an unrestricted lower bound on $`L(k)`$ follows from this obstruction.

## Evidence

The hand proof above and [Shear.lean](Shear.lean) concern the same one-graph test. The eight Lean reports cover the extreme slopes and secant of the signed combination, midpoint bound, width identity, weighted averaging and pair identities. Axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. Geometric interpretation, the row law, graph induction, coverage and asymptotics are hand arguments. Earlier project citations use `4c1e2fe2871d3ac57cf2c83585a611d4b0bd1709` unless pinned separately. Author candidate pending independent review. Priority is open.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-subtract-span
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Shear.lean")
node graph/github_math.cjs "$d/shear.md"
```
