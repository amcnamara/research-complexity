# What one edge forces before convolution

**MICRO · candidate for [faces](../../../../../../OBLIGATIONS.md).** A contact has an exact based, signed local test. At a prescribed edge of $`C_n`$ it forces a quantitative tradeoff between total inequalities and the rank of tight rows on hidden directions. The same prices charge both lifts. The argument does **not** improve the unrestricted $`\Omega(D\log D)`$ order or exclude every polynomial without an additional rank bound.

## Statement and proof map

Take $`C_n`$ to be the hull of the singles and pair products of binary words in $`D=n(n+1)/2`$ dimensions. Use a single exact real pair $`R=C_n+Q`$ with arbitrary polyhedral lifts costing $b$ positive and $a$ negative inequalities. Equations are free. Both visible images are bounded. All signed real objectives, ties and arbitrary redesign are allowed. The sheaf argument uses bounded lifts. The facial and row bounds use the original lifts even with unbounded fibers.

1. [Linear test, (1)–(6)](contact.md) at `8a6434aaddbfd86c1dcef74c6d20e37d54ac6638`. For the difference map and a maximizing price $u$, target covector $`-u`$ pulls back with opposite signs on the two factors. The source test selects the closed positive face times the relative interior of the negative face, shifted by the latter's dimension. The entire closure occurs in microsupport. Proper pushforward gives the **closed target face** in degree zero. The direct image upper estimate also allows translations by differences in the negative face. A square exhibits strict excess. Kashiwara–Schapira Theorem 2.5 and Corollary 2.7 supply the qualitative PL setting. The lower test uses the support calculation and the exact summand identity.
2. [Shallow faces, (7)](shallow.md) at `b0c82295ffc5abf63193191063cec464e0627f03`. With polynomial $b$, near the joining price of any prescribed edge both visible bodies have $`2^{\Omega(n^2)}`$ different contacts of ambient codimension $`O(n\log^2 n)`$. In particular each visible body has at least $`2^{\Omega(n/\log^2 n)}`$ relative facets. The price family uses the **closure** of the open edge wall. The whole edge can lie in a larger tie.
3. [Representative lists, (8)–(9)](ranks.md) at `8197af90b81df16a067eb2e93fff9263e02e1c46`. Take a finite list of negative points meeting the winners throughout the nearby open wall. Choose arbitrary fixed preimages of those points and of their translates by a fixed point of the edge on the other side. A trace is the sublist maximizing at a price. The large dimension conclusion persists on traces. For polynomial total cost, on almost all selected prices in (8), **every** certificate of the support inequality on each side uses rows of rank $`\Omega(D)`$ on the observed hidden differences. At $`O(D\log D)`$ total cost the rank is $`\Omega(D\log D)`$ there.
4. [Facet steps, (10)–(13)](steps.md) at `62e0af96b685831bc5368f458fe80e498c829f3b`. A subset of rows from either or both lifts can select a trace if exactly its columns make every row tight. On paired preimage differences with zero visible motion, let $r$ bound the least selecting rank at each relative facet of the positive joining face retaining the edge and meeting the list. Then

```math
                       (1+r)\log_2^3(1+a+b)=\Omega(n).
```

In particular, a constant rank cap costs at least $`2^{\Omega(n^{1/3})}`$ inequalities. A different side may pay at every facet. For polynomial total cost, exponentially many distinct joining facets force simultaneous hidden rank $`\Omega(n/\log^3 n)`$. On every saturated positive flag to almost every selected contact in (7) with two positions per block, one step forces **both** lifts to lose at least this factor times the combined visible dimension drop. For bounded negative lifts this concerns the change of the source shift after accounting for the visible part.

The charge is a constraint on each presentation after arbitrary redesign. The list, winning contacts and expensive rows can change with the presentation. No canonical labeling of the inequalities across presentations is assumed.

## Adverse comparisons

### A common apex is cheap

In the cube pyramid $`0\le t\le1`$, $`0\le z_i\le1-t`$ for $p$ coordinates, use the identity positive lift and a point negative body given by equations. This costs $`2p+2`$ rows. For $`x\in\{0,1\}^p`$ use price $`(2x-\mathbf1,\lvert x\rvert)`$. The apex has score $`\lvert x\rvert`$. The deficit at base word $y$ is $`d_H(x,y)`$. Thus $`2^p`$ distinct simple apex walls have genuine based conormals through the same apex. There are no hidden directions here. Charging one inequality for every singularity already fails on this example. Counting many *large* faces adds information. Even that information and the resulting hidden rank can coexist with counting-scale cost, as the [polar pyramid example](ranks.md#a-control-with-the-same-order-of-charge) shows on another target with factorially many different traces at one edge.

### Redundancy and common addition

A duplicate inequality increases a displayed count and creates no extra row rank. A negative interval projected to zero raises both the total shift and every source face shift by one. Its relative interior integrates out, and every change of shift stays fixed. A free line in an original unbounded lift contributes identical lineality to all preimages. A common added visible body $S$ changes both exposed faces by $`S^u`$ and can change which traces occur. The target stalk in (4) is unchanged. The proof repeats with the new bodies and the actual two new lift costs. It assumes no inverse operation that identifies a preferred summand inside a supplied lift.

### Checked apex walls and accuracy

The [checked wall comparison](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md) concerns an integral addition and maximum graph. In its notation $C$ is the base, $K$ its pyramid and $P$ sums the physical maximum polytopes. An exact identity $`P+C=Q+K`$ forces a nonpoint face of $P$ on every simple apex wall, since the base there exposes a point and $K$ exposes a segment. This is the same based addition requirement as (6). For the converse the reviewed proof uses integral endpoints and the unit height of the apex to get a jump of at least one. Over the reals take $`P=K/2`$. Every such face is a nontrivial segment, yet $`P+C`$ has just half the required exposed length. No summand on the other side can shorten that segment. This checks why bare nonvanishing cannot replace the based condition with the right extent.

In the reviewed accuracy comparison $`N=1+k+\binom k2`$, $`\epsilon=2^{-B}`$ and one graph per dimension and precision costs $`O(N^2(B+1+\log N)^2)`$ physical operations. It has $`Q+K\subseteq P+C\subseteq Q+K+\epsilon B_1`$ for the sum-norm ball, yet all wires expose points at every generic simple apex wall of weight at least two. A difference on at most two coordinates cannot be a nonzero multiple of the wall direction there. The test of exact contacts cannot be deduced from these approximate inclusions. The comparison supplies no bound on the lift cost of that $Q$.

### Redesigned apex cover

The [published caps argument](../../../../../exact-apex-coverage/runs/apex-dec31/reports/caps.md) is conditional on [the simultaneous face lemma](../../../../../exact-apex-coverage/runs/apex-dec31/tickets/ac-escape-menus/menus.md) at `1d2737df4eeb501afcb78c0a02b91c9883586931`. Here $`N=\binom k2`$. For a supplied graph of size $s$ the new size is $`O(s+N^2\log N)`$, preserving generic simple coverage with no global nonpoint common child summand at a capable maximum. At any wall, for $`1\le r\le N/17`$ integral, if every entry's edge directions lie in the common union of $`J\lt2^{6r}`$ subspaces of dimensions at most $`N-17r`$, dense coverage by the specified contacting entries needs at least $`2^r`$ entries. A local common factor on the wall remains possible. The original graph is still an available presentation. This obstructs turning the number of pieces of a supplied physical maximum into an unavoidable cost. The mixed-row test never assigns a supplier to a wall. It uses one list and both original row sets of whatever exact pair has been chosen, with no restriction on the directions of pieces.

## Status and reproduction

The earlier [reviewed floor](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md), [visible-chain count](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md), checked comparison and caps argument were read as published at `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54`. The investigation began with the assignment alone, before the brief or internal proof search. The first adverse test was reuse at a cheap apex and under redundant factors. Earlier counts already give the leading logarithm. The proposed additional information is simultaneous large trace dimension and the loss charged to actual rows on hidden motion, even at a single transition.

**Hand proof.** The source test, rank extraction, dimension estimates, geometric applications and adverse comparisons are author arguments. The external inputs, locators, version checks and incomplete priority search are recorded in [contact](contact.md), [shallow](shallow.md#reading-a-cube-through-a-contact) and [ranks](ranks.md#verification-and-attribution). The extension lower bound uses the corrected Kaibel–Weltge preprint. The factorial control uses the cited sorting-network size and extension bounds. No independent review of this ticket or priority verdict is claimed.

**Formal coverage.** [Micro.lean](Micro.lean) and [Steps.lean](Steps.lean) check nine linear and finite lemmas including compression of actual row indices, the dimension split, the joint count and the flag union. All report only `propext`, `Classical.choice` and `Quot.sound`. Neither the geometric hypotheses nor the sheaf calculations are formalized.

**Finite checks.** [The local script](controls.py) checks integer identities against prescribed equality sets. It checks eight product inputs, 1,024 selector switches, 110,592 flag and count patterns, 50,360 prefix deficits, 192 overlapping scores and 40,824 translated increments (6,416 negative, 9,120 zero and 25,288 positive height coefficients). It also checks 87,380 pyramid deficits, 48,612 polar inequalities yielding 870 distinct facet traces through six labels, and 729 small rank identities. The [sprint script](../../../../controls.py) gives 2,166 planar and 1,125 interval comparisons, and the expected binary direction counts through seven labels. These checks do not establish an asymptotic result.

```sh
S=programs/geometric-complexity/sprints/cost-of-convolution
T="$S/runs/convolution-dec31/tickets/cv-micro"
python3 -B "$S/controls.py"
python3 -B "$T/controls.py"
for f in Micro Steps
do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/$f.lean")
done
node graph/github_math.cjs "$T"/*.md
node --test graph/test_markdown_math.cjs
```

**Decision.** The selected test yields (13) and the simultaneous loss in (11). The cheap polar control defeats an inference of a higher order from these statistics alone. The missing implication is a constraint preventing the **same rows** from attaining the required large hidden ranks on all the correlation contacts at polynomial cost. A distinct next test would have to compare the actual row dependencies across incompatible edge traces. No such constraint, unrestricted transfer or lower bound beyond the verified order follows here.
