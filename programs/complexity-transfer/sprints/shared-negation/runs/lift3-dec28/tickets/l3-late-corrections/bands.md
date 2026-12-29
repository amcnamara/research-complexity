# A correction at every change of range

**GUARD · reuse · candidate.** The [previous bound (10)](../l3-guard-packing/repeat.md#simultaneous-limit-on-the-shifted-orders) at `15ae81d7a75257b01307858aa99af2de594986f4` leaves a term for changing ranges frequently. This term is needed. On the **same two full redesigns** it is possible to change ranges at every step of a certified descent. At full depth one round reduces the order to $`O(P/\ell)`$ positions. The price is polynomial even charging the original physical DAG at every different input where we need it. A separate implementation for the shift makes just one traversal per range.

## Setting and quantifiers

Keep [the brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Fix the labelled ordered split graph, split trees, constants, matching, request order and singleton charge at the first core vertex before the circuit. Let $`P=16v`$ and $`\ell=\log_2 P`$. Accept the entire upward closure $U$ of coherent binary edge-address rows. Reject the entire downward closure $V$ of common two-entry edge-table columns meeting all prescribed parities. Require deterministic zero error. Count binary AND, OR and unary NOT gates once each, including input complements. Inputs, constants, wires, fan-out and depth are free. All choices are nonuniform.

Take a full separator and an increasing label $`T\in[0,Q-1]`$, $`Q=2^h=o(P)`$, on physical inputs. Increasing means weakly increasing on comparable words. An odd cut at $b$ is a positive circuit computing on required inputs

```math
 J_b=[T\gt b]\lor([T=b]\land [x\in U]).
```

Charge $A$ for one such circuit. An actual NOT-input transcript in a fixed topological order gives such cuts for the total physical size, by [the fixed comparison](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md). Set each complement to the opposite of the corresponding bit of $b$. From the resulting output sweep backwards, taking OR with the modified producer for guessed zero and AND for guessed one. The first mismatch decides. The producer graph costs once. The transcript is increasing by looking at the first differing producer. We will also use the cuts of a virtual order when its physical realization would exceed the stated cap.

After seeing the separator take **one** product of $`m=\Theta(P/\ell)`$ disjoint logical blocks. We use the following properties.

* Each has positive top. Every monotone decision of any one block costs more than $M$. All positive completions go to $U$. All completions with one specified failure and others positive go to $V$.
* Each block has a monotone predicate $`f_i`$ with a signed circuit of size $`O(\ell^3)`$ on at most $`H\ell`$ distinct physical ports. On the placed inputs all predicates pass at success and at least one fails at failure. There need be no such guarantee off the placement.
* The basic placement is by constants and uncomplemented wires. We also price a variant with monotone preprocessing and a common positive guard $G$ at total cost $L$. It suffices that all successes pass $G$ and both placement guarantees hold when $`G=1`$. Evaluate labels on the actual preprocessed input. In the basic case take $`G=1,L=0`$.

### Two residual placements

Use the [direct tasks](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. Under the [three Lift2 lower premises](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) of induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree we can take $`M=4P^\alpha`$ for **any fixed** $`\alpha\ge 11`$. Use pieces with $`\lceil K\ell\rceil`$ owners for a sufficiently large fixed $K$ depending on $`\alpha`$, allowing a constant loss in expansion and retained size. Choose $K$ to make the middle boundary exceed $`768\lceil\log_2(4M+2)\rceil`$. Each piece has $`O(\ell)`$ independent permission ports with constants depending on $K$. This determines $H$ before the width choice below.

Take $`f_i`$ to be feasibility of that piece's binary cell-sum equations and one odd unit equation using supported coefficients. Permission zero forces the coefficient to zero. This predicate is monotone by relaxation. There are $`O(\ell)`$ rows and columns, since the alphabet and degree are fixed. Use binary elimination with a first available pivot, its broadcast and updates costing quadratic size per column as in [the local circuit count](../l3-projected-budget/budget.md#physical-circuit-cost) at `812d6c58bf954295bbc902deddfc45780f44b82a`. The upper construction below only uses the signed size.

1. [The core placement](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) at `570dc500ef509dfb9874f879449eeaba8e9ff428` gives the wire case inside the residual condition $Z$ throughout one chosen linear-width interior band. Use a sufficiently small constant in $m$ so the pieces fit. The path supplies a unit to every selected piece. Every permission is an individual nonzero port. All completions work in the same placement. In particular we can decide the **whole** placed cube, including multiple failures.
2. [The pruned placement](../../reports/2026-12-29-004629-pruning.md#one-extra-test-keeps-the-weight-in-range) at `a9e01311c2e7f2aadceb44e8ae19500b9fde751d` for a catalogue of volume at most $`P^\gamma`$ gives the second case. Use $`\alpha\ge\max(11,3\gamma+1)`$. The positive preprocessing is pruning after the wire substitution. Take the AND of all prescribed exterior ones as $G$, for $`L\le 4P^{3\gamma}+P`$ including pruning. The report places guarded words in the fixed-point residual band and proves $`G=1`$ on every success. Apply each $`f_i`$ directly to the **surviving** permission ports. A surviving coherent row still forces the units from the carrier and supplies valid coefficients for each block, since it is a row of the raw word. On failure deletion cannot restore feasibility in the failed piece. Thus the same predicates work. Only the first case is needed for a wire product.

These applications use the cited installation arguments as candidate premises. None requires that a failed pruning preserve the exterior. Charge $G$ once, AND it into all nonconstant flags and into each final comparison. A rejected exterior is then harmless even if its label is high.

## The local rule

Choose $`0\lt\delta\lt H/2`$ so small that $`\delta\log_2(eH/\delta)\lt1/2`$, and put $`d=\lfloor\delta\ell\rfloor`$. Use a range of labels $`[a,b]`$. Suppose that on every placed positive $x$ in the range, for any $d$ distinct **absent** ports $S$ of a single piece,

```math
 T(x\lor S)\ge b . \qquad (1)
```

Here $`x\lor S`$ sets those ports to one. A piece with fewer available absent ports imposes no condition. There is no requirement on rank changes between negatives.

For a piece convert its signed circuit to a positive circuit on both literal polarities, by computing both gate polarities with De Morgan's laws. At a set $S$ of size below $d$, use this circuit on $`x\lor S`$. Input literals for fixed ports are constants, and other positive literals are actual ports. Replace every remaining negative literal $`\neg x_i`$ by the answer at $`S\cup\{i\}`$. At size $d$ use $`J_b(x\lor S)`$. Build once per subset in decreasing order of size. Take the AND of the empty-set answers over pieces, guarded by $G$, to give $F$.

* On a placed positive in range, induct downwards only at sets of originally absent ports. Every extension remains in $U$ and the piece predicate stays true. At size $d$ the cut accepts by (1), including equality. An absent port's negative literal is correctly supplied one by induction. A present port's negative literal can only be overestimated. Positivity of the simulation gives one.
* On a guarded failure in range, fix a failing piece. Induct only at sets of originally **present** ports of this piece. Its input has not changed. The cut rejects at size $d$ since $`T(x)\le b`$ and $`x\in V`$. A present port's negative literal is correctly supplied zero. Other signs can only be underestimated. The failing simulation returns zero.

Thus one $F$ works for **all pairs of cells** in the range. Off the placement no local recognition is needed, but a terminal call at a positive extension can leave the pruned fixed-point promise. It uses the full host separator. A decision promised only on the original projected words would not justify that call.

This is the dual of the substitution in [Kardeş v1, Lemma 5.1, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10), which clears bits and shortens weight intervals. [Lift2's shared restrictions](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/bands.md) at the brief pin already cache by subset. Here fixing ones makes the **positive** trajectory move, and the last test is a signed transcript comparison on a different physical input. Substituting a strict rank increase past $b$ for the odd cut would lose the clipped endpoint.

## Placing the ranges

In [the two implementations](../l3-guard-packing/cost.md#size-of-the-redesign) let the old source have $k$ NOTs, $`N=2^k=o(P)`$ and size $`s\le P^8`$. Use the actual labels of the given redesigns or analyze their virtual orders separately. In both, $`Q\le2N`$.

* For [CERT](../l3-cert/shift.md) at `038ef2040fb81a9752f2a1f5005bf0b9f6d09a6c`, $`T=p+\lfloor |x|/w\rfloor`$ with original word $p$, $`w=\lfloor P/(N+1)\rfloor+1`$ and $`Q=2N`$. A gain of $d$ ports increases $T$ by at least $`\lfloor d/w\rfloor`$. Eventually $`Qw\le 4P`$.
* For [SPREAD](../l3-spread/grid.md) at `f7c8aa470d11cd1dd699d990f23a11284ce563eb` with grid parameter $N$, on comparable positives the grid level gain is at least the increase in $`\lfloor N|x|/P\rfloor`$. The larger positive is either at the clipped last label or both are regular. So either $`T(x\lor S)=Q-1`$ or the gain is at least $`\lfloor Nd/P\rfloor`$. Only the positive-to-positive charge of the grid is used for this step.

For either choice (1) therefore holds whenever $`b-a\le\lfloor dQ/(4P)\rfloor`$. Fix any depth $`j\le h`$ with $`n=2^j=\omega(P/\ell)`$. Use $`B=Q/n`$ and

```math
 c=\left\lfloor\frac{dn}{4P}\right\rfloor,\qquad
 r=\lceil n/c\rceil .
```

Here $`c\to\infty`$. Group consecutive $j$-bit cells of length $B$ into ranges of $c$ cells each, with a possibly shorter last range. The same proof allows arbitrary unequal ranges up to $`cB`$ positions, and arbitrary subdivisions. Use $F$ for each flag except the constant one on the last cell. By [the offset operation (6)](../l3-guard-packing/repeat.md#the-allowed-operation), the new length in the specified grouping is $`S=rB`$. Hence

```math
 r=\Theta(P/\ell),\qquad
 \frac{(m+1)Q}{S}=\Theta((m+1)c)=\Theta(n). \qquad (2)
```

At full depth $`B=1`$ the corrected order is exactly the range number. For **any** such range an odd cut of its number is given on guarded inputs by

```math
 J_a\land(J_b\lor F). \qquad (3)
```

Below the range the first factor fails. Above the range both cuts pass. Inside, $F$ supplies the sign and both endpoints respect ties. This also suffices for the weaker comparison obligations at every offset in a wider replacement. On a slice with unprocessed blocks at top and earlier blocks fixed positive, use the comparison of the current top's range. Every one-block failure has at most that range, so is rejected. If the budget fits, block hardness gives a missed positive **in a strictly earlier range**. Save it. All $m$ steps on this same product change range. Thus $`m+1\le r`$. Adding any affordable extra positive hits rejecting every failure preserves the strict changes. No repeated round is necessary. At full depth (2) reaches order $Q$, the maximum scale allowed by $`m+1\le S`$.

This is a growing gain over $`P/\ell`$ **conditional on already being in the deep regime**. The factor $c$ depends on $n$. Substitution in $`Q\ge(m+1)Q/S`$ supplies no independent lower bound that would force this regime.

## Physical prices

By the [single tag traversal](../l3-guard-packing/repeat.md#paying-once-for-all-requested-targets), the original source gives either order's odd cuts at

```math
 A=s+P(P+1)+2(N-1)+4k+8N .
```

Indeed the monotone tag table at each fixed old tag just tests one weight threshold. The input of a terminal call is the port vector with $S$ set, wired without charge. We buy an entire traversal for every different such query. Let $D$ bound the positive size per nonterminal signed simulation after supplying its literal rails. With $`t=\lceil H\ell\rceil`$ the number of subsets used per piece is bounded by

```math
 E=\sum_{i=0}^d\binom{t}{i}\le(et/d)^d\le P^{1/2}
```

eventually, by bounding the binomial expansion at $`d/t`$ and the strict choice of $`\delta`$. The price for **all** range flags and (3) simultaneously is at most

```math
 L+r\left(mE(D+A)+m+2A+3\right). \qquad (4)
```

The term $m$ includes the guard on $F$ and the last three gates include the final guard. The same test feeds all required flags in its range. There is no extra factor counting pairs or input assignments. For $`D=O(\ell^3)`$ this is $`L+O(P^{21/2})`$, below $M$ eventually. Thus even buying all outputs before the choice of a slice is permissible at this block scale. This sufficient price need not fit $`P^8`$ per flag.

### A cheaper flag for the shift

For the shift alone one can obtain the **flag and the needed comparison on the same wire**. On the physical input to the old source let $`f=\bigwedge_i f_i`$, $`v'=|x|`$. First make all unary thresholds of

```math
 Z'=v'+df .
```

This costs $`O(P^3)`$ for all intervals together by [the regional unary construction](../l3-projected-budget/budget.md#physical-circuit-cost). For each piece compute all thresholds of local weight plus $`df_i`$ with cleared-subset recursion at cost $`O(E(t+d+1)(t+1)^3)`$. Append the exterior ports by the two-gate threshold recurrence in $`O((P+d)^2)`$ gates. AND the corresponding thresholds over pieces to take the minimum. This argument applies even on overlapping supports. It computes positive threshold wires directly.

For a group ending at $b$, ask for

```math
 G\land [Z'\ge w(b+1-p)] . \qquad (5)
```

This is increasing in the old tag for fixed unary wires. Use one tag traversal with a threshold lookup per tag. It does not read the final old output, so it needs only the union of the binary ancestors of all old NOTs, say $`u_*`$. On a positive with $`T\ge a`$, $`v'\ge w(a-p)`$ and $`w(b+1-a)\le wcB\le d`$. Thus it passes. On a guarded negative with $`T\le b`$, $`Z'=v'\lt w(b+1-p)`$. This proves both flag and comparison demands, including cases where the right side is nonpositive or above the largest possible count.

The joint price is $`L+O(P^3)+r(u_*+O(N+k+1))`$. On the raw wire placement the **individual** flag and comparison fit $`P^8`$ if $`P^8-u_*`$ covers the additive cost. Even for a saturated source, all outputs fit $`4P^9`$ eventually, so block hardness at that scale suffices for the shift. For this last choice set the piece size for that scale before choosing $`\delta`$. A joint upper bound multiplying $`u_*`$ by $r$ is not a lower bound on sharing among outputs.

### Literal cap on the separator

For the full physical redesign apply [the explicit budgets](../l3-guard-packing/cost.md#size-of-the-redesign), using the stated revisions of CERT and SPREAD. With $u$ old binary gates and $`b_*`$ distinct binary gates between NOTs these are $`u+hb_*+O(P^2)`$. If the actual count or a sufficient budget fits at eight, the claim applies at eight. A source of size at most $`P^8/(2(k+2))`$ suffices eventually. A saturated source alone gives $`O(P^8\ell)`$, hence $`P^{8+\epsilon}`$ eventually for any fixed positive $`\epsilon`$. Equations (4) and (5) price monotone **proof tests** on products. They neither build a full cheap separator nor reclaim the physical cost of redesigning one.

## Replay

[Terminal.lean](Terminal.lean) checks induction on the two families of signed demands, the terminal inequalities with a clipped endpoint, and formula (3) on guarded inputs. All three declarations report `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0, trust zero. [bands.py](bands.py) builds binary positive DAGs with identical gates shared and evaluates all 256 permission inputs of a two-piece control with four ports each and one exterior bit. It checks a raw placement and an idempotent thinning preserving successes. The toy predicates are thresholds with a signed Shannon expansion. Old digits are four individual inputs. The cut table is implemented directly for this control. The general traversal, host placements, gate estimates and asymptotic deductions are hand proofs.

Across the four cases there are 327,680 comparisons, 412 positive terminal ties and 1,320 cache hits per case. In each grid test five positives reach the last label. Replacing the terminal there by a strict cut gives eight wrong in-range answers per grid case. The exterior vanishes on 16 inputs of each thinned case. The finite tests do not certify hardness or transfer the conclusion to arbitrary transcripts.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-late-corrections
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Terminal.lean")
python3 -B "$d/bands.py"
node graph/github_math.cjs "$d/bands.md"
```
