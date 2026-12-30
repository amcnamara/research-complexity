# Many triples after one choice of face

Let $`C_n`$ be the hull of the vectors $`p(x)=(x_i,x_ix_j)_{i,j}`$ of singles and unordered distinct pair products of a binary word. Put $`N=n+1`$ and $`D=\binom N2`$. Fix any exact identity of real polytopes $`C_n+Q=R`$ with a positive lift of $R$ using $b$ inequalities. Equations are free. There is no bound on auxiliary dimension, coefficients, fibers or the size of a lift of $Q$. The results apply to the pair actually being tested, including after any redesign.

**Finding.** It suffices that the negative polytope has bounded variation in a positive fraction of the dimensions, in a precise Euclidean sense below. The other directions can be arbitrarily long. At constant width, one can keep $`m=\Omega(n/\log^3 n)`$ labels and take **all** $`\binom m3`$ triples, with one fixed negative point for all words. The [singleton estimate (6)](../paired-slack/sunflowers.md) at `fe781bf8ad72686a1bca5cf448b479f877d7cfb8` would give $`b=\Omega(n^3/\log^9 n)`$. A separate balanced cut argument below gives a stronger bound on $b$ without (6). Neither estimate establishes the width hypothesis for arbitrary pairs.

## The width hypothesis and its quantifiers

Use cut coordinates on $N$ labels with distinguished label zero,

```math
z_{0i}=x_i,\qquad z_{ij}=x_i+x_j-2x_{ij} .
```

Use the same invertible **linear** change on $Q,R$. A particularly simple sufficient hypothesis is that $Q$ projects onto a set of Euclidean diameter at most $W$ in some subspace of dimension at least $`\alpha D`$, $`0\lt\alpha\le1`$. Equivalently all its displacements are within $W$ of the orthogonal complement. This includes every $Q$ of dimension at most $`(1-\alpha)D`$ at $W=0$. It allows full dimension at every $W\gt0$.

Here is a more general version for $J$ simultaneous tests. Choose integral $`2\le h\le\sqrt N`$ and set $`t=\lfloor N/h\rfloor`$, $m=t-1\ge4$. Assume

```math
h\ge 4 C^2\alpha^{-2}\log^3(2NJ)                                   \qquad (1)
```

with $C$ the absolute constant in [the signed grouping estimate](compression.md). Before selecting the face, fix $J\ge1$ symmetric contractions $`0\preceq M_j\preceq I`$ on cut coordinates with $`\mathrm{tr}(M_j)\ge\alpha D`$. For a negative displacement $z$ put $`c(z)=\min_j\|M_j^{1/2}z\|_2`$.

Consider every price exposing a target face given by a signed identification of the labels into $t$ groups of sizes $h,h+1$. That means every label in a group follows the same cut bit up to its prescribed complement. For each such price $u$, require any two points of the **whole** negative face $`F_Q(u)`$ to be joined inside it by a finite chain of displacements $`z_l`$ with

```math
\sum_l c(z_l)\le W .                                                \qquad (2)
```

One displacement suffices for the simple hypothesis, using the projector as the single operator. The chain may vary with the endpoints and price. For a sum of terms one may move one summand at a time, adding their measured diameters even with different measuring subspaces. At zero tolerance it suffices to cover the edge directions in these faces by the kernels, by connectivity of a polytope's edge graph and convex interpolation of paths to vertices. More explicitly, from a convex combination of vertices, move each weighted vertex to one fixed vertex in turn along a scaled edge path. All intermediate combinations remain in the face.

## What one adaptive restriction does

Choose the grouping from (1) and [compression (2)](compression.md) for these tests, using the notation $U$ there. The hypothesis concerns *all* the indicated faces before this choice. Nothing depends on which row will be tested. Flip signs within whole groups so the chosen representative of each group has positive sign, including label zero in its group. This preserves the bound.

A penalty of one for each violated within-group relation exposes precisely the required cuts, up to an additive constant and a change of sign for maximization. Their convex hull is a translation of $`UC_m`$ in cut coordinates. The small cut hull spans its edge space, since the zero cut and the cuts isolating one and two labels recover every edge unit by linear combinations. Thus the direction space of the target face is $`V=\mathrm{im}(U)`$ of dimension $`d_m=\binom{m+1}2`$. Within $`V^\perp`$ the normals giving exactly this whole face contain an open set, by the strict gap to all remaining cuts. Avoid there every hyperplane orthogonal to a difference of two vertices of $Q$ outside $V$. There are finitely many and each is proper. At the resulting single $u$ every displacement of $`F_Q(u)`$ belongs to $V$. This step adapts the exact exposure in [shallow-image](../shallow-image/image.md) at `d1590b31f0558a074dacc464f062b0b431822a9e`.

Take $`\pi`$ to retain just the cut coordinates between representatives, so $`\pi U=I`$. Termwise nonnegativity of support deficits and linearity give

```math
C_m+Q'=R',\qquad Q'=\pi F_Q(u),\qquad R'=\pi F_R(u).
```

For each chain displacement $`z_l=Ux_l`$, compression gives $`\|x_l\|_2\le\sqrt{2/\alpha}\,c(z_l)/h`$. By the triangle inequality,

```math
\mathrm{diam}_2(Q')\le d,\qquad d=\frac{\sqrt{2/\alpha}\,W}{h}.       \qquad (3)
```

This is a diameter **in cut coordinates**. The negative face and its image have equal dimension at most $`\min(\dim Q,d_m)`$. Both the positive face and its image have dimension exactly $`d_m`$ because they contain a translate of the corresponding target and all their displacements are in the indicated space. Restricting the original lift by the pulled-back optimum equation and projecting uses the same $b$ inequalities. Auxiliary dimensions need not decrease.

For example $`Q=K+\epsilon C_n`$ with $K$ in a subspace of codimension at least $`\alpha D`$ meets the simple hypothesis with $`W=\epsilon\sqrt D`$ in cut coordinates. Yet under **any** exact common face and projection to $`C_m`$ the negative image contains a translate of $`\epsilon C_m`$, so its dimension is $`d_m`$ for every $`\epsilon\gt0`$. This separates the metric guarantee from collapse of dimension. No cheap lift of this example is assumed.

## Singleton averages and a converse for lists

Return to binary coordinates after the restriction. Write $`\ell=m-3`$, $`P=\ell^2+1`$. For each of $L$ distinct triples $A$ choose one prefix center $`w_A`$. Selector singles and pairs get $P,-2P$, payload singles and pairs get $1,2$, and selector-to-payload prices are the negative odd numbers through $`2\ell-1`$ in any order per selector. With $a$ active selectors and $l$ active payloads, the score before cross costs is $`Pa(2-a)+l^2`$. At $a=1$ cross costs are at least $`l^2`$, with equality for prefixes, and otherwise the score is at most $`\ell^2`$. The support is $P$, including all ties.

Put $`t_A=w_A/P`$. Its sum norm is bounded by $`9+(\ell^2+3\ell^2)/P\le13`$. In cut coordinates each pair coefficient is replaced by three coefficients of half its magnitude, giving Euclidean norm at most $`39/2\lt21`$. Thus **every** point of $Q'$ has deficit at most $21d$ on every normalized row, including every order. In particular the same point can be used on every word.

For clarity, the exact optimum when a different point per word is allowed also has a simple form. Take $`p=1/3072`$, $`s=3p(1-p)^2`$. Draw $B$ by independent inclusions with probability $p$, and choose a row uniformly and independently. Put $`I_B=\{A:|A\cap B|=1\}`$. The least conditional mean negative deficit at a singleton over choices of one $`q_B\in Q'`$ per word is

```math
\delta_*=\frac{1}{Ls}\mathbb E_B
\left[\sum_{A\in I_B} h_{Q'}(t_A)-h_{Q'}\left(\sum_{A\in I_B}t_A\right)\right].   \qquad (4)
```

Indeed on each word the only point-dependent term is minus the total compatible price evaluated at that point. Any maximizer works, including the empty sum. The optimum is translation invariant, nonnegative and additive on Minkowski sums for a fixed row family. In particular a decomposition $`Z'+Y=Q'+S`$ gives $`\delta_*(Q')=\delta_*(Z')+\delta_*(Y)-\delta_*(S)`$.

Conversely, suppose every point is within normalized deficit $`\tau\gt0`$ on at most $H$ of these centers. For any column choices with conditional mean $`\delta`$,

```math
(\tau-\delta)Ls\le \tau H .                                        \qquad (5)
```

For each $B$, all but at most $H$ compatible rows pay at least $`\tau`$. Average and use $`\mathbb E |I_B|=Ls`$. Taking $H$ to be the maximum number actually covered by any one column point proves extraction from the list itself. For $`\delta\le 1/48`$ and $`\tau=1/32`$ one point works on at least $`Ls/3`$ rows. Keeping those triples and that point everywhere still gives a positive constant in (6) of the cited singleton estimate, since $`0.97-24/32\gt0`$. Thus word dependence alone cannot change the asymptotic row count at these two tolerances. The loss in the numerical threshold matters.

## Cost from triples

Assume $`d\le1/1008`$. All $`L=\binom m3`$ rows have $`\delta\le1/48`$. Use the same positive lift of $`R'`$ for every row, choosing one feasible preimage of $`p(B)+q_B`$ per word. Each exact support slack is a nonnegative combination of the $b$ inequality slacks on those preimages by linear programming duality. The finite optimum is attained, dual equality removes any extra constant, and equations contribute zero. This holds for unbounded fibers. Hence the numerical sum of the two slacks has nonnegative rank at most $b$. The [pinned author estimate (6)](../paired-slack/sunflowers.md) yields $`b=\Omega(L)`$. This application treats that estimate as a premise, with no independent verdict.

In particular $`h=o((n/\log n)^{1/3})`$ suffices for $`L=\omega(D\log D)`$. At fixed $`\alpha\gt0`$ and polynomial $J$, one can take $`h=\lceil C'(\log^3(2NJ)+W)\rceil`$ for a large enough constant depending on $`\alpha`$. This works whenever $`W=o((n/\log n)^{1/3})`$. It gives the near-cubic count in the opening statement for $`W=O(\log^3 n)`$.

## A stronger consequence on different rows

The following step uses [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 5(i)](https://arxiv.org/pdf/1204.0957v3#page=16) for a **fixed** shift. It is independent of the singleton estimate. It adapts the grouped columns and nonnegative row correction in [small-defect](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/defect.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. The change is the balanced cut with reservoirs, so the price norm is linear in the number of used labels even when the desired intersection is small.

Choose positive integers $g,r$ with $`(3g+2)r\le m`$ and $`2(g+1)d\le r`$. Reserve $g$ groups of $r$ labels, $rg$ further labels fixed to one, and $`r(g+2)`$ fixed to zero on the chosen columns. For $`J_0\subseteq[g]`$, activate precisely its groups, use these fixed bits and zero elsewhere. Use one common negative point $q$ in cut coordinates. For $`I\subseteq[g]`$, take the cut row of all unit edges inside the set of its groups, all fixed ones and enough fixed zeros to reach $`2r(g+1)`$ labels. There are enough zeros even for empty $I$. The target maximum is $`r^2(g+1)^2`$ by balancing the cut. On the column, $`r(g+|I\cap J_0|)`$ of those labels are one. Hence target slack equals $`r^2(1-|I\cap J_0|)^2`$.

The Euclidean row norm is at most $`2r(g+1)`$, so each extra row deficit $`e_I`$ at $q$ is at most $`2r(g+1)d\le r^2`$. Add the nonnegative row constant $`r^2-e_I`$ at cost at most one factor, then divide by $`r^2`$. The entries at disjoint and singleton intersections are respectively two and one. The cited theorem gives $`b+1\ge 2^{\Omega(g)}`$.

For growing parameters one can take $`g=\lfloor\min(m,\sqrt{m/d})/10\rfloor`$, reading the square root as infinity for $d=0$, and $`r=\lfloor m/(3g+2)\rfloor`$. For $g\ge1$ we have $`r\ge m/(10g)`$ and $`2(g+1)d\le4gd\le m/(25g)`$. By (3) this yields

```math
\log(b+1)=\Omega\left(\min\left\{n/h,\sqrt{n\sqrt{\alpha}/W}\right\}\right) .       \qquad (6)
```

When the minimum is bounded the nontrivial positive image already suffices. Thus for polynomial $b$, whenever (1) is feasible, any such budget (2) must have $`W=\Omega(n\sqrt{\alpha}/\log^2 n)`$. This includes the diameter of **every** projection of $Q$ onto at least a fixed positive fraction of the cut dimensions. The quantitative claim concerns a supplied pair in fixed cut units. The obstruction to removing the hypothesis is that low description cost alone permits large variation in every projection.

## Verification

[Singleton.lean](Singleton.lean) proves the deterministic threshold count and its weighted-column consequence (5) given the probability mass and conditional-cost identities. It also checks the balanced slack identity and the sign of the padding correction. With `D` set to the path of this ticket from the repository root, run

```sh
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Singleton.lean")
```

Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for all four statements. The geometry, probability, duality, asymptotics and rank bounds are hand arguments or explicitly cited inputs. No transfer to signed scalar computation or unconditional cancellation bound is claimed.
