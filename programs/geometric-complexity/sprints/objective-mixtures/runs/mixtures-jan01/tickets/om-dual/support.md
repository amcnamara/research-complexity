# Sparse witnesses below the count and dense failures above it

**DUAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** Two different quantifiers in the [mixture test](../../../../MODEL.md) give very different answers about support.

* Fix any $`0\lt\delta\lt1`$. For every $Q$ and every dictionary below a positive constant depending on $`\delta`$ times $`D\log D`$, one simultaneous signed violation needs only $`O(n^{1+\delta})`$ masks and columns. The available mixtures can keep all single frequencies and most pair frequencies fixed.
* Given any successful input of cost $`a+b`$, there is a failing dictionary at cost $`a+b+O(D)`$ for which **every** violation needs $`\binom k2`$ masks even in a sparsest representation, and at least $`\binom k2+1`$ signed columns. It can pass a prescribed finite grid as well. This holds starting at the unknown minimum $`B(n)`$.

Both attacks use the complete final dictionary. The second example admits a one-row repair. It precludes a universal reduction of the fixed-dictionary test to sparse mixtures. It puts no floor on the cost of a redesign.

## Uniform mixtures on fewer masks

Put $`r=\lfloor n/12\rfloor`$, $`k=3r`$. Choose integers $`t,u\ge1`$, $`p\ge2`$, $`t\le r-2`$ and $`t+u+p\le2r+3`$. Set $`s=u(p-1)`$. For any nonnegative dictionary of width

```math
         b\lt tu\log_2 p-\left(tp+\binom t2\right)\log_2(s+1)           \qquad (1)
```

there is a **uniform** mixture of $s$ distinct masks with a signed violation. There are at most $`t(p-1)`$ positive entries at a single winning vertex and just one negative entry. For the asymptotic claim take

```math
     u=r,\qquad t=\lfloor\delta r/8\rfloor,\qquad p=\lfloor r^\delta\rfloor+1.
```

For sufficiently large $r$ the label budget holds. The first term in (1) is at least $`\delta tu\log_2 r`$. The deduction divided by $`tu\log_2 r`$ is at most $`3(p/r+t/(2r))\lt\delta/2`$ eventually. The conclusion follows since $`D=\Theta(r^2)`$.

Reserve two labels $`a^+,a^-`$ for each of $t$ modes, $u$ item labels, $`p-1`$ anchor labels and $`r-2-t`$ inert fillers. An array $J$ assigns an independent tag $`J_{ai}\in[p]`$ to each mode and item. For each item $i$ and anchor $`e\in[p-1]`$ one mask contains those two labels, all fillers and one label per mode. Use $`a^+`$ if $`J_{ai}\gt e`$ and $`a^-`$ otherwise. The masks have size $r$.

Keep one largest class with identical counts of the following events.

* Each positive mode label occurs.
* Both positive labels of each pair of distinct modes occur together.
* A positive mode label occurs with a specified anchor.

There are $`tp+\binom t2`$ counts, each from zero to $s$. Thus the binary logarithm of the class size is at least the right side of (1). By complementarity and the fixed item-anchor grid every single and every pair count is fixed **except possibly those between a mode label and an item**. The count of $`a^+`$ is $`\sum_i(J_{ai}-1)`$, so the sum of tags in each mode is fixed.

Use target words with the two distinguished bits set to $`(0,1)`$. For mode $a$ turn on just $`a^+`$ among mode labels. At threshold $`l\in[p-1]`$ turn on the items with $`J_{ai}\le l`$ and the anchors with $`e\gt l`$. All other labels are off. At this word the mask for $`(i,e)`$ has hit count

```math
            1_{\{J_{ai}\le l\}}+1_{\{l\lt e\}}+1_{\{e\lt J_{ai}\}}.
```

This is one or two by the three comparisons, giving zero deficit. If $`J,K`$ in the class differ, there is an $`a,i`$ with $`J_{ai}\lt K_{ai}`$, since the row sums agree. The word of $K$ at mode $a$ and threshold $`l=J_{ai}`$ has **zero** hits on the mask of $J$ with $`e=l`$, giving strictly positive deficit. The same reasoning works in the opposite direction.

For each array take the mean $`\nu_J`$ of its displayed columns at any one maximizing vertex of its own mixture. By (1), two arrays have identical supports of $`F\nu_J`$ among the $b$ coordinates. Let $w$ be the displayed column of $K$ losing at $J$, with its own vertex retained. Its factor support is contained in the shared support. As in [the original simultaneous argument](prefix.md#one-vector-against-the-entire-dictionary) at `bbfd4ed2fa631d030ac1e80fcbba52c364e445d3` take $`z=(1+\epsilon)\nu_J-\epsilon\delta_w`$ for a common sufficiently small positive $`\epsilon`$. Then $`Fz\ge0`$ and $`S_J^\top z\lt0`$ even if both translations maximize at $J$. This uses no independence of the factors and allows all signed kernel corrections. If pure rows work, the mass-one pairing forces strictly positive subtraction.

## A limit of this way to save masks

Fix the payload domain $`X\subset\mathbb R^m`$ finite and the same $s$ affine payload hits $`H_j`$ for all arrays in a given mode. Allow any binary mode flags $`d_j`$. Consider only the trace

```math
       W=\{x\in X:H_j(x)+d_j\in\{1,2\}\text{ for every }j\}.
```

If $W$ is nonempty, take the mean $v$ of **all** its points. For each $j$, $`H_j(v)\gt1`$ requires $`d_j=0`$, and $`H_j(v)\lt1`$ requires $`d_j=1`$. At equality every point of $W$ has hit exactly one before adding its flag, since its possible deviations have just one weak sign. Thus the signs of $`H_j(v)-1`$ determine $W$. Indeed use the forced flags where strict and require hit one at equality. These conditions contain $W$ and imply all the original tests.

The number of sign patterns, including zeros, is at most $`\sum_{i=0}^m 2^i\binom si`$. To see this add a hyperplane. Each old relatively open sign region crossing it gains two regions, and crossing regions inject into the sign regions of the old arrangement on the new hyperplane. Regions contained in it or disjoint gain none. The recurrence with base value one gives the sum, also covering constant and repeated tests. For $`s\ge m\ge1`$ the sum is at most $`(2\mathrm e s/m)^m`$ by the binomial expansion with parameter $`m/(2s)`$. For $`s\lt m`$ count the $`2^s`$ flag lists directly.

With $t$ modes the logarithm of the number of trace tuples is at most $`O(tm\log(1+s/m))`$ including the empty trace. Our example has $`m=u+p-1`$, and reaches this order with the stated choices for each fixed $`\delta`$. In particular $`s=O(n\log n)`$ and $`m,t=O(n)`$ give only $`O(n^2\log\log n)`$ bits **for this fixed payload scheme**. A stronger bound may exploit changing payload hits, other words, joint factor incidence or numerical values. The [overall zero count](levels.md) at `591a22736675cda3fdef22ff934eb7454f12114d` has a different, unrestricted scope.

## Both support requirements can be tight at once

Apply the [tie example](tie.md) at `8fbb856bcd4eb2ca8f838a09d0065bd66b3b9340` with $`r\ge2`$. Use $`d=\binom k2`$ and the pair vector $y$ of a mixture. Every target and translation reading depends only on $y$. Its feasible affine hull has dimension $`d-1`$ by [the exchange argument](tie.md#the-whole-negative-body). The convex hull of any $`d-1`$ or fewer pure pair vectors lies in a proper affine subspace. There are finitely many such hulls. Conversely every feasible $y$ is representable by at most $d$ masks by affine dependence elimination.

When choosing $`y^*`$ in that example, avoid all those proper subspaces, all old reading ties between distinct affine functions, and **any preassigned finite union of proper affine subspaces** of the feasible affine hull. Such a choice exists in the relative interior, since the excluded union has empty interior there. It admits a mixture positive on every mask. Indeed one can extend the segment from the uniform average through $`y^*`$ a little farther within the image, and mix the resulting point with a little of the uniform average. Shrink the closed band to remain disjoint from all exclusions before setting the guard scale. This changes no counts.

The dictionary then works off the band, including **every** mixture representable by fewer than $d$ masks and the preassigned probes. All failures lie in the band, and at the center the explicit signed violation needs $`m+1`$ columns, with $m$ the number of tied vertices. Every violation needs at least these many columns by the individual indicator inequalities. The center may be represented using exactly $d$ masks with the same row, so both minima hold simultaneously. Taking the simplex $`m=d`$ gives the stated overhead. Taking the cube $`m=2^j`$, $`1\le j\lt d`$, gives the same mask requirement together with the near-width column bound of the tie example at its stated extra cost. The prescribed probes precede the dictionary. An adaptive probe chosen from a particular dictionary is outside this exclusion.

## Comparisons and checks

[OUTER's order argument](../om-outer/orders.md) at `f3effb935e7cd1b30d4b230afdbd4c7a2c67639f` already fixes every single frequency with quadratically many ordered pairs. Here one threshold per item suffices for a witness against another array. The smaller crossed family and the extra frozen pair frequencies cost a constant in the exponent. These bounds do not exceed the order $`D\log D`$. No independent or priority claim.

[Sparse.lean](Sparse.lean) checks tightness, loss at the distinguishing threshold, the crossing implied by equal sums, and the aggregate sign and equality implications. Lean 4.19.0 with zero trust reports only `propext`, `Classical.choice` and `Quot.sound`. [sparse.py](sparse.py) checks 6,561 and 4,096 arrays, respectively 7,056 and 576 ordered comparisons in the largest classes, and all 256 and 512 single-mode flag lists. The arrangement count, support arguments and generic band choice are hand deductions.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual
python3 -B "$t/sparse.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Sparse.lean")
node graph/github_math.cjs "$t/support.md"
```
