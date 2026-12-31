# Even the common normal fan can force large loss

**Full-cover counterexample.** Enlarge the [signed wire span test](shear.md) to **all** polytopes whose supports are linear on every chamber of the common normal fan of the actual wires. This permits a separate linear rule on each chamber subject to global convexity. There are exact covers for which every such body has large loss at every balanced word, even with no list or lift cost limit.

The two constructions have different costs. [Two height shifts](shear.md#2-the-graph-and-every-intermediate-wire) work for the wire span with linear overhead on **any** supplied cover. The graph here is explicit and exponential in $k$. It tests what can follow from full coverage and the fan alone.

Use $`n=4\lfloor k/4\rfloor=4r\ge4`$, $`c=2r-1`$ and the [same rows and notation](shear.md#1-prices-faces-and-the-test). Write $`J_X(M)`$ for the mean support on marked rows minus the support at their mean $`z_X`$ and $`W_X(M)`$ for the range of heights in $`M^{z_X}`$. For any power of two $`A\ge1`$ a graph of size $`O(2^k k^2+\log A)`$ satisfies

```math
                      J_X(M)\ \ge\ \frac{Ac}{64}W_X(M)                   \qquad (1)
```

for every balanced $X$ and every convex support linear on its wire chambers. In particular choose $`A\ge128 n^2`$. Any positive segment of difference $`\lambda H_X`$ in the exposed face forces loss greater than $`n^2\lambda`$. The proposed transfer fails before payment for a list or a lift. This statement about a supplied graph gives no lower bound on the minimum $`L(k)`$.

## 1. Two differently ordered pyramids

For each pair of complementary balanced words $`X,Y=[n]\setminus X`$ use one block, ordering each pair once. Both words have zero spare bits. As functions on prices $w$ abbreviate

```math
              x=-H_X\cdot w,\qquad y=-H_Y\cdot w,\qquad t=A(y_1-y_2).
```

Here $`y_1,y_2`$ denote the first two input singles, independent of the notation $y$ for the second gap. The block has **all prefixes** of the following two maximum chains, evaluated from the left.

```math
                \max(-t,0,x,y),\qquad \max(t,0,2y,x).                   \qquad (2)
```

Add $`A(y_1+y_2)+2a`$ to each arm. All coefficients become nonnegative integers. These linear inputs use just additions, including shared doublings for the two large multiples. Each displayed chain uses three binary maxima, and common initial comparisons can be shared across pairs. For every word $Z$ outside the balanced family use the single comparison $`\max(a,c_Z\cdot w)`$. No comparison combines the outputs of different blocks. This gives the stated cost.

For $`t\ge0`$ the first chain ends in $`\max(0,x,y)`$ modulo its translation. For $`t\le0`$ the second ends in $`\max(0,2y,x)`$. Thus either simple contact $`x=0\gt y`$ or $`y=0\gt x`$ produces a nonpoint maximizing face. This holds on the whole wall, with arbitrarily small margins, including the transition $`t=0`$. The remaining comparisons cover every other word. This is exact coverage by one graph, so the [exact subtraction identity](../ac-subtract/flags.md#budget-and-identity) holds for its physical aggregate.

An individual terminal polytope in (2) is a tetrahedron up to translation in its three-dimensional span. Its six edge directions constrain any convex support linear on its own fan to be a translated nonnegative multiple of its support. Indeed on adjacent vertex chambers the two gradients differ by a nonnegative multiple of the corresponding edge, by continuity and convexity. Around a triangular face the three multiples must be equal by linear independence of two edges. These triangles connect all edges. This standard pyramid property by itself does **not** treat the fan of the two tetrahedra and all the prefixes, which can allow many more functions.

## 2. Localization at the actual mean

The two words share the same marks and mean. At $`z=z_X=z_Y`$ one has $`x=y=t=0`$. For every other word the apex gap is strictly positive, by the [exchange argument](shear.md#4-a-true-wall-at-the-mean-and-all-nearby-contacts). Each of the two open simple walls approaches this price with either sign of $t$. At this mean **every other block** has only the transverse choice between $`\pm t`$ and zero in its exposed faces. All its other arms are strictly excluded. Every unpaired comparison exposes a point. Thus the local fan, disregarding linear terms, is exactly the pullback of the fan of the six prefix functions in (2). The prefix list includes both transverse hinges.

Let $`\pi`$ send a direction to the three values $`(x,y,t)`$ above. It is onto. A pair coordinate internal to each balanced half separately detects its gap, and $t$ involves singles alone. These coordinates exist even for $`r=1`$. Put $`P=M^z`$. Then for some linear form $L$ and a support function $H$ on three-dimensional space,

```math
                        h_P(v)=L(v)+H(\pi v).                            \qquad (3)
```

Moreover $H$ is additive on any two directions on which **each of the six prefixes is additive**.

Here are details of the compatibility step. At $z$, every wire support has directional derivative equal to the support of its face. Their linearity chambers are the incident chambers translated to directions at $z$, since strict gaps persist for small positive motions. If two directions give equality in subadditivity for all the face supports, then each face has a vertex attaining in both directions. In fact the subface exposed by the sum consists precisely of the joint maximizers. A small common generic perturbation of the sum selects one such vertex on every face simultaneously. The closed chamber for these choices contains both directions. Hence the derivative $`h_P`$ is additive there. Equivalently, lift that chamber by a small positive displacement from $z$ into an original wire chamber and use linearity of $`h_M`$ on its closure.

For a direction in $`\ker\pi`$ and its negative this gives zero width on $P$. Subtracting any point of $P$ puts all differences in the image of $`\pi^\top`$. The inverse in that image gives (3). Every instance of additivity of the six prefixes lifts to additivity for the old face supports, since the only remaining local functions are linear terms and the same transverse hinges. Subtracting $L$ preserves the equality. This proves the claimed three-dimensional condition without a simplicity or independence hypothesis on the full fan.

## 3. A width inequality for the six prefixes

Define

```math
 \begin{aligned}
 \omega &= H(0,0,2)+H(0,0,-2),\\[0pt]
 f(u,v)&=H(u,v,0),\\[0pt]
 g_+(u,v)&=H(u,v,2)-H(0,0,2),\\[0pt]
 g_-(u,v)&=H(v,u/2,-2)-H(0,0,-2).
 \end{aligned}
```

For $`|u|,|v|\le1`$, each centered slice $`g_+,g_-`$ is convex and linear on the regions of the same two planar functions

```math
                         \max(0,u),\qquad \max(0,u,v).                    \qquad (4)
```

Indeed on the first slice the first chain has prefix values zero and (4), while **all three** prefixes of the second chain equal two, even when $`2v=2`$. On the other slice the roles reverse because the second gap coordinate is $`u/2`$. All linearity regions in (4) contain the origin in their closures. Restriction of a common linear functional on the three-dimensional chamber is affine on the slice, with the constant removed by centering.

For a centered function $g$ write $`w_g(q)=g(q)+g(-q)`$. Denote the coordinate directions by $i,j$ and their sum by $d'$. For either slice,

```math
                       w_g(d')=w_g(i)\ge w_g(j).                         \qquad (5)
```

In the region $`u\ge0,\ u\ge v`$ linearity gives $`g(d')+g(-j)=g(i)`$. In the negative quadrant $`g(-d')=g(-i)+g(-j)`$. These imply the equality. Convexity at the midpoint of $`d',-i`$ and linearity on the half-ray through $j$ give $`g(j)\le g(d')+g(-i)`$. This proves the inequality.

For a fixed planar price $q$ and transverse coordinate $`b=\pm2`$, subadditivity in the two directions gives

```math
       H(q,b)-H(0,b)\ \le\ f(q)\ \le\ H(q,b)-H(0,b)+\omega .             \qquad (6)
```

Here zero in $`H(0,b)`$ is planar. Apply (6) also at $`-q`$. Write $`U=w_f(i), V=w_f(j), D=w_f(d')`$. By (5) and (6),

```math
 \begin{aligned}
 U &\le w_{g_-}(j)+2\omega \le w_{g_-}(i)+2\omega \le V/2+2\omega,\\[0pt]
 V &\le w_{g_+}(j)+2\omega \le w_{g_+}(i)+2\omega \le U+2\omega,\\[0pt]
 D &\le w_{g_+}(d')+2\omega = w_{g_+}(i)+2\omega \le U+2\omega .
 \end{aligned}                                                         \qquad (7)
```

In the first line a unit primary displacement on the second slice is only half a unit in the second coordinate of $f$. Homogeneity gives its half-width. It follows that $`U\le6\omega`$ and $`D\le8\omega`$. This is the cost of admitting both contact directions in the two different planar fans. It holds for every compatible support, independently of the number of available chambers elsewhere.

## 4. From the local width to loss

Since $`\pi e=(-1,-1,0)`$, equation (3) gives $`W_X(M)=D`$. Every marked row maps to $`(0,0,t)`$, with $`t=Ac,-Ac`$ each of probability $`p\ge1/4`$, and zero otherwise. By (3), $`h_M\ge h_P`$ and $`L(z)=h_M(z)`$. Using homogeneity,

```math
                 J_X(M)\ \ge\ p\,\frac{Ac}{2}\,\omega
                       \ \ge\ \frac{Ac}{64}\,D .
```

This proves (1). In contrast, replacing $`2y`$ by $y$ in the second chain makes the low-loss support $`\max(0,x,y)`$ linear on all chambers. On each transverse half it agrees with one translated terminal function. It exposes the required segments and has zero loss on the common marks. A single pyramid, or merely counting the number of pieces in a split wall, misses this distinction.

### Controls and cost limits

* There is a small proper-wall test using just one balanced pair. It has the same obstruction at that mean. It misses other simple contacts on generic open patches. For example at a simple unpaired wall with $`t\ne0`$ the other two gaps are strictly negative and neither chain has a nonpoint face. The full graph explicitly includes all the other words.
* A witness can be a last comparison with shared suppliers. On $`t\gt0`$ at the simple $Y$ wall the first chain's terminal comparison is the only useful maximum there, away from other exceptional hyperplanes. It may be placed last and the same sum of earlier wires added to both of its arms. Their difference is unchanged and this operation adds no new chamber to the common fan. On the $X$ wall on that side its preceding comparison and the terminal one both have nonpoint faces. Several witnesses are allowed throughout.
* The [unrelated folds](../../../../TRANSFER.md#failure-test-for-b) on height and the first single can be included with $`O(b)`$ extra gates for $`2^b-1`$ interior breaks. At every tested mean the height $`r^2`$ is strictly greater than the first single $`c/2\gt0`$. The first fold is strictly on its descending arm, giving a negative value. All later folds are strictly on their doubling arm. By the difference-pair formulas all added wires are locally linear there. No extra local fan is introduced.
* The [approximation examples](../ac-subtract/caps.md#2-a-simultaneous-adverse-test) allow every generic contact to be missed and cannot provide the required exposed segment. In this example both exact coverage and the high loss are proved directly. Giving the span a different basis, or allowing all chambers without charging their number, cannot fix the latter.

The example leaves open whether some **redesign** of comparable size always admits a small, jointly affordable list of low-loss supports. In particular the construction is not a size-preserving operation on an unknown polynomial family. The [wire span obstruction](shear.md) does have that transfer under a smaller readout class.

## Verification and attribution

[Fan.lean](Fan.lean) checks the complementary contacts and all six prefix values on the two slices. The theorem `ApexFan.ratio` proves the full three-dimensional inequality $`D\le8\omega`$ directly from subadditivity and additivity on pairs where all six prefixes add. In particular it checks the needed common regions by evaluating both chains on the relevant directions and sums. The final averaging inequality is separate. Ten axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The physical implementation, local fan reduction, balanced combinatorics and interpretation of the geometric inequalities remain hand proofs.

The general pyramid property is recorded in [Wang and Yost, v4, Theorem 1.1(1)](https://arxiv.org/pdf/2102.10868v4#page=2). Compare [Castillo et al., v3, Theorem 3.3 and following discussion](https://arxiv.org/pdf/2009.07252v3#page=5) on weak summands and coarser normal fans. The argument uses direct inequalities for a **refinement** including every prefix. No external deformation theorem is a premise. Project citations use `4c1e2fe2871d3ac57cf2c83585a611d4b0bd1709` and the [first parent](shear.md) at `4c39ead3a19d7b08f3add3036c3397481c70ede2`. Independent review and priority are open.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-subtract-span
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Fan.lean")
node graph/github_math.cjs "$d/fan.md"
```
