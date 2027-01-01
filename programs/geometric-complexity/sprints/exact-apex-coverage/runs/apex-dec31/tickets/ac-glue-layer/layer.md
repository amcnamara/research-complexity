# A polynomial change can leave an exponential one-layer completion cost

**Given any exact cover, the separation is possible.** It costs at most four times the supplied size plus a polynomial in the number of bits and the desired local test size. For each fixed polynomial test size, any group of that many missed patches can share one comparison. Completing them all in a single layer can still take exponentially many comparisons. This is an author result for the faces question. It does not require the existence of polynomial exact covers.

The [supervisor's shared-layer candidate](https://github.com/amcnamara/research-complexity/blob/f044ec8afd9d722cf8995f0aa3e4a94c510ad43e/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports/shared-layer.md#small-groups-can-all-pass-while-the-common-layer-is-exponential) provides the ambient-slope criterion, the interpolation idea and the exponential initial example. Two changes remove that initial expense. A small graph of signs replaces the exponential table of labels. A copy of the supplied cover receives the original price wherever a guard is zero, but receives identically zero on the open patches used for the lower bound. Accounting for the **physical** slopes of its entire implementation is essential.

## Statement

Use the [sprint model](../../../../SPRINT.md). For a binary word $X$ on $k$ positions let $p(X)$ consist of singleton bits and distinct unordered pair products. Write $`w=(a,y)`$ for the price and $`H_X=(1,-p(X))`$. A simple wall has $`H_X w=0`$ and all other gaps strictly positive. A fixed graph uses raw coordinates, zero, binary sums and binary maxima. Depth, sharing, repeated inputs and unused gates are unrestricted. Each physical gate costs one. Exact coverage asks for a nonpoint maximizing face at some physical maximum on every simple wall away from proper equality cuts between vertices within a wire. There is no output or tolerance.

An initial graph $B$ misses a patch if it is a relatively open part of a simple wall where all of its wires have fixed point faces. Let $C(B)$ count the fewest additional physical maxima in **one** layer needed to complete coverage. Their inputs may be arbitrary shared sums of raw and initial wires, with no added maximum feeding another. This number does not charge the new sums. We give a separate bound on those sums for the local tests.

Take $`k=n+b+2`$, with $`n\ge2`$ and $`b\ge0`$. The positions are an anchor $0$, a set of $n$ free positions, $b$ spare positions and one further position $`\star`$. Fix $`3\le r\le 2^n`$ integral. Put

```math
 \begin{aligned}
 m&=4(n+1)r, & d_F&=(n+1)(m+1),\\[0pt]
 \ell&=2(n+m+1), & t&=2d_F\ell+4.
 \end{aligned}                                                          \qquad (1)
```

For **every** exact cover $G$ on these $k$ positions of physical size $s$, there is a single initial graph $B$ of size at most $`4s+(k+r)^{O(1)}`$ with all of the following properties.

* Every region of fixed earlier choices meets at most one missed label, even using weak choices at ties.
* For any set of at most $r$ free words, one comparison serves **every** missed patch whose label restricts to a word in the set. In particular any $r$ missed patches share one comparison.
* The whole layer obeys

```math
               \frac{2^n}{t-1}\le C(B)\le\left\lceil\frac{2^n}{r}\right\rceil . \qquad (2)
```

The lower bound holds even for fractional covers by comparisons. There are test patches with arbitrarily small positive margins after normalization. One can designate up to $`\min(m,\binom b2)`$ spare pair prices whose signs at every miss are prescribed by the construction as functions of the free word.

Thus for $`b=0`$ and any fixed positive integer $c$, take $`r=\min(k^c,2^n)`$ for sufficiently large $k$. Each choice of $c$ gives its own family. The initial cost is $`4s+k^{O_c(1)}`$ and $`C(B)\ge 2^k/k^{O_c(1)}`$. For the finitely many small sizes, including $k=2,3$, compare the height separately with each nonzero label form, omitting the zero word. Only its wall remains and one comparison suffices. For an example using only spare prices as markers in the sign bank, take $b$ a sufficiently large constant times $n$ and $`r=n`$. This gives $`C(B)\ge2^{\Omega(k)}`$ and $`\binom b2\ge m`$.

## A compact family of signs

For each free word $x$ we need a vector $`z_x`$ of $m$ bits with these two properties.

1. The vectors $`(1,z_x)`$ on any set of at most $r$ distinct words are independent over the rationals.
2. For every real $`(n+1)\times(m+1)`$ matrix $F$, fewer than $t$ words satisfy

```math
                     F(1,z_x)=\lambda_x(1,-x),\qquad \lambda_x\ne0.       \qquad (3)
```

In addition the bits must be signs of functions of the **free singleton coordinates only**, obtained with polynomially many minima, maxima and negations. We prove existence, with the graph fixed before all prices. There is no runtime randomness.

**Short tables.** On the binary cube choose $nt+2$ linear maps over $`\mathbb F_2`$ into $`\rho=\lceil\log_2(t^2)\rceil`$ bits such that every set of at most $t$ words is separated injectively by one map. Indeed for a fixed set of size $`\min(t,2^n)`$ a uniform binary matrix has collision probability at most $`\binom t2 2^{-\rho}\lt1/2`$. Use independent matrices and a union bound over at most $`2^{nt}`$ sets. Extend smaller sets to this size. Fix the maps.

For each map give each image address an independent uniform $m$-bit entry. Let $`z_x`$ be the coordinatewise sum modulo two of the entries at the images of $x$. On any set of at most $t$ distinct words these vectors are jointly uniform and independent. Condition on all tables except one whose corresponding map is injective there. Its selected entries are independent uniform translations.

For the sign realization, a positive free singleton represents one and a negative one represents zero. Negation reverses a sign, minimum takes conjunction and maximum takes disjunction. Use the absolute value of one free singleton and its negative for constants. Parity of two signs takes a constant number of these operations. Each binary map therefore costs $`O(n\rho)`$ such operations. An address is specified by a conjunction of its literals, and a table bit by a disjunction of the corresponding addresses. Combining these signs costs at most

```math
              O\big((nt+2)(n\rho+m2^\rho(\rho+1))\big).                   \qquad (4)
```

Write $`Z_j`$ for the resulting signed functions. Whenever no free singleton is zero and their signs specify $x$, the sign of $`Z_j`$ is $`(z_x)_j`$ with a positive sign representing one. Its magnitude is at least the least absolute free singleton, since every operation returns a signed copy of one of them. All intermediate functions depend only on those coordinates.

**Incidence count.** For a specified ordered list of $`j\le r`$ distinct words, the chance that the last augmented vector lies in the span of the preceding ones is at most $`2^{j-1-m}`$. A subspace of dimension $h$ contains at most $`2^h`$ binary vectors by projection to independent coordinates. Summing over lengths and choices gives at most $`\sum_{j=1}^r 2^{nj+j-1-m}\lt1/4`$.

For a fixed $F$, each possible vector $z$ can match at most one word by (3), since the height reading determines the nonzero multiplier. For all ordered lists of $t$ distinct words the corresponding events on a **common space of ordered marker tuples** are pairwise disjoint. The tuple of sampled entries on each list is uniform on that space. Hence the expected number of matching lists is at most one. At least $t$ matches would give at least $t!$ matching lists, with probability at most $1/t!$. If $`t\gt2^n`$ this bad event is empty.

To cover matrices chosen after the tables, use all height-zero tests and all coordinate tests for (3) on every binary input $z$ and every free word $x$. Each coordinate test adds the corresponding bit times the height to that coordinate. These are at most $`L=(n+1)2^{n+m}`$ linear forms in the $`d_F`$ entries of $F$. The vanishing ones are determined by a basis selected from the vanishing forms, with at most $`d_F`$ elements. Thus at most $`(L+1)^{d_F}\le2^{d_F\ell}`$ distinct matching relations occur. Take one matrix per relation, independently of the sampled tables. The total failure probability for (3) is at most $`2^{d_F\ell}/t!\lt1/4`$ by (1). Both required properties follow simultaneously. Fix one such family for the rest of the construction.

## Gates of the initial graph

We describe signed functions throughout. Represent $f$ by two physical wires $`(f^+,f^-)`$ whose difference is $f$. Add pairs componentwise and negate by exchanging the components. The maximum of two pairs has representation

```math
      \big(\max(f^++g^-,g^++f^-),\ f^-+g^-\big).                          \qquad (5)
```

This costs at most four physical gates including all sums. The input gap of the physical maximum is exactly $f-g$. A minimum uses negation. Use $`[u]_+=\max(u,0)`$. Positive integer multiples use binary doublings and sums. These conventions count all intermediate wires, with each pair shared at all uses.

**Spare signs and the guard.** Designate any subset of marker indices, assigning each a different raw pair price $`U_j`$ between spare positions. This set may be empty. With $`A=16k`$ and $`J=32k^2`$ put

```math
 \begin{aligned}
 V_j&=JU_j\ \text{at designated indices},\qquad V_j=Z_j\ \text{elsewhere},\\[0pt]
    E_j&=\max\{\min(Z_j,JU_j),\min(-Z_j,-JU_j)\}\quad\text{at designated indices}.
 \end{aligned}
```

Take $`d_*`$ to be the minimum of $`y_0`$, all absolute free singletons, all negated spare singletons and all designated $`E_j`$. Exclude $`y_\star`$ from this minimum. Put

```math
        P=\sum_{i\lt h}|y_{ih}|,\qquad L_y=P+\sum_i |y_i|,\qquad D=[A(d_*-P)-L_y]_+. \qquad (6)
```

The two sums include all positions. A single wrong sign or zero at a designated test makes $`E_j\le0`$, so $`D=0`$. This still holds with any number of wrong signs. If $`D\gt0`$ then $`d_*\gt P`$, $`A d_*\gt L_y`$, and every designated sign agrees with the marker sign. In that case $`|V_j|\ge d_*`$ at **every** index. Use explicit positive parts of every singleton other than $`\star`$ to record the strict signs.

**Copy of the supplied cover.** For every raw price coordinate $u$, including height, supply $G$ in (5) with the signed input

```math
                          [u-D]_+-[-u-D]_+.                              \qquad (7)
```

Supply zero by the zero pair. Include every gate of $G$ once in this representation, even if unused. When $`D=0`$ the signed inputs are the original prices. When $`D\gt|u|`$ the two positive parts in (7) vanish strictly on a neighborhood. These two statements will be used in different regions.

**Bank and adjacent labels.** Include

```math
                 [A V_j]_+,\qquad [A V_j+q]_+                             \qquad (8)
```

for every marker and every raw coordinate $q$, including height. For every position $`i\ne\star`$ include the positive parts in the following expression and also include $`[T]_+`$.

```math
              T=y_\star+\sum_{i\ne\star}\big([A y_i+y_{i\star}]_+-[A y_i]_+\big). \qquad (9)
```

This completes $B$. Apart from $4s$ and (4) times an absolute constant, the cost is $`O((k^2+m)\log(k+1)+mk^2)`$, sharing scaled wires. No coefficient bound on $G$ is needed.

## All missed patches, including transition regions

The nonpoint locus of a wire is closed, as a finite union of sets where specified distinct vertices both maximize. A finite cover of the generic part by such loci therefore covers every simple contact, by density. A wire with a point face agrees with its attained linear form on an ambient neighborhood. These observations apply to physical wires.

First suppose $`D=0`$ at a simple contact missed by $B$. Every physical wire would be locally linear. In particular the signed guard is locally linear. A nonnegative linear form vanishing at an interior point of a neighborhood is zero on that neighborhood. Thus (7) would there give back the original graph, all of whose values would be locally linear by (5). This contradicts exact coverage of $G$. This argument handles all boundaries of the guard, including intersections of branch changes and the case of vanishing raw coordinates.

It remains to treat simple contacts with $`D\gt0`$. The anchor bit must be one, spare bits zero, and free bits $x$ given by their positive singleton signs. Indeed the contribution to a single bit change from all incident pairs has absolute value at most $`P\lt d_*`$. A mismatch at any of those positions would violate a strict comparison with the word differing only there. This argument holds for either value of the last bit. Write $`X_0(x),X_1(x)`$ for the two labels so specified, distinguished by the bit at $`\star`$.

By (6), all $`A|y_i|`$ for $`i\ne\star`$ exceed $`L_y`$, so (9) equals the linear difference between the two label forms throughout a neighborhood,

```math
                    T=(p(X_1(x))-p(X_0(x)))^\top y .
```

The simple wall label is $`X_1(x)`$ when $`T\gt0`$ and $`X_0(x)`$ when $`T\lt0`$. A zero would contradict simplicity. The physical maximum for $`[T]_+`$ and the singleton comparisons have strict choices. Thus even a region of **weak** fixed choices cannot meet missed patches of two different labels. The conclusion holds regardless of all branches of (7) and of the copy of $G$. Extra contacts there may remove patches from consideration.

At a wall $`|a|\le L_y`$. Hence $`A|V_j|\gt |q|`$ for every coordinate in (8). On an ambient neighborhood of each such price the following identities hold, including the indicated ambient slopes.

```math
     [A V_j+q]_+-[A V_j]_+=(z_x)_j q,\qquad H_{X_0(x)}w-[T]_+=H_{X_\eta(x)}w \qquad (10)
```

Here $`\eta`$ is the bit of the wall label at $`\star`$. The first equality cancels *all* slope variation of the marker itself, even on different patches with that sign. For up to $r$ free words use independence to prescribe each coefficient of $`H_{X_0(x)}`$ as a rational affine function of $`z_x`$. Take the corresponding linear combination of raw prices and differences in (10), then subtract $`[T]_+`$. This single signed expression has exactly the required nonzero slope and zero value on **every** assigned patch. Splitting the signs after clearing a common denominator yields one physical comparison. In a missed patch all its old summands have point faces. Its two summed inputs therefore expose distinct points at equality.

For $`h\le r`$ distinct free words, solve on any nonsingular $h$-column minor of their augmented rows with all other coefficients zero. The determinant and every replaced-column determinant have magnitude at most $h!$ by expansion. One common positive denominator works for all coordinates, with $`O(r\log(r+1))`$ bits for all numerators and denominator individually. Using the bank pairs, even private sums cost $`O((m+1) k^2 r\log(r+1))`$ gates per comparison. Partitioning the free words into groups of size at most $r$ proves the upper bound in (2). No restriction on coefficients or sum reuse will be needed for the lower bound.

## Actual misses and the complete slope count

For every free word $x$ choose the following open ranges. Use the required signs of the anchor, free and spare singletons with pairwise distinct magnitudes in $(2,3)$. Take all pair magnitudes in

```math
                          (1/(8k^2),1/(4k^2)).
```

All pairs are positive except that the designated spare prices have their required signs. Set $`y_\star`$ so that (9) is $`-\epsilon`$ or $`+\epsilon`$, with $`0\lt\epsilon\lt1/(16k^2)`$. Explicitly subtract from the desired value of $T$ the sum of $`y_{i\star}`$ over the positive nonstar singletons. These incident prices are positive and include the anchor term. In particular $`y_\star`$ is strictly negative and $`|y_\star|\le P+\epsilon`$. Set height equal to the form of the designated $`X_\eta(x)`$. With the last bit fixed, any label differing from the dominant signs loses more than two in singleton contributions and can gain at most $P$ in pairs. The two labels matching the dominant signs differ by exactly $`\epsilon`$. These inequalities give a simple wall. As $`\epsilon`$ tends to zero this supplies arbitrarily small positive margins even after scaling to unit norm. One may perturb within the strict ranges on the simple wall.

Now $`P\lt1/8`$, $`L_y\lt3k+1`$ and $`d_*\gt2`$. Indeed each scaled designated magnitude exceeds four and its matching signed marker has magnitude in $(2,3)$. Thus $`D\gt L_y`$, all raw inputs of $G$ lift to zero in (7), and they do so identically on an ambient neighborhood. We verify both that **all** physical wires have point faces and that none supplies additional directions that could invalidate the count.

Project ambient slopes to height and the $n$ pair coordinates $`y_{0i}`$ between the anchor and free positions. On these test patches each physical wire has a projected slope of the form

```math
                            R(1,z_x)                                    \qquad (11)
```

for one matrix $R$ per wire, fixed across words. The following cases account for the entire graph.

1. Raw slopes are constant. The sign calculations are linear locally, since each selected expression is a signed singleton. Equalities at intermediate comparisons between these expressions can occur only for identical local forms by the distinct magnitudes. In (5) identical input forms for the signed comparison mean the actual two inputs also agree identically there. Thus these physical wires have point faces. Their projections are zero. The same reasoning applies to all guard minima and agreement tests, as the checked magnitudes exceed four and the agreements reduce locally to absolute marker values. No checked spare price lies on a projected axis.
2. In $P$ and $`L_y`$ every absolute value is strict. The only pair coordinates seen in projection have fixed positive signs. Hence all physical intermediates of (6) have constant projected slopes, including the strict positive arm defining $D$. In (7) both arms compared with zero are strictly negative. Every physical component of these pairs has constant projected slope. In particular the two components of each resulting zero difference agree as forms on this neighborhood. This property persists throughout the paired copy of $G$. A sum adds equal components and a maximum compares two identical cross sums, then returns a pair of equal components. No accidental nonpoint face arises. The projected slopes remain constant even if the original graph had arbitrarily many unrelated breaks.
3. The terms in (9) involve only singleton and $`\star`$-incident coordinates. All comparisons there are strict, including the last one. Their projected slopes are zero.
4. In (8) both tests are strict. The pair for $`A V_j`$ has zero projection. Adding the raw $q$ and taking its positive part contributes just $`(z_x)_j`$ times the projected coordinate vector of $q$ to the signed slope. The negative component used in (5) has zero projection for this implementation, since $q$ uses the pair $(q,0)$. This accounts for the two physical components, all intermediate sums and also $`[A V_j]_+`$. Thus (11) holds.

These verifications give actual missed open patches, allowing removal of any finite list of proper cuts. A further sum of any wires still has (11), with arbitrary multiplicities and shared uses. Each new comparison therefore has one projected difference $`F(1,z_x)`$ valid on all the test patches.

Take one such patch per $x$, say with last bit zero. In any finite successful layer some comparison must have full ambient difference a **nonzero** multiple of $`H_{X_0(x)}`$ there. Otherwise each comparison with distinct slopes could be tied only on a proper cut of the patch, and coincident slopes give point faces. A finite union of the proper cuts, including the genericity exceptions of the enlarged graph, cannot exhaust this relatively open set. This is the necessary direction of the supervisor's [linear criterion](https://github.com/amcnamara/research-complexity/blob/f044ec8afd9d722cf8995f0aa3e4a94c510ad43e/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports/shared-layer.md#a-linear-criterion). The projected normal is exactly $(1,-x)$ by the anchor. Hence (3) bounds each physical comparison by $t-1$ of the chosen patches, proving (2). With nonnegative weights on comparisons serving whole patches the same count follows by summing the constraints that each patch receives weight at least one. Simultaneous witnesses cannot lower this count.

## Limits and verification

The example applies to one fixed initial graph and one last layer. It does not constrain arbitrary redesign, more layers or deletion of terminals from a true minimum. In particular $L(k)$ is still open. The supplied $G$ may concentrate its contacts at one last maximum with shared suppliers, or have many witnesses and exponentially many irrelevant breaks. Its whole size enters $4s$. Adding arbitrary new wires to $B$ before the final layer could invalidate (11).

The [reviewed exact subtraction identity](https://github.com/amcnamara/research-complexity/blob/f044ec8afd9d722cf8995f0aa3e4a94c510ad43e/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md) applies to $G$ and to an exactly completed graph. With $`P_{\rm all}`$ the sum of all physical maximum polytopes once, $`C_{\rm base}`$ the correlation base and $K$ its pyramid with apex $e$, it gives $`P_{\rm all}+C_{\rm base}=Q+K`$ for $`Q=P_{\rm all}\cap(P_{\rm all}+C_{\rm base}-e)`$. There is no estimate here on the price of that intersection. The initial graph has open misses. Replacing exact coverage of $G$ by prescribed accuracy would leave the argument at $`D=0`$ unjustified. The conclusion concerns geometry only.

[Control.lean](Control.lean) checks twelve statements on pairs, the two clipping cases, nonnegative linearity at zero, sign agreement, the guard inequalities, dominance, the bank and adjacent labels. [Incidence.lean](Incidence.lean) checks uniqueness under nonzero rational alignment, disjoint tuple counts, the factorial number of orderings and the finite tail estimate under uniformity of the specified events. All sixteen reports use only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The table existence and size estimates, matrix pattern count, gate and face arguments, projection and asymptotics are written proofs. Independent review and priority are open.

```sh
ticket=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-glue-layer
node graph/github_math.cjs "$ticket/layer.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Control Incidence
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$f.lean" || exit 1
  done
)
```
