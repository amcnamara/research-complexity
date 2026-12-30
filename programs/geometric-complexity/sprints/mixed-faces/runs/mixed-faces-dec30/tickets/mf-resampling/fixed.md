# Fixed physical residuals under a change of test

**INTERSECT · author candidate, 30 December 2026.** [Experiment](../../../../SPRINT.md) · [faces](../../../../../../OBLIGATIONS.md) · starting main `16dad95578114ec8938ae1d7dcb5d169bcc1e27c`. Use [the exact dependency test](../mf-relations/relations.md) at `e99c5c0e7f032c51412f8de35670a33bd8e1228f`. References to (24)–(26) and to the local estimates below are to [the common kernel argument](../mf-common-kernel/shared.md) at `9dae1d80b1a5f21de2e80d5090e3b414667c238a`.

## What stays fixed

Let $`p=m`$, $`d=m^2`$, $`n=pm^{3/2}`$ and $`b\le C_0 n`$ for a fixed $`C_0\ge1`$. Here $n$ measures a number of inequalities. Keep the value-preserving real lift with free equations, affine output, possibly unbounded fibers and one preimage per binary atom before any test. Test $t$ specifies a bank and a word at each label. Write $`I(t)`$ for its list of slack coordinates vanishing on all chosen winners. The joint decoder $`V^t`$, padded by zero elsewhere, reads the prescribed mixed outputs on all columns. In particular on the one-selector columns $`z_j(x,y)\in\mathbb R^b`$ it reads

```math
         V^t z_j(x,y)=(x-q_j)y^\top\quad\text{or}\quad x(y-q_j)^\top .
```

Use [both residual families (2)](../mf-common-kernel/local.md) in the full physical coordinates. Their span $`K_j`$ is killed by every $`V^t`$. Write $`V^t_A`$ for the map using only the terms indexed by $A$. We allow a different inclusion-minimal support at every test. Minimum cardinality is allowed as well. There are only finitely many such matrices, even over the reals. On a minimal support the slack rows on the tested columns are linearly independent, since a dependent row could be eliminated. Thus each support fixes its decoder uniquely. If only the one-selector columns are required throughout, use minimality on those columns instead. The argument also works for any prescribed finite family of choices per test.

For a slot $i$ and label $j$, let $`\alpha_{ij},\beta_{ij}`$ be the fractions of left and right words occurring in positive entries, respectively. Write

```math
 h_{ij}=(\alpha_{ij}+\beta_{ij})/2,\qquad
 s_i=\sum_j h_{ij},\qquad U=\{i:s_i\le M\}.
```

All of these are computed **before** testing. At a uniform test the probability that $i$ is unavailable because of $j$ is $`h_{ij}`$. The choices at distinct labels are independent.

## Statement

Fix $`0\lt\epsilon\lt1/10`$. Constants may depend on $`C_0,\epsilon`$ and we take $m$ sufficiently large. There are constants $`M,C,L,\eta`$, a partition of $U$ into $L$ parts, and an initial set $`J_0`$ of at least $`(1-\epsilon/2)p`$ labels. Call a test **cheap at** $j$ if

```math
                 \sum_{i\in I(t)\setminus U}h_{ij}\le\eta m^{3/2}.       \qquad (1)
```

A uniform test fails (1) with probability at most $`\epsilon^3`$ at each $`j\in J_0`$. This is still true if any one label and its side and word are prescribed arbitrarily, including $j$ itself.

Use any anchor test $o$ cheap at all but $`\epsilon p/2`$ of $`J_0`$. Such anchors occur with probability at least $`1-2\epsilon^2`$ by Markov's inequality, also under the single prescription. Retain the cheap labels $`J\subseteq J_0`$. There are spaces $`W_j\le K_j`$ and lists $`S_j\subseteq U`$ such that

* $`W_j`$ is zero on $`(U\cup I(o))\setminus S_j`$. Each list has size $`O(d)`$. The lists have maximum multiplicity $`O(\sqrt m)`$ and can be partitioned into $`O(\sqrt m)`$ classes with disjoint lists inside a class.
* Each listed slot sees $`\Omega(\sqrt m)`$ labels at which it is hit with probability $`\Omega(1/\sqrt m)`$ even counting only choices hitting $`O(m^{3/2})`$ slots of $U$ there. Both projection densities at each of those labels are $`\Theta(1/\sqrt m)`$. These witnesses can include labels outside $J$.
* For every $`j\in J`$, every new test $t$ cheap at $j$ and **every** decoder at $t$, some part $A$ of the fixed partition satisfies

```math
                    \dim V_A^t W_j\ \ge\ a d                             \qquad (2)
```

for a fixed $`a\gt0`$. This step does not require minimality. The part may depend on the decoder. The physical space $`W_j`$ does not.

For any sufficiently small fixed $`\rho\gt0`$ take $`r=\lfloor\rho d\rfloor`$. There are **fixed** injective linear maps $`Z_j:\mathbb R^r\to W_j`$ with images $`E_j`$, and one fixed $`D:\mathbb R^d\to\mathbb R^r`$ such that for every cheap pair $`(t,j)`$, every minimal decoder and every cut $`A\subseteq U`$,

```math
 \mathrm{rank}(D V_A^t Z_j)=\min(r,\dim V_A^t W_j).                    \qquad (3)
```

We can impose (3) also with the difference of any two such decoders in place of the decoder. A random cut of $U$ by independent fair coins gives rank $r$ with failure probability $`2^{-\Omega(d)}`$ for any specified cheap pair and decoder. The other side in the **full** slot list gives the negative map. Thus one cut works simultaneously on any $`2^{o(d)}`$ prescribed cheap pairs with a decoder specified for each, regardless of dependence between tests. If the decoder is chosen after the cut, (2)–(3) still give a choice among the $L$ parts.

At the anchor a common successful cut gives (24) itself upon multiplying each $`Z_j`$ on the right by the inverse of its own reading there. Keep this basis thereafter. The new readings need only be invertible. A common left multiplication that normalizes them all again is not assumed. The physical vectors can have arbitrary entries off $`U\cup I(o)`$. The restriction to $U$ keeps the same support lists through the changes. For any nonempty $`F\subseteq J`$, whenever the cut works at the anchor, the sum of the images for $F$ has dimension $`\Omega(\max(d,|F|m^{3/2}))`$ even on either side restricted to $`I(o)`$. Take a largest class within $F$ and use injectivity on each disjoint list. In particular these are directions of (24) with its joint charge.

## Choose the global lists

Set $`C=16MC_0/\epsilon`$, $`L=\lceil(10^5 C)^4\rceil`$ and $`\eta=1/(10^6 L)`$. All are polynomially bounded in a sufficiently large constant $M$, including the reciprocal of $`\eta`$. Omit labels with $`\sum_{i\in U}h_{ij}\gt C m^{3/2}`$, at most $`\epsilon p/16`$ labels by the sum of the $`s_i`$. A partition of $U$ exists giving each remaining label weight at most $`2C m^{3/2}/L`$ on every part. Assign slots independently to uniform parts. Each sum has mean at most $`C m^{3/2}/L`$ and variance at most that same upper bound, since weights are at most one. Chebyshev and a union bound over $`pL`$ choices suffice.

For any one prescription the probability of availability is at most $`e^{1-s_i}`$ by independence at the remaining labels. Summing the resulting bounds on the expected left side of (1) over labels gives at most $`bM e^{1-M}`$. The bounds hold simultaneously as bounds for all single prescriptions. Choose $M$ large enough that $`C_0 M e^{1-M}\le\epsilon^4\eta/16`$. Omit labels whose individual upper bound exceeds $`\epsilon^3\eta m^{3/2}`$. This costs at most another $`\epsilon p/16`$.

At each remaining label keep a word on one side if it hits at most $`2C m^{3/2}/\eta`$ slots of $U$ on its fiber. The excluded fraction on each side is at most $`\eta`$, by the sum of that side's projection densities. Write $`\alpha^*_{ij},\beta^*_{ij}`$ for the fractions of **all** words which both pass this screen and hit slot $i$. Put $`B=C/\eta`$ and take $`0\lt\tau\lt1`$ sufficiently small as below. Form the lists

```math
        P_j=\{i\in U:h_{ij}\le B/\sqrt m,\space
                      \alpha^*_{ij}\beta^*_{ij}\ge\tau^2/m\}.            \qquad (4)
```

Here each retained projection density is at least $`\tau^2/(2B\sqrt m)`$, and $`h_{ij}\ge\tau/\sqrt m`$. Thus $`|P_j|\le Cd/\tau`$, with maximum multiplicity $`\Delta=M\sqrt m/\tau`$.

## Local rank with the word screen

Fix such a label and two cheap tests $o,t$. Suppress the label index. Work on $`I=U\cup I(o)\cup I(t)`$, with slack function $`z=\pi_I z_j`$, space $`K=\pi_I K_j`$ and decoder $`V=V^t`$ padded by zeros. This list can include unavailable coordinates. Only the padded decoder is applied to it. Let $`O=I\setminus P_j`$. As in [the linear section (7)](../mf-common-kernel/local.md), lift $`\pi_O K`$ linearly into $K$ by $F$ extended by zero on a complement. Put $`G=1-F\pi_O`$. Then

```math
          VG=V,\qquad GK=K_* = K\cap\mathbb R^{P_j}.
```

Use the $L$ parts and the extra part $`I\setminus U`$. For a part $A$, let $`N_A`$ be the mixed coefficient map of $`V_A Gz`$, given by the unit mixed differences at zero. Their sum is the identity in dimension $d$. For at least one part $`\mathrm{rank}\,N_A\ge d/(L+1)`$. We claim $`\dim V_A K_*\ge d/(4L)`$. This will also exclude the extra part, where $`V_A K_*=0`$.

Otherwise the rank $k$ of $`N_A`$ modulo $`V_A K_*`$ is at least $`d/(4L)`$. Modulo this image $`V_A Gz`$ is affine in each bank separately by the two residual identities. Use the [two-sided contraction in (20)](../mf-common-kernel/cuts.md) with $`R=\lceil\sqrt k\rceil\le m`$. In the selected orientation, the sum of $R$ mixed differences on independent uniform quadruples is affine in the unprimed second words conditional on the others. Its expected linear rank is at least $`k/4`$ by the nonzero minor and Boolean multiplicity argument there.

Now draw each word independently conditioned on passing the screen. The same expected rank is at least $`k/4-2\eta d`$. Couple by replacing each failing word independently from the retained set. The linear part uses just the two first-side words in each quadruple. Replacing either changes a block of at most $m$ columns, with expected total rank loss at most $`2\eta Rm`$. In [the support estimate (6)](../mf-common-kernel/local.md), conditioning the unprimed second words increases the right side by at most $`R\log_2(1/(1-\eta))\le3\eta d`$. Indeed the same Boolean subspace bound is multiplied by $`(1-\eta)^{-R}`$. The remaining proof of (6) only uses this cap and the unconditional inclusion probabilities in the new experiment.

Write $`\phi(u)=u\log_2(2e/u)`$, extended by zero at zero. Each position in the sum of mixed differences has hit probability bounded by $`u_i=16R\alpha_i^*\beta_i^*`$, using the two conditioning probabilities and a union bound over $`4R`$ inputs. For $`u_i\le1/2`$ it costs at most $`\phi(u_i)\le4\sqrt{u_i}`$ by (6). Larger bounds cost one, also at most $`4\sqrt{u_i}`$. The direct terms $`V_A z`$ therefore cost at most $`24 k^{1/4} t_A`$, where $`t_A=\sum_{i\in A}h_i`$, since $`\sqrt R\le\sqrt2 k^{1/4}`$. For the corrections $`-V_A F\pi_O z`$ use the following separate charges.

* Outside $U$ the total weight is at most $`2\eta m^{3/2}`$ by (1) twice. The same estimate costs at most $`48\eta d`$.
* In $U$ positions of weight greater than $`B/\sqrt m`$ cost at most $`Cd/B=\eta d`$ fixed directions.
* All remaining positions of $O$ satisfy $`u_i\le16\tau^2`$ with $`\sum\sqrt{u_i}\le4Cd`$. Take $`16\tau^2\le1/2`$ and $`\sup_{0\lt u\le16\tau^2}\phi(u)/\sqrt u\le\eta/(4C)`$. The limit at zero permits this. The cost is at most $`\eta d`$.

The same coordinate can be paid separately as a direct term and a correction. The total implies

```math
          k/4\le24 k^{1/4} t_A+55\eta d,\qquad
          t_A\le 2C m^{3/2}/L .
```

The first term divided by $k$ is at most $`48 C 4^{3/4}/L^{1/4}\lt1/32`$, and the second ratio is at most $`220\eta L\lt1/32`$. This contradiction proves the claim. The only test-dependent shortening so far was that of $`\pi_I K_j`$ on the enlarged list.

## Return to the same physical spaces

At most $`\sigma b\sqrt m`$ incidences in the lists (4) are on slots occurring in fewer than $`\sigma\sqrt m`$ lists. Delete those incidences and omit labels losing more than $`d/(32L)`$ positions. Taking $`32 L\sigma C_0\le\epsilon/8`$ leaves at least the required number in $`J_0`$. Use the original lists before this deletion to count the screened witnesses of each remaining slot. To get disjointness, give label pairs weight equal to their remaining list intersection size. Each weighted degree is at most $`Cd\Delta/\tau`$. Minimize the total same-color weight using $`\lceil32LC\Delta/\tau\rceil`$ colors. Moving one label to its best color cannot improve this choice, so its own same-color weight is at most the degree divided by the number of colors. Delete all positions shared inside a color, at cost at most another $`d/(32L)`$ per label. Write $`S_j`$ for the resulting lists.

For the chosen anchor take

```math
      W_j=\{w\in K_j:w_i=0\ \text{on }(U\cup I(o))\setminus S_j\}.
```

In $`K_*`$ from the local argument impose the two deletions. They cost at most $`d/(16L)`$ dimensions, so the partial map on the selected part still has rank at least $`d/(8L)`$. Every remaining vector has a lift into $`W_j`$ by the very definition of $K$ on the union. The selected part lies in $U$, so the lift keeps its reading. This gives (2) with $`a=1/(8L)`$. The same $`W_j`$ works for **all** cheap completions, without any stability of the decoder.

For (3), take matrices of variables for the columns of $`Z_j`$ in a basis of $`W_j`$ and for $D$. For any one requirement the asserted rank can be attained by selecting independent images and a projection retaining that many. One minor of that size is thus a nonzero polynomial. The product over the finite list of requirements is nonzero at some real point. This gives (3) and injectivity by (2) at the anchor. In particular $D$ can be the same for all labels, decoders and tests.

We recall the [random cut argument](../mf-common-kernel/shared.md) for later use. Suppose a partial map on a space is a sum of rank-one terms $`v_i f_i`$ over a cut and there are $l$ slots with **both** the vectors and the coordinate functionals independent. Such slots exist when some cut gives rank $l$, by expanding a nonzero minor by Cauchy–Binet. In a fresh fair cut of the ground list, condition on all other slots. After restricting the input and projecting the output by dual bases, the matrix is fixed plus a diagonal of $l$ independent bits. For each growing leading square, rank never decreases and rises with conditional probability at least half. Border a nonsingular minor of the preceding rank by the fresh row and column, whose corner bit has nonzero coefficient in the new determinant. This includes the empty minor. The final rank $R'$ thus satisfies

```math
        \mathbb E\,2^{-R'}\le(3/4)^l,\qquad
        \Pr[R'\lt l/4]\le(2^{1/4}3/4)^l .                              \qquad (5)
```

The original rank dominates $R'$. Apply this to (2) on $`W_j`$ and use (3) with $`\rho\lt a/8`$. This completes the proof.
