# A forest of exact wall comparisons admits the outside prices

**The proposed treewidth implication fails, including on the specified balanced columns.** This is an author counterexample to a proposed upper bound on the level needed for exclusion. The [lower bound on the level](https://github.com/amcnamara/research-complexity/blob/0bc42c03e2ea1365e3260790fdeeb1fd3ab6b591/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports/local-choices.md) is unaffected.

The construction has $m$ ordinary high prices and one central high price. Each physical comparison changes its prescribed choice from the center on at most one ordinary row. Each of its two slacks separately has a similar property. An outside price comes from giving the center a small negative coefficient. Even when **all choice masses are marginals of one genuine probability on complete high choices**, the price and wire first moments can still have this defect.

## Statement and model

Use the [exact coverage model](../../../../SPRINT.md). Let $`N=1+k(k+1)/2`$, $`k\ge2`$, and write $`H_x=e-c_x`$, so $`H_x w=a-p(x)^\top y`$ at price $`w=(a,y)`$. Put $`\mathcal X=\{w:H_x w\ge0\ \forall x\}`$. A single graph on the raw prices and zero has binary additions and maxima with unrestricted depth, repeated inputs, fan-out and discarded wires, no output and no error. Each physical gate costs one. At every generic simple wall some physical maximum must expose a nonpoint face. We use all within-wire vertex differences in the genericity test.

A complete binary choice fixes one input per maximum, with one choice for all uses. Its weak cone is the set of prices where all chosen comparisons hold weakly after substitution. A choice is high if this cone is full dimensional and contained in $`\mathcal X`$. A prescription fixes up to $q$ maxima. Give each prescription a nonnegative mass and one vector of price and wire moments, zero at zero mass. Positive mass requires a high extension. The empty mass is one. Mass and vector each split additively on any further maximum within budget. Every vector obeys the input and sum equations and both inequalities at **every** maximum, with equality at the specified input on every prescribed gate.

**Theorem.** Given any exact cover of size $s$ and internal wiring treewidth $b$, and any integer $`m\ge4`$, there is another exact cover of size

```math
 S=O\big((s+1)mN\big(N(s+2)+\log(m+1)\big)\big)                              \qquad (1)
```

with treewidth at most $`\max(1,b)`$ after deleting the raw inputs and zero. For $`q=m-2`$ it admits the following empty prices in the stated system.

* For any fixed $`n=4r\le k`$ with $`r\ge2`$, **one graph** works for every balanced column, every $`1\le t\le n/8`$ and every constant $`C\ge1`$ in (4) of the linked note. The price for column $X$ has $`H_X w=-t^2/C`$.
* A version for every $`k\ge2`$ admits the price with height zero, first single one and all other entries zero.

The graph may depend on $n$ or on the version. It is fixed before the column and price. The table of moments can depend on the price. The argument uses no estimate on $L(k)$ and no external distributional theorem.

**Unconditional forest.** Start with a separate comparison between $a$ and the sum of coordinates of each word, using fresh addition trees. This is an exact cover of size $`O(2^k N)`$ with internal wiring a forest. The construction keeps a forest. At fixed $k$, (1) is $`O_k(m\log(m+1))`$, and the number of maxima is $`\Theta_k(m)`$. Thus even levels linear in the number of maxima up to a constant factor can fail. On unbounded sizes take $`m=2^k`$, giving $`\log(2+S)=O(k)`$ while $`q=2^k-2`$. For any absolute $`C_0,c_0\gt0`$, the proposed level $`\min(g,\lceil C_0(b_{\rm new}+1)\log^{c_0}(2+S)\rceil)`$ is eventually smaller than this tested level. Restrict the table to that budget. Here $g$ is the number of new physical maxima and $`b_{\rm new}\le1`$.

One can also take $m$ polynomial in $k$ starting with **any supplied polynomial cover**, if one exists. For example $`m=k+2`$ defeats every level at most $k$ simultaneously on all the indicated columns, still with polynomial size. These implications concern arbitrary supplied covers. They leave size minima and the exclusion of polynomial bounds on $L(k)$ open.

## A sufficient condition for a table

Write $`P=8m^2`$. For each of $m$ ordinary rows and a center row $0$, take actual prices and all actual wire values, denoted by vectors $`Z_j`$, and fix high complete choices attaining at those prices. The following two properties suffice.

1. At each maximum the bit differs from the center on at most one ordinary row.
2. For each physical slot slack $h$ separately, $`h_0\le P h_j`$ on all but at most one ordinary row. The exceptional row can depend on the slot. A slack is the maximum value minus the value of one specified input.

For a prescription $E$ use the rows whose choices agree with $E$. Assign the vector

```math
        \frac{P\sum_{1\le j\le m:\ j\in E} Z_j-\mathbf1_{\{0\in E\}}Z_0}{mP-1}.       \qquad (2)
```

The notation $`j\in E`$ refers to this agreement. One may use the same formula on the constant coordinate one for masses. Alternatively take the **uniform masses** of the $m+1$ actual complete choices, retaining (2) for all price and wire coordinates. The latter convention separates global consistency of the choice probabilities from the failure of the joint moments.

Splitting holds because a further choice partitions the retained rows. A cell missing the center is an ordinary nonnegative sum. A cell containing the center retains at least $`m-q\ge2`$ ordinary rows by property 1. Its mass is positive under either convention. For each slack one of those rows pays the entire center term by property 2. Thus **both inequalities of every gate** hold in every vector, including for unprescribed maxima. All linear identities and prescribed equalities hold termwise. A zero-mass cell is empty, and every nonempty cell has a high extension. This proves exactly the local requirements. The price at the empty cell will be fixed below.

## The prices to be admitted

Fix a target $`w^*`$. Use integer linear forms $`c,F_1,F_2,F_3`$ and two raw coordinate directions $`u_1,u_2`$ so that, with $`D=8(k+1)`$,

```math
 \begin{aligned}
 c(w^*)&=\gamma\gt0,& F_i(w^*)&=0\quad(1\le i\le3),& \|w^*\|_1&\le D\gamma,\\[0pt]
 c(u_j)&=F_3(u_j)=0,& F_i(u_j)&=\mathbf1_{\{i=j\}}\quad(1\le i,j\le2).
 \end{aligned}                                                                \qquad (3)
```

For the balanced family take $`c=\sum_{i=1}^n y_i`$, $`F_i=2y_i+\sum_{h\le n,\ h\ne i}y_{ih}`$ for $`i=1,2,3`$ with unordered indices, and $`u_1,u_2`$ the coordinate directions of $`y_{14},y_{24}`$. The graph will use these forms, all independent of $X,t,C$.

Indeed let $`B,X\subseteq[n]`$ have size $2r$. The row $`w_B`$ has height $`r^2`$, singles $2r-1$ on $B$, pairs $-2$ within $B$, remaining entries zero except spare singles $-1$. The two uniform laws $`\mu_X,\rho_X`$ on rows have intersection sizes $r,r-t$ respectively. At each row the three $`F_i`$ vanish, $`c=2r(2r-1)`$ and $`\|w_B\|_1=r^2+2c+k-n`$. Therefore

```math
             w^*=(1+C^{-1})\mathbb E_{\mu_X}w_B-C^{-1}\mathbb E_{\rho_X}w_B
```

satisfies (3), since the sum of the absolute weights is at most three. The identity $`H_Xw_B=(|B\cap X|-r)^2`$ gives the violation claimed in the theorem. In the second version simply use $`c=y_1`$, $`F_1=y_2`$, $`F_2=y_{12}`$, $`F_3=a`$, and directions of $`y_2,y_{12}`$.

## A polygon and its signs

Choose $v$ with raw coordinates the successive descending powers of $`2^{s+2}`$ down to one, height first. Then $`H_x v\ge1`$ for every word. Every nonzero integral row of max norm at most $`2^s`$ reads a nonzero integer at $v$, by reduction modulo the base. This includes all formal comparison rows of the old graph, since the entries of each possible old slope are nonnegative integers at most $`2^s`$. Put $`\beta=F_3(v)\ge1`$.

For $`1\le i,j\le m`$ set

```math
 \begin{aligned}
 X_j&=6j-3(m+1),& Y_j&=6j^2-(m+1)(2m+1),\\[0pt]
 d_i&=6i^2-6(m+1)i+(m+1)(2m+1)-3,&
 \Delta_j&=X_j u_1+Y_j u_2 .
 \end{aligned}
```

The ordinary mean of $`\Delta_j`$ is zero, $`\|\Delta_j\|_1\le12m^2`$ and $`0\lt d_i\le6m^2`$. The last assertion follows by completing the square, with minimum at least $`(m^2-7)/2`$. Define the flag rows

```math
 L_i=F_2-2iF_1+d_i c,\qquad \ell_i=\beta L_i-L_i(v)F_3 .                       \qquad (4)
```

Each $`\ell_i`$ annihilates $v$ and is nonzero, for example on $`u_2`$. Take

```math
 A=2^{s+1}(D+12m^2),\qquad T=2mA,\qquad
 w_0=w^*+mP A\gamma v,\qquad w_j=w^*+\gamma\Delta_j+A\gamma v .              \qquad (5)
```

The signed combination of prices in (2) is exactly $`w^*`$. The flag readings are

```math
 \ell_i(w_0)=\beta\gamma d_i,\qquad
 \ell_i(w_j)=\beta\gamma\big(6(j-i)^2-3\big).                               \qquad (6)
```

Thus only row $i$ flips flag $i$. For any nonzero formal gap row or wall row $R$, orient it to have $`R(v)\ge1`$. By (3) and the slope bound, the contributions from $`w^*+\gamma\Delta_j`$ and from $`w^*`$ each have magnitude at most $`A\gamma/2`$. In particular **all the prices in (5) are strictly high**, and

```math
          R(w_j)\gt0,\qquad 0\lt R(w_0)\le (mP+1) A\gamma R(v).             \qquad (7)
```

These inequalities also explain why the construction works for all the target prices with the same graph.

## Shifted copies with an affine correction

Use $m+1$ nonnegative functions of the raw prices,

```math
       S_i=T(\ell_i)_+\quad(1\le i\le m),\qquad
       S_\circ=T\sum_{i=1}^m(-\ell_i)_+ .                                  \qquad (8)
```

Make one copy of the supplied graph for each shift $S$, at formal prices $w+S(w)v$. The following implementation is important for both the treewidth and the list of comparisons.

Write $`T\ell_i=A_i-B_i`$ by separating its integer coefficients into nonnegative parts. A flag comparison $`M_i=\max(A_i,B_i)`$ uses only sums of raw prices and one maximum. Then $`S_i=M_i-B_i`$ and $`S_\circ=\sum_i M_i-\sum_i A_i`$. In each case write $`S=U-V`$ where $U$ is a flag maximum or a sum of them, and $V$ is **linear with nonnegative integer coefficients**.

For each old wire $f$ put $`b_f=v_h`$ at raw coordinate $h$, zero at the zero wire and the sum of the two child coefficients at either type of gate. The new wire is

```math
                    f(w+Sv)+b_f V(w).                                     \qquad (9)
```

This requires only the allowed gates. At raw input $h$ use $`w_h+v_h U`$ and at zero use zero. Additions add the new wires. At a maximum of children $`f_1,f_2`$ add $`b_{f_2}V`$ to the first new child and $`b_{f_1}V`$ to the second. The resulting inputs have the same affine correction. This proves (9) by induction, preserving **both** old slot slacks at the shifted price. In particular the flag comparisons and the copied maxima are the complete list of physical maxima.

### Costs and the separator

Use a fresh formula for each raw occurrence $`w_h+v_h U`$, including all its flag comparisons. The multiple $`v_h U`$ uses only repeated doublings, with the same child in both slots. For each added offset $`b_f V`$ use a fresh sum of raw coordinates with the multiplied **linear** coefficients. Such a linear form with coefficient bit lengths at most $l$ costs $O(N(l+1))$ gates in a tree. For a single coordinate use successive doublings and additions of that raw coordinate, then add the terms. The bit lengths needed are $`O(N(s+2)+\log(m+1))`$, since $`b_f\le2^s\max_h v_h`$ and (4), (5), (8) use only products and sums of the displayed constants. A positive-shift copy has one flag per raw occurrence, the residual copy has $m$. There are at most $2s$ raw occurrences per copy. This proves (1).

After deleting raw inputs and zero, the wiring of each copy is the old wiring with some edges subdivided and private trees attached. For repeated inputs at one maximum use the same correction path for the two identical children. No parallel paths between internal gates are introduced. The width bound follows. In detail, a forest remains a forest. For width at least two a subdividing vertex can be placed with both edge ends in a new bag attached to a bag containing them, and this works repeatedly. Each private tree needs only bags of size two. Disjoint copies require no larger bags.

In the forest example one can also take **one shared internal wire**. Use the same output of a single flag maximum in one raw occurrence of copy $i$ and in one occurrence of that flag in the residual copy, keeping its two source trees once. Make every other occurrence private. These components previously belonged to disjoint trees and are joined only through that wire. The shared maximum is a separator. Its choice and slacks are identical at the two uses, and no proof below changes. A connecting tree of extra additions can join disjoint components if desired. Either construction has $`\Theta_k(m)`$ maxima at fixed $k$ because the original comparison forest has at least one raw occurrence and fixed size.

### Exact walls, including the approximation control

Off the flag hyperplanes at least one shift is locally zero. If any flag is negative use its positive-part copy, and if all are positive use the residual copy. On a neighborhood where $`S=0`$ the entire copy is the original graph with affine translations. None of the flag rows is proportional to a wall row since $`\ell_i(v)=0`$ and $`H_x v\gt0`$. Hence coverage holds on a dense relatively open subset of each simple wall, with arbitrarily small positive margins. It extends to all required prices by finiteness of the list of exposed vertex pairs and closedness of exposure for each pair.

In fact no open missed patch is repaired by this construction. Fix all strict flag signs locally. Write $`S(w)=T L w`$ with $L$ an integer row annihilating $v$. If $`L\ne0`$, no comparison of this copy can first create a bend along a generic simple $x$ wall. Such a bend would force some nonzero old comparison row $R$ to satisfy

```math
             R/R(v)+T L=H_x/H_x(v).
```

Indeed the new comparison row before normalization is $R+T R(v)L$ by (9), and an initial nonpoint comparison with point inputs along a wall patch has a nonzero row parallel to $`H_x`$. The displayed equality is impossible in a coordinate of $L$ of magnitude at least one, since $`T\gt2^s+1`$. One can exclude all nonparallel formal row equalities on a dense wall subset. For $`L=0`$ there are only the old bends. Thus an original missed generic price, which has an open missed neighborhood in the wall, still yields an open miss. This applies to the [prescribed-accuracy controls](https://github.com/amcnamara/research-complexity/blob/0bc42c03e2ea1365e3260790fdeeb1fd3ab6b591/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md). No approximate coverage is used.

## Why the vector tests all pass

At all prices in (5) each flag comparison is strict. Its slacks are the positive and negative parts of $`T\ell_i`$. The negative part vanishes at the center. For the positive part the center is at most $`6m^2 T\beta\gamma`$ while every row except $i$ has at least $`3T\beta\gamma`$. This gives both properties of the table for every flag occurrence, including one shared between copies.

At every copied maximum use the same choice as at $v$ in the original graph, with a fixed tie choice. By (7) and nonnegativity of $S$, strict choices remain strict on every row including the center. A tied formal row at $v$ must be zero and both translated inputs are then identical locally, by induction through the copy. Thus the complete choices attain on open neighborhoods of the rows. Their weak cones are full dimensional and high. Indeed their interiors meet the interior of $`\mathcal X`$ by (7). A cone extending outside would cross a simple wall in its interior by a generic segment, since distinct wall normals are independent in pairs. Every wire is affine on that interior by fixed substitution, contrary to coverage. Closedness handles the boundary.

A nonzero slack of a copied maximum has the form $R(w)+R(v)S(w)$ for the corresponding oriented row. At the center $`S(w_0)\le P T\beta\gamma`$ by (6). On all but at most one ordinary row $`S(w_j)\ge3T\beta\gamma`$. For $`S_\circ`$ this holds on every ordinary row, thanks to its own negative flag. Now $`(mP+1)A\le PT\beta`$, so (7) gives

```math
 h_0\le 2P T\beta\gamma R(v),\qquad
 h_j\ge3 T\beta\gamma R(v)\quad\text{outside at most one row}.
```

The other slot slack is zero. Identical comparisons have two zero slacks. Thus the two properties for (2) hold on the full physical graph. This proves the theorem.

### Scope of the obstruction

For any exact instance the [reviewed subtraction identity](https://github.com/amcnamara/research-complexity/blob/0bc42c03e2ea1365e3260790fdeeb1fd3ab6b591/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md) still holds with the sum $`P_{\rm all}`$ of the new physical maximum polytopes once each, the base $`C_{\rm base}`$ and pyramid $K$. The remainder is $`P_{\rm all}\cap(P_{\rm all}+C_{\rm base}-e)`$. The table is no bound on the cost of that intersection.

The input graph can have [one last supplier](https://github.com/amcnamara/research-complexity/blob/0bc42c03e2ea1365e3260790fdeeb1fd3ab6b591/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-glue/links.md) with extensively shared ancestors or several simultaneous witnesses. Each copy counts its internal gates once. Several shifts can vanish together. No preservation of uniqueness after copying is asserted. One may also supply the [exponential padding in the sprint](../../../../TRANSFER.md#failure-test-for-b) before the transformation. It is paid in $s$ and all its physical slacks are included in (7). No count of breaks on a price line enters the proof.

In particular the theorem refutes the proposed exclusion **even on all the marked columns** for the displayed examples. It does not contradict the conditional inference in the supervisor note. A criterion specific to a size minimum, a modification of the local moment constraints or a bound after separately justified simplification would require another argument. The signed identity is geometric and has no computational class conclusion.

## Verification boundary

[Cells.lean](Cells.lean) checks the spare row, binary splitting, additivity, prescribed zero slack, nonnegativity with or without the center, positive mass and the empty price calculation from centered offsets. [Polygon.lean](Polygon.lean) checks both finite sums, flag identities and bounds, the tilt, translated maximum and gap, exclusion of an extra direction and the scalar slack estimate. The seventeen declarations passed with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` using only `propext`, `Classical.choice` and `Quot.sound`. The application of these statements to a physical graph, the high cones, wall coverage, size and treewidth are written proofs. Independent review and priority are open.

```sh
ticket=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-glue-local
node graph/github_math.cjs "$ticket/forest.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Cells Polygon
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$f.lean" || exit 1
  done
)
```
