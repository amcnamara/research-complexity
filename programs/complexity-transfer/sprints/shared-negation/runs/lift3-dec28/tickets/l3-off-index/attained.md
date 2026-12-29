# Transport at indices attainable in the selected interval

**WINDOW · circuit · candidate.** The [off-index substitution](transport.md) still works if high-rank arrays must have **both** values of the observed coefficient on genuine matched positives inside the selected interval. The first construction can use a different active set for every request. No dense change of coordinates is needed.

Here are the costs on the fixed connected partition of the same ordered split host. Write $g$ for the largest interval length minus one, $s$ for the ordinary positive computation over all flags, and $L$ for the maximum number of active groups in any observed array. Constants can depend on the fixed group bound $d$. The first line works for growing widths. The last two are explicit small-mask counterexamples to the [earlier incidence inequality](https://github.com/amcnamara/research-complexity/blob/85e695ffa6f0d166946bb62737eaeb487b90b001/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-coupled-windows/entries.md#readout-at-fixed-flags) after dropping coefficient translation invariance.

| Construction | $L$ | Total cost including selection and all projections |
|---|---:|---:|
| Isolate one or two exterior groups | $`2d+2`$ | $`s+O(P^5)+P\,2^{O_d(g+1)}`$ |
| Singleton masks with shared direction tests, $`g=5`$ | 1 | $`O(P^7)`$ |
| Distinct triples with separate direction tests, $`g=4`$ | 3 | $`O(P^7)`$ |

All three use just the original rank selector. The last two fit the literal $`P^8`$ cap eventually at every order. The first has smaller added cost than any fixed degree above five when $`g=\lceil\log_2\log_2 P\rceil`$. It transfers a raw $`o(P^8)`$ result there if one becomes available. There is no claim of slack in an arbitrary saturated $`P^8`$ budget.

## The input to a coefficient

Use [the same model and notation](transport.md#same-costs-and-required-answers). In particular the edge tables are common at the two ends, the charge is the fixed first-core singleton, and the promise includes both exact closures at zero error. The ordinary decision with flags frozen is monotone on raw ports and only owes answers in the interval on live promised words. All gates are physical, including the shared AND and OR producers of signed entries. No input complement is free. No additional NOT is needed.

Take an interval starting at $a$. Let $U$ be a nonempty proper active set, $w=r(U)$, $`E=r(\bar U)`$ and $`D_U`$ its active capacity. Write $`C=D-D_U`$. Take a cut edge $e$ entering the active set at incidence $b$. Put $b$ first among the active coordinates, with the right side last. At the match the **zero sign of the first pivot diagonal** must say

```math
G_{U,b}= [\text{the active unit at }b\text{ extends through the exterior directions}].
```

Exterior directions are the subspaces $`S_i-S_i`$. Use homogeneous equalities, and require all active entries except $b$ zero. This equivalence holds even if the affine system is inconsistent, by the [augmented convention and first-pivot argument](transport.md#a-varying-coefficient-and-different-masks). It also follows directly by eliminating exterior columns. Any remaining row using $b$ excludes this unit. In the absence of such a row, the remaining homogeneous rows all accept the unit, so back substitution extends it. The projection records coefficients of all the remaining equations even at a contradiction.

A **live negative** has some crossing edge with slope one in its covering tables. Otherwise summing each group's equations would give a constant identity on its nonempty list. Adding them gives odd charge equal to zero. If a slope-one edge crosses the cut at $b$, then

```math
w\lt D_U,\qquad G_{U,b}=0. \qquad (1)
```

The active endpoint group satisfies a nonzero affine equation on its boundary. Summing the homogeneous equations at all exterior groups cancels internal contributions and imposes the slope-weighted parity check on the cut. The unit at $b$ fails it. These arguments work for arbitrary subsets of the tables' local solutions, even when a list is a proper subset of its hull.

## The substitution

For each raw port bit $x$ in group $p$, include an observation for each crossing edge $e$. Orient it with active endpoint group $j$ different from $p$ and exterior endpoint group $c$. Such an orientation always exists. Use a mask containing $j$ but neither $p$ nor $c$. It can be chosen before the input. Additional observations for the opposite orientation when legal are harmless.

For an integer threshold $t$ take $`h=a-t`$. The only sign used from this array is

```math
Z=( [E\ge h]\land H_{U,b,h})\lor([E\gt h]\land x). \qquad (2)
```

Here $H$ is positive, exact for $G$ at exterior rank $h$, and has the further soundness stated for each construction below. The other signs come from the ordinary masked projection. Formula (2) uses only exterior information at fixed flags. It is increasing, is low below the index and has the correct matched value. Both signs may be high above the index. The opposite sign stays exactly as in the ordinary array. No other modification is needed to the constant, contradiction or right-side conventions.

The readout substitutes for $x$ the AND over its observations of

```math
[w\ge t]\lor Z . \qquad (3)
```

Use only legal thresholds as specified below. On any word of interval rank, if $`w\lt t`$ then $`E=R-w\gt a-t=h`$. Consequently the substituted word always contains the original. It suffices on a negative to find one observation **per port** with $`w\lt t`$ and $`H=0`$. That observation bounds (3) by $x$, so the entire decoded word equals the original on the negative. Use the same slope-one edge from (1) for all ports, choosing its orientation according to the port.

Therefore the original monotone computation accepts on every required positive, and returns its original answer on every required negative. The flags are taken from the original word. If the enlarged positive is a gap word or even lies at a different rank, the monotonicity comparison at fixed flags still applies. No test of a reselected interval is involved. Nonlive words reject by the final liveness gate. The new readout has access only to allowed observations.

### Local direction calculation with no width dependence

Put $`I=\{p,c\}`$, possibly a singleton. Include every group adjacent to $I$ outside $I$ in $U$. In particular $`j\in U`$. If needed add two more groups outside $`I\cup U`$ to distinguish the masks. There are at most $`2d+2`$ groups in the result. For completeness, one can choose two dummies on every request so that all $`O(P^2)`$ masks are distinct. Let $V$ be the nonempty base of neighbors and fix $`j_0\in V`$.

Choose a constant $K$ large enough that fewer than $`N/4`$ groups have already been used as dummies $`KN`$ times, using the bound on the total number of requests. Never choose those groups as dummies. Every group occurs in only $`O_d(P)`$ base sets counted with multiplicity. Indeed for the group to be a neighbor of $p$ there are boundedly many choices of $p$ and its ports and $`O(P)`$ edges. For it to be a neighbor of $c$ there are boundedly many choices of $c$ and the edge, and $P$ ports. Thus the number of earlier final sets containing $`j_0`$ is $`O_d(P)+KN`$. There remain $`\Omega(N^2)`$ candidate pairs outside $`I\cup V`$ with loads below threshold. At most linearly many would duplicate an existing mask. Choose any unused pair, giving the stated bound with two extra groups. This is a nonuniform choice made before the inputs.

Use $`t=D_U`$ and compute $`H=G`$ exactly at **every** rank. No edge joins $I$ to any other exterior group. Enumerate a direction at each group of $I$, requiring agreement within $I$ and the prescribed unit on the incidences facing $U$. Other exterior groups can use zero. Conversely any extension restricts to one of these choices. Each direction flag is an OR of products of point flags at that group and the enumeration has constant size. This proves positivity and exactness without a large projection test. The observation for the edge in (1) now has $`w\lt t`$ and $`H=0`$, as required.

Use this construction for $`(2d+2)d\lt a\lt D`$. Every index lies strictly between zero and $C$. At $`a=D`$ there are no live negatives and a constant one at the live readout suffices. All intervals starting at or below $`(2d+2)d`$ use the [bounded connected tests](transport.md#rank-zero-in-the-same-interval) with $`W=(2d+2)d+g`$. We use this estimate when $`g=O(\log P)`$ or smaller. For longer intervals one may separate the fixed initial segment into its own interval and apply the construction to the remaining parts. This changes the number of intervals by at most one.

### Very small active sets

For singleton masks take $`U=\{j\}`$. For distinct triples use $j$ and two other groups avoiding $p,c$. For triples, split groups into two balanced classes, and require both dummies to be in the class opposite $j$. The anchor $j$ is recovered as the unique minority-class member. For each $j$ there are $`O_d(P)`$ requests and $`\Omega(N^2)`$ choices at each step excluding the forbidden vertices. Pick a different pair on each request. A triple may provide several indices, once each. No two copies with identical mask and index are needed. The singleton version uses separate observed entries for different ports, with their remaining calculations shared.

The local isolation proof need no longer apply. For each request provide (3) for every

```math
1\le t\le D_U,\qquad 1\le h=a-t\lt C.
```

Here take $`a\gt 3d`$, handling all earlier intervals by the low test with $`W=3d+g`$. For an edge as in (1), choose $`t=w+1`$ in the proof. This is an available threshold. Indeed $`w\lt D_U`$, $`h\ge1`$, and

```math
1\le E-h=R-a+1\le g+1,\qquad E\le C .
```

Its factor needs to be sound at most $`g+1`$ above the exterior index. Obtain $H$ from the [reviewed affine window recurrence](https://github.com/amcnamara/research-complexity/blob/40cdfd0e51d172679391ac8538b1ddabe8a2018e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md#a-monotone-test-on-one-window). Use the exterior groups with their nonempty linear spaces of differences, which have the same ranks. The fixed equations impose equalities on exterior edges and the prescribed bit on each exterior end of the cut. With lower anchor $h$ and gap $`g+1`$, this monotone test accepts if $`E=h`$ and $`G=1`$, and rejects if $`h\le E\le h+g+1`$ and $`G=0`$. This is enough both for exactness in (2) and for the chosen factor on a negative. Responses beyond this range are immaterial. All factors on a positive either pass the active threshold or get the port at strict surplus.

### The indices really can match

For every used high-interval threshold one has $`1\le h\lt C`$ and $`1\le t\le D_U`$. Take all internal bits zero and any $t$ free active incidences. Take $h$ free exterior incidences, either including or excluding the exterior mate of $b$. All other incidences are fixed to zero. At each physical vertex allow every tuple with these independent freedoms. The resulting group lists are coordinate subcubes. The all-zero assignment witnesses positivity. Total rank is $`a=h+t`$ in both cases, the selected exterior rank is exactly $h$, and the unit extends precisely in the inclusion case. Thus the two matched values occur at the same total rank under the same flags.

At a match within the interval, $`w\ge t`$, and (3) bypasses this observation. The test of attainability concerns the **producer**. It does not require a particular use at equality. The transmitted value is used strictly above equality. A stronger syntactic rule forbidding any use that could be bypassed at its match would be an additional premise. Conversely an observation can be inlined or replaced by its implementing formula. What cannot in general be discarded is the off-index information while retaining just the other allowed observations.

## Joint budget and consequence

Let $`K=\lceil(D+1)/(g+1)\rceil`$ for the regular grid. The [one shared selector](transport.md#all-ranks-and-the-first-failed-inference) uses $`\lceil\log_2 K\rceil`$ NOTs. For a fixed set and $t$, each flag specifies $`h=a-t`$. Decode tests of the form $`[h\le q]`$ by OR of the appropriate flags and thresholds of exterior ranks by ordinary positive counting. When a factor is omitted on some flag, route a constant one into the AND for that occurrence. One may give the unused computation a fixed valid index there. Costs of the decoders and routing are $`O(P^2)`$ per set and threshold, more than sufficient even with separate ORs. No negative use of a flag or second selector is needed. With flags fixed the actual designated arrays depend on exterior inputs only.

Even if every sign of every array is produced, a full ordinary array at one selected index costs $`O_d(P^3)`$. To see this, test each local equation and its opposite using the exterior score and the score with one group intersected with a hyperplane. At equality only a containing hyperplane can retain the rank with nonempty intersection. The threshold tables for $`O_d(P)`$ hyperplanes cost $`O_d(P^3)`$. Signed elimination with backward reduction costs the same, see the [implementation](../l3-coupled-windows/entries.md#these-assumptions-have-a-shared-implementation). Formula (2) supplies the indicated zero sign of the pivot bit. Shared ordinary arrays are unaffected in all other entries.

* Isolated exterior groups require $`O_d(P^2)`$ arrays, one per request. Summing the cubic price gives $`O_d(P^5)`$. The directions in (2) cost a constant per request once the point flags are available.
* With singletons there are $`O_d(P)`$ choices of $`j,b,t`$. Use one ordinary array and one $H$ for each, shared across all eligible ports. At fixed $`g=5`$ each $H$ costs $`O_d(P^6)`$ by the rank-window price at gap six. For a moving lower anchor the flags only supply the original root thresholds and select the root answer. Each lower-anchor computation runs **once**, including its chosen-parent projections and all unions. No multiplication by $K$ occurs. The additional $`O_d(P^2)`$ port-dependent gates and wires in (2) and (3) fit within the total $`O_d(P^7)`$.
* With triples there are $`O_d(P^2)`$ separate choices including all thresholds. At fixed $`g=4`$ each $H$ costs $`O_d(P^5)`$ by the same reasoning. Again the total is $`O_d(P^7)`$.

For these last two cases the ordinary decision can use the reviewed all-ranks construction, of size $`O_d(P^5)`$ at gap five and $`O_d(P^4\log(2P))`$ at gap four. All costs include the low tests, the active thresholds, the coded input to the decision, the rank selector on the original input and output routing. Both use at most $`\lceil\log_2 P\rceil-16`$ NOTs eventually because $`19200\cdot5\ge2^{16}`$. There is no new best constant saving here. The [index-one version](transport.md#a-varying-coefficient-and-different-masks) retains seventeen. At a gap of six the singleton estimate by this particular shifted construction alone would only give big-O at degree eight and does not certify the literal cap.

On whole intervals in the earlier linear band the count would require $`\binom Ng\le\sum_i\binom{|U_i|}{g}`$. Both small-mask versions make the sum zero. Thus no conversion can preserve the same flags, these masks and the single decision while restoring the coefficient comparisons of that argument, even with extra polynomial gates. This is also a test against deleting all signed observations and retaining scores, liveness, edge checks and the specified polynomial list of total parity tests. The [common negative](../l3-coupled-windows/entries.md#the-same-mask-against-all-the-fixed-tests) still makes all those remaining observations increase or stay fixed. Some off-index use at a changing coefficient is required by the [first failure test](../l3-coupled-windows/entries.md#why-a-sign-must-have-a-large-mask). The argument concerns what information reaches the decision. A redesign can change the names and organization of the gates.

For the growing gap, the isolated-group version shows that prohibiting rank indices unreachable under the flag on the adverse **high** intervals is insufficient. The initial low intervals use the separate rank-zero consistency construction as stated. If every single index must be attainable even in the low regime, one can combine the whole initial segment through the end of the last low interval into **one** interval starting at zero, and run that same low test. Its zero index is attained there. The number of flags cannot increase. This changes the grid on only the initial segment. The open question is a fixed-degree ordinary decision on the long rank windows, or a barrier for that decision independent of this representation. Neither arbitrary redesign of the selector nor an unrestricted NOT lower bound follows from the counterexample.

## What still fails at rank zero

There is a separate obstruction for very long intervals in the original incidence coordinates. Suppose all active sets are nonempty and proper and the **same** flag configuration must work at rank zero and at any one rank of the [linear band](../l3-coupled-windows/entries.md#a-linear-band-and-many-parity-tests). Even completely arbitrary monotone coefficient extensions above their indices cannot do this. The statement uses the same observation list as the earlier count. One may include polynomially many fixed total parity checks. If also using the earlier terminal decisions, require their below-match condition on the coherent zero word tested here. It does not allow unrestricted raw inputs or a new basis.

Use the coherent word with only the all-zero tuple at every vertex. As the common negative use the band column at the chosen rank with the slope mask outside the list, exactly as in the [simultaneous comparison](../l3-coupled-windows/entries.md#the-same-mask-against-all-the-fixed-tests). Unary scores, liveness, the edge tests and the listed total parity flags do not fall. Every positive index is below match on the zero word and the associated entry signs are low. The earlier terminals there obey the same below-match condition. Index-zero terminals are high on the negative by the two-matched-subwords proof because the exterior of any proper mask has positive rank.

Consider a signed array at index zero. On the coherent zero word the projected equations are pins to zero on the cut and disjoint internal equalities, with no contradiction. The negative has a subword of exterior rank zero with a consistent projection. Indeed use the connected internal and spanning support of the band construction to put the one defect at an active vertex. Pin every exterior boundary incidence following those addresses, leaving the active inputs unchanged. One can require **any one** chosen cut address to be zero in this construction. Unused edges can always take zero. For a used cut edge the exterior component has another used exit by the bridgeless spanning support. Flip the two exits and a path between their exterior ends if necessary. This changes no exterior parity and no prescribed zero pin.

Each such subword has at the match exactly the same coefficient matrix as the zero word. For a right-side position use the subword making its own pin zero. Every needed sign is therefore high on the single negative by monotonicity, which contradicts a falling decision. The proof uses no comparison under translations. This gives a reason for the possible extra interval when separating zero in the general transfer. It does not constrain short windows away from zero.

[Reproduction and comparison](checks.md) distinguish the checked implications from the hand constructions.
