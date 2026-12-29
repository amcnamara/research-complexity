# Re-encode an arbitrary separator with spread and at most one extra NOT

**SPREAD · reuse · candidate.** Start after unrestricted optimization, with no assumption on how the circuit splits or shares signals. Keeping just its decision, one can impose the short-prefix obstruction at a cost of **at most one extra NOT** and an explicit binary-gate overhead. In some cases neither budget increases past the allowed bounds. This construction is separate from the [pruning theorem](pruning.md). It uses no lifting premise.

## Statement

Use [the fixed experiment](spread.md#quantifiers-and-bound), including $`P=16v`$, the singleton charge, both closures, deterministic zero error and arbitrary gap answers. Count physical binary AND, OR and unary NOT gates, including complements at inputs, once per gate. Constants, inputs, wires, depth and fan-out are free. Take **any** correct separator $C$, including one minimizing NOTs under a prescribed size cap. Fix one topological NOT order. Write

* $k$ for its NOT count, $`N=2^k`$ and $p$ for its actual NOT-input word as an integer, high bit first,
* $u$ for its binary gate count and $b$ for the number of these gates on a directed path from one NOT to another,
* $`w=|x|`$ for port weight, $`\ell=\log_2 P`$, and $`q(w)=\lfloor H w/P\rfloor`$ for an integer $`1\le H\le N`$.

Choose $`H\ge\delta N`$ for a fixed $`0\lt\delta\le1`$. The [grid parameter](#which-cells-force-an-increase) below gives $`D\le N+H`$. There is a separator with just one output, with $`h=\lceil\log_2 D\rceil\le k+1`$ NOTs, and total size at most

```math
 G(h)=u+hb+P(P+1)+(h+1)(2N+4k)+16N\,2^h+h .
 \qquad (8)
```

It obeys both of the following.

1. **No spare constant signs.** Fixing any nonempty subset of its NOT outputs to any simultaneous constants at all uses breaks a required answer. In particular all NOTs reach the decision. This does not forbid replacing the whole circuit.
2. **Spread.** On every common product with individual monotone hardness above a cap of at least $`P^8`$ covering the new size, every [CONTROL](../../../../CONTROL.md) minimizing sequence and every nonnegative prefix score through depth $`J\le h`$ of positive uniform mean satisfy

```math
 \frac{(m+1)\alpha}{W}\le 2^{J+1}+\frac{4P}{5\delta\ell}.
 \qquad (9)
```

Here $m$ is the number of steps, $W$ is the uniform word mean, and $`\alpha`$ is the average or any lower bound on it. It is enough for each block to be hard above **both** the actual new size and $`P^8`$. With hardness only above the actual new size, replace the right side by $`(2+P^{2/3})2^J+16P/(\delta\ell)`$. The product, order, ties and scores can be chosen after seeing the new circuit. In particular these bounds are $`O_\delta(P/\ell)`$ through every fixed multiple of $`\log_2\ell`$.

## Consequences at the gate cap

At $`k\le\lceil\ell\rceil`$, the overhead in (8) beyond $`u+hb`$ is $`O(P^2)`$. Taking $H=N$ gives the following alternatives.

* If $`G(k+1)\le P^8`$, the new separator fits the same cap with at most one extra NOT. This includes $`u+k\le P^8/(2(k+2))`$ eventually. More generally (8) charges only the between-NOT portion repeatedly.
* For a source with $`k=K_8(P)`$, if $`G(k)\le P^8`$ and $`D\le N`$ for **some** $`H\ge\delta N`$, the result attains $`K_8(P)`$ itself. Indeed fewer than $k$ NOTs would contradict optimality. A sufficient condition for the second test is $`F\le (1-\delta)N`$ for the unweighted grid count below, taking $`H=\lceil\delta N\rceil`$. Thus a proposal that **all** optimal circuits must concentrate must exclude this combination of size slack and room in the ordered observations, in every order of every optimizer.
* Starting with only $`u+k\le P^8`$ gives $`O(P^8\log P)`$ and hence $`P^{8+\epsilon}`$ eventually for every fixed $`\epsilon\gt0`$. This is a changed cap. Starting at $`P^{8-\epsilon}`$ with $`k\le\lceil\ell\rceil`$ instead fits eight. Neither argument assumes stability of the optimum under a change of degree.

In particular, **over the union of fixed polynomial degrees**, existence of separators with an unbounded saving is equivalent to existence with the same asymptotic saving up to one NOT, with properties 1 and 2 above. This preserves the distinction between all sufficiently large orders and a subsequence. For the forward implication use $H=N$ and (8) at any fixed larger degree exceeding two and the old degree. The reverse implication forgets the two properties. This makes a universal concentration claim restricted to hypothetical growing savers at *every* degree as hard, in this precise existence sense, as excluding those savers. It does not decide whether any such circuit exists. At exactly eight the two explicit costs above matter.

## Which cells force an increase?

On the promised inputs collect the attained cells $`z=(p,w)`$, with a set of signs $`A_z\subseteq\{0,1\}`$ for each. Order cells coordinatewise. Distinct cells in this order need not come from comparable host inputs. For a strictly increasing pair $`z\lt z'`$ put

```math
\begin{aligned}
 f(z,z')&=[p\lt p'] [1\in A_z][0\in A_{z'}],\\[0pt]
 e(z,z')&=[1\in A_z][1\in A_{z'}]\big(q(w')-q(w)\big),\\[0pt]
 c(z,z')&=\max\{f(z,z'),e(z,z')\}.
\end{aligned}
```

Let $`L(z)`$ be the maximum sum of $c$ along an increasing chain ending at $z$, allowing zero edges. This is the pointwise least nonnegative level function satisfying $`L(z')\ge L(z)+c(z,z')`$, by summing along chains and by appending an edge. Set

```math
 D=1+\max_{z:\,0\in A_z} L(z).
```

Define $F$ by the same rule with just $f$. On each chain the strict transcript advances pay at most $`N-1`$ falls. Weight advances sum to at most $H$. Thus $`D\le F+H\le N+H`$. Each charged fall also contains a fall in the [earlier sorted sign list](../../reports/2026-12-28-ordered-signs.md) between the positive tag $`2p+1`$ and the negative tag $`2p'`$. These intervals are disjoint along a chain. So $F$ is bounded by that list's one-plus-falls count. Testing comparability in weight can reduce the count.

The grid is selected nonuniformly. It need not be inferred by the circuit. Its size is at most $`N(P+1)`$, though the computation below uses just threshold wires from the grid. Extend $L$ to unattained cells by the maximum over dominated attained cells, defaulting to zero. This agrees at attained cells. For a bit $s$ define the integer

```math
 V(2p+s,w)=\max\left(\{2L(p,w)\}\cup
 \{2L(i,j)+1:1\in A_{(i,j)},\ 2i+1\le2p+s,\ j\le w\}\right).
 \qquad (10)
```

Use attained cells in the second set. This is increasing in the old tag and in weight, and its integer half is $`L(p,w)`$. On a promised input its low bit is exactly $C(x)$. A positive contributes its own odd tag. At a negative, any contributing positive has strictly smaller old transcript, hence forces an increase by $f$. This is why $f$ does not charge a sign change at **equal** transcript. There is at least one positive of level zero, by taking a minimal cell supporting a positive. Every positive-length charge requires a positive at its starting cell.

## Monotone queries from one pass

The old tag is not given in binary as a free input. We show how to compare (10) against a target $T$ using only binary AND and OR after cutting all old NOTs. Targets are fixed integers indexed by parent or leaf flags. Simultaneously setting several flags will test against the **least** active target. With no flags the result is zero.

In old NOT order, let $d_i$ be a producer value in this pass and $a_i$ the wire supplied to all uses of that NOT. Earlier pairs supply both signs of the tentative transcript prefix as long as they are opposite. For each $i$ let $z$ be that prefix followed by zero and then all ones, the largest transcript with this choice at bit $i$. Set

```math
 a_i=[V(2z+1,w)\ge T].
```

Before any equal pair, $`d_i=[p\gt z]`$. Two ones force the desired comparison true, by monotonicity in the tag. Two zeros force it false. Opposite bits give the exact old complement. Start the reverse fold at the comparison with the full tentative tag including the cut output. Use

```math
 (d_i\land a_i)\lor((d_i\lor a_i)\land\text{tail}).
```

Agreement passes the tail. At the first equal pair the answer is forced regardless of subsequent mistakes. With no such pair the final comparison is exact. For **even** targets the output bit is unnecessary since the integer half of (10) is independent of it. With no flags all supplies and the terminal are zero, and the fold gives zero.

To implement the comparisons, generate prefix indicators by splitting each live prefix by its two tentative rails, starting at one. At cut $i$ use the indicators before that split. OR over flags and possible prefixes the conjunction of flag, prefix indicator and the corresponding threshold on $w$. Each threshold exists by monotonicity of (10) in $w$ for a fixed tag, and may be a constant. At the full prefix use the same rule for even targets. For odd targets at each full prefix use the threshold for low bit zero OR the product of the cut output with the threshold for low bit one. Inconsistent rails after a forcing pair need no correctness guarantee. This construction handles several active flags by taking the OR over them before supplying each bit, giving precisely the stated minimum-target behavior through the forcing pair.

## Routing, padding and constant deletion

Let $`Q=2^h`$. Give level $l$ code $l$ for $`l\lt D-1`$, and give **all** levels $`l\ge D-1`$ code $`Q-1`$. The first positive level and the greatest negative level therefore realize all zeros and all ones respectively, including when $`D=1`$ and the word is empty.

Starting with the root active, use binary search over the $Q$ codes. At a split whose right child starts at code $j$, use even target $`2\min(j,D-1)`$. Run one pass with the parent flags. Negate the resulting bit once. Split each parent with the negative sign on the left and the positive sign on the right. Exactly one parent is active in each genuine round. Thus the new actual NOT-input word is the specified code.

At the leaves use one last pass, with no NOT. Leaf $`Q-1`$ uses odd target $`2(D-1)+1`$. Every other leaf $j$ uses $`2\min(j,D-2)+1`$. The latter rule is used only for $`D\ge2`$. A regular leaf tests its own level and returns precisely the required low bit. The top leaf also accepts greater levels, all of which must be positive on the promise.

Now force any nonempty subset of NOT outputs to constants. If the first forced constant is zero, the level-zero positive loses all flags at this split. No later split revives them and the final pass rejects. If the first is one, take a negative of level $`D-1`$. Its true path is right at every split, so at the first alteration a lower sibling is also live. All subsequent even comparisons on this input pass as long as a flag survives, since all targets are at most $`2(D-1)`$. The lower sibling thus has a surviving rightmost descendant, regardless of later forced values. Its terminal target is at most $`2(D-2)+1`$, so this negative is accepted. This explains the unusual unused leaves. Giving them the top terminal target can hide a forced sign. No identity wrappers, second output or independent display of weight are needed.

## Counting physical gates

Compute all weight thresholds once by the unary prefix recurrence for at most $`P(P+1)`$ gates. Prefix indicators in a pass cost $`2(N-1)`$ ANDs, with $`4k`$ fold gates. For each active-flag **position**, whether or not active on a particular input, the supply lookup sums over $`N-1`$ possible prefixes across the cuts. Each term costs at most three gates including the OR aggregation. At the terminal there are $N$ terms per flag of at most five gates each, allowing the two tests for the output bit. Thus the lookup price is at most $`6N`$ per internal flag and $`8N`$ per leaf flag. Summing over $`Q-1`$ internal and $Q$ leaf flags would give $`14NQ`$ before the child ANDs. There are at most $`2(Q-1)`$ child ANDs. Together these costs are at most $`16NQ`$.

The old NOTs are removed. A binary gate with no NOT ancestor is computed once. A binary gate with no NOT descendant can wait until the final pass to evaluate the answer. Only the $b$ other gates can need all $`h+1`$ evaluations, each shared within that pass. Including the $h$ new NOTs gives (8). The prefix labels are internal lookup wires, not separate returned bits. Off-line choices consist only of the target table and weight thresholds hardwired by the described connections.

## Why the words spread even if the source did not

At any step with host top $y$ the [small-loss proof](spread.md#a-small-rank-loss-gives-a-cheap-monotone-separator) works with **one vertex per group**. Deleting a tuple from a list that stays nonempty lowers its affine dimension by at most one. Thus every positive $`x\le y`$ retains at least $`2^{-(|y|-|x|)}`$ of the common assignments at $y$. A fresh block touching $n$ physical ports whose every positive loses at most $d$ ports would have an exact monotone separator of size $`O((n+1)^2 2^d)`$ by the same nonuniform hitting proof. No sampling is performed by the actual circuit.

Take $`d_* = 5\ell`$ at cap hardness. Some positive alternative $x$ loses more than $`d_*`$ ports by taking $`d=\lfloor d_*\rfloor`$. With only actual-size hardness take $`d_*=\ell/4`$ and omit at most $`E=P^{2/3}`$ large steps as in [the actual-size argument](spread.md#hard-only-against-the-actual-gate-count). At cap hardness $E=0$. The **old** transcript on $x$ cannot exceed that on $y$, since their first differing producer is monotone after earlier signs are fixed. The cells are comparable and positive, so

```math
 L(p(y),|y|)-L(p(x),|x|)
 \ge q(|y|)-q(|x|)\ge\lfloor H d_*/P\rfloor .
```

The new full transcript strictly descends by [the one-sided comparison](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md#a-descending-sequence) since each block is hard above the new size. In particular the last code, even if shared by many levels, can occur only once. Except for a step beginning there and the $E$ exceptions, a minimizing choice drops by at least $`b_*=\max\{1,\lfloor H d_*/P\rfloor\}`$ codes, whatever breaks ties. Each prefix of length $j$ contains at most $`2+E+(2^{h-j}-1)/b_*`$ selected words. Use $`2^h\le2N`$, $`b_*\ge H d_*/(2P)`$ and sum the nonnegative weights as in [equation (2)](spread.md#quantifiers-and-bound). This proves (9).

## Strict difference from a list of ordered signs

The following test is on the same host and closures. It distinguishes **two sufficient tests for room**. It does not separate the underlying optimal circuit costs.

Fix one port $z$. On each side of the promise every weight from $v$ through $`P-16`$ occurs with each value of $z$. For positives choose a coherent row including or excluding it, then add ports. For negatives one can make any chosen vertex the sole empty row by constant offsets, using a path from the charged vertex. Put that hole at the vertex of $z$ or elsewhere, and delete ports while preserving the chosen value. Every negative loses at least sixteen ports, since a nonconstant edge table gives half rows at both ends, and all constant tables have at least one hole.

Let $M$ be the greatest power of two at most $`P-16-v+1`$. Partition that range into $M$ consecutive intervals of one or two weights. Give the outer tails to the first and last bin and write $`j(w)`$ for the increasing zero-based bin index. Use the selector with $`N=2M`$ leaves for the monotone integer

```math
 p=M z+j(w).
```

One NOT per level reads off this integer as in [the rank selector](spread.md#which-circuit-is-observed), now with monotone split tests on weight and $z$. To see the physical price, let $f$ decide common affine feasibility with singleton groups, of ordinary size $`O(P^3)`$. For each interval on the original range use the clipped weight test, zero below it and one above it. At width one, on the exact layer $w$ supply each negative literal by the threshold at $w$ omitting its port, and guard the two outer cases. This costs $`O(P^3)`$ by separate quadratic thresholds and the two-sign circuit. At width two apply [Kardeş's substitution](https://arxiv.org/pdf/2612.00464v1#page=10) once, replacing each negative literal by the width-one clipped restricted function with its port cleared. This costs $`O(P^4)`$ per bin. A true negative literal on a true input is retained, and a false negative literal on a false input stays false. The clipped tails are legal since there are no positives below $v$ and no negatives above $`P-16`$.

At each flagged leaf $i$ accept if $`p\gt i`$, or if $`p\ge i`$ and the clipped test of its bin accepts. OR the gated answers. This ordered comparison costs $`O(P^5)`$ overall, including the flags and thresholds, and has $`k=\log_2 N\le\lceil\ell\rceil`$. A first forced zero kills the bottom positive path and a first forced one accepts the highest negative by a surviving lower leaf. All constant fixings fail, though a full redesign could simply use the bin without the marker.

Both signs occur at every integer, so the one-dimensional segment count is $N$. Yet a chain in the grid can charge at most $`M-1`$ strict advances within marker phases combined, since weight and hence $`j(w)`$ never decrease. At most one further step switches phase. Thus $`F\le M+1`$. With $`H=M/2`$ eventually $`D\le M+1+M/2\le N`$. The re-encoding meets (8) at eight **without** an extra NOT despite the saturated one-dimensional count. This example shows why the test on an optimizer would need to control the joint order. The example is not claimed optimal.

## Comparison and checks

The [ordered-sign report](../../reports/2026-12-28-ordered-signs.md) at `d040a7b5cfc0b7d33665d81a8adef5eccad821ce` supplies the one-dimensional fall test. The [two-output comparison](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-two-streams/comparison.md) at `376173076427d400927457c27e42f0d2fa67efbf` and [MERGE](../l3-merge/merge.md) at `3a3d445ce558ed5f8553e1c9c10ad9cff1322dcd` supply the cut traversals and between-NOT accounting. [CERT's concurrent shift](../l3-cert/shift.md) at `038ef2040fb81a9752f2a1f5005bf0b9f6d09a6c` also achieves spread with one further NOT and the same leading overhead, using an ordered segment plus a coarse population count. Count that conclusion once. CERT also treats a partial transformation. Here the additional tests are the joint grid of attainable cells, the smaller room criterion, and the endpoint and padding choices making **every joint constant deletion** incorrect. The [different positive choice](../l3-prefix/switch.md) at `86776e03576e6c0ac760925189493f018671a5f0` illustrates why the result is about minimizing sequences only.

[Compare.lean](Compare.lean) checks the first-forcing-pair comparison for a monotone tag map at fixed weight and two arithmetic facts about spacing and clipping. The consistency hypotheses apply through the first forcing pair. The wire realization, grid extension, sign witnesses, physical cost, weight loss and asymptotic statements are by hand. Lean 4.19.0, trust zero and warnings as errors reported only `propext`, `Classical.choice` and `Quot.sound`. Use [the same commands](pruning.md#checks-and-limits) replacing `Bypass.lean` by `Compare.lean` and `replay.py` by `grid.py`.

[The replay](grid.py) tested 4,089 finite sign tables, including every table with both signs present on two transcript values and three weights. It checked 169,792 decisions with different off-path bits and 21,904 nonempty simultaneous constant substitutions. The first version using the greatest target also for unused terminal leaves failed this test. The corrected padding is used above. The tables are finite algebraic controls, without assuming every table comes from a legal DAG. No independent review or priority is claimed.
