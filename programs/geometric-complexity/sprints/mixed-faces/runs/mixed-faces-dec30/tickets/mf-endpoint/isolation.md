# Isolating every equality atom on the same projected body

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Author result.** Consider any admissible projected body at the full active radius $1/m$. At an extra cost of $`O(pm\log(2m))`$ inequalities its lift can be replaced so that, at **every** single changed bit against an all-ones opposite word, at most **three** inequalities tight on the winners become positive. This holds simultaneously on **all preimages** of those atoms. Each of those positive slacks, on varying the opposite word, is exactly the all-ones indicator. A single such restriction can therefore account for all $m$ neighbors of the all-ones word.

There is also a comparison of optimal widths. Delete all atom columns admitting equality at positive loss from the full corner table. Its nonnegative rank changes by at most $4pm$. All remaining losing entries are at least the loss, irrespective of the other signs. Thus it is the numerical cost on the remaining columns that must grow faster than $`pm^{3/2}`$ for such a lower bound. Neither the additional zeros nor a large count of available inequalities becoming positive at the equality atoms is necessary for that cost.

## 1. Prices, words and the obstruction

Use [the active experiment and notation](degree.md#1-the-test-on-a-line) at `70266579b492eedfa034c6fae2aac6bcd0670bb5`. Include all labels and mixtures with the usual marginal equations and bounds. For a test $T$, $H$ an arbitrary sign matrix, the price slack is $`S_{T,H}=mL+\langle H,A\rangle`$. We impose it on the whole projected body $K$. There is no restriction on the real lift, its fibers or the choice of multipliers. Each one-selector atom has a label and two binary words $x,y$. Call the atom special if $`x=\mathbf1`$ or $`y=\mathbf1`$.

At a label prescribing the left bank with word $q$, each mismatch $a$ contributes

```math
                      \sum_b (1+(x_a-q_a)H_{ab}y_b).                    \qquad (1)
```

Each summand is nonnegative. At a loss-positive atom this can give total zero only if $`y=\mathbf1`$ and every mismatched row has all cancelling signs. Transpose for a right prescription. Conversely every special atom can be saturated by changing just one prescribed bit and choosing cancelling signs on its line. All other signs are independent. This identifies the entire union of extra equality columns across **all** tests. Zero-loss atoms remain subject to all the original ties.

The earlier [line argument, §3.1](../mf-active-radius/lines.md#31-perturbing-one-prescribed-line-in-a-signed-mixture) at `996041492c47f19fc21cb2f6f22f802091e2aa48` uses an affine function of the opposite bits on a changed line. A decrease from the all-ones word to a neighbor contributes one of a limited number of incidences. For nonlinear functions a single normalized slack $`f(y)=[y=\mathbf1]`$ decreases by one at **every** neighbor. In a signed mixture placing mass $`z_b\ge0`$ at each one-zero neighbor and the remaining mass at $`\mathbf1`$, its nonnegativity forces $`\sum_b z_b\le1`$. Hence the attempted change has $`0\le1-z_b\le1`$ for every position. The sparse change with large total mass used in the affine proof is unavailable. In fact (2) of [the degree comparison](degree.md) admits one such factor per line with all remaining factors zero there, using the same nonnegative residuals as in its §3. We now enforce the obstruction at every line on any fixed projection.

## 2. Replacement theorem

Suppose $K$ has a lift of $B$ inequalities. We construct one of size at most

```math
                 B+4+p\big(1+4m+2m\lceil\log_2 m\rceil\big).            \qquad (2)
```

For any test and any selected line at any label, let $u$ be the atom with the prescribed bank equal to the test word and the opposite bank all ones. Let $v$ change only the prescribed bit of that line. For any preimage of $u$ and any preimage of $v$, **at most three** inequalities have slack zero at the former and positive at the latter. This includes every slack vanishing at the chosen preimages of all winners and becoming positive at $v$. It also includes every such slack vanishing on the whole lifted winning face. Each newly positive slack is exactly $`[y=\mathbf1]`$ on all preimages when varying the opposite word $y$ of $v$. These quantifiers include the case when changing the bit reaches the all-ones word on both banks.

### 2.1. Two faces and a truncation

The face with all pooled right means one is exactly the convex hull of the atoms with $`y=\mathbf1`$. Indeed all positive labels have right means one conditionally. Prescribe that bank and word at every label. At zero loss the mixed entries must be the pooled left means. Every such point is a mixture of atoms on this face by independent free bits at each label. The converse follows by containment. The left analogue is identical. The two faces together have only special vertices.

Cut the original lift by the two inequalities

```math
                 \sum_a X_a\le m-\epsilon,\qquad
                 \sum_b Y_b\le m-\epsilon
```

on the pooled bank singles. Choose $`0\lt\epsilon\lt1`$ below every positive gap to either bound $m$ at the finitely many projected vertices off the two faces. The resulting bounded projection $`K_0`$ still contains all those vertices, including all nonspecial atoms. Therefore $K$ is exactly the convex hull of $`K_0`$ and the special atoms. This is an existence argument for real lifts. No vertex list is charged or required as an output.

Choose one preimage for each projected vertex of $`K_0`$. Add one bound on the sum of all slacks so far, at least their maximum sum on these finitely many preimages. Convexity retains all of $`K_0`$. Homogenize this piece with weight $`t\ge0`$, including this last bound. At scale zero every original and cut slack must vanish, as must the sum-bound slack. All remaining directions at scale zero have zero projected output by boundedness of $`K_0`$. This handles unbounded lift fibers without any injectivity or bounded-preimage assumption. The two cuts, sum bound and scale cost four inequalities.

### 2.2. Unique paths for all special atoms

For each label take one acyclic flow network with source and sink. The direct arc denotes the all-ones pair. There are two disjoint sets of $m$ position vertices, one per bank. A nondirect path visits the increasing list of **zero** positions of one bank, the other bank being all ones. Add arcs from the source to each position and from each position to the sink.

To implement jumps between consecutive listed positions, in each bank recursively split the sorted interval into two nearly equal contiguous halves down to singletons. For each split insert a new intermediate vertex. Draw arcs to it from every left-half position and from it to every right-half position. For $`i\lt j`$ there is exactly one such two-arc jump from $i$ to $j$ without another position visit. It uses their first separating split. Ordinary position indices increase, so cycles are impossible. Each level costs at most $m$ arcs per bank. This is the arc count in (2).

Use nonnegative arc flows and free conservation equations. The total source flow over all labels plus $t$ equals one. Path outputs are linear on the flows. A label's throughput is its weight. Subtract each position's throughput from that weight for its selector-bank entry. On these paths the mixed entry at that label is the sum of the two corresponding selector-bank entries minus the label weight, since one of the bits is always one. Sum over labels, keeping zero selector pairs and the usual pooled singles. Add the scaled $`K_0`$ output. Nonnegative flow on the acyclic network decomposes into nonnegative path flows by repeatedly subtracting a minimum along a positive path. Thus the new lift projects precisely to $K$, including all fractional mixtures. No change of price or of radius was made.

### 2.3. Counting changes at every preimage

A mixture projecting to an atom must agree on its binary label and bank singles at every positive component, since these coordinates lie in the unit interval. At a special atom the scale $t$ must be zero by the cuts. The label and position list determine the unique path, including the direct path for two all-ones banks. Every preimage thus has the same arc flows and all base slacks zero. At any nonspecial atom all special-branch flows are zero.

Flipping a bit inserts or removes one position in the appropriate path list.

* A removal joins the neighboring positions by at most two arcs, or uses an end arc or the direct arc.
* An insertion at an end adds at most a new end arc and a two-arc jump. Insertion into an empty list adds only two end arcs.
* Insertion between $i$ and $j$ replaces one jump by two. At the split separating $i$ and $j$ the inserted position lies in one of the halves. If it lies on the left, the arc from that split's intermediate vertex to $j$ survives. If on the right, the arc from $i$ to that vertex survives. Thus at most three of the four arcs are new.

These are the only slacks that can become positive. For the changed prescribed word other than $`\mathbf1`$, varying the opposite bank away from $`\mathbf1`$ makes the atom nonspecial. Every new arc slack then vanishes. If the changed prescribed word is $`\mathbf1`$, the only possible positive arc at the saturated atom is the direct one, which vanishes on all other words as well. This proves the indicator assertion.

There must be at least one newly positive slack, since $L$ has minimum zero on the winners and value one at the changed atom. For **every** choice of dual expressions, any positive contribution at that atom comes from one of these at most three arcs. On this whole changed line the contributions of those arcs are exactly $`S_R(0)[y=\mathbf1]`$ in total at each price, using the notation of [the line test](degree.md#1-the-test-on-a-line). The remaining terms supply every other value and vanish at the saturated word. This holds even with arbitrary signs outside the line. In particular a minimum-width body admits this behavior at a lower-order additional cost than $`pm^{3/2}`$, and it persists under choosing new preimages after the replacement.

## 3. Removing the equality columns changes width by at most quadratic order at balance

Use the matrix $S$ of all prices (1) on all atoms, with the appropriate transpose and sums over the mismatches. Let $`S^\circ`$ retain just columns with neither bank all ones. Let $`B_*`$ be the optimal active inequality count when the designer chooses the whole body and lift. Write $`r_+`$ for nonnegative rank. Then

```math
 \begin{aligned}
 r_+(S^\circ)&\le r_+(S)\le r_+(S^\circ)+4pm,\\[0pt]
 r_+(S)&\le B_*\le r_+(S)+4pm+p+4m^2 .                               \qquad (3)
 \end{aligned}
```

The second line uses (1) for all words, including changes of any number of bits. The first line applies also to nonnegative factorization **with entries left unspecified** off the union of the prescribed winners and single changes at each test. In that version $`r_+`$ means the least width agreeing on all specified entries simultaneously, and there is no assertion of sufficiency for a lift in the second line.

To see the first line, restriction can only decrease width. Partition special columns by label and by the all-ones bank, assigning their intersection to just one part. For the special part $`y=\mathbf1`$ use the $2m$ nonnegative column functions $`x_i,1-x_i`$, zero outside that part. On prescribing the left bank, each mismatch has a constant nonnegative coefficient by (1) and its indicator is a literal. On prescribing the right bank the mismatch set is fixed, and each summand is $`1+H_{ab}x_a=(1-x_a)+(1+H_{ab})x_a`$. This works for all tests with one common list. Transpose on the other part. Pad the factors on the remaining columns by zero. This adds at most $4pm$ even when some entries were left unspecified.

For scale, the ordinary real rank of the special block is exactly $p(2m+1)$. On each label all entries are affine combinations of the singles and constant there. Varying signs recovers all mixed readings linearly. Changing the prescription of one bit at one label in one such reading then isolates each selector-bank bit of the opposite side. Changing both orientations gives both sets. Sign averages recover $mL$ and a one-bit change in $L$ then recovers each label indicator using those bits. These $2m+1$ functions per label are independent on the union of its two cubes, by the all-ones atom and its $2m$ single changes.

The second line of (3) follows by the factorization argument for a nested pair. In one direction minimize each price on the lift, with optimum zero on the genuine winning atoms. LP duality and one fixed set of preimages give the factorization. In the other, give each nonnegative factor its own nonnegative variable, impose all price identities by free equations and add the usual marginal rules. Use the $p$ weight bounds, $4pm$ selector-bank bounds and optionally $`4m^2`$ ordinary pooled product bounds. The remaining marginal rules are equations. The factor columns supply a feasible lift at each atom. Every feasible point satisfies all prices and the projection is bounded. Fractional winners are realized as in [the degree proof](degree.md#1-the-test-on-a-line). The construction also handles polyhedral lifts with unbounded fibers.

Thus, at $p=m$, a width lower bound of order $`\omega(pm^{3/2})`$ in the question is **equivalent** to that same growth for $`r_+(S^\circ)`$. There are no extra loss-positive equality columns in this latter table. Every losing entry of $`S^\circ`$ is at least $L$ by (1), since each mismatch has an opposite zero somewhere. This comparison preserves all nonzero numerical entries of the restricted table. It does not replace that table by a mere zero pattern or by winner conditions.

**What the zeros alone cost.** The least number of rectangles covering the positive support of the full table without any zeros is between $pm$ and $8pm$. For the upper bound choose a label, side, line and prescribed bit. One rectangle asks for the opposite word different from all ones and the actual bit mismatching. A second asks for the same mismatch and an all-ones opposite word, restricting the prices to those with some noncancelling sign on that line. These are rectangles and (1) proves the cover. For the lower bound prescribe the left bank everywhere and restrict to columns with right word zero. The $`2^{pm}`$ prescriptions have distinct row supports, since the forbidden left word at each label is its prescribed word. A cover by $b$ rectangles gives at most $`2^b`$ row supports. Both bounds apply with all extra zeros and no affinity assumption.

## 4. What remains and how to check it

The result rules out extending the large count of changed-line incidences of the separately affine argument to all lifts, even by looking for a better section on a replacement lift. It also separates new equality columns at additive $O(pm)$ from the full numerical price comparison. It does **not** bound the cost of simultaneously representing the remaining numerical columns from above by $`O(pm^{3/2})`$. A lower bound using the latter coefficients could still succeed. The natural next question is to bound their joint nonnegative factorization when the masks on winners alone admit small rank tests. Compare the [independently checked sampling bound](../mf-check-sharp/review.md) at `6dd708330572f4ef982f24e467cb1251dfa4b244` and the [earlier joint test](../mf-active-radius/joint.md#5-adding-an-arbitrary-independent-formulation) at `ffeb18e388dbf2c78afc50893ad1b13542cf5432`. No stability norm, charged addition or signed computation is used.

* The nested-pair method is classical. See [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7). For the interval construction compare [Alon and Schieber, §2, two-step preprocessing](https://arxiv.org/pdf/2406.06321#page=4), where an interval crossing the split uses a suffix on the left and a prefix on the right. Here those two pieces become arcs in a lift, and the count uses uniqueness under bit changes. The linked archive is a later posting. The [index and coverage limitations](degree.md#4-verification-and-provenance) apply also to reference and citation checks for arXiv 2406.06321. Searches included positive support of slack matrices and transitive-closure spanners of the directed line. Priority unresolved.
* [Finite replay](isolation.py) enumerates 16,368 unique paths and 180,228 directed changes through $m=12$, with maximum three new arcs. It checks 526,368 sign, orientation and word cases through $m=3$, including 132,128 special-cube computations counting the overlap twice. [Lean](Isolation.lean) checks the single-entry equality condition, literal decomposition, zero-scale slack implication, binary mixture implication, the bound given the two subgap counts, and the single-ray cutoff. Lean 4.19.0 at trust zero with warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. The path construction, lift replacement and matrix arguments are hand proofs. No independent review.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-endpoint
python3 -B "$d/isolation.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Isolation.lean")
```
