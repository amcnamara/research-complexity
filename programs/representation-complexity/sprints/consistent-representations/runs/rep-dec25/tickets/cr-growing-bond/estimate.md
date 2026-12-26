# Approximate directions at both ends of a hidden edge

**COINS · cr-growing-bond · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate.** For polynomially growing bond there is a conversion whose exponent is independent of the bond, under local conditions on approximate directions and on the coupling of siblings. It works on the given tree at arbitrary depth. The estimates use finite labels. The continuous correction uses degree two per child in each amplitude, including when the approximation error at both children is nonzero. The [applications](#directions-from-local-views) include positive trees with weak local variation on **any shape**, positive chains of constant local ratio, and classes of zero and unit networks.

## Source test and result

Take a full binary tree with $`n\ge2`$ Boolean leaves. The source sends nonnegative vectors $`g_v`$ up the tree by nonnegative leaf tables and joins

```math
g_{vi}=\sum_{j,k}T_{ijk}g_{Lj}g_{Rk}.
```

The children are $L,R$, each edge dimension is at most $r$, and the root has scalar output $P$. Fix $`K\ge1`$, $`\delta=1/(2nK)`$ and $`\lambda=1+\delta`$. The following test uses no target amplitudes.

**Directed labels.** Assign a deterministic finite message in each direction on every edge. A message from a vertex toward a neighbor depends only on the messages entering from its other neighbors and on its own bit if a leaf. The tree makes every message unique. Allow different rules at all positions. At most $M$ labels are used in any direction at any edge, each specifying a nonnegative vector of coordinate sum one or the zero vector. Use $`p_v`$ for the direction sent up from $v$ and $`q_v`$ for the one sent toward $v$ from above. Think of a scalar exterior at the root with $`q_{\rm root}=1`$ and require $`p_{\rm root}`$ to be zero or one.

The leaf $`p_v`$ is its exact normalized leaf table on that bit, retaining zero. In every other direction contract the local table against the incoming vectors except on the edge being sent. Write $s$ for this vector and $t$ for the chosen outgoing direction. Require the same support, and on nonempty support require

```math
\frac{\max_{i:t_i\gt0}s_i/t_i}{\min_{i:t_i\gt0}s_i/t_i}\le\lambda . \qquad (4)
```

This is relative accuracy up to one freely chosen scale. As an example, in the direction toward the left child, $`s_j=\sum_{i,k}T_{ijk}q_{vi}p_{Rk}`$ and $`t=q_L`$. At the root the one incoming exterior vector is interpreted literally. One may check just the tuples that occur. The definitions imply exact supports by induction in both directions.

For an upward message let $`\gamma_v=\max_{i:t_i\gt0}s_i/t_i`$, or one on empty support, using the actual leaf output for $s$ at a leaf. Set $`C_v=\prod_{u\text{ below or at }v}\gamma_u`$ and $`f_v=C_v p_v`$. These scales are products of local constants read from the labels. Only on inputs with $`P\gt0`$ define

```math
\pi_{vi}=\frac{p_{vi}q_{vi}}{\sum_a p_{va}q_{va}},\qquad
w_{ijk}=\frac{T_{ijk}p_{Lj}p_{Rk}}{\gamma_v p_{vi}},\qquad
\mu_{jk}=\sum_i \pi_{vi} w_{ijk} .
```

Use a zero row of $w$ when $`p_{vi}=0`$. Each denominator for $`\pi`$ is positive because the two supports share a state of a positive assignment. The $w$ and $`\mu`$ are local to a join. Nonzero-support rows have sums in $`[1/\lambda,1]`$. The second condition is

```math
\mu_{jk}\le K^2\pi_{Lj}\pi_{Rk}. \qquad (5)
```

**Claim.** Given these messages, $P$ has a pointwise exact list of compatible real squares with $`O(nr^5)`$ scalar outputs and

```math
O(n^2 M^{12}r^{17}) \qquad (6)
```

expanded edges including the sum, even with separate compilation of all squares. No numerical precision bound enters. The number $K$ affects the required accuracy of the labels. One can use the tests with zeros, and with arbitrary positive-entry log range. In particular polynomial label count suffices for polynomial growing bond.

## Local energy comparisons

The one-sided analogues of (5) hold automatically with a much smaller loss,

```math
\sum_k\mu_{jk}\le\lambda\pi_{Lj},\qquad
\sum_j\mu_{jk}\le\lambda\pi_{Rk}. \qquad (7)
```

In fact the first vector is proportional to $`p_{Lj}\sum_{i,k}T_{ijk}q_{vi}p_{Rk}`$, except possibly for terms with $`p_{vi}=0`$. Such terms vanish because $`T_{ijk}p_{Lj}p_{Rk}=0`$. Its total mass is at most one. Replacing the sum by the leftward direction $`q_L`$ and normalizing changes each positive coordinate proportion by at most a factor $`\lambda`$ by (4). This gives the first inequality and the same calculation gives the second.

Define a radius $`h_v`$ equal to zero at leaves and otherwise

```math
h_v=\delta+\lambda(h_L+h_R)+K h_L h_R.
```

Then $`1+Kh_v\le(1+K\delta)(1+Kh_L)(1+Kh_R)`$ since $`\lambda\le1+K\delta`$. Inducting over joins gives $`1+Kh_v\le(1+K\delta)^{n-1}\lt2`$. In particular $`h_v\lt1`$ regardless of depth.

On positive upward support put $`e_{vi}=1-g_{vi}/f_{vi}`$, with zero off support. Use $`z_{vi}=e_{vi}/h_v`$ if internal and zero at a leaf. The vectors of scaled child errors are $x,y$, respectively. On any row of positive upward support, direct expansion gives

```math
h_v z_i=1-\sum_{j,k} w_{ijk}
 +\sum_{j,k} w_{ijk}(h_L x_j+h_R y_k-h_L h_R x_jy_k). \qquad (8)
```

Use zero throughout on the other rows. A leaf has zero actual error. Put $`X=\sum_j\pi_{Lj}x_j^2`$, $`Y=\sum_k\pi_{Rk}y_k^2`$, $`Z=\sum_i\pi_{vi}z_i^2`$ and

```math
(a,b,c,d)=\frac{1}{h_v}(\delta,\lambda h_L,\lambda h_R,K h_Lh_R),
\qquad H=a+bX+cY+dXY.
```

All four weights are nonnegative and sum to one. The next point is to certify the inequality $`Z\le H`$ by **actual squares** on the given tree.

### A weighted contraction identity

Let $W$ be any nonnegative array with row sums at most one. Let $p$ be a probability vector on its rows and $u$ a probability vector on its columns. Suppose $`\sum_i p_i W_{ij}\le k^2 u_j`$ for $`k\gt0`$. For an input $s$ and $`t=Ws`$,

```math
\begin{aligned}
k^2\sum_j u_j s_j^2-\sum_i p_i t_i^2
={}&\sum_j \left(k^2u_j-\sum_i p_iW_{ij}\right)s_j^2\\[0pt]
 &+\sum_i p_i\left[\left(1-\sum_j W_{ij}\right)t_i^2+
                \sum_j W_{ij}(s_j-t_i)^2\right].
\end{aligned} \qquad (9)
```

This is expansion of a variance with an extra observation zero. The mean has no row denominator.

By (8), $z$ is the weighted mean, with weights $`a,b,c,d`$, of the following four vectors.

1. The row shortfalls $`(1-\sum w_{ijk})/\delta`$, taking zero on inactive rows.
2. $`\sum_{j,k}w_{ijk} x_j/\lambda`$.
3. $`\sum_{j,k}w_{ijk} y_k/\lambda`$.
4. $`-\sum_{j,k}w_{ijk}x_jy_k/K`$.

The first vector has entries in $`[0,1]`$. Its squared norm under $`\pi_v`$ is at most one, leaving a nonnegative constant. For the second apply (9) with $`W_{ij}=\sum_k w_{ijk}`$, $`p=\pi_v`$, $`u=\pi_L`$, $`k=\lambda`$ in the notation of (9), then divide by $`\lambda^2`$. This uses (7). Do the same for the third. For the fourth use paired columns, $`W_{i,(j,k)}=w_{ijk}`$, $`u=\pi_L\otimes\pi_R`$ and scale $K$, using (5). Its input energy is $`XY`$.

Thus the four differences between $`1,X,Y,XY`$ and the four corresponding squared norms are sums of weighted squares. Add them with their weights and add the weighted squared distances of the four vectors from $z$, all in the $`\pi_v`$ norm. This gives $`H-Z`$ as $`O(r^3)`$ squares of functions of degree at most one in each child separately. No maximization or square root of a continuous input-dependent weight is used. The coefficients depend on local label tuples only.

## Propagating the same list

Use $`1-Z^2`$ as in the [fourth-power calculation](fourth.md#one-scalar-multiplier-for-every-inherited-list) at `0314ffca1c88029f2c2bc79f733201fbd62f1ee6`. The weighted version is

```math
\begin{aligned}
1-Z^2={}&(b+dY^2)(1-X^2)+(c+d)(1-Y^2)\\[0pt]
 &+a(1-H)^2+b(X-H)^2+c(Y-H)^2+d(XY-H)^2\\[0pt]
 &+(H-Z)(H+Z).
\end{aligned} \qquad (10)
```

Indeed the second line is the variance of the scalars $`1,X,Y,XY`$. The energy sum $`H+Z`$ is directly $`O(r^2)`$ squares of biaffine functions, including the pairs of one child coordinate from each side. Therefore the last line is at most $`O(r^5)`$ **local** squares, by pairing the two lists. Every new local amplitude has degree at most two in each child. Start a separate two-real-coordinate group for each new scalar amplitude by padding with one zero. At a leaf start one group $`(1,0)`$.

Identify each group with a complex number for the following two real linear updates. Multiply every inherited left group by $`\sqrt b+\mathrm i\sqrt d\,Y`$, and every inherited right group by $`\sqrt{c+d}`$. The square of the norm therefore scales by the required coefficients in the first line. All factors outside the group itself use the **other** subtree, after fixing labels. Only the current local group count is added. No extra choice of a hidden coordinate is paid at each ancestor.

At the root of any active word the direction is one and $`Z=z^2`$ for scalar $z$. Put $`h=h_{\rm root}`$. Then

```math
4P/C_{\rm root}=4(1-h)+h\left[2(1-z)^2+(1-z^2)^2+1-Z^2\right]. \qquad (11)
```

Use three additional scalar squares for the constant and first two root terms and the propagated list for the last term. Inactive words get zero in every slot.

### Circuit implementation

The labels are finite annotations, including the symbols of the leaf tables. A hidden edge carries the two oppositely directed labels. Each internal local case specifies the pairs on its incident edges and checks all three directed updates at that vertex. A leaf checks its own outgoing label and symbol. The root uses the prescribed exterior. Given a word there is exactly one complete consistent assignment, by evaluating the upward rules and then the downward rules. Require a positive upward root and defined approximate marginals, rejecting every other case. By support preservation exactly the words with $`P\gt0`$ survive. All retained local cases are those occurring in some such assignment, which can also be chosen by finite support propagation. There is no numerical test at circuit evaluation.

For each fixed boundary pair, a given interior input has at most one consistent interior configuration because the boundary specifies the incoming context. Store the local indicator, the vector $z$, and its pair products, all masked by this configuration and all multiplied by the **same** factor $`\sqrt{C_v}`$. At an internal case use (8) to express the vector and its pair products as polynomials of degree at most two separately in each child. Substitute using the two stored bases. Each product of one left entry and one right entry contributes $`\sqrt{C_L C_R}`$, including for the constant. Multiply the coefficients by $`\sqrt{\gamma_v}`$ to obtain the correct scale. At a leaf the entries are singleton tables. Sums over all consistent cases with the same boundary labels implement the masks by uniqueness.

For a fixed group, at its origin evaluate its local polynomial in the same manner. Above it carry two additional entries for the group times the common scale. At a left inheritance multiply by the right constant and the right quadratic $Y$ as specified, using the stored right basis. At a right inheritance use the left constant. This introduces one copy of the appropriate scale at every node. Apply the global factor one half and the constants from (11) at the root. Root terms involving $z$ use the root basis itself. Coefficients can depend on all incident labels in a case. The children are still on disjoint scopes. This produces one family of **real** amplitude circuits sharing the original tree on all words.

There are at most $`M^6`$ tuples per internal vertex and a constant times $`M^2`$ leaf cases. The $`O(r^2)`$ entries per boundary and group can be formed from at most $`O(r^4)`$ products each per tuple, including the sums over tuples. Thus one scalar circuit costs at most $`O(nM^6 r^6)`$. The scoped pair cache described in [the first edge calculation](fourth.md#edge-accounting) costs $`O(n M^{12} r^{12})`$ per self-product. There are $`O(nr^5)`$ scalar outputs including both real parts of the groups. Taking separate caches and the final incoming links proves (6).

## Directions from local views

Here is a class where the conditions can be checked **without** enumerating possible message vectors. Suppose all internal tables including the root are positive with within-table ratio at most $C$, $`1\le C\le2`$. Nonnegative leaf tables may have zeros. A zero leaf vector at a bit value makes the output zero on that slice. Replace such vectors by a fixed positive vector and mask all outputs by the product of the corresponding validity indicators at the end. Every internal outgoing direction is positive with coordinate ratio at most $C$.

For any upward direction labels chosen as normalized actual messages, with the leaves exact, the row weights satisfy $`w_{ijk}\le C p_{Lj}p_{Rk}`$. Indeed $`\gamma_v p_{vi}\ge\sum T_{ijk}p_{Lj}p_{Rk}`$. The context labels coming from a positive internal vertex have ratio at most $C$ if also chosen as actual directions. This gives $`\pi_{Lj}\ge p_{Lj}/C`$ and likewise on the right. Thus (5) holds with $`K=3`$ since $`C^3\le8`$.

On two positive messages measure their distance by the oscillation of the coordinatewise log ratio, that is, the largest log ratio minus the smallest. Scaling either message has no effect. Group all other incident legs into a product index for a local update. Its output distance is at most $`\theta=1-1/C`$ times the sum of incoming distances. To see this, interpolate the product input geometrically between the two endpoints. At any interpolation time the derivative of each log output is a mean of the input log ratios with weights proportional to the table row times the interpolated input. These row probabilities all dominate $`1/C`$ times the normalized interpolated input. Removing that common part bounds the difference of two means by $`\theta`$ times the input oscillation. Integrate and use additivity of oscillation for products. An identical input with zeros may be restricted to its common positive support. This elementary contraction estimate is related to the dynamic-range estimates of [Ihler, Fisher and Willsky, Theorems 6 and 8](https://www.jmlr.org/papers/volume6/ihler05a/ihler05a.pdf#page=9). The contraction by itself is an approximation statement.

Choose a nonnegative integer $l$. In each directed message store the assignments of all observed leaves on its side at distance at most $l$ from the sending vertex. Use those observations and set all others on that side to a fixed default to define the normalized exact direction. The labels update by merging and trimming the incoming views. Leaves always send their actual tables normalized. At an internal step, applying the local table to the incoming directions corresponds to another completion agreeing on the stored leaves. The two completions have identical messages on all observed leaves in the view. At distance $l$, differing internal messages have distance at most $`2\log C`$. There are at most $`2^l`$ frontier vertices. By the preceding bound, (4) holds whenever

```math
2\log C\,(2\theta)^l\le\log(1+1/(6n)). \qquad (12)
```

For $`l=0`$ use the undamped bound. A smaller number of differing frontier vertices replaces $`2^l`$ when known. With at most $s$ observed leaves in each such view, $`M\le2^s`$. The label contains just their values, since their positions are fixed by the edge.

### Three regimes

* **Arbitrary shape.** Put $`l=\lfloor\log_2\log_2(n+2)\rfloor\ge1`$. Allow **all** positive internal tables with $`C\le1+\tfrac12(24n)^{-1/l}`$. Then $`2\theta\le(24n)^{-1/l}`$ and (12) holds, using $`\log(1+1/(6n))\ge1/(12n)`$. The observed leaves in a directed view form an antichain of size at most $`2^l`$, so $`M\le n+2`$. This proves polynomial size for every polynomial bond on **any** full binary tree. Arbitrary data-dependent constants at a leaf are allowed. The local ratio tends to one but its $n$-th power can exceed every polynomial.
* **Limited local observations.** For $`C\le4/3`$ choose $`l=\lceil\log_2(24n)\rceil`$. Then $`2\theta\le1/2`$. Any shape with $`O(\log n)`$ observed leaves in each such directed view qualifies. For example separate successive branching vertices of a skeleton by paths of length greater than $`2l`$ with one new observed bit hanging off each internal path vertex. A view meets at most one skeleton vertex and only linearly many path positions in $l$. This allows arbitrarily many genuine branching joins.
* **Chains.** On a comb there are at most two internal frontier vertices per view for $`l\ge1`$, with $`O(l)`$ observed leaves. Thus $`4\log C\,\theta^l`$ suffices in (12) in place of the left side. This gives polynomial size for $`C\le2`$ with $`l=\lceil\log_2(48n)\rceil`$. More generally any fixed finite $C$ works by increasing $K$ to at least $`C^{3/2}`$ and taking $`l=O_C(\log n)`$ with $`4\log C\,\theta^l\le\log(1+1/(2nK))`$. A bit-dependent matrix at a path position can be implemented by its own leaf selecting a slice of a trivalent table. The ratio premise then applies to that table. A scalar per bit value can first be removed and restored by singleton square roots.

### Zero and unit realizations

On exactly the same tree let every table have **positive integer** entries at most $A$, with the indicated ratio condition on the internal vertices. Replace each nonroot edge state by the state and a copy number between one and $A$. Each nonroot table ignores child copy numbers and allows its own outgoing copy numbers one through the original entry. To handle the root, give one child edge an additional independent copy number between one and $A$, ignored at the child and allowed at the root through the root entry. Every accepting configuration now has weight one. Summing the copies gives the exact previous table on all words. These sources have $`B=0`$, with bond at most $`rA^2`$. Polynomial $A$ suffices. For example on arbitrary trees use **any** pattern of either $D$ or $`D+1`$ at each internal position with $`D=\lceil 2(24n)^{1/l}\rceil`$ in the first regime. The result applies by summing the copies first. Individual original tensors can have full leg ranks, for example constant background plus a diagonal increment. No claim that arbitrary zero patterns admit such a representation is needed.

The label test itself permits other zeros. Its failure on certain unit sources with cheap squares is tested separately.

## Comparison and checks

The [reviewed tree argument](../cr-joins/construction.md) at `c81ba0cdc223e095732b1c2371513354502855a9` pays for individual coordinate choices through the ancestors of a defect. [The branching identity](../cr-branch/branch.md#proof-of-3) at `b1f6802aa2719e2b7f62adfcf693e49af95a8e5a` instead increases powers at each join. Neither cost appears in (6). The dependence here is on (4) and (5), beyond the original source hypotheses. [The linear word identity](../cr-words/ratios.md#local-shares) at `8b6d0ca50bb5abd4022065a69bf398527d230ee3` uses two directions but no product of two varying child errors. [The interval comparison](../cr-switch/scale.md) at `0f7228c1a25039f07451d90463041dfdd584a8a1` allows extremely large gaps and optional exact identity links at width two. A uniform local contraction need not hold there. Conversely (6) applies at arbitrary polynomial bond, uses neither diagonal data nor a fixed link and includes arbitrary branching.

[The concurrent scalar estimate theorem](../cr-free-range/gauge.md) at `f765a88ac6f0485669a0ea1384e48245596dac93` needs only an unambiguous scalar approximation up to a factor exponential in the log-range parameter and retains an exponent depending on the source bond. Here the messages yield a single unambiguous approximation by the product of the scales $`\gamma_v`$, restricted to the supported words. It overestimates by at most $`\lambda^{n-1}`$ by (4) and multilinearity. The internal local accuracy and joint bound are used to remove the bond dependence of the exponent. They are additional assumptions.

[Estimate.lean](Estimate.lean) proves the centered-sum identity, (9), the radius inequality, (10) and the scaled root equation. Use [the Lean command and pin](fourth.md#checks-and-scope) with `Estimate.lean`. All five results give only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The directional contraction, marginal comparison, unambiguous implementation and resource estimates are hand proofs.

Run `python3 -B estimate.py` here. [The rational test](estimate.py) uses five bits, bond three and a branching join on unequal subtrees. On all 32 dense cases the internal directions are the default all-zero-input directions, irrespective of the actual input. There are 128 positive local corrections. In the unit-table test the directions are locally rounded after exact normalization of the candidate. The checks include 16 active and 16 zero words with 64 positive corrections on active words. The test verifies every row and column surplus, both variance identities, both local marginal comparisons through the corresponding coefficients, scaled errors and equality of the weighted squares with direct contraction. It computes squared group norms and checks the final scale, without constructing the compiled DAG or testing asymptotics. No independent review or priority claim is assumed.
