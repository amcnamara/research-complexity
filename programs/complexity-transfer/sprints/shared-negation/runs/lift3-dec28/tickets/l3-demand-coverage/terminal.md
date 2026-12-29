# A high negative against a bank of final tests

**Candidate obstruction for image certificates.** Use [the middle promise (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) with $`P=16v`$, $`M=16P`$, $`h=g`$, $`m=M+2g`$, $`16\le g\le\ell=\log_2P`$ growing. One fixed binary matrix and mark suffice for the following test, for every sufficiently large order. The bank sees both before deciding what to observe.

At $`w=M`$, $`r=M-g`$, a reader may use **any** fixed projection $C$ of at most $r$ rows, a linear or affine label $H$ of at most $q$ bits, and any list of linear block tests $`F_j`$ of ranks at most $k$. Use the same mark $t$ for all. Give the reader the stronger check that its label equals $`H(t)`$. Consider this sufficient condition for accepting at that name and label.

* For each $j$ there is a record $Y$ with zero auxiliary, $`CY=Ct`$, $`H(Y)=H(t)`$ and $`F_jY=F_jt`$. Different blocks may use different records. Include presence as a rank zero test if needed.
* On every size $M$, rank $r$ submask of the tested word the reader supplies, at this name, each genuine such record in the span of the submask, in the sense of the flags required for its own tests. These flags and the admission of their common slot persist on passing to the larger word.

The second bullet is the **coverage condition under test**. It suffices for the scan to have an onto list along each true path on those submasks, by the [all-label lower observation](pin.md#why-the-pinned-vote-still-works), and to transport block flags if used. The tests must actually be on records at the mark name. A separate check proving some particular lower record irrelevant can escape. Extra negative information, such as learning an exact count port, is unavailable. A loss of coverage can escape too. Below I give the number of readers forced to lose coverage or accept. No premise that every trial of the pin satisfies this stronger condition is made.

### Statement

Fix nonnegative reader weights summing to one, allowing the same gates or the same reader to be used repeatedly, arbitrary orders and different projections for all readers. Let $J$ bound the number of blocks per reader, $`J\ge1`$. Put $`a=g-q-k\ge1`$. There is **one** negative of size $`M+g-1`$ and nullity $g$ on which the weight of readers that reject **and** meet the coverage condition is at most

```math
                 4J(9/16)^a+o(1).                                \qquad (2)
```

The estimate is useful when the first term is small. In counting $J$ one can merge tests with the same joint row space modulo the projection and label, whenever actual covered records supply the tests. The error in (2) is uniform even in the choice of bank. In particular if $`q+k\le(1-\epsilon)g`$ and $`J=2^{o(g)}`$, an overwhelming fraction must accept or abandon some required admission or record. This attacks target-specific tests, even when no separation of other labels is requested. It allows an arbitrary number of readers.

With three nested decisions of the form strict map majority within one list, OR of lists and strict trial majority, use equal trial weights and equal weights on maps in **one fixed list per trial**. A rejection at the root needs at least a quarter of that mass rejecting. If the right side of (2) is smaller, the difference must violate coverage on that same word. If every reader meets coverage the whole vote reverses. This count also applies when auxiliary lists assist with increments and change during the scan. Further layers of majority give a factor of two each. An intersection at the end of a very long list can have a much smaller rejection threshold.

### Fixed matrix

Inside the row-coordinate ambient space choose $V$ of dimension $M$ with subspace $U$ of codimension $`b=P/4`$ in $V$. Write $`V=U\oplus R`$, $`\dim R=b`$. Use $`29P`$ independent fair columns in $U$, $P$ in $V$, $`2P`$ in the full ambient space and the independent fair mark in $U$. Call the three ordinary groups the first, second and filler groups. The choices will be fixed before the bank.

For the global conditions, any nonempty short sum vanishes with probability at most $`2^{-\dim U}`$. There are fewer than $`2^{M/4}`$ supports through weight $`M/32`$ by the binomial bound. A row functional nonzero on $U$ gives independent fair bits everywhere. The union bound on short row words for these functionals is at most $`2^{m+M/4-2M}`$. If it vanishes on $U$ but is nonzero on $V$, use the $`3P`$ independent bits on the last two groups. There are at most $`2^{b+2g}`$ such functionals. The lower tail through $`P/2`$ is at most $`\exp(-2P/3)`$ by the fair-binomial deviation bound. If it vanishes on $V$ and is nonzero use $`2P`$ filler bits, with at most $`2^{2g}`$ choices and tail at most $`\exp(-P/4)`$. These estimates include zero row words. All columns project independently and uniformly to $U$. The rank loss from the smaller side of any one projected rectangle reaches $`z=\lceil3\sqrt M\rceil`$ with probability at most $`4\cdot2^{-z^2}`$ by counting $z$-spaces of the smaller kernel. The union over $`2^{2M+1}`$ subsets is harmless. Since $`m-\dim U=b+2g`$, this proves the required lower rank $`\min(m,|I|)-P-3g-z`$ for every augmented subset $I$, along with both support bounds above $`M/32`$ and full row rank.

### A distribution on normals after fixing the matrix

For $`x\in V^*`$ start with uniform mass and multiply by

```math
               W(x)=\prod_{i=1}^{29P}(1+\alpha(-1)^{x(B_i)}),
               \qquad \alpha=1/8 .
```

Normalize by the uniform expectation of $W$, at least one by expansion. The restriction to $R$ remains independently uniform. This is only a proof distribution. Its two useful properties will hold simultaneously for one matrix.

**Supply of columns.** Except with vanishing probability under the normalized law, $`x|_U\ne0`$, the first group killed by $x$ contains at least $`\dim U-1+g`$ positions and spans $`U\cap\ker x`$. The second group killed by $x$ has a basis modulo $U$ and many extra columns. More precisely we can take one such basis and at least $`P/16`$ extras whose coordinates in it have pairwise distance at least $`b/4`$ and weight at least $`b/4`$.

Indeed average the unnormalized exceptional mass over the matrix. The contribution of $`x|_U=0`$ is at most $`2^{-\dim U}(1+\alpha)^{29P}`$. At any other fixed $x$ the tilt gives independent first-group columns with zero probability $`9/16`$ for their $x$ bit. The expected number killed is $`261P/16`$, exceeding $`\dim U`$ by $`9P/16`$. Conditional on the bits, the killed columns are uniform in the hyperplane of $U$. Binomial concentration then a union bound over nonzero forms of that hyperplane give exponentially small failure. In the second group the count killed has mean $`P/2`$ and the killed projections are uniform on $R$ since $`x|_U\ne0`$. Reserve the first $`\lfloor3P/8\rfloor`$ killed projections for finding the basis and the next $`P/16`$ for extras. The same estimates give spanning and the distance and weight claims by a union over singletons and pairs. Markov's inequality proves the asserted high probability over fixed matrices.

**Spread against arbitrary projections.** Under this same law, for any subspace of $`V^*`$ of codimension $a$ between one and $g$, its probability is at most

```math
                (9/16)^a + 2^{-\Omega(P/\ell)}.                   \qquad (3)
```

Here and below the estimates are uniform. This step is necessary because the bank is allowed to depend on all the columns. Write $`B_S`$ for the sum of first-group columns indexed by $S$. Fix the matrix also to satisfy

```math
 \sum_{S\ne\varnothing,\ B_S=0}(\sqrt\alpha)^{|S|}
              \le 2^{-\Omega(P)} .
```

This is possible by Markov since the expected sum is at most $`2^{-\dim U}(1+\sqrt\alpha)^{29P}=2^{-\Omega(P)}`$. To bound the probability of vanishing on any $a$-space $`D\subseteq V`$, expand the indicator into its character sum over $D$. The unnormalized mass is exactly

```math
            2^{-a}\sum_{y\in D}\sum_{S:B_S=y}\alpha^{|S|}.
```

For each attainable $y$ take a minimum support $`S_y`$. Every other support in that inner sum differs by a distinct nonempty zero sum of length at most twice its own length. Its total contribution is bounded by the preceding exponentially small estimate. Among the minimizers consider those of weight at most $`w=\lfloor M/(64(g+1))\rfloor`$. Pick a basis of their **images** in $D$. Every short minimizer equals the sum of the corresponding basis representatives, since otherwise the difference gives a nonempty dependence of weight at most $`(a+1)w\lt M/32`$. Thus all short supports lie in a binary space of dimension at most $a$. Projecting injectively to pivot coordinates bounds the sum of their weights $`\alpha^{|S_y|}`$ by $`(1+\alpha)^a`$. Each longer minimizer contributes at most $`\alpha^w`$. Normalization can only reduce this upper bound, proving (3).

Fix all global and distributional properties at once. The mark is nonzero in $U$. By (3) with $`a=1`$, the event $`x(t)=1`$ together with column supply has mass at least $`7/16-o(1)`$. Condition on this event. For a positive control take $`x(t)=0`$ with column supply. Such a choice exists since the unconditioned mass of $`x(t)=0`$ is at least $`1/2`$ by the same nonnegative character expansion. No choice of mark changes between the signs.

### Genuine lower-rank records on a high mask

Take a first-group basis of $`U\cap\ker x`$ plus $g$ other killed first-group columns. Take also one basis of $R$ from the killed second-group projections. The enabled span is exactly $`V\cap\ker x`$, rank $`M-1`$, weight $`M+g-1`$, nullity $g$. Either sign therefore has the specified high realization. Removing any $`e=g-1`$ second-group basis elements gives a true low mask of size $M$ and rank $`r=M-g`$, still of nullity $g$.

For one reader and block the desired equations are

```math
                 CY=Ct,\qquad HY=Ht,\qquad F_jY=F_jt,\qquad x(Y)=0,
                 \qquad Y\in V .
```

They are feasible unless $x$ is in the row span of the first three linear parts restricted to $V$. Indeed otherwise translate $t$ by a vector annihilated by the first three and seen by $x$. The span has codimension at least $a$. Equation (3), conditioning and union over $J$ blocks bound the chance any test is infeasible by $`3J((9/16)^a+2^{-\Omega(P/\ell)})`$.

It remains to justify **arriving** at the record. We use the following additional column supply property. In the original second-group basis coordinates take at least $`P^2/8`$ groups of $`2e`$ extras each with pairwise intersection at most $e$. Require each group invertible on the first $`2e`$ pivots and every nonempty subset of the union of any two groups to sum to a word of weight above $`b/8`$ on the other coordinates. A single group is also covered.

Here is the extra probability check for this property in the averaging step above. Draw $`P^2`$ independent uniform $`2e`$-subsets of the $`P/16`$ extra indices before exposing their coordinates. A given pair intersects in more than $e$ positions with probability at most $`2^{2e}(32e/P)^{e+1}`$ by a union over subsets. Since $`e\ge15`$ the total error tends to zero. The expected fraction of groups with invertible square is at least $`1/4`$ by counting ordered bases, and its variance is at most $`P^{-2}+O(e^2/P)`$ since disjoint groups have independent squares. The additional weight requirement fails with exponentially small probability for each nonempty subset and there are at most $`P^4 2^{4e}`$ to test. Thus the required groups exist with probability tending to one. This argument merely strengthens the supply event, retaining (3) and the conditioning mass.

Replace the first $`2e`$ pivots by a uniform such group. Call a vector $Y$ in $`V\cap\ker x`$ lost when its projection to $R$ has fewer than $e$ zero coefficients in the resulting basis. Otherwise one can delete $e$ zero positions and retain $Y$ in a legal low span, since the first group supplies every remaining difference killed by $x$ inside $U$. For a lost word more than $e$ of the new columns must be used. If lost under two groups, their used subsets have nonempty symmetric difference by the intersection bound. Their sums would agree on all but at most $`2e`$ of the other coordinates, since in both bases all but fewer than $e$ of the unchanged coefficients are one. This contradicts the weight requirement. Consequently each fixed word is lost with probability at most $`8/P^2`$.

For each reader with feasible tests take the uniform distribution on the fiber with just projection, label and $x$ fixed. Every feasible block holds on at least a $`2^{-k}`$ fraction by rank. Averaging the lost fraction over the **same** random basis for all readers, Markov bounds the chance of losing an entire needed block by $`2^k 8/P^2\le8/P`$, with no further factor of $J$. Now average the rejecting and covered weight. The feasibility and loss estimates prove (2), absorbing the exponential error when $`J(9/16)^a\le1`$ and using triviality otherwise. This fixes one high negative after the bank. The lower masks for different blocks, lists or scans may differ. Each of their true count and rank flags and required signs survives at the common high slot by positivity. A whole-slot rank check that already passed on a supplying submask cannot remove it there.

### Boundary and escape

For a rejection requirement of constant mass with full coverage, the conclusion is the tradeoff $`J(9/16)^{g-q-k}=\Omega(1)`$ whenever $`q+k\lt g`$. A charge of separate label cells and separate outcomes of tests **within** each reader would thus be exponential in $g$ in this regime. Summing such charges across readers would require ruling out reuse. Formula (2) already allows reuse in its test of correctness. It is no physical direct sum.

Counting distinct block restrictions matters. If $C$ has rank $r$ on $V$, the residual ambient kernel in $V$ has dimension $g$. Testing one representative of every linear form on that kernel, with witnesses at the same right side, rejects every such negative even with no label. Indeed when $t$ is absent one restricted form separates it from the affine set with $`CY=Ct`$ in the enabled span, unless that set is empty already. A true hit supplies every test. Even coordinate tests can have this property when a kernel of dimension $g$ has generator columns including all nonzero $g$-bit words, possible since $`2^g\le P`$. This is a terminal observation assuming genuine records and an upper bound on the flags for those records. It supplies neither the records nor their sound propagation at earlier cuts. The pinned algorithm keeps larger labels, with a proof of coverage per input for a majority of independently chosen trials. In particular (2) does not force it to reverse its decision.
