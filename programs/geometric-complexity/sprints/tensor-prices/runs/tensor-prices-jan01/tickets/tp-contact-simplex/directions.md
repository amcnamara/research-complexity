# How many spaces can cover the edges of a cheap contact solution?

CONTACT · [slack](../../../../../../OBLIGATIONS.md) · [direct prices](../../../../TRANSFER.md#1-the-actual-table) · author result, 1 January 2027.

Use $`k=3r`$, $`r=\lfloor n/12\rfloor`$, $`d=\binom k2=\Theta(D)`$. Project the physical body $Q$ to the polytope $R$ of its pair readings, so a point $p$ in $R$ scores $`w^\top p`$ at the price $w$. This is possible since singletons and constants are linear on pair vectors. All $d$ coordinates are visible by [triangular independence](../tp-contact/flags.md#one-law-against-arbitrary-redesign). Work with the **original** fractional support price $`f=f(Q)`$ for every contact in the entire table. It is at most the numerical cost $`\eta`$ with arbitrary excess.

Fix any $`0\lt\delta\lt1`$. Call the following a list of spaces. It contains $N$ real linear subspaces of pair readings, each of codimension at least $`\delta d`$. The list may depend arbitrarily on $Q$. The following are unconditional necessary conditions, for all large sizes.

* If $`f\le r^C`$ for fixed $C$, then **any list covering the edge directions of** $R$ **has** $`N\ge 2^{c_{\delta,C} r}`$ for some positive constant. More strongly, fewer spaces cannot contain all directions needed to distinguish winners even inside the price domain. In particular arbitrary fixed affine comparisons in the prices require exponentially many comparisons to split the domain into parts of affine support. This covers equality strata and arbitrary changes of the comparison orders.
* Suppose $R$ is the convex hull of $H$ translates of Minkowski sums. Each summand in each sum is a polytope, allowed arbitrary size, with all its differences in one of the listed spaces. For $`N\le r^C`$,
```math
                  \log_2 H+\log_2 f=\Omega_{\delta,C}(r/\log r).                 \qquad (1)
```
Even for $`N\le 2^{c r}`$ one has $`Hf\gt r^A`$ for any prescribed constant $A$, with $`c=c_{\delta,A}\gt0`$. Sums may have different decompositions for every translate. The bound for one sum is also an immediate edge consequence, since a nonzero edge of a sum is parallel to an edge of a summand.
* For **any lift**, take slack coordinates with an affine map to $R$. Split them into polynomially many groups of size at most $`(1-\delta)d`$. At one arbitrarily chosen preimage of each vertex of $R$, record the contribution of each group to the equations on the slack coordinates. The number of distinct lists of contributions satisfies (1) as $H$. This is a necessary condition on **every** such partition and choice of preimages. The proof below also allows large groups whose internal changes have restricted images.

The same body has to pay throughout. No new losses, bit bound, precision assumption or condition on a triangulation occurs here. Many directions and many distinct lists of contributions can occur in small lifts. There is no general charge of one inequality per direction or per list.

## The simultaneous restriction

Fix the spaces first. We construct $m$ logical bits and a set of real **word columns** indexed by $`Y\subseteq[m]`$, all in mode $`01`$. Let $T$ be all masks with one or two hits at **every** such word. The words have three properties.

1. Each logical bit occurs as a literal on its own label. At least $`r+2`$ labels have constant value zero.
2. For every listed space $V$,
```math
              V\cap\{p:\ w_A^\top p=0\ \text{for all }A\in T\}=\{0\}.           \qquad (2)
```
3. One may take $`m=\Omega_{\delta,C}(r/\log r)`$ for $`N\le r^C`$. For each fixed $A$ one may instead arrange $`(3/2)^m\gt r^A`$ for all $`N\le 2^{c_{\delta,A}r}`$.

Here $`w_A`$ is the true pair vector. The second scale uses arbitrary subset indicators of blocks of states on the auxiliary labels. They all remain Boolean word bits. Giving each label only a signed copy loses the exponential list size in this argument.

**Consequences of (2).** Choose a strictly positive distribution on $T$, with price $z$, avoiding the zero sets of a given finite collection of forms that do not vanish everywhere on $T$. This is possible because each such zero set is a proper affine section of the probability simplex or empty. Include all pairwise reading differences relevant to the desired finite statement. For example, include differences of vertices of each summand and of $R$ itself. Thus any relevant difference that vanishes at $z$ and belongs to a listed space is zero in pair readings. If all edges of $R$ are covered, the exposed face $`R_z`$ is a point, since any positive-dimensional polytope face contains an edge. In the hull-of-sums case each summand has a unique winning point, so $`R_z`$ has at most $H$ vertices. The same conclusion holds if only edges of the summands are covered.

For each subset $I$ of the $m$ literal positions take the mask of its labels padded to size $r$ with zero labels. Write $`v_I`$ for the price. At
```math
                         (1-t)z+t v_I
```
with a common sufficiently small $`t\gt0`$, all winning vertices of $R$ belong to $`R_z`$, even for every mixture of these rows, by the finitely many strict gaps at outsiders. The word losses are $`t\,g(|I\cap Y|)`$ with $`g(j)=(j-1)(j-2)/2`$. If $R$ has affine support on parts given by signs of a fixed list of affine comparisons in the prices, use their homogeneous coefficient lines for the spaces. The same genericity makes every nonzero tested sign strict at $z$. Support is then affine throughout the perturbed hull. One vertex maximizing at a positive average wins throughout by nonnegative affine deficits.

Choose a single original vertex over each winning image vertex, possible by extremality. Assign each perturbed row to one winner. At each assigned vertex, the rectangles of a fractional support cover still avoid all single hits on the assigned rows. A rectangle meets at most $`2^m`$ of the disjoint pairs by Kaibel and Weltge, [corrected v6, proof of Theorem 1, p. 3](https://arxiv.org/pdf/1307.3543v6#page=3), [journal](https://doi.org/10.1007/s00454-014-9655-9). If started on cell vertices, extend a rectangle to a row when any positive constituent of its chosen cell decomposition belongs to the rectangle. All those constituents retain every tie and forbidden zero by nonnegative affinity. A positive contact has at least one positive constituent, retaining weight at least one. Thus
```math
                    3^m\le |\mathrm{vert}(R_z)|\, f\,2^m.                        \qquad (3)
```
This actually charges individual vertices. The [larger count of incomparable lists](../tp-contact/shared.md#what-this-charges-after-arbitrary-redesign) concerns faces, so it cannot replace (3) by a stronger individual count without another argument.

**Lift interpretation.** In full generality take $`R=\pi\{x:Ax=b,\ x_j\in I_j\}`$ with intervals closed at each finite endpoint and an affine map $`\pi`$. Let $`\pi_0`$ be its linear part. For the slack form of an arbitrary lift, the image of the free equation space in the slacks is affine and the output factors through it. Indeed every direction preserving equations and slacks gives a feasible line through a feasible point, with zero output change by boundedness. This covers free equations and unbounded fibers. Take any partition into groups $J$ such that each image $`\pi_0(\ker A_J)`$, using zero extension of coordinates, is in a listed space. For each tuple $`(A_J x_J)_J`$ seen on the chosen preimages, allow all combinations of the group vectors seen with that tuple. They preserve feasibility. Taking convex hulls separately on the groups still does. Their projected sum with the affine translation has the required directions. The hull of these sums contains every vertex of $R$ and lies in $R$, giving (1). Only finitely many chosen vectors are used. The assignment can also be made to any finite preimage list generating $R$.

## Encoding the words

Use $b$ blocks of $l$ logical bits, $`q=2^l`$ states per block, $`m=bl`$ and $`p=bq`$. Reserve one pin with value one, and one indicator label per state in each block. Also reserve the $m$ literal labels, one per logical bit. Every nonpin label is either a filler with value zero or carries the indicator of membership in some subset of the states of one block. The pin, a complete set of indicators of a single block, or a label for a subset together with the indicators for its complement are examples of sets with exactly one hit at every word.

The remaining labels will be randomized independently. With probability one half make a label a filler. Otherwise use the distribution specified below. We always have $`p+m=o(k)`$ and $`q+2\le r`$. With probability tending to one there are at least $`r+2`$ fillers, since their expected count is $`k/2-o(k)`$ and their variance is at most $`k/4`$. Below we show the identities conditional only on having enough fillers. The probability estimates for their necessary consequences are **unconditional**.

### All surviving directions use the same state coordinates

Let a pair reading vanish on every tight mask. Its value, a quadratic in mask membership, is invariant under permutations of the designated fillers. Here is the [filler exchange](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense/slices.md#putting-the-cube-inside-one-negative-face) in this encoding. For two fillers compare inserting one or the other in an $`(r-1)`$-set avoiding both. The difference is affine on that layer. It vanishes on the pin with fillers and on the pin with any other label and fillers. By substitutions all nonpin coefficients agree. A full state partition without the pin, padded with fillers, also gives zero. Thus the affine difference vanishes on the whole layer. Averaging over filler permutations now gives a quadratic in just the nonfillers, since the needed filler count is $r$ minus the nonfiller count. Write this as
```math
 F(S)=c-\sum_{i\in S}a_i+\sum_{\{i,j\}\subseteq S}B_{ij},\qquad B_{ii}=a_i ,
```
where $S$ is the chosen set of nonfillers. Use zero coefficients on fillers. Every small set tested below can be padded to a real mask.

At the pin $u$ alone and with each other label we get $`a_u=c`$ and $`B_{ui}=a_i`$. A pin with two labels for disjoint events gives $`B_{ij}=0`$. For any set $E$ of labels that always hits exactly once, adding an outside label $j$ to it gives $`\sum_{i\in E} B_{ij}=a_j`$ by subtracting the two zero readings, whenever $`|E|+1\le r`$. In particular the singles of each complete state partition sum to $c$ by adding the pin.

Let $C$ be the symmetric $`p\times p`$ matrix on the state labels. For each random label $i$ let $`X_i`$ be the indicator vector of its chosen subset within the $p$ coordinates, zero for a filler. Then for distinct random labels
```math
                         B_{ij}=X_i^\top C X_j.                               \qquad (4)
```
Indeed replacing the states of a subset by their subset label in the complete partition preserves the sum against any outside column. Against a state of that same block the entry is zero outside the subset by disjointness. Inside the subset it equals the single of that state, by testing the subset label with the complementary states and inserting the state. Hence the row adds exactly on state columns too, using $`B_{ii}=a_i`$. Apply the row identity twice. It also holds for the reserved literals. In particular $`C=0`$ forces every single, constant and pair coefficient to be zero. No independence of the state indicators as functions is assumed.

## Killing a fixed list of spaces

For each space $V$ take its annihilator. Keep the equations supported on pairs of random positions only, and orthogonal to the constant and singleton readings. This loses at most $`(p+m+1)k+k+1=o(k^2)`$ dimensions. In pair space the original coefficient at $`i,j`$ is
```math
               B_{ij}-(a_i+a_j)/(r-1)+c/\binom r2
```
by equality on every mask and triangular independence. Thus the retained equations must hold on (4) alone for any surviving reading in $V$.

Put $`L=\lfloor\delta k/16\rfloor`$. In lexicographic order $`(i,j)`$ with $`i\gt j`$ put the equations in echelon form with distinct **last** nonzero pairs. For large $k$ there are more than $`2kL`$ such pivots. Hence at least $L$ first indices have at least $L$ pivots each, since otherwise there are fewer than $`2kL`$. Select $L$ of these indices and $L$ pivots for each. Their equations are
```math
 X_i^\top C Y_{ij}+A_{ij}(C)=0,\qquad Y_{ij}=X_j+\sum_{s\lt j} c_{ijs}X_s .
```
Here $`A_{ij}`$ depends only on labels preceding $i$ and is linear in $C$. This pivot arrangement follows [DENSE on triples](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/spaces.md#a-simultaneous-choice) at `453ad2b8d287b9a6cea62667c75ff877b255fb41` and [the subset lemma](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense/slices.md#full-subset-cube-lemma) at `a4924be07c4d0befe6fe2b622407ff9c2311602f`.

### Polynomial lists with many retained bits

Use $`l=1`$, and conditional on a nonfiller choose uniformly one of the $p$ unit vectors. Write $`p=2b`$ and choose $`b=\lfloor \epsilon k/\log k\rfloor`$ for a sufficiently small fixed positive $`\epsilon`$ depending on $`\delta`$ and the polynomial exponent. For a fixed selected $i$, expose the $`Y_{ij}`$ in increasing $j$, also exposing all nonpivots as they arise. At current codimension $s$ of the span of those already seen, at least $s$ unit vectors are outside it. At each of these positions at least one of zero or that unit vector stays outside after adding the known shift. Equivalently choose the unit vector first, then toss a fair coin to use it or zero. Thus the expected codimension contracts by a factor at most $`1-1/(2p)`$. Failure to span after $L$ steps has probability at most $`p\exp(-L/(2p))`$.

For the second exposure use the $L$ selected first indices in increasing order. Immediately before $i$ let $K$ be the remaining linear space of symmetric matrices satisfying the earlier selected rows. If the $`Y_{ij}`$ span, the expected rank imposed on $K$ is at least $`\dim K/(2p)`$. Indeed, for zero and unit vector $`e_s`$ the two equation maps have difference of rank equal to the rank of $`C\mapsto e_s^\top C`$ on $K$. Their ranks sum to at least this much. Sum over $s$, using that all the matrix rows together determine $C$. Track the remaining dimension as zero forever if any tested span has failed. The failure at step $i$ is known before $`X_i`$ is drawn, so the expected tracked dimension contracts by the same factor, without conditioning on future success. The probability of a span failure or surviving nonzero matrix for one space is at most
```math
                   (Lp+p^2)\exp(-L/(2p)).
```
For $`N\le r^{C_0}`$ a small enough $`\epsilon`$ makes the union probability tend to zero. This gives $`m=b=\Omega(r/\log r)`$.

### Exponential lists with a prescribed contact threshold

Choose $`l=\lfloor(\log_2 k)/4\rfloor`$ and $b$ a sufficiently large **constant** for $`(3/2)^{bl}\gt r^A`$. Conditional on a nonfiller, choose a uniform block and take every state in that block independently with probability one half. A nonconstant affine function of the $p$ entries is nonzero with probability at least $`\theta=1/(4b)`$. Take the nonfiller event, the block of any nonzero coefficient and then expose the corresponding bit last. Flipping it changes the value.

At each step with deficient span in the first exposure, apply this to a nonzero functional killing the current span, evaluated at $`Y_{ij}`$. In the second exposure, if the span test at $i$ is good and $`K\ne0`$, take any nonzero $C$ in $K$. At least one $`C Y_{ij}`$ is nonzero. Its equation therefore drops the remaining dimension by at least one with probability at least $`\theta`$. Count a success deterministically if already done. In the second exposure declare the process done also upon any span failure, charging those failures separately.

In either process, if $Z$ counts the successes, $`\mathbb E 2^{-Z}\le (1-\theta/2)^L`$ by conditional expectation. A failed first test has fewer than $p$ successes. A surviving matrix with no span failure has fewer than $`p^2`$ successes in the second test. Hence one space fails with probability at most
```math
                     (L\,2^p+2^{p^2})\exp(-L/(8b)).
```
Since $`p=b\,2^l`$ and $`p^2=o(k)`$, this is exponentially small in $k$. A union over all $`N\le2^{c_{\delta,A}r}`$ spaces works for a sufficiently small positive constant. Together with the filler event, these two constructions prove (2) and the asserted scales.

## Scope and verification

A fixed polynomial cost for $`a+\eta`$ is now known by [ESCAPE](../tp-escape/flags.md). The theorem implies that this very comparison body must have exponentially many edge directions, even allowing a new lift. Its particular large integer order list also has the [separate physical charge](polar.md#what-overlaps-with-the-other-contact-result). A cheap general lift can have high-dimensional changes and dense equations coupling every partition. Counting the distinct contributions in (1) does not yet rule it out.

The [GROUP example](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-group/group.md#an-exact-escape-with-one-copy-per-bit) at `f3e76c215602ba5232bc28b4e0025a5afd50e6a2` already escapes raw pair orders by complementary words. [DENSE](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md) at `a05955782ae6ba6f5c0e31d0f017d8a25222dc71` charges affine tests for triples. [TUPLE](../tp-tuple-budget/rounds.md) at `62949a1255ed33e6d2fb64d7ab9d9cf2edfa3f74` keeps a direct subset table even through adaptive polynomial comparison rounds. Here the sparse case uses the DENSE rank argument explicitly. The new block-of-states choice kills an exponential family of arbitrary spaces of proportional codimension on the full pair image. This conclusion concerns a fixed list. It does not give the same bound for adaptive comparisons. The [visible graph test](../tp-cut-visible/visible.md) at `eb0da87baa87f1834d36e2746b42002511834e83` concerns graph distance to winners and has a different payment requirement.

I searched the program index and original records for edge directions, comparisons and tight masks and the academic graph for edge directions of polytopes. The graph warned of stale vectors. For the external rectangle estimate I checked the corrected primary proof and both identifiers as [recorded here](tangent.md#verification-and-related-work). The sparse rank estimate uses only the elementary two-map argument above. Priority and independent review remain open.

[Directions.lean](Directions.lean) checks the partition identity, disjoint entries, bilinear restriction, last-bit and exponential moment calculations, a two-sided feasible change and the weighted union charge. Seven axiom reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [directions.py](directions.py) gives matching lower and upper dimensions of 4 and 7 for two spaces vanishing on tight masks, with 4,964 and 4,004 tight masks respectively. It checks 80 actual hit counts, 85,184 bit flip values and 129,024 shifted pivot equations. Over the two-element field all 16 dense examples and 11 of 16 sparse ones have full rank 36. The other sparse examples have ranks 34 or 35. A modular full-rank minor certifies real full rank, whereas a modular miss need not imply real deficiency. The estimates are existence statements for large parameters. Geometry, rank and probability assembly are hand arguments.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-contact-simplex
python3 -B "$d/directions.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Directions.lean")
node graph/github_math.cjs "$d/directions.md"
```
