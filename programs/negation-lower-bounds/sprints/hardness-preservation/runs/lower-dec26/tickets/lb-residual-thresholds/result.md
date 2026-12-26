# Overlapping subset thresholds cannot supply a fixed exact K3 subtree at constant losing score

**RESIDUAL · candidate obstruction.** For every fixed number of bottoms, at every sufficiently large length, exactness on the full cube forces the score to change on some loser if every high word uses only individual unweighted subset thresholds and constants. The subsets may overlap arbitrarily and differ at every position. Low words may use the entire joint positive circuit. There is **one minimal winner and one maximal loser** ordered in the wrong direction by all the actual high answers at base score under the constant-score hypothesis.

This excludes the threshold case of [the fixed subtree proposal](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/result.md#exact-model). It gives no increase in the negation lower budget. The case of unrestricted joint polynomial positive preprocessing remains open.

## Exact model and conclusion

Use [Kardeş v1, §3](https://arxiv.org/pdf/2612.00464v1#page=6) and [Theorem 3.2](https://arxiv.org/pdf/2612.00464v1#page=7) at $`\varepsilon=1`$ as in [the pinned family](https://github.com/amcnamara/research-complexity/blob/32c46314a1a243d4820e21451c49dafd7e1e00d9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-mixed/result.md#fixed-family-and-cost). Logs are binary. Let $m$ be the least prime at least $`(\log n)^2(\log\log n)^3`$, with the fixed $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$ and $`s=\lceil k/2\rceil`$. On one word $`x\subseteq\mathbb F_m`$, the seed $h$ accepts exactly when $x$ contains the image of $`1,\ldots,k`$ under a polynomial of degree below $c$ over the field and that image has size at least $s$.

Fix $`B=2^\ell`$ independently of length. A full subtree has $B$ bottom and $`B-1`$ fresh words of length $m$. One nonuniform positive binary DAG of size at most $`n^A`$ for fixed $A$ supplies them from the **same** source $x$. Count each distinct AND and OR once with arbitrary depth, fan-out, sharing and redesign. Wires and constants are free. No threshold primitive or complement is supplied. A threshold on $d$ bits can be implemented by $`O(d^2)`$ positive binary gates using unary counts. Even independent implementations for the high words cost at most $`O_B(m^3)`$.

A leaf on $y$ answers $`h(y)`$ with score $`[|y|\ge s]`$. Each parent takes the majority of its two child answers and its fresh answer with score $`\max(0,s_1+s_2+s_3-1)`$. Write $T$ for the root answer and $S$ for its score. A high leaf scores one on $`x=\varnothing`$. Its positions must be constants or $`[|A'\cap x|\ge b]`$ for individual subsets $`A'`$ and thresholds $b$. All choices may vary with length. There are no further restrictions on low leaves. We exclude

```math
T=h\ \text{on all words},\qquad
h(x)=0\ \Longrightarrow\ S(x)=S(\varnothing). \qquad (21)
```

## From shorter vectors to the score contradiction

Assume the second part of (21). Put $`d=S(\varnothing)`$ and $`g=[S\gt d]`$. This increasing bit satisfies $`g\le h`$. It has polynomial positive size, using the original DAG plus $`O_B(ms)`$ gates for the leaf scores by unary counting and $`O_B(1)`$ gates for the remaining score tests. At each node one can OR over triples of child lower bounds whose sum reaches the required level plus one. Scores are bounded by the number of physical leaves. This is an auxiliary circuit on the raw word, with no calls to the seed.

Each high word spends at least $s$ positions on fixed ones by monotonicity. Take as its answer $`F_j`$ the actual $h$ applied to that word. After substituting constants this is an increasing readout of at most $`m-s`$ threshold bits. Apply [the threshold comparison](thresholds.md) with $`t=2B-1`$, padding with dummy zeros for low leaves, and $`\sigma=1/2`$. It gives a winner and a loser with $`g=0`$ on both and with all high answers ordered. Minimize the winner among winning subsets and maximize the loser among losing supersets. Monotonicity on the former and the losing-score condition on the latter yield

```math
\begin{aligned}
h(P_*)&=1,\qquad h(N_*)=0,\\[0pt]
S(P_*)&=S(N_*)=d,\qquad
F_j(P_*)\le F_j(N_*)\quad\text{for all }j .
\end{aligned} \qquad (22)
```

At base score [erasing low answers leaves the root answer unchanged](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/line.md#applying-it-to-an-arbitrary-fixed-projected-subtree). In brief, each passing node has positive score. A passing proof using a low leaf would propagate a strict increase over base up that path, since at each majority another input also passes. Hence at both words the root equals the same increasing expression on the high answers alone. This implies $`T(P_*)\le T(N_*)`$, contradicting exactness, including for $`B=1`$. The proof holds for every fixed size exponent and includes all fresh leaves.

## Why overlapping supports are covered

1. [Color sparse winning witnesses](colors.md) by their full high-answer vectors. Assign a different witness of the same color to each observer. One common losing word can now be compared to just one sparse witness per observer. Each such comparison loses only one private point and retains the whole background on the losing side.
2. [Select possible private points](thresholds.md#select-a-short-list-from-each-vector) away from singleton wires. Short ORs have a uniform chance of being covered on the background, jointly across the lists despite shared arguments. Apply the pinned affine embedding to the tests on that very background.
3. [Bound the dangerous intersections](thresholds.md#where-an-unweighted-threshold-could-fall). A higher short threshold needs at least two witness points. A long threshold that falls needs a dense witness intersection. The minimizing witness may have been chosen using everything in the background, so we use the independent affine map for its pair moment. We use the **original sampled row** for the separate cap on possible private points.
4. [Sample the lists independently](thresholds.md#only-exceptions-containing-a-selected-private-point-matter). The count of nonsingleton slots is at most the number of unwired points. For each point the probability of list membership is at most a constant times $k$ divided by that number. These factors cancel in (12), giving total exception probability $`O((\ln m)^3/k)`$ on the cap event. No common order of the supports or bound on their incidence is used.

[The affine-plane test](plane.md) uses only individual thresholds. Even a high answer of superpolynomial positive size, essential on every input and with every line pivotal, can occur. At each plane point any proposed set of up to $`\delta k`$ replacements can fail on some input **at the answer itself**. Comparison at chosen witnesses avoids the need for a replacement rule valid on all inputs.

## A consequence for wider vectors

The same proof gives (3) for some wider observation vectors as well. Keep the fixed number of increasing Boolean readouts and the same auxiliary $g$. For each vector separately let $q$ count the raw positions absent as singleton wires. With $D$ as in [the threshold proof](thresholds.md), it suffices that

```math
q\ge \sigma k,\qquad
\#\{\text{nonsingleton short ORs}\}=O(q),\qquad
\#\{\text{all nonsingleton tests}\}=o(qk/(\ln m)^3). \qquad (23)
```

Indeed replace the eligibility cutoff two by twice a fixed upper bound of at least one on the short OR count divided by $q$. The probability and list-size constants change but stay positive. There are at most $`O(m^{3/2})`$ distinct tests to consider after repetitions of wires and constants are removed, so the simultaneous tail bounds still hold with the displayed choice of $C$ in the threshold proof. Replace the factor $`q_j`$ counting slots in (12) by the actual nonsingleton count. The result is still $`o(1)`$. In particular, if every vector has at most $`m+O(k)`$ positions, exact decoding by a function increasing in the readouts at fixed control requires at each length a vector with $`m-o(k)`$ distinct raw singleton wires. The choice of observer may vary with length. Otherwise an infinite subsequence has a common positive fractional shortfall on the $k$ scale and satisfies (23).

There is a simple control beyond both count bounds in (23). In the wider model, omit $q$ wires and for each omitted $x$ choose a translated identity image $`Y_x`$ of size $k$ avoiding $x$. Supply the $k$ pair ORs of $x$ with its members. Take their AND for the reconstructed bit. On any loser some member of $`Y_x`$ is absent, so every bit is recovered exactly. On any winner the reconstructed word contains the original one. An arbitrary increasing readout can therefore give the exact seed using $`m-q+qk`$ positions. This uses a larger observation vector and an extra readout operation. It gives no physical word satisfying (21).

## Remaining decision

The [two-proposal application](https://github.com/amcnamara/research-complexity/blob/32c46314a1a243d4820e21451c49dafd7e1e00d9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-mixed/local.md#what-a-successful-local-construction-would-buy) would gain a fixed fraction of sources if such a fixed local copy existed. The obstruction is at the local copy itself. It places no restriction on a redesigned continuation, on larger subtrees or on a response that mixes many sources.

The [single-observer test](https://github.com/amcnamara/research-complexity/blob/09f0974dc32805148f897fe8172288dd7338ff2d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/one-observer.md) gives a second way to use the comparison. On our successful sample, take the pins to be the minimizing set minus all the private sets, and keep just $t$ successful rows. For every observer and every such row, the test requiring acceptance of that witness and exactness on its one-row subcube fails. Indeed if it accepts the witness it accepts the union of the pins and that row's private set minus the chosen point, since this word contains the background and all other points of the witness. This contradicts the finite extraction there with one required row if all witness and loss pairs are separated. This use of the test requires our selected background and rows. For the specific [plane control](plane.md#both-sorts-of-errors-occur), even the original experiment without background fails with high probability for that observer. Each of a fixed number of sampled images has at most logarithmically many points in each active support by (11), so their union still activates none of the signals in $E$.

For general joint positive preprocessing the first missing implication is a common comparison for actual high answers with arbitrary supplied functions. A specific remaining test is a supplied bit $`x_i\lor [|A'\cap x|\ge b]`$ with $`i\notin A'`$ and growing $b$. Such a bit can act like a wire on sparse witnesses without being a wire, and like a threshold elsewhere. The dichotomy underlying (6) and (9) no longer applies directly. It remains open how often one such high leaf can be exact on a collection of private rows.

[Reproduction and attribution](checks.md) separate finite experiments and checked Lean declarations from hand estimates. This is a candidate result. Independent review and priority remain open.
