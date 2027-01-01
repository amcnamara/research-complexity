# A large cut from changing just the two inputs together

**Supervisor hand proof · convolution-dec31 · 1 January 2027 · [faces and slack](../../../../../OBLIGATIONS.md).** Independent verification is incomplete. The [preceding result](2027-01-01-hidden-cuts.md) at `236ffc57ab4353516e1784afa632d139bc92e4c3` permits affine dependencies of the target at a single negative point. Its cyclic example already gives a large cut with a point as negative body. Here we discard **all** such dependencies. Compare a winning translation with one fixed reference. Use only the change in slack differences between target vertices tied on this one face. Every additive table has zero change in this test.

At $`O(D\log D)`$ positive cost, almost every test forces a cut of dimension $`\Omega(D/\log^4 D)`$ on these changes alone, even on the coordinates of any one supporting certificate. A tree of width $O(n)$ on the full space of such mixed changes would force $`\Omega(n^{9/4})`$ positive inequalities. The missing step is a reason for such small width, or an extra price for large width, on arbitrary redesigned pairs. The [unrestricted floor](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) stays at order $`D\log D`$.

## 1. Test and quantitative statement

Take the binary moment hull $`C=C_n`$ of singles and unordered pair products, $D=n(n+1)/2$. Use any **one** exact real pair $R=C+Q$ for all signed prices including ties. Charge $b$ positive and $a$ negative inequalities on the two lifts. Equations are free, images compact and fibers possibly unbounded. There is no restriction on $a$. This applies anew after arbitrary redesign.

Write $`s(z,q)\in\mathbb R^b`$ for positive lift slacks chosen over the sum of the moment vertex of word $z$ and a point $`q\in Q`$. Repeated sums need not use the same preimage. The linear map $P$ on the direction space of feasible slacks reads output changes. A lift direction with zero slack change gives a line, hence zero output. The hull is full dimensional by evaluation on words of weight at most two, so $P$ is onto and $`b\ge D`$. Put $`H=\ker P`$.

For a subspace $U$ in the row coordinates use
```math
 \kappa_J(U)=\dim U-\dim(U\cap\mathbb R^J)-\dim(U\cap\mathbb R^{\bar J}).
```
Take the maximum over edge cuts of a tree with the $b$ inequalities as leaves and internal degree three. Its minimum over trees is $w(U)$. Denote by $`\pi_I`$ the projection keeping only coordinates in $I$, zero elsewhere.

Set $`m=\lfloor n/3\rfloor`$. Use $m$ selector bits $e$, two banks $x,y$ of $m$ bits each and the remaining bits $v$. Write $(j,x,y)$ for a word with the single selector $j$ and $v=0$. Fix the tree, a reference vertex $`q_0`$ of $Q$, and all preimages at $`q_0`$ for these words **before** drawing a test.

Independently at each label $j$, draw a fair choice $`B_j`$ of bank $X$ or $Y$ and a uniform binary word $`u_j`$ of length $m$. In test $T$ the target winners are all $(j,x,y)$ agreeing with $`u_j`$ in bank $`B_j`$. They give exactly the vertices of one face $`F_T`$. Minimize
```math
    \left(\sum_j e_j-1\right)^2+\sum_j e_j d_H(B_j,u_j)+\sum_i v_i ,
```
where $`d_H`$ is Hamming distance evaluated on the selected bank. This is affine on moments and each summand is nonnegative on words. Use a generic maximizing price for this face as in Section 2. The negative of the displayed penalty need not itself be generic.

Choose any negative winning vertex $q$ and **any** preimages above the winning sums at $q$, even after the price is chosen. For any one winning word $`z_*`$ put
```math
 W_*=\mathop{\mathrm{span}}\nolimits_z
 \{s(z,q_0)-s(z_*,q_0)-(s(z,q)-s(z_*,q))\},                         \qquad (1)
```
using just the winning words $z$. These changes have zero output. Take the support $I$ of any positive supporting multiplier at the price. For all sufficiently large $m$ put $`\tau=64b/m^2`$ and assume
```math
               \tau^3\log_2 m\le m/2^{24}.                              \qquad (2)
```
Except on a fraction at most $`2^{-m/2}`$ of tests, **every** such generic price, support, vertex and choice of preimages satisfies
```math
 \max_{J\ {\rm edge\ cut}}\kappa_J(\pi_I K)
     \ \ge\ \frac{m^2}{2^{22}\tau^4}
       \qquad\text{for every } W_*\subseteq K\subseteq H.              \qquad (3)
```
The cut may depend on the support. The exceptional set can depend on the tree and the reference table. A menu of $L$ preassigned tree and reference choices costs at most $`L2^{-m/2}`$ in exceptional fraction by a union bound. In particular a fixed negative vertex cannot win at any generic price for more than a $`2^{-m/2}`$ fraction of the tests under (2). Otherwise reuse its reference preimages, giving $`W_*=0`$.

For one fixed complete table on all target and negative vertices let $W$ span their four-corner differences as in (1), now with both words and both negative vertices arbitrary. Then for **every** $`W\subseteq K\subseteq H`$, with no assumption (2),
```math
 b\ \ge\ c\min\left\{\frac{m^{7/3}}{(\log_2 m)^{1/3}},
                       \frac{m^{5/2}}{(1+w(K))^{1/4}}\right\}           \qquad (4)
```
for an absolute $`c\gt0`$. Indeed take a minimizing tree for this $K$ before testing and use the table throughout. Projection onto a subset of coordinates cannot increase the dimension at a given cut. The cut dimension equals the intersection dimension of the two spans of coordinate functionals on $K$, by rank-nullity. Deleting coordinates shrinks these spans. Now (3) gives the second bound, and failure of (2) gives the first. This uses no monotonicity under enlarging $K$. Minimizing the tree anew on (1) **after** seeing the test is outside (3).

## 2. From partial readings to a fixed reference table

Use the matrix of affine moment functions
```math
 A_T=xy^\top-\sum_{j:B_j=X} e_j u_j y^\top
                -\sum_{j:B_j=Y} e_j x u_j^\top .                         \qquad (5)
```
It vanishes throughout $`F_T`$. Its entries are thus constant along the direction space of that face.

Use the relative open set of prices exposing $`F_T`$, in the orthogonal complement of its direction space. As in the [partial certificate argument](2027-01-01-hidden-cuts.md#2-a-target-face-test-for-partial-sums), remove proper negative tie hyperplanes and the exceptional boundaries for each multiplier support. To see why this works, a certificate represents the support gap by a nonnegative combination of slacks on the whole lift. It exists by linear programming duality. For a fixed strict support, a maximizer for one such representation has all those slacks zero, so also maximizes every other with this support. Interpolation is exact and the price set convex. In each open region with constant negative winners, avoid the affine hulls of lower dimensional intersections and the relative boundaries of full dimensional ones. There are finitely many supports. The remaining prices are the generic ones used here.

At any such price, for each support $I$ present, nearby prices with that support span the orthogonal complement. Multipliers read the **negative** of the corresponding prices on output changes. Taking signed combinations separately for the entries of (5) therefore gives a linear map $`M:\mathbb R^b\to\mathbb R^{m\times m}`$ supported on $I$, zero on $H$, reading changes in (5) on every feasible slack difference. Every coordinate of $I$ is tight at every winning sum used in (1).

Let $`M_J`$ zero out inputs outside $J$. On any $K$ as in (3), the two readings for opposite sides cancel. They factor through $`\pi_I K`$ and each vanishes on the subspaces supported on either side alone. Hence
```math
   \dim M_J W_*\le\kappa_J(\pi_I K).
```
Put $`w_*=\max_J\dim M_J W_*`$ over the tree edges. Use
```math
 h=\left\lfloor\frac{m^2}{2^{22}\tau^3}\right\rfloor,\qquad
 h\ge m\log_2 m,\qquad h\ge\frac{m^2}{2^{23}\tau^3}
```
by (2). Before the test partition the leaves into $g$ groups $J$ of size at most $h$ with at most $2b/h$ edge cuts. Root at a subdivided edge. While more than $h$ leaves remain detach a deepest subtree with more than $h/2$ remaining leaves. Its children each have at most $h/2$. For each component the complementary leaves partition into the exterior branches at its boundary edges. Count each cut twice to obtain
```math
 Z=\sum_J M_J W_*,\qquad r=\dim Z\le\sum_J\dim M_J W_*
                                  \le 4 b w_*/h .                     \qquad (6)
```

For each group fix $`f_J(z)=(1,s_J(z,q_0))`$. At a prefix $P'$ of labels let $`E_J(P')`$ span the $`f_J`$ of all winners at the specified labels only. These spaces start at zero and can only grow. At the next label $j$ define
```math
      v_J(x,y)=f_J(j,x,y)\bmod E_J(P').
```
Their ambient dimensions are at most $`h+1\le2h`$. The vectors are fixed **before** the next choice. For every completion of the prefix, there are linear maps $`L_J`$ depending on that completion and the certificate choices such that
```math
       A_T(j,x,y)-\sum_J L_J v_J(x,y)\in Z
                  \qquad\text{for all }x,y.                           \qquad (7)
```
Indeed, the linear reading on the augmented vector $`f_J(z)`$ subtracts the same anchor to give $`M_J(s(z,q_0)-s(z_*,q_0))`$. At every winner this belongs to $`M_J W_*`$, since the corresponding two slacks at $q$ vanish on $I$. Modulo $Z$ it kills the entire winning span and hence the prefix span. Lift the resulting linear map on the quotient by choosing a complement to $Z$. Summing the original readings gives (5) by the anchor identity and the output map. This proves (7) even when the reference table is highly nonlinear in the target points.

## 3. Why two large sets of inexpensive proposals are impossible

At one prefix, put
```math
 a_J(x)=\dim\mathop{\mathrm{span}}\nolimits_y v_J(x,y),\qquad
 b_J(y)=\dim\mathop{\mathrm{span}}\nolimits_x v_J(x,y),\qquad
 t=\tau m.
```
Fixing $x$ at the next label increases $`\sum_J\dim E_J`$ by exactly $`\sum_J a_J(x)`$. Fixing $y$ gives the other sum. Call a proposal inexpensive if its increment is at most $t$. Let $X,Y$ be the respective sets of inexpensive words at this prefix.

Suppose both sets have size at least $`2^{7m/8}`$. We show that **no completion**, even one making an expensive choice here, admits (7) with $`r\le m^2/8`$.

**Sample whole rows.** Draw $`\ell=\lfloor m/(64\tau)\rfloor`$ independent uniform words from $X$, with replacement. In group $J$ let $`P_J`$ span the vectors for these sampled words paired with **all** right words. Then
```math
                    \sum_J\dim P_J\le \ell t\le m^2/64 .
```
For fixed $`y\in Y`$ and a fresh uniform $`x\in X`$,
```math
            \Pr[v_J(x,y)\notin P_J]\le b_J(y)/(\ell+1).                 \qquad (8)
```
In the list of $`\ell+1`$ samples, mark each index whose vector at $y$ is outside the span of the other whole rows. Marked vectors in this one column are independent, since a nontrivial relation would put one in the span of the others. Exchangeability proves (8), including repeated draws.

Summing over the groups and averaging over $Y$ fixes one sample with the mean number of missed groups per pair in $`X\times Y`$ at most $`t/(\ell+1)\lt64\tau^2`$. Take $`u=\lceil 2^9\tau^2\rceil\le 2^{10}\tau^2`$. At most one eighth of pairs miss more than $u$ groups. Thus at least three quarters of $x$ have at least half their $y$ with at most $u$ misses.

**Separate two kinds of exceptions.** For such an $x$ call a group heavy if $`a_J(x)\gt A=64h\tau/m`$. There are at most $`m^2/(64h)`$ heavy groups. Since $`g\le b`$ and $`\log_2(g+1)\le4\log_2 m`$ by (2), there are at most
```math
           (g+1)^{\lfloor m^2/(64h)\rfloor}\le 2^{m/16}
```
possible lists by padding. Keep one common heavy list on at least $`2^{3m/4}`$ of the good $x$. Pay for the entire images of these groups in one space of dimension at most $`2h\cdot m^2/(64h)=m^2/32`$.

For each retained $x$ separately fix a missed list of size at most $u$ occurring on at least $`2^{3m/4}`$ right words. This is possible since
```math
   u\log_2(g+1)\le 2^{12}\tau^2\log_2 m\le m/4096 .
```
The missed list may change with $x$. In (7) the terms outside it belong to the common sum of $`L_J P_J`$. For this $x$, all remaining light misses together have image in a space of dimension at most
```math
             A u\le 2^{16} h\tau^3/m\le m/64 .                          \qquad (9)
```
Indeed each such group uses vectors from the single row at $x$ of dimension at most $A$. Thus (7) puts the retained tensors in a common space of dimension at most $`r+m^2/64+m^2/32`$, plus a space of dimension at most $m/64$ private to each left word.

**Count independent products.** At label $j$ the matrices (5) are $`(x-u_j)y^\top`$ or $`x(y-u_j)^\top`$. The same translation on one side holds for all pairs in the test. A real subspace of dimension $d$ contains at most $`2^d`$ points of a translated binary cube by projection on pivot coordinates. Choose $`k=\lfloor m/2\rfloor`$ independent left vectors after the prescribed shift, if any. At each chosen vector, the retained right vectors span at least $3m/4$ dimensions, again allowing the shift. The corresponding matrix spaces add directly by applying dual functionals on the left. This contradicts
```math
        3km/4\le r+m^2/64+m^2/32+km/64\lt3km/4
```
under the assumed bound on $r$. This contradiction only needed **one** completion with a small common error space. It imposed no consistency of its readings with any other completion.

## 4. Count the exceptional paths

On every path the total increment is at most $`b+g\le2b`$, so at most $m/32$ steps can cost more than $t=64b/m$. If any choices on a completed test give $`r\le m^2/8`$, every proper prefix must have fewer than $`2^{7m/8}`$ inexpensive proposals on at least one side by Section 3. At such a prefix the conditional probability of an inexpensive step is at most $`(1+2^{-m/8})/2`$. Prefixes failing the condition cannot lead to the bad event.

For each possible set of expensive positions expose the path in order, enforcing the prefix condition and charging only the other positions. For all sufficiently large $m$ the total probability is bounded by
```math
  \sum_{i\le m/32}\binom mi\left(\frac{1+2^{-m/8}}{2}\right)^{m-i}
        \le 2^{m/4}(0.51)^{31m/32}\le 2^{-m/2}.                          \qquad (10)
```
Here $`\sum_{i\le m/32}\binom mi\le32^{m/32}(1+1/32)^m`$. There is no union bound over prices, supports or tables chosen after the test. Outside this exception (6) gives $`w_*\gt m^2h/(32b)=2h/\tau`$, proving (3).

## 5. Controls, attribution and scope

* **One bank throughout.** If only $X$ can be fixed, group the $`2m^2`$ raw features $`x_a y_c,e_j y_c`$ by $c$. Each group can read its column of (5) by itself and vanishes under that reading on every winner. This gives (7) with zero error through all prefixes on that restricted family. At the empty prefix, fixing $x$ adds just one dimension per group, while fixing $y$ to all ones gives $m+1$ per group. The opposite choice is essential. This is a signed table test only. It supplies neither a lift nor any supporting multiplier.
* **Choice of reference.** If a new reference can be chosen for each price, take $`q_0=q`$ and copy the preimages to erase (1). The [trimming example](../tickets/cv-trim/result.md) `bd5bdce9` examines a subfamily's own witnesses. The fixed reference here need not be a winner. A point negative factor, as available on the [cyclic control](2027-01-01-hidden-cuts.md) and the [other binary example](../tickets/cv-target-rows/binary.md) `f05c409f`, permits a table with $W=0$. Neither control has this conclusion for the target tests. Conversely a single tree with large width says nothing about the minimum across trees unless fixed choices cover all of them as in (4).
* **Earlier rank evidence.** [MICRO](../tickets/cv-target-rows/rows.md) `ff430f95` and [CHECK](../tickets/cv-check-target/review.md) `495474b1` give a mixed rank of order at least $`n/\log n`$ at polynomial cost and a stronger rank using target dependencies. They treat actual facets and a complete table. Here the normal cone can have large dimension, the range (2) is narrower, and only two negative columns at the tied target words enter the cut. The earlier hidden bound remains stronger on its larger space.
* **Published comparisons.** [The two-bank check](../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-banks/review.md) `e88d46b4` treats a single outer body preserving all the specified winners. [Sampling](../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-intersect/sampling.md) `cdd3c3f6` prices scalar supports of fixed columns. [Common kernel](../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-common-kernel/cuts.md) `49c543c4` uses partial cancellation in (21) and a quarter-power tradeoff for separate nonlinear residuals. None of these comparisons supplies one fixed preserving outer body here. We instead quotient by the mixed changes of one translation and sample spans of whole rows in the resulting groups. The references motivate the test. The proof above does not assume their conclusions. Priority is open.

[MixedOnly.lean](MixedOnly.lean) checks five supporting steps in Lean 4.19.0 at trust zero with standard axioms. They cover the tight-column identity, vanishing on a prefix span, independence of the marked samples in (8), the arithmetic of (9) and the final dimension contradiction. [Exact controls](mixed_only.py) use the adjacent [integer rank routine](hidden_cuts.py). They check 4,096 penalty entries including 512 ties, 98,304 one-sided readings, 256 ordered sampling triples with 96 misses, 64 prefix paths and 6,648 scale choices. The geometry, simultaneous quantifiers, sampling probabilities and application to cost are hand arguments. This is a structural necessity for supplied descriptions. There is no unrestricted improvement, independently checked transfer or claim of polynomial exclusion.
