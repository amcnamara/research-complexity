# An odd volume is forced strictly inside the apex cone

**Supervisor result on [signed reuse](../../../../../OBLIGATIONS.md).** Suppose two supports have opposite formal height parities and agree on the boundary of the apex cone, as in [the paired contact test](contacts.md). Near a tie with a base simplex of dimension $q$ satisfying the binary independence condition below, their **sum** must expose a face of odd projected $q$-volume at a price where the apex **strictly wins**. In fact there is a parity identity over all the interior rays of a specified local fan. It does not require the two supports to exchange order on crossing the boundary.

For $q$ a power of two, at least one reached physical maximum already has such a face. With $`q+1`$ selector bits and $m$ tag bits, the required binary direction spaces at these interior prices take at least $`2^{m(q+1)}`$ different values. The same maximum can realize the local test on that many prescribed patches at polynomial cost. The cost over **all** patches remains **Open**.

## Setting and local coordinates

Use the minimum $`J(d)`$ from [the contact reduction](contacts.md#three-measurements) at `978fd5441f3777fe0ca4cfb7cf0e59fbc59bf71f`. Write $`D=d(d+1)/2`$ and $`p(x)`$ for a binary word's singles and distinct pair products. On prices $`w=(a,y)`$, the apex has score $a$, the base words have scores $`p(x)\cdot y`$ and $`h(y)`$ is their maximum. Let $U,V$ be wires with every formal coefficient of $a$ even in $U$ and odd in $V$, and

```math
                       U(h(y),y)=V(h(y),y)
```

for all $y$. Use only prices and zero, exact binary addition and maximum, charging every physical gate once under arbitrary depth, repetition, fan-out and redesign. This is a necessary test arising from the all-signed-integer parity problem with unrestricted lattice slack. We do not assume an output formula for any base score. The statements below concern just the two wires of the test.

Fix $`r=q+1\ge2`$ base words $`x_1,\ldots,x_r`$ whose columns

```math
                   H_i=(1,-p(x_i))
```

are independent modulo two. Suppose a price $`w_0`$ ties them with the apex and excludes every other word. Put $`H=[H_1,\ldots,H_r]`$. There exist an integral matrix $L$ and a positive odd integer $b$ with

```math
                 H^\top L=bI_r,\qquad L\mathbf1=b e_a ,
```

where $`e_a`$ is the unit apex price. Use an odd minor of $`H^\top`$ and its signed adjugate on those coordinates for the first equation. Add the discrepancy $`b e_a-L\mathbf1`$, in the kernel of $`H^\top`$, to one column for the second.

Take the exposed faces at $`w_0`$ of the wire polytopes of $U,V$ and map them by $`L^\top`$ to lattice polytopes $A,B$ in $`\mathbb R^r`$. The wire polytopes come from coordinate points and zero by Minkowski sums and convex hulls of unions. Write $`S=A+B`$, $`f=h_A-h_B`$. Every vertex of $A$ has even coordinate sum and every vertex of $B$ has odd coordinate sum by the second equation. Images of nonvertices need no parity assumption.

Consider the simplex of gap directions

```math
              \Delta=\{z\ge0:\ \mathbf1^\top z=1\}.
```

At $`w_0+\epsilon Lz`$ the gaps to the specified words are $`\epsilon b z_i`$. For all sufficiently small positive $`\epsilon`$ the other words stay excluded, as do all previously losing vertices at every wire. Finiteness and compactness give one such bound for the whole simplex. Consequently

```math
          f(z)=0\quad(z\in\partial\Delta),\qquad
          a\gt h(y)\quad(z\in\mathrm{relint}\,\Delta)
```

with the second relation at the perturbed price. The first follows by subtracting the contact equality at $`w_0`$ from the equality on the boundary and dividing by $`\epsilon`$.

## The parity identity

Let $`\mathcal Z`$ be the interior vertices of the subdivision of $`\Delta`$ by the normal fan of $S$. Equivalently these are directions with strictly positive coordinates, normalized to sum one, where the exposed face $`S^z`$ has dimension $q$. Indeed the normal cone there is a ray, and the converse follows by intersecting the cone with the simplex. This includes the case of a one-dimensional normal space to the entire polytope when $`\dim S=q`$.

Delete any one coordinate by $`\pi_k`$ and use normalized volume $`V_q=q!\mathrm{vol}_q`$ in the fixed coordinate lattice. Then

```math
             \boxed{\displaystyle
             \sum_{z\in\mathcal Z} V_q(\pi_k S^z)\equiv1\pmod2 .}            \qquad (1)
```

At a term of odd volume the primitive integral vector $v$ along the ray through $z$ has **every coordinate odd** and $`f(v)`$ is an odd integer. In particular the two distinguished wires have different values there. If $`w_0`$ is integral we can use actual signed integer prices $`2M w_0+L v`$ for every sufficiently large integer $M$. Their apex price is odd and all other prices are even. Rational centers can first be scaled. Real centers can be approached in the same relative interior by rational ones.

### Flag cancellation

We give the combinatorial argument. For each nonempty cell $G$ in the subdivision label it by an integer vector $`a_G`$ as follows.

* If $G$ is contained in the boundary, use $`e_i`$ for the **least** index whose coordinate vanishes throughout $G$.
* Otherwise its relative interior exposes a fixed face of $S$. Select a vertex of that face and write it as $`u+v'`$ from $A,B$. Use $`a_G=u-v'`$. The decomposition of a vertex of a Minkowski sum is unique, by exposing it uniquely. Make the same selection for the same face.

Every label has odd coordinate sum. Also $`a_G\cdot z=f(z)`$ for all $`z\in G`$. For a boundary label both sides vanish. For the other labels use that each summand is maximizing and pass to the closure.

For each full flag $`G_0\subsetneq\cdots\subsetneq G_q`$ of cell dimensions zero through $q$, form the matrix $M$ with these labels as rows. Work modulo two. Its row sums are one. Replacing row $i$ by $`e_r`$ gives $`M_i`$ with

```math
                         \det M=\sum_i\det M_i .                              \qquad (2)
```

Indeed $`M\mathbf1=\mathbf1`$, so $`\mathrm{adj}(M)\mathbf1=(\det M)\mathbf1`$. Read entry $r$ and use the cofactor formula. No invertibility assumption is needed.

Sum (2) over all flags. A flag with one dimension omitted has two completions except when the omitted member is the top cell and the last remaining facet lies in the boundary. For a missing vertex use the two ends of an edge. For an intermediate dimension use the two facets through a ridge of the next face. For a missing top cell use the two sides of an interior facet. The paired determinants are identical, since the label at the missing dimension was replaced.

An unpaired flag contributes one exactly when its remaining labels are the distinct vectors $`e_1,\ldots,e_{r-1}`$. There is exactly one such flag. The least missing indices cannot decrease along an increasing chain, so the labels must occur in that order. Its first vertex must be $`e_r`$ since every indicated coordinate vanishes there. At dimension $i$, all indices $`i+1,\ldots,r-1`$ are still missing. Thus that cell lies in the original $i$-face with vertices $`e_r,e_1,\ldots,e_i`$. Inductively the preceding cell is a boundary facet of the subdivision on this original face. It has exactly one full-dimensional incident cell there, whose least missing index is $`i+1`$. This proves both existence and uniqueness.

The determinant sum is therefore one. Any flag starting at a boundary vertex contributes zero **before replacement**. Its matrix kills the primitive integral vector on the starting ray since every row gives value zero there. The vector stays nonzero modulo two. The vertices of the subdivision are rational since the fan is integral.

### Reading the interior stars

Fix an interior vertex $z$. The cells containing $z$ correspond in reverse order to the nonempty faces of $`S^z`$. To see this, small changes from $z$ keep every exclusion and expose faces within $`S^z`$. Every linear functional on its differences is attainable by changes in the hyperplane of coordinate sum zero, since one can subtract a multiple of $z$ from any direction. The normal fan on that hyperplane thus gives the stated correspondence. In particular full flags starting at $z$ correspond exactly to full flags of this exposed polytope.

Modulo two the chosen difference label equals the chosen sum vertex. In each flag matrix replace column $k$ by the sum of all columns, preserving the determinant. This gives a column of ones. Its determinant is now the normalized simplex volume modulo two of the chosen vertices after deleting coordinate $k$. The projection is injective on the exposed affine hull since $`z_k\gt0`$.

These simplex volumes sum to $`V_q(\pi_k S^z)`$ before reduction if taken with absolute signs. Recursively cone the facets of each face to its selected vertex. Facets containing that vertex contribute zero volume. The other cones cover with disjoint interiors, and the recursion produces the full flags, including zero terms. This argument also works for nonsimplicial faces. Summing over the interior vertices proves (1).

If the volume at $z$ is odd, some flag there has invertible matrix modulo two. Its unreduced matrix satisfies $`Mv=f(v)\mathbf1`$ for the primitive vector on that ray. Reducing and using $`M\mathbf1=\mathbf1`$ forces $`v\equiv\mathbf1`$ and $`f(v)\equiv1`$, since $v$ is primitive. The claimed price parity follows from $`L\mathbf1=b e_a`$. The argument allows actual contact without a sign reversal. For instance replacing a supplied pair by $`\max(2U,2V),U+V`$ preserves the two formal parities and changes the difference to its absolute value.

## What one physical maximum must carry

At an odd term of (1), the face under test is the projection by $`\pi_k L^\top`$ of the sum of the two wire faces at the perturbed price. Its projected edge differences have rank $q$ modulo two, since a simplex in a face flag has odd determinant. This already forces $q$ independent physical rows at **one** price. Choose one maximizing reference per wire, coherent across all uses. At a tied maximum record the difference of the two child reference slopes. Deviations from a reference at sums add, and switching a maximum contributes its row in addition to a child deviation. Hence these rows span all exposed differences, including in the projected sum. At least $q$ distinct reached tied maxima are needed.

Suppose now $`q=2^j`$. By [mod-two additivity of normalized volume](../tickets/po-lattice/volume.md#what-survives-the-even-summand), one of $U,V$ has odd projected volume there. The input is the lattice mixed-volume integrality and binomial parity recorded there, with attribution to Averkov, Hojny and Merkert. Descend through sums to an odd child and through strict maxima to the winner. At a tied maximum with an odd child continue to that child. Leaves have zero volume, so some reached **physical maximum** has odd projected volume with neither child odd. This concerns the one actual graph with all uses of a wire shared. If $q$ is not a power of two, mixed terms need not vanish and we make only the aggregate assertion.

Choose $`w_0`$ generic for the graph within the specified tie. Then all exposed differences of every wire at $`w_0`$ lie in the real span of the columns of $H$. Indeed the tie has relative interior in $`\ker H^\top`$ and there are finitely many extraneous equality hyperplanes. Subsequent small perturbations can only shrink those faces. Any integral difference in this span reduces into the binary span of the same columns, by solving on the odd minor. After removing unused gates, all formal terms at each individual wire have one height parity, by [propagation to the two distinguished outputs](contacts.md#restoring-actual-vertices-and-hiding-them-under-projection). Thus the odd-volume maximum has exposed-vertex differences spanning **exactly**

```math
            \mathrm{span}_{\mathbb F_2}\{H_i+H_r:1\le i\lt r\}.        \qquad (3)
```

The even-height condition gives containment and the projected determinant gives the full rank $q$. The same space is forced for the sum in every dimension. Genericity is needed for this exact ambient identification. Formula (1) holds at every stated center.

## Many different spaces and the cost gap

Apply [the selector family](../tickets/po-lattice/selectors.md#a-family-of-genuine-ties) with $r$ selectors, one active per word, and $m$ tag bits. Choose an arbitrary tag vector $`b_i`$ for each selector. The listed words have binary independent columns by their selector entries. The cited price exposes exactly these words, and the apex ties at price one. In (3) the unique element with selector projection $`e_i+e_r`$ records the whole of $`b_i`$ and $`b_r`$ on the two blocks of selector-tag products. Thus (3) recovers the entire prescription. There are $`2^{mr}`$ different spaces. For dyadic $q$ and $g$ physical maxima, some one maximum must exhibit at least $`2^{mr}/g`$ different such spaces inside the strict apex cone. This counts different responses, with each physical gate still charged only once.

**Adverse check.** It is important that the claim applies arbitrarily near **every** generic center, not just near the named price for each prescription. The [published selector control](../tickets/po-lattice/selectors.md#one-polytope-that-passes-the-local-tests) already gives a polynomial-cost failure of the latter charge. Use its notation and odd $`m\ge3`$. Take $U$ to be support of its hull $T$, and take $`V=a+\sum_j h_{B_j}`$. All formal heights are respectively zero and one. At the named center, and on the cited neighborhood, every $`B_j`$ has a fixed exposed point. Their sum is the common translation of the actual base face in $T$. Hence the contacts hold locally. In gap coordinates, after a common linear term, the two supports there are $`\max_i(-b z_i)`$ and zero. At equal positive gaps the single root of $T$ supplies the odd projected simplex of normalized volume $`b^q`$. The same physical root works for the whole family. On [another patch of the same simplex](../tickets/po-lattice/selectors.md#a-failure-within-the-same-true-cone) the base score is four but the translated hull exceeds it by one after removal of the common shift. Taking the apex price four violates contact.

A sufficient missing step would bound the number of different spaces (3) assigned to each maximum by $`2^{(1+\log_2(s+2))^c}`$ for fixed $c$, for some simultaneous choice of centers and odd witnesses in a contact graph of size $s$, allowing a justified polynomial-cost redesign. Taking $`q+1`$ and $m$ both of order $d$ would then force a stretched exponential. The example refutes this kind of charge based solely on the listed centers. It does not settle the cost of full coverage or any claim specific to minima.

## Scope and verification

The starting main revision is `424972bd847e97e0762bb0418fddae41e17973da`. The [flag review](../tickets/po-check-flags/review.md) concerns first changes on a descending chain. The [earlier volume results](../tickets/po-lattice/volume.md) give the dyadic step and the [selector result](../tickets/po-lattice/selectors.md) gives both the prescribed simplices and the local control. Here the new argument under test is the determinant sum **inside** the apex cone, from boundary agreement of the two height classes, with no assumption that either support is correct away from that boundary. No priority, independent review or class conclusion is claimed.

The [exact replay](interior_volume.py) counts 11,626 full flags on five subdivided simplices with arbitrary odd-sum interior labels. It tests sums of weighted coordinate simplices for $`2\le r\le5`$, including repetitions, several contributing rays and even-total controls. The prescribed weights yield independent exposed simplex factors after repeated factors are grouped, checked by determinants. All coordinate deletions are tested. The selector checks distinguish 64, 512 and 32,768 binary spaces. [Lean](InteriorVolume.lean) checks (2), cancellation given the incidence involution and one nonzero unpaired term, the boundary kernel step, the odd primitive-ray argument and the determinant column change. Building the involution on this complex, identifying the unique boundary chain, converting interior stars to volumes and the physical gate application are written proofs. The dyadic corollary uses the cited mixed-volume integrality. The flag identity itself does not need that premise.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/interior_volume.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/InteriorVolume.lean")
node graph/github_math.cjs "$r/interior-volume.md"
```
