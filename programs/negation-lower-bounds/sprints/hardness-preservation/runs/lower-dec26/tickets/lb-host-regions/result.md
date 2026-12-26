# Local information and mixed clauses on the K3 seed strip

**HOST · family · candidate lower bounds.** If **all alternatives in each clause share one region**, a polynomial cover is impossible, even with arbitrary computation on that region. If **each alternative separately** uses one region, different alternatives can use different regions. This second problem remains open in full. The bounds below address dense mixtures even at full joint rank. They do not raise the unrestricted K3 negation budget.

The strongest unconditional requirement on general mixing here is [linear information across regions](rows.md). The [direct signed tests](heads.md) rule out several whole classes even when the available measurements recover the entire input.

## The common target

Take the [Kardeş seed at parameter one and the fixed model](reserve.md#target-and-model). Write $`L=\log_2 n`$, $`\ell=\log_2 L`$, $m$ for the least prime at least $`L^2\ell^3`$, $`\lambda=\log_2 m`$ and $`\nu=\log_2\lambda`$. A witness is the image of $`1,\ldots,k`$ under a polynomial of degree below $c$ over the field of order $m$, with at least $`\lceil k/2\rceil`$ distinct values. Here $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\lambda)`$ and $`m^c\le 2^{k/2}`$. The seed tests containment of a witness.

At **each** integer weight $`m/32\le p\le m/16`$ for all sufficiently large lengths, use [both original promises including the anchors](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md). Accept every true word with a pivotal deletion. Reject every false word missing at most $`\lceil2k/\log_2\ell\rceil+\lfloor L/\ell^6\rfloor`$ positions of a witness. All other answers are free.

An OR of CNFs uses a fixed partition **per term**, with $`O(\ell^5)`$ regions of size at most $`\lfloor L\rfloor\lfloor L/\ell^2\rfloor`$. The [actual source](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data) charges the partitions, modular coefficients, membership sets, signed occurrences and wiring under one $`n^A`$ description bound across weights and lengths. We study its single-region atoms, including arbitrary tests of subset counts. We grant free internal functions in the lower bounds. No values are supplied from outside.

## What every accepting term has to reveal

By [the row bound](rows.md), even granting an arbitrary decision function on regional summaries, some pivotal winner forces **every accepting term** to have at least $`\Omega(m)`$ bits in the sum of the logarithms of its regional alphabet sizes. This holds even with $`\lfloor m/512\rfloor`$ bits set aside for free per term, and even with rejection required only for losers missing one witness position. An unknown pivot must be fixed by any local label that determines the term at the actual exterior. Exposing a random ordering of the free positions bounds the number of fixed bits of a typical label. Charging for the selected witness only within one group lets interpolation exclude simultaneous blocking of all its pivots.

For linear forms modulo $m$ each basis row supported on a bounded number of regions requires only a bounded number of partial sums. Hence some accepting term needs field rank $`\Omega(m/\lambda)`$ **after its best column deletion** of the indicated size. Include literal rows used in mixed clauses. This improves the [previous rank test](https://github.com/amcnamara/research-complexity/blob/ed790be5712837c50c90802aaa80c1225ea699c3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/vectors.md#price-and-promises) in the local case. [Detecting matrices match this order](rows.md#what-the-information-test-can-decide) under free postprocessing. The result does not give that rank bound on the nonliteral part alone when raw literals supply all the bits.

Here is a consequence for unrestricted Boolean atoms. Take the disjoint cuts $U$ in [the communication bound](rows.md#consequences-on-the-actual-slice) with no set-aside bits. There are $`\Omega(k/c)`$ of them, each of size $`d=\Theta(m/\lambda)`$. The inside can report one bit for all wholly inside clauses and one truth value for the inside disjunction of each crossing clause. This determines the term given the exterior. Even counting identical inside disjunctions just once, **each cut needs $`\Omega(d)`$ of them**, or $`\Omega(m)`$ incidences in total. In particular one common region per clause cannot suffice.

Both truth values must occur at the winner on $`\Omega(d/L)`$ crossing clauses each. Indeed, use the protocol sending the less frequent value, its count and the corresponding indices, plus the bit for wholly inside clauses. If that count is $j$, the cost is $`O_A((1+j)L)`$, whereas [the bound on the actual transcript](rows.md#consequences-on-the-actual-slice) is linear in $d$. Conversely the exterior needs $`\Omega(k/L)`$ crossing clauses on which **no** exterior alternative is true. Otherwise sending those indices and receiving one bit of confirmation would violate the same bound at $`a=\lfloor 2^{-33}c\lambda\rfloor`$ bits of exterior help. The protocols are fixed before drawing the winner. We do not assume that a gate is recomputed once per cut.

## A region and additional positions in the same clause

**[Signed bound](rate.md) and [one-negative improvement](heads.md).** For each fixed $`A\ge1`$ there are constants $`\epsilon_A,\tau_A\gt0`$ such that no such cover exists when every clause is any of the following, freely mixed within a term.

* Any Boolean function of a whole region and up to $`\epsilon_A k/L`$ further bits. Choose these bits separately for every clause, with no restriction on the union.
* A regional predicate in disjunction with any number of positive literals anywhere.
* A disjunction of signed input literals of arbitrary width.
* A regional predicate in disjunction with at most $`\tau_A(k/L)\nu`$ outside literals when at most one of those literals is negative.

Here $`k/L=\Theta(\lambda^{3/2})`$. The proof can even group regions, with cap $`\lfloor mc_0/(4096k)\rfloor`$ for $`c_0=\Theta_A(L)`$ as specified in [the larger group calculation](extension.md#larger-signed-tests-without-the-separate-parity-and-vector-systems). If the second kind also uses negative outside positions, at one winner **every accepting term** must have $`\Omega(k/c_0)`$ groups each using more than that cap of distinct such positions across its assigned long clauses.

**Where the rate enters.** First choose a pool $P$ independently of the unconditioned image $S$. Take $`K\subseteq S\setminus P`$ minimal making $`P\cup K`$ true. Every true subset of $`P\cup K`$ must contain $K$. With [suitable padding and a thinned reserve](raw.md#a-small-live-reserve-inside-the-larger-pool), obtain a weight $p$ winner with more than $`k/16`$ pivots in $K$. Inside one group replace its pivots by equally many points from their union with the reserve there. Every changed word in this family is a required loser. Rejection forces a unique passing choice when the actual exterior is held fixed.

For [each group](outside.md) fix its actual inside word and simplify the clauses it activates outside. A short accepting path protects these clauses against changes in other groups. Summing path lengths leaves many groups with few queries coming in. To change one of them, its **own** new inside word can activate completely different clauses. Guess a small part of the exterior pivots and initially omit the rest. With positive outside literals, restoring ones is safe. With negative literals a wrong inside word may pass provisionally.

[The extension argument](extension.md) branches on sets of further pivots contained in a change that would falsify the provisional answer. It pays for a guessed set $D$ by the joint inclusion bound $`\Pr[D\subseteq S]\le(k/m)^{|D|}`$ within the interpolation budget. [The improved estimate](rate.md#test-every-completion-of-the-exterior-image-at-once) leaves the exterior image live together with one fresh random mask. If **any** passing completion lacks a cheap cover of its bad changes, a decision tree must usually hit many of them. Switching bounds the depth for all completions together. This removes a sum over partial guesses. At a reserve density of a sufficiently large constant times $`k/m`$, the resulting probability bound pays for all terms before conditioning on the winner.

**Limit of this estimate.** At $`\lceil k/L\rceil`$ further positions a [polynomial menu of actual parity and negative tests](rate.md#a-limit-on-the-uniform-cover-estimate) has, on every word in the strip, a passing term with too many mandatory singleton changes. This persists after deleting up to $k$ exterior ones and withholding up to $k$ more positions. In the one-negative case the negative positions of failed clauses identify a noninterfering set of additions, yielding the extra factor $`\nu`$ in width. A [separate control using constant-weight colors](heads.md#a-limit-using-only-one-negative-literal) reaches that new order for the same proof step. Both examples charge all signed occurrences and local tables. Both accept losers too. They limit the uniform estimate and give no upper bound for separation.

## A loser that matches all short observations of one color

Here is a consequence for two whole regions that uses the freedom to pick a different observation at **each failure**. Color the pivotal winners arbitrarily with at most $`n^A`$ colors. Give each color a prescribed partition. For sufficiently small fixed $`\epsilon,\tau\gt0`$ depending on $A$ define

```math
 w=\lfloor\epsilon k/L\rfloor,\qquad
 v=\lfloor\tau(k/L)\nu\rfloor,\qquad
 r=\lfloor L/\lambda\rfloor .
```

Some required loser $Y$ and **one** color have the following property. Each observation of $Y$ below agrees with a winner of that color. The winner may depend on the observation.

* Any $r$ bits.
* Any whole region together with any $w$ outside bits.
* Any whole region together with up to $v$ outside bits containing at most one observed one.

**Proof.** Build a term for each color. For region $H$ and each allowed outside partial assignment $`\sigma`$, form a predicate on $H$ that accepts precisely the restrictions of winners of this color matching $`\sigma`$. Require that predicate or a literal disagreeing with $`\sigma`$ somewhere. The last observation gives at most one negative outside literal. For the first observation forbid each unrealized pattern by a signed clause. This builds exactly the required agreement test on the slice. All winners pass their own term. The number of patterns of length at most $r$ is at most $`(r+1)(2m)^r=n^{1+o(1)}`$, and $`w,v=o(r)`$. Regions and occurrences cost only another $`n^{o(1)}`$ factor per pattern. Use [the signed bound with one negative allowed](heads.md) at exponent $`A+3`$ to choose $`\epsilon,\tau`$. That lower bound grants free regional functions, so these projections need no small-table assumption. It forces acceptance of a required loser.

Now color each winner by one accepting term of a proposed correct cover. At the resulting $Y$, this term must fail. For **every** clause it fails, a certificate of failure means fixing some bits to their values in $Y$ so that the clause fails on every completion on the slice. No such certificate fits any listed observation. In particular, if the clause is a disjunction of predicates on two different regions, **both** predicates at $Y$ individually need more than $w$ bits to force falsity, and more than $v$ if using at most one observed one. Indeed, fix the entire other region as well. The two individual certificate sizes must also sum to more than $r$ by the first observation.

For a predicate accepting certain counts on $s$ positions, let $`[a,b]`$ be the maximal interval of rejected integers containing the observed count. On the regional cube its minimum failure certificate has size $`a+s-b`$. Fixing $i$ ones and $j$ zeros allows exactly the counts from $i$ through $`s-j`$, so one needs $`i\ge a`$ and $`j\ge s-b`$, and equality is possible. Thus for **each side** of such a failed pair, $`a+s-b\gt w`$ and, if $`a\le1`$, even $`a+s-b\gt v`$. The two sizes sum to more than $r$. These tests apply to the same loser and term. Narrow rejected intervals such as isolated forbidden counts on large supports can pass them.

[Projection.lean](Projection.lean) verifies that a color implies its tests, excludes any failure certificate from a matched observation, and proves the interval criterion given the range of completions. [The finite check](projection.py) compares the clauses with 498,792 observations across six classes on a toy slice, including cases where different observations need different members. It also checks 98,305 rejected counts over every acceptance set on at most 12 positions.

## What a choice of true alternatives costs

Fix a term $F$ rejecting **every** required loser and accepting at least $`n^{-A}`$ of [the planted winner law](raw.md#a-small-live-reserve-inside-the-larger-pool). Condition that law on acceptance. In clause $`r_i\lor p_i`$ let $`a_i,b_i`$ be the conditional failure probabilities of the signed disjunction and regional predicate, respectively. The region may vary by clause.

[The list argument](choices.md) needs a bound for **any preselected conjunctions of raw subcollections**, including ones never produced by taking the failed regional predicates of an actual winner. We prove this extension. For $`M=\lfloor2^{2^{-19}c\nu}\rfloor`$, any list of $M$ such conjunctions, each paired with the regional requirements for raw sides it does not imply, covers conditional mass at most $`2^{-\omega(L)}`$. The supervisor's sampling argument for SYNTH's entropy test now gives

```math
 \sum_{i:\,a_i+b_i\gt 0}(a_i+b_i)H_2\!\left(\frac{a_i}{a_i+b_i}\right)
 \ge \log_2 M+\omega(L).
```

Choose raw independently with probability $`b_i/(a_i+b_i)`$ when the denominator is positive and choose either way when it vanishes. The left side is the expected negative binary logarithm of the success probability given the word. In unrestricted mixed clauses, if a choice must name one true **region** per clause, with literals assigned to their own regions, [even randomized and correlated successful choices](choices.md#choosing-one-supplying-region-in-unrestricted-mixed-clauses) carry $`\Omega(k)`$ bits of mutual information with the word. Neither cost counts gates.

[The SYNTH comparisons](choices.md#which-synth-comparisons-change-the-test) have different uses. One outside negative literal already prevents a density argument for short lists. The [smaller support estimate](https://github.com/amcnamara/research-complexity/blob/74873d5a7b15dcb20901dec243b282630bf307ff/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/matrix.md#scope-theorem) locates the list threshold in support size, even with near stability under single exchanges. The [clause count estimate](https://github.com/amcnamara/research-complexity/blob/3fe802c1cb84767b93fdce20e251e1e45b71e2fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/count.md#threshold-for-a-common-regional-side) puts the critical order at $`(c\nu)^2/L`$ for outside literals and a common largest region. Overlap changes this estimate. These clarify where a short list suffices. We retain the direct loser tests, which already handle the disjoint common-region case at any polynomial clause count.

**After the SYNTH handback.** [The compatibility criterion and (27)–(28)](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/compatibility.md) give another reading of these bounds. For two alternatives per clause, join two accepting inputs if one forces a side and the other forces the opposite side of the same clause. Every independent set admits one successful choice throughout it. In each clause there is at most one forced side among its members. Conversely the success set of any fixed choice is independent. Thus in the vertex-packing formula for graph entropy one can minimize the expected negative log success probability over distributions on choices. Enlarging each independent set to the success set of its choice cannot increase the cost.

[The shifted tail estimate](choices.md#sampling-and-the-two-sided-entropy-sum) holds uniformly in this optimization, giving graph entropy at least $`\log_2 M+\omega(L)`$ for the raw and regional split. If instead **both sides individually** are regional predicates, the bound from (4) there gives at least $`(1-o(1))c\lambda/8=\Omega(k)`$ bits. There is no requirement that the same pair of regions occur in different clauses. With three or more alternatives pairwise compatibility can miss a conflict, since true sets $`\{1,2\},\{2,3\},\{1,3\}`$ intersect pairwise without sharing an element.

## Other necessary conditions on unrestricted mixing

Each test below gives a winner common to all accepting terms. Different tests can use different winners.

* In every region ordering, [the accepting rectangle cover number](reserve.md#what-a-mixed-clause-has-to-do) exceeds $`2^{c\lambda/16}`$ across each of $`\Omega(k/c)`$ disjoint intervals cut from the rest.
* Choose a true supplying region per clause and join it to every other region in that clause. [The resulting graph](probes.md#consequences-for-the-region-graph) has $`\Omega(m)`$ positions in regions of degree $`\Omega(\lambda)`$ for every choice.
* For each union containing between $`\lfloor c/2\rfloor`$ and $c$ selected pivots, [fix a family of losing replacements](flags.md). Over any field, every polynomial in the clause violation bits of degree at most $`\lfloor c\lambda/(128AL)\rfloor`$ and nonzero at zero stays nonzero on at least $`\lfloor2^{c\lambda/16}\rfloor`$ of these losers. This forces $`\Omega(k/L)`$ distinct positive failure counts.

## Further excluded classes

* [Decomposable AND and OR circuits](tree.md) of arbitrary depth, with leaves of up to the prescribed region size and disjoint child scopes at AND gates, require more than $`2^{c\nu/2}`$ gates plus wires. No common partition is needed.
* [The parity estimate](blocks.md) allows [arbitrary functions of global parities](parity.md) with up to $`\lfloor\sqrt{\nu}/8\rfloor`$ parities per constraint alongside local predicates. [The prime field estimate](prime.md) adds [clauses of exact vector equations](exact.md) with up to $`\lfloor\sqrt{\nu}/16\rfloor`$ alternatives on distinct regions within a clause. With [a different counting argument](pack.md), up to $`\lfloor\nu^{1/18}\rfloor`$ [exact alternatives](lists.md) can even repeat regions with unrelated matrices modulo $m$. This last version permits separate signed CNFs too, and [a region with additional signed tests](extension.md) on $`o(\lambda/\nu^2)`$ further bits per additional constraint.
* [Polynomial approximation on symbols](sandwich.md) allows [arbitrary residue sets and signed literals](swap.md) at up to $`\lfloor L/\lambda^{12}\rfloor`$ symbols per constraint under the stated measurement count and separation of phases on disjoint pairs for every short nonzero frequency combination. General subset counts need not satisfy that hypothesis.

## Decision and limits

[The regional parity control](https://github.com/amcnamara/research-complexity/blob/81bfefb71cae060b8249c8c870de9579cd5cc3d1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-slices/result.md#a-control-on-extending-the-restriction-estimate) rules out assuming low degree on the live positions. [The third partition](https://github.com/amcnamara/research-complexity/blob/3f00a7db6435793da7314d962ae85920e2b718ec/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/third-partition.md) obstructs repeated short changes requiring fresh positions. Our direct tests use rejection and can make one long replacement. They need neither repeated moves nor preservation of all measured counts.

The next unresolved test is a clause with **two arbitrary predicates on different whole regions**, even just two subset counts with arbitrary allowed sets. Allow unrestricted incidence, rank and repeated use within the description budget. Exact equalities and a small number of further positions do not exhaust this case. Free postprocessing would lose the CNF restriction. We have no general cover or impossibility proof for that case, no unrestricted boundary score or rank construction, and no ordinary circuit size lower bound for the seed.

## Sources and checks

We use [Kardeş, v1 §3](https://arxiv.org/pdf/2612.00464v1#page=6), [CKR, v2 Lemma 2.5 and Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=7), the [biased switching argument](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md) and [the fragment bounds and comparison to TABLE](rate.md#repeating-a-fragment-step), including Park and Pham and Park and Vondrák. The individual notes give the other source comparisons. The local semantic and citation searches included references and citations where available. Coverage was partial for S2AG CS v2 through 2026-11-10, arXiv metadata through 2026-12-25 and Crossref to arXiv through 2026-07. Some vectors were stale, older and DOI records incomplete, and the Kardeş corpus ID unresolved. No priority claim or independent verdict.

The 18 Python scripts exercise finite examples. The 16 Lean files give 50 axiom reports at trust zero on Lean 4.19.0, using at most `propext`, `Classical.choice` and `Quot.sound`. These check selected lemmas. The probability bounds, asymptotics and combination into the stated lower bounds remain hand proofs.

From the repository root run

```sh
set -e
p=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions
node graph/github_math.cjs "$p"/*.md
for f in "$p"/*.py
do python3 -B "$f"
done
(cd lean
 for f in "../$p"/*.lean
 do ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$f"
 done)
```
