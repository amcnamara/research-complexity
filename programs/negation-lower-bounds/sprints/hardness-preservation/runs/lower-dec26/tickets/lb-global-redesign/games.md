# Invariant tests recover the directed gap

Use [the action, circuits and representative map](lift.md#finite-statement-for-any-action) there. Let $P,Q$ be invariant laws on the input cube. They need not have opposite answers. Write $`d_s(P,Q)`$ for the maximum of $`\mathbb E_P G-\mathbb E_QG`$ over positive Boolean tests of size at most $s$. Use $`d_s^{\rm inv}`$ if only invariant functions computed by these circuits are permitted. The invariance requirement is on the whole cube.

## A uniform simulation of the orbit mean

For an integer $`b\ge1`$ fix

```math
a=n+1,\qquad D=32a^2 b,\qquad m=16abD,
\qquad
S=2(n+1)n^2+(n+2)(ms+2m^2)+2(n+1)A+3m(n+1).
```

Here $A$ is the ordinary size of the representative map. For **each** positive $G$ of size at most $s$ there is one list of $m$ **invariant positive Boolean tests** of joint price at most $S$, whose mean differs everywhere from $`p(x)=\mathbb E_\pi G(\pi x)`$ by at most $`1/(4b)`$. The list may depend on $G$ but works for all input laws at once.

Indeed use [the sampling proof](lift.md#taking-one-sample-for-every-graph-and-every-cut) for a single test, with $`2D^2/m=4a`$. Write $U(x)$ for the sampled count and $V(x)=U(c(x))$ for the count evaluated at the representative. Each differs from $mp(x)$ by at most $D$. For each $`j=1,\ldots,m`$ compile the test

```math
[V(x)+4D|x|\ge j].
```

Equation (4) of [the layer argument](lift.md#positive-implementation-of-the-invariant-cuts) works with initial threshold $j$ in place of $h$, taking nonpositive thresholds as constant true. That argument does not need a parity condition. All thresholds share the $U$ table and each of the layer tables, paying only the final $`3m(n+1)`$ gates for the different choices of $j$. Their mean is $`\min(m,V(x)+4D|x|)/m`$, hence differs from $p(x)$ by at most

```math
\frac{(4n+1)D}{m}\le\frac1{4b}.
```

This approximates a real-valued mean by an average of **exactly invariant** functions. No individual function has to apply an exact threshold to the true orbit mean.

## Comparing both games

For invariant $P,Q$, expectations of $G$ equal those of $p$ separately under each law. Thus one of the simulated tests witnesses the directed gap of $G$ up to $`1/(2b)`$. In particular

```math
d_s^{\rm inv}(P,Q)\le d_s(P,Q)
 \le d_S^{\rm inv}(P,Q)+1/(2b).
\qquad (7)
```

Use [the alternating game](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/game.md#averaging-the-alternating-game) for capacity $K$, so $t=2K-1$. The minimizing player chooses laws $`P_0,\ldots,P_t`$ supported on yes and no words in alternation, starting with yes. The maximizing player chooses a link and a positive test. Let $`D_s(t)`$ be the minimum of $`\max_{1\le i\le t} d_s(P_{i-1},P_i)`$ and use $`D_s^{\rm inv}(t)`$ for the corresponding value with invariant tests.

In either game we can take all the laws invariant. Uniformly averaging each law over the group cannot increase the maximum for unrestricted tests, since every relabelling is still an allowed test. For invariant tests the averaging has no effect at all. Applying (7) on a common list of laws and then minimizing proves

```math
D_s^{\rm inv}(t)\le D_s(t)
 \le D_S^{\rm inv}(t)+1/(2b).
\qquad (8)
```

These estimates also apply in both directions of a two-sided comparison by interchanging the laws. It is the approximation of each test after a price increase that permits this inference. Averaging the laws alone would leave the test classes different.

## What the values buy at a fixed integer capacity

Take $F$ nonconstant so all the required supports exist. The [alternating criterion](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md#proof) works for both classes, as in [the earlier invariant game](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/game.md#averaging-the-alternating-game). Here are its precise uses.

* One rank of capacity $K$ with cut price $s$ gives value at least $1/t$ in the corresponding game. Sum the drop of cut $i$ across link $i$. At position $i$ the answer has parity opposite to $i$, so consecutive cuts there agree. Including exterior cuts one and zero makes the sum telescope to one.
* A value at least $`\delta\gt0`$ gives one rank at **the same capacity** with joint price at most $`Ls+2L^2+t`$ for $`L=\lceil8(n(t+1)+1)/\delta^2\rceil`$. By finite minimax over alternating tuples and link-test pairs, some mixture gives expected payoff at least $`\delta`$ against every tuple. All tuple laws give allowed marginals and any list admits a product coupling. A sample of $L$ columns has positive total drop simultaneously on every tuple with positive probability, since the probability of failure is at most $`2^{n(t+1)}\exp(-L\delta^2/2)\lt1`$ by the bounded range $[-1,1]$ and Hoeffding.

For the second assertion, let $`H_i`$ count the accepting tests assigned to link $i$ in such a list and use zero exterior counts. Set $`r_0=0`$ and

```math
r_{i+1}=r_i+\min_{F(x)=1-(i\bmod 2)}
   (H_{i+1}(x)-H_i(x))\qquad (0\le i\le t).
```

The minimum total drop equals $`r_{t+1}`$ by independent choice of each word. Thus $`r_{t+1}\gt0`$. The tests $`[H_i\ge r_i]`$ start true, end false and cannot first fail just after an index of parity opposite to $F$. Consequently the index before the first failure has parity $F$ and lies in $[0,t]$. Take the prefix ANDs of the tests as the score cuts. Their gates are covered by the stated bound using unary count tables and hardwired thresholds. When the original tests are invariant the count, prefix and rank functions are invariant as well.

## The native comparison and its converse use

At native orders $v$ put $`n=\binom v2`$ and choose **any one** polynomially bounded integer schedule $K(v)$. These four eventual properties are equivalent with possibly different polynomial prices.

1. An unrestricted rank exists at capacity $K(v)$.
2. An invariant rank exists at capacity $K(v)$.
3. The unrestricted alternating game has inverse polynomial value or larger at some polynomial price.
4. The invariant alternating game has inverse polynomial value or larger at some polynomial price.

The first two properties require polynomial positive price on all cuts. The criterion above pairs 1 with 3 and 2 with 4. For the remaining direction use [the native reduction](lift.md#why-native-half-clique-supplies-its-own-representative-map) on 1. Alternatively, 3 first gives ordinary polynomial circuits at the larger orders $V=4n$. Use (8) at $v$ with $`b\ge1/\delta`$ for the unrestricted guarantee $`\delta`$. This gives value at least $`\delta/2`$ at polynomial price in 4. An ordinary polynomial upper bound on HC supplied separately suffices for (7) and (8) at polynomial cost even without any assumption on the game values.

Hence a lower bound excluding **all** invariant polynomial-price families at a schedule excludes unrestricted polynomial-price families there too. More quantitatively, let $B$ and $Z$ be any proposed caps on the joint unrestricted cut size at $v$ and on ordinary HC size at $4n$. If the invariant joint minimum exceeds (1) with (6), at least one of those two caps must fail. This does not locate a hard **unrestricted** rank at the very same order without control of $Z$. If circuits are given instead at a larger polynomially bounded order $`V'\ge V`$, add $`\lceil V'/2\rceil-\lceil V/2\rceil`$ new vertices joined to each other and all old vertices, and leave the remaining new vertices isolated. This preserves the old answer since the target clique has size at least two. It supplies the missing $Z$ on those lengths.

This comparison uses all original wires. In particular, applying the cut circuit anew after the input-dependent relabelling can distinguish inputs indistinguishable by the [fixed observations](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/law.md#statement). A lower bound against that restricted redesign has a different quantifier.

## Checks

Run `python3 -B average.py` here. [The enumeration](average.py) ranges over all 30 subgroups of the permutations of four coordinates, all 168 increasing Boolean tests, and $`b\in\{1,3\}`$. It uses a deliberately biased sample formed from full group repetitions with one batch replaced by identities, taking the group size as $D$ for this deterministic check. It verifies the error, invariance, monotonicity and layer formula with every lower layer spuriously accepting, over 161,280 word cases. It also checks that the products of stabilizer representatives exhaust each group. This tests the pointwise approximation underlying (7). It does not solve a game numerically.

Run the [Lean command](lift.md#verification) replacing `Lift.lean` with `Average.lean`. [Three lemmas](Average.lean) cover the clipped count, bounds after multiplication by a common denominator, and scaling. The minimax, group averaging and family implications are hand arguments.
