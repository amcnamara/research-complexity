# A real mass bound for the three lifted blocks

**Confirmed.** For every integer $`n\ge32`$, every finite real list on the stated formula satisfies

```math
\Big(\forall x,\ \sum_j c_j W_j(x)=1\Big)
\quad\Longrightarrow\quad
\sum_j |c_j|\ge 2^n .
```

I reviewed only (8) of [joint.md](https://github.com/amcnamara/research-complexity/blob/fbc855ab75ebca642c8c15cd997e08b90a68e724/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-real/joint.md) with the count argument in [count.md](https://github.com/amcnamara/research-complexity/blob/fbc855ab75ebca642c8c15cd997e08b90a68e724/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-real/count.md) from `ge-unary-real` at `fbc855ab75ebca642c8c15cd997e08b90a68e724`. This uses one list on the whole input cube, with both literal polarities, no extensions, no approximation and no degree, support, sign or precision bound. The result deals with absolute coefficient mass. I found no unsupported step for this statement.

The test and material prior exposure were frozen before disclosure. I am a returning reviewer of earlier mixed refinements, the simultaneous width-eight construction, the regular family and other work in this run. I knew related signed and parity arguments. The default pin preserves twelve file hashes. The verdict is confined to the two arguments above on this formula. It gives no verdict on upper proofs, modified formulas or priority.

## A test that can see a cheap competing identity

Write $A$ for the chain, $B$ for the optional link and $P$ for the interval block. The chain has $`n+1`$ initial ones and $n$ successive disjoint lists of $`2n`$ activity bits. Each link adds $n$ ones to the previous list and faces it against two copies of the new list. The terminal link faces the last list against $n$ ones. Block $B$ faces $`n+1`$ ones against $n$ new individual bits. Each port has its own internal cuts and one step per opposite port in list order. It starts at its activity and ends at zero. A step descends on the pattern $`(1,0)`$. A raw violation fixes an ascent or the entire two facing steps with unequal descent indicators, or violates an interval rule. The interval rules require true singletons, propagation from both immediate subintervals, and a false full interval. Simplification removes fixed coordinates and inconsistent patterns. Each lifted clause specifies one complete two-bit preimage on every involved raw coordinate. Extra literals can be anywhere. Contradictions contribute zero and repetitions can be erased. If one cube witnesses several violations, choose any one.

I first tried using only one block. Put $`C_0=n+1`$ and use $`C_i`$ for the activity sum at layer $i$. Summing differences along the cuts gives the imbalances $`C_{i-1}+n-2C_i`$ and finally $`C_n-n`$. In a constant linear combination of these imbalances every free $`C_i`$ forces the next multiplier to be twice the current one. The first multiplier must be one for the target constant, so the last is $`2^n`$. The two copies use a single activity but count as two ports. On $B$ the imbalance is $`1+\sum_v(1-z_v)`$, which has variable slack. On $P$ a short derivation by implication does not specify a pointwise sum. These checks only rule out the simple shortcuts. Any one block could still carry the entire list, or refinements could mix them.

### The required estimates on one common evaluation

On each raw block construct a normalized real signed measure. A finite table of all positive monomial moments specifies such a measure by expanding the indicators of complete assignments in literals. Positivity of the atoms is unnecessary. For a consistent lifted cube let $k$ be the number of pairs fixed in full and $p$ the number with only one bit fixed in that block. Decode the full pairs into a raw cube $W$. The needed estimates are

```math
|\mu(W)|\le 2^k\quad\text{for any cube},\qquad
|\mu(W)|\le 2^{k-n}\quad\text{if it fixes a raw violation}.
\qquad (I)
```

Given raw bit $x$, lift to $`(r,r\mathbin{\oplus}x)`$ with a fresh fair bit $r$ independently on each coordinate. Fixing either component alone has conditional probability one half for either value of $x$. A full pair has probability one half if compatible and zero otherwise. Thus the lifted value is exactly $`2^{-k-p}\mu(W)`$. In particular, an extra observation on another block has absolute value at most one after lifting. This matters because some **raw** values really do exceed one.

## The count chain

### Construct the low moments

Set $`\delta=2^{-n}`$. Within the count argument let $`c_i=n+2^{-i}`$ denote the formal activity count at layer $i$. Denote a falling factorial by $`(x)_{\underline r}`$. On the $`2n`$ bits of each layer prescribe the moment of any $r$ specified ones to be $`(c_i)_{\underline r}/(2n)_{\underline r}`$. Use independent layers. The moment of $r$ specified ones and $t$ specified zeros at distinct positions is

```math
\frac{(c_i)_{\underline r}(2n-c_i)_{\underline t}}
     {(2n)_{\underline{r+t}}}.
```

This follows by adding one zero as the difference between leaving a coordinate free and fixing it to one. It is nonnegative for $`r+t\le n`$. With fewer than $`2n`$ tested positions, multiplication by the layer sum acts as the scalar $`c_i`$. On $r$ positive requirements the already used positions contribute $r$ and the other $`2n-r`$ give $`c_i-r`$ in total, relative to the original moment. Expansion gives the mixed case.

Given the activities, prescribe inclusion moments on each link independently. A set of $s$ edges has moment $`1/(H)_{\underline s}`$ if it is a matching of active ports and $`s\le n+1`$, and zero otherwise. Here $H$ is the formal left total. Through the first $n$ links both totals are $`2n+2^{1-i}=2c_i`$, including $`2n+1`$ at the first. At the terminal link $`H=n+\delta`$ faces $n$. All needed denominators are positive. Inversion assigns zero mass to every assignment containing a forbidden edge set since all inclusion moments of supersets are zero. Only partial matchings on active ports remain.

A cut after a positive number of slots is the indicator that the matched edge is in a later slot. Keep the initial activity. Every cut is nonincreasing, and the descent in the slot facing $v$ is $`e_{uv}`$ plus the residual $`R_u=X_u-\sum_v e_{uv}`$ if that slot is first. Here $`X_u`$ is the activity and $`R_u`$ indicates active and unmatched. A discrepancy cancels the common edge. The extra edges are used solely to construct weights on actual raw assignments.

### Check the port count and its boundary

Let $M$ contain at most $n$ required edges and activity literals in total. Repeated requirements can be merged. In a consistent monomial, an edge requires at most one activity per layer. Its moment is a product of matching denominators inverted and the corresponding activity moments. Let $s$ be its edge count in a particular link. If $u$ is unused by these edges and $K$ is the opposite formal total, then

```math
\mu\left(M\sum_v e_{uv}\right)
=\frac{K-s}{H-s}\mu(M X_u).
\qquad (II)
```

To check this, add a free opposite endpoint. It costs a denominator $`H-s`$ and imposes both activities. Sum the opposite activities using the layer recurrence on at most $`n+1\lt2n`$ positions. Each of the $s$ occupied ports was already active. Even if two occupied ports share an activity, they remove two slots. For example subtracting just one for two copies would give $`(H-1)/(H-2)\gt1`$ on a balanced link. If $u$ was used, its edge sum already equals its activity on the event.

Only a fresh terminal left port can have a nonzero residual moment in (II). Its factor is $`\delta/(H-s)`$. For a positive product and $`s\lt n`$ the denominator is at least one and adding the activity cannot increase the moment. This remains true at the extra positive position because its conditional ratio is $`(c_i-r)/(2n-r)`$ with $`r\le n`$. At $`s=n`$ all factors must be terminal edges, requiring $n$ distinct left bits. The residual factor is one, but the extra activity ratio is

```math
\frac{c_n-n}{2n-n}=\frac{\delta}{n}.
```

Thus the full-rank case still has the required loss. In the pinned small-violation proof each positive product expands into incident-edge choices with total nonnegative moment at most one. This follows by branching through its factors using (II) before each addition. A used port retains only its required edge. Multiplying a violation by the signed difference of its two fixed descent indicators preserves it up to sign. After canceling the edge, at most one terminal left residual remains. Expanding the negative literals produces at most $`2^k`$ positive products. This checks the bound at $`k\le n`$, including simplified endpoint patterns.

### An independent check by grouping unmatched ports

For any $`k\le n`$ raw observations record each distinct queried activity, and for each port with a queried internal cut record its matched edge, inactivity or active unmatched status. This determines all queried bits. Even a whole row of internal cuts needs only one port outcome. There are at most $k$ records.

Group the cells by the set $D$ of active unmatched ports. A cell has weight $`\mu(M\prod_{u\in D}R_u)`$, with at most $`k-|D|`$ factors in $M$. Discard conflicts, including edges into $D$. If a member of $D$ is outside the terminal left list, expand the other residuals and use (II) on that member. Terms in which its port has become occupied give zero too. Otherwise write $`d=|D|`$ and let $s$ count required terminal edges in $M$. For $`s+d\le n`$ the weight is

```math
\mu\left(M\prod_{u\in D}X_u\right)
\sum_{t=0}^{d}(-1)^t\binom dt
\frac{(n-s)_{\underline t}}{(H-s)_{\underline t}}
=\mu\left(M\prod_{u\in D}X_u\right)
\frac{(\delta)_{\underline d}}{(H-s)_{\underline d}} .
\qquad (III)
```

Indeed inclusion-exclusion chooses $t$ of these active ports to be matched and injects them into unused right slots. This count works with arbitrary other link requirements because every term imposes the same marked activities. To see the identity, multiply by the denominator of length $d$ and first replace $`H-s`$ by an integer $`a\ge n-s+d`$. Counting injections of $d$ labels avoiding $`n-s`$ bad slots gives $`(a-(n-s))_{\underline d}`$. Both sides are polynomials in $a$ after clearing the denominator, so the desired evaluation follows. For $`d\ge1`$ the ratio has magnitude at most $`\delta(d-1)!/d!=\delta/d`$ since $`H-s\ge d`$.

For fixed $D$ the active moments in (III) sum to at most one. Start with the marked activities and branch on the other observations. Both polarities of an activity split its parent exactly. The inactivity and edge branches at a fresh port cost at most its parent by (II) since $`0\le K-s\le H-s`$. The active and inactive child moments are nonnegative throughout this branching within $k$ factors. A used port can only repeat its already required edge. Dropping incompatible branches can only reduce this sum. This explicitly accounts for repeated activities across links, distinct ports sharing a bit, and the same edge encountered from both ends.

Hence the empty group costs at most one in absolute weight and all nonempty groups together cost at most $`(2^k-1)\delta`$. This also checks the small-violation price directly. Every port has at least two steps, so any fixed step includes an internal cut, even after constants are simplified. A mismatch requires an observed active unmatched port. Ascents are impossible. Only nonempty groups contribute to a violation. This check uses no extra factor in the full-rank case.

### Complete one functional, before seeing the list

Every product of $`k\le n`$ distinct raw signs $`1-2x_i`$ is constant of magnitude one on each cell. Its moment is bounded in absolute value by $`1+(2^k-1)\delta\lt2`$. Set **all higher sign moments to zero**. Products of the independent coordinate signs form a basis, so this specifies one signed measure of mass one agreeing on every cube through width $n$. A width-$k$ cube expands into $`2^k`$ signed terms with coefficient magnitude $`2^{-k}`$, hence its completed value has magnitude at most two for every $k$. For $`k\gt n`$ this suffices since $`2\le 2^{k-n}`$. The generic bound in (I) follows for $`k\ge1`$, and the empty observation has value one. This argument allows arbitrary negative tests. High-degree vanishing of a particular original event need not survive completion.

## The optional link

I reconstructed the full measure by giving each specific partial matching of size $s$ weight

```math
w_s=(-1)^{n-s}\frac{(n-s)!}{n!}.
```

This agrees with the prescribed edge moments. For any specified matching of $s$ edges, summing over its extensions by $t$ edges gives

```math
\sum_{t=0}^{n-s}\binom{n+1-s}{t}\binom{n-s}{t}t!\,w_{s+t}
=\frac{(n-s)!}{n!}.
```

The remaining alternating binomial sum is the expansion of $`(1-1)^{n+1-s}`$ with the last term removed and the sign adjusted. This includes normalization at $`s=0`$. Conflicts have zero weight. Give each right port the activity of being matched and each internal bit the later-slot rule from $A$.

For arbitrary cubes average over a uniform injection of right into left. Given the injection, give a specified retained subset of size $s$ signed weight $`(-1)^{n-s}(n+1)/(n+1-s)`$. There are $`(n+1-s)!`$ completions of the retained edges to injections, so this reproduces $`w_s`$. Given the injection every queried bit is constant or reads a single retention bit. If the conjunction is consistent it requires $h$ retentions and $d$ exclusions with $`h+d\le k`$. Summing over the remaining choices, using the integral of a monomial to express each denominator, gives

```math
(-1)^d(n+1)\int_0^1 t^d(1-t)^{n-h-d}\,dt
=\frac{(-1)^d(n+1)}{(n+1-h)\binom{n-h}{d}}.
```

Its magnitude is at most $`(n+1)/(n+1-h)\le h+1\le2^k`$. The raw response on just one positive right activity is $`1+1/n`$.

For a violation the only possibility on this support is the first step of an unmatched left row $u$. An active matched row has just its matched descent. Every right descent also comes from a matched edge. On the event that $u$ is missing, each matching of size $s$ extends to exactly $`(n-s)!`$ perfect matchings of the other $n$ rows to the right ports. Thus its weight is precisely the uniform average over these perfect matchings of the alternating subset sum with sign $`(-1)^{n-s}`$, giving (10). A conjunction on the subsets is empty or fixes individual edge retentions. Any free edge cancels the sum, and a fully fixed subset has magnitude one. Survival requires $`k\ge n`$. This proves (I) on $B$, including the case of multiple simultaneous violations.

## The interval block

Direct paths from singletons to the full interval, growing by one endpoint per step. For a set $M$ of marked vertices let $`Q(M)`$ be the sources with an unmarked path to the sink. Give the positive monomial indexed by $M$ moment $`[Q(M)\ne\varnothing]`$. The empty moment is one. Expanding negatives gives the generic part of (I). A sink violation requires a positive sink literal and hence has zero value. For an internal violation the predecessors are positive. Once both are marked, deleting their successor cannot change connectivity, so the negative successor literal gives zero in every refinement.

A source violation at $i$ requires the negative literal at $i$. Take disjoint additional positive and negative sets $`T,U`$, avoiding $i$, and put $`k=1+|T|+|U|`$. Only paths from $i$ can be lost by marking it. The signed value is

```math
\sum_{H\subseteq U}(-1)^{|H|}[Q(T\cup H)=\{i\}].
\qquad (IV)
```

### First hits and last hits

If there is any contributing term, every path from each other source meets $`T\cup U`$. Let $D$ consist of the first such hits over all these paths. In a contributing term an open path from $i$ avoids $D$. Otherwise splice the untested prefix from another source to the meeting vertex with the open suffix. Thus marking $D$ alone isolates $i$.

On an open path from $i$, consider the first interval containing each $`j\ne i`$. A path from $j$ can join there by holding $j$ as the newly entered outer endpoint and growing the other endpoint. Its prefix before joining must meet any marks isolating $i$. These prefixes are disjoint. At each expansion from an interval of length $r$ to one of length $`r+1`$, the $r$ new prefix intervals contain the new endpoint and are proper subintervals of the enlarged interval. All earlier prefix intervals lie within the old interval. Hence $`|D|\ge n-1`$.

I checked the cancellation in two ways. The pinned reverse search pairs configurations differing at the first unqueried negative test. Such a flip leaves the whole search unchanged since it never reads that vertex. In a remaining contributing term, every member of $`D\cap U`$ is queried and must be marked, since an unmarked query has an open suffix and this vertex has an untested prefix from another source.

For a separate count group (IV) by the choice of $`G=H\setminus D`$. Put $`B_0=T\cup G`$, $`F=D\cap U`$ and write $`H=G\cup S`$ with $`S\subseteq F`$. Let $`J\subseteq F`$ consist of vertices with a suffix to the sink avoiding $`B_0\cup D`$ strictly after its start. Then

```math
Q(B_0\cup S)=\{i\}
\quad\Longleftrightarrow\quad
Q(B_0\cup F)=\{i\}\ \text{ and }\ J\subseteq S .
```

An unmarked member of $J$ supplies an open path from another source using its untested prefix. Conversely, if all of $J$ is marked, no open path can meet $D$. Its **last** such vertex would be an unmarked member of $J$. Marking the rest of $F$ therefore changes nothing. This proves the equivalence, including when the sink itself is tested.

For fixed $G$ the allowed $S$ form an empty family or a cube with compulsory set $J$. Its alternating sum has magnitude at most one. Since $`|U\setminus D|\le |T|+|U|-|D|\le k-n`$, the total cost is at most $`2^{k-n}`$. Taking every other source as an extra negative test leaves only the term marking all of them. This gives raw magnitude one and lifted magnitude $`2^{-n}`$ with no partial pairs.

A small countertest explains the need for cancellation. On three singletons take $`i=1`$, $`T=\varnothing`$ and $`U=\{[2,2],[3,3],[2,3]\}`$. Isolating the first source requires marking the second and at least one of the last two tests. There are three contributing masks, exceeding $`2^{4-3}`$, but their signed sum is one.

## Return to all columns

The three normalized lifted laws use disjoint inputs. Take their product once. Each consistent column factors across the blocks. At least one factor fixes a violation and its lifted value has magnitude at most $`2^{-n-p}`$ in that block. Every other factor has magnitude at most $`2^{-p}`$ with its own partial-pair count. These estimates hold for an unbounded number of additional literals. Assigning a cube to any one of several witnesses suffices. Applying the product law $`\Lambda`$ to the pointwise equality, with $`p_j`$ the total number of partial pairs in column $j$, yields

```math
1=\left|\sum_j c_j\Lambda(W_j)\right|
\le 2^{-n}\sum_j |c_j|\,2^{-p_j}
\le 2^{-n}\sum_j |c_j|.
```

There is no union bound over the list or choice of a test after seeing it. One-block proofs and lists with arbitrarily many small coefficients are included.

## Correction to the finite example at the pin

**Disclosed after the freeze by UNARY through the supervisor.** The sign problem in [count.py, lines 96–120](https://github.com/amcnamara/research-complexity/blob/fbc855ab75ebca642c8c15cd997e08b90a68e724/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-real/count.py#L96-L120) was identified by UNARY. My original nine-coordinate test used a separate step predicate. The following eight-coordinate replay responds to the alert. The pin and the frozen exposure are unchanged.

Write $`X,\ell,r`$ for the first terminal left activity and the first internal left and right cut bits at the facing pair. The initial right bit is one. The pinned test sets $`(X,\ell,r)=(1,0,0)`$. Both steps descend, as in a valid match of the first two facing ports. The first premise that fails in this example is the interpretation of these literals as an unmatched left port. For only the left step to descend use $`(1,0,1)`$. I replayed the pinned code unmodified and with only the right literal moved to the positive set in memory. [sign.py](sign.py) separately counts the edge choices for each sign and all $`3^5`$ refinements on the other five coordinates.

| $n$ | Both descend, as pinned | Left alone descends |
|---|---|---|
| $2$ | $`9/512`$ | $`11/512`$ |
| $3$ | $`1/48`$ | $`53/12288`$ |
| $4$ | $`1/64`$ | $`1/1024`$ |
| $32$ | $`1/512`$ | $`2^{-41}`$ |

The first three rows agree between the in-memory replay and the separate count. The last row is from the count. For example, both copy tests in the original panel compete for the last slot of the first link, so their joint positive moment is zero. The second-link half-row sums a full copy of the next layer and costs one half conditional on its activity in the low moments. For the terminal columns the count separates choices using row two from choices avoiding that row, enforcing distinctness and charging each shared activity once.

The bare three-coordinate masks for $`n\ge3`$ explain the difference. In the terminal link $`H=n+\delta`$. Summing the possible edges gives $`\mu(Xr)=(H-1)/(2n)`$ and $`\mu(\ell r)=(n-1)/(2n)`$. Since $`X\ell=\ell`$ on the original support, $`\mu(X(1-\ell)r)=\delta/(2n)`$. Also $`\mu(X(1-\ell)(1-r))=1/(2n)`$. Lifting divides each by eight. At $`n=32`$ the second exceeds $`2^{-n}`$, as permitted for a generic cube. It is not a counterexample. The proof of (I) uses **unequal** descent indicators and the corresponding residual, so the invalid finite witness does not change the mathematical verdict.

## Independent verification and limits

All numerical checks use exact arithmetic. Small cases below the stated threshold test the mechanism.

* [boundary.py](boundary.py) tests the link multipliers, repeated port counts and (III) by inclusion-exclusion. At $`n=32`$ it checks 3,072 layer and copy examples and all 528 size pairs $`(s,d)`$ with $`d\ge1`$, $`s+d\le n`$. Of the latter, 256 have negative factors. The extra full-rank residual is $`2^{-37}`$ relative to the required edge event.
* [panel.py](panel.py) enumerates projected exact partial matchings on the last two links. For $a$ active rows and $b$ active columns, inversion gives an atom of size $s$ the sum over $`0\le j\le\min(a,b,n+1)-s`$ of $`(-1)^j\binom{a-s}{j}\binom{b-s}{j}j!/(H)_{\underline{s+j}}`$. The test collects these atoms by occupied columns and observed cuts. The initial position in each activity list is distinguished and the other activities can be grouped by count because the observed suffixes treat all other positions within a copy alike. It compares the original and sign-completed projections for all 19,683 masks at each of $`n=2,3,4`$. Of 10,287 masks containing a tested violation at side four, 9,485 change from zero to nonzero. All meet the priced bound. These are different coordinates and a different maximum from the eight-coordinate replay.
* [optional.py](optional.py) compares missing-row atoms with alternating sums over perfect matchings through five columns. At side four it tests 177,147 masks on right activities, the whole first row and first column. Of these 1,008 exceed one in raw magnitude. The largest lifted value on the first mismatch is $`1/64`$. It also checks all 561 counts of positive and negative retention tests at side 32.
* [pyramid.py](pyramid.py) groups the masks in (IV) by the outside choices and tests the full family obtained by reopening first hits. At side four it checks all 78,732 source refinements. In 808 cases the unsigned count would fail. It checks the disjoint prefixes on every path through side twelve and 91 selected paths at side 32.
* [mixed.py](mixed.py) builds all $`2^{18}`$ lifted assignments on a projection of three count, four optional and two interval coordinates at side two. Swaps and simultaneous flips within each parity pair reduce all $`9^9`$ masks to $`4^9`$ orbits. The direct transform agrees with the factored answer throughout, including 126,359 mixed orbits with partial pairs and 60 nonzero orbits hitting a violation in each block.

Lean 4.19.0 checked the following 19 declarations with only `propext`, `Classical.choice` and `Quot.sound` in the axiom reports.

| File | Coverage |
|---|---|
| [Discrepancy.lean](Discrepancy.lean) | Six declarations on falling products, the scalar induction for (III) and its bound for nonempty sets. |
| [Cells.lean](Cells.lean) | Four declarations on aggregating cell charges, the low sign bound, the absolute sign average and the two width ranges. |
| [Fibers.lean](Fibers.lean) | Four declarations on free-edge cancellation, compulsory marks, the last-hit reduction under the stated path conditions and the outer count. |
| [Mass.lean](Mass.lean) | Five declarations on signed evaluation of a fixed list, the product of three laws, parity scaling and the unrestricted mass conclusion from the three local estimates. |

The construction and support of the signed laws, the activity recurrence and port branching, the identification of characters and parity fibers, and the actual interval path properties remain hand proofs. The finite correction concerns a literal sign and the measured peaks. No numerical estimate is used as a premise of the universal proof.

## Comparison and decision

[Potechin and Zhang, ICALP 2024, Definitions 5–9 and Proposition 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=6) give the total coefficient accounting and dual criterion. The argument above supplies its all-refinement estimate for this particular conjunction. [Göös et al., version 3, §2.5 question 3](https://arxiv.org/pdf/2205.02168v3#page=10) ask about unary and integer Nullstellensatz on CNFs. The confirmed lower bound applies also to repeated signed units, while a comparison with binary proof length requires separate upper evidence. [Braulov, Filmus and Smal, version 1, Theorems 3.4 and 4.1](https://arxiv.org/pdf/2612.37676v1#page=12) distinguish signed and weighted hitting and attribute the qualitative strictness to Cavalar and coauthors by personal communication. That attribution does not specify these real coefficient estimates on this formula.

The shared semantic search returned related earlier support and coefficient checks, with stale vectors on some shards. The academic graph used S2AG CS dated 2026-11-10 with CS citing pairs since 2020, Crossref to arXiv dated 2026-07 and arXiv metadata through 2026-12-25. I checked the preprint and DOI records of the first two papers and the recent preprint, and inspected the primary texts. The Göös identifiers gave 42 citing and 67 referenced S2AG records. The Potechin–Zhang preprint gave one and 27 respectively. The ICALP DOI and the recent preprint had no resolved S2AG corpus IDs. Citation coverage is incomplete and priority remains open.

For the simulation obligation the mass conclusion survives arbitrary real support. The next verification target is the port branching proof with duplicated activities. Reopen if a full observation cell evades its charge, if a raw violation can escape a complete parity pattern, or if the formula changes.

## Replay from the repository root

```sh
set -eo pipefail
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-fourteen
for script in boundary panel optional pyramid mixed sign
do
  python3 -B "$d/$script.py"
done
node graph/github_math.cjs "$d/review.md"
root="$PWD"
work="$root/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for name in Discrepancy Cells Fibers Mass
do
  lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$name.lean"
done
```
