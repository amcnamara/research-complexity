# One forest forces a choice between negative reads and the remaining positive computation

**TABLE · reuse · candidate for review.** The [partial-rail history at 9d3a41d80, (12)–(15)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/weak.md) cannot supply a polynomial winning list on one forest by paying for the negative answers read and guessing a few additional positives. This failure holds with rejection required only at the requested upper weight. A circuit may bypass negative reads. In that case a separate test forces depth in the winning proof itself, even after the total weight and every count in a fixed pairing are revealed.

**Unrestricted redesign at this gap remains open.** The same incidence rule admits a prescribed matching as its first probes. Those probes can pass every priced rail to an arbitrary terminal. The adverse distributions even admit a filling on which a polynomial circuit needs no forest negatives. The remaining question is how to supply the terminal on every low true graph at one polynomial price.

## Exact decision and quantifiers

Assume eventual ordinary size $`N^A`$ for native HALF-CLIQUE on $`N=\binom V2`$ labelled edges with clique order $`K=\lceil V/2\rceil`$. At each sufficiently large order choose one central start $`N/3\le w\le2N/3`$ and one star forest $F$. Keep [the one-forest criterion (16)–(22)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md#the-condition). Each entry has its own fixed $`E\subseteq F`$ of size $`m\ge N^\beta`$ and rejects every false graph at

```math
q=w+g,\qquad g=\lceil\sqrt{\log_2 N}\rceil .
```

Each low true graph needs just one winning entry and one genuine proof with at most $`mN^{-\gamma}`$ distinct negative labels in its priced set. Both exponents are fixed positive constants. Use polynomially many fixed entries of one common polynomial size bound. Charge binary AND and OR and unary NOT, including input negations. Constants, wires and fan-out are free. Even with sharing, count each named alternative in the list. The cost of an unshared OR is the sum of sizes plus one fewer gate than the number of entries.

Each distributional test uses a low graph law chosen **before** all entries, sets and rules, given the single forest and start. The winner among the fixed entries, the stopping point and the proof may all be chosen after seeing the individual input. The bounds are simultaneous for each fixed polynomial list. No sparse matching hardness, correctness on other upper layers or ordinary size assumption is used for the negative tests.

## Costs at the single gap

**1. Complete read accounting fails.** [Equations (1)–(5)](law.md) embed a balanced threshold on random data positions of the forest, with random ignored spares. On the good partition event (3), every cheap proof must contain every high data position. Omitting one would permit deletion of that edge and insertion of exactly $`g+1`$ unused spares, producing an accepted false graph at $q$.

For any fixed adaptive read rule and any prefix let $z$ count priced zeros read and $h$ count distinct priced positive leaves outside the prefix. From [(6)–(9)](history.md), except with exponentially small probability in $m$, every cheap proof satisfies

```math
 z+h\gt\alpha m/4
```

for an absolute $`\alpha\gt0`$. This includes stopping in hindsight. Thus the former certificate with $`z=o(m)`$ and $`h=O(1)`$ fails even with redesigned address logic and a terminal using only the two promised layers. Covering by such fixed rules takes exponentially many in the minimum set size. A proof using few additional positives would have to omit linearly many negative replies from its actual leaves.

**2. Allowing omitted negatives still costs depth.** [Equations (10)–(13)](pairs.md) add a balancing group and fix every count in an arbitrary prechosen pairing of the priced positions. Swapping a data one with an ignored zero after adding $g$ spares forces a rejection at that **same** upper weight. The comparison also works with both spare rails suppressed. [Equations (14)–(19)](depth.md) use one circuit truncation covering all shallow proofs and the external criticality theorem cited there. For every fixed $`0\lt\eta\lt\zeta\le\beta`$, when at least $`cN^\zeta`$ active pair orientations remain variable for fixed $`0\lt c\lt1`$, the winning proof on a typical low graph needs more than

```math
 \left\lfloor(\zeta-\eta)\frac{\log_2 N}{\log_2\log_2 N}\right\rfloor
```

consecutive AND/OR blocks on a path, after collapsing all subgates constant on that cube. This holds simultaneously at all adaptive prefixes, even with up to $`\lfloor N^{\eta/3}\rfloor`$ further positions pinned in hindsight as in (19). At the empty prefix take $`\zeta=\beta`$ and small $c$. More than $`\lfloor N^{\eta/3}\rfloor`$ distinct pairs must carry deep paths. The proof pays for the choice of spare sets by a probability union bound with logarithm $`O((\log N)^{3/2})`$. No such copies are granted to the circuit.

**3. Early incidence limits are sharp.** [Equations (20)–(21)](incidence.md) test a fixed forest prefix of length $`L\le V/2048`$ while the unread threshold $t$ satisfies $`t\le\binom K2-L+1`$. Exact maximization permits precisely matchings. The factor-16 rule from the earlier count estimates permits precisely maximum degree at most five. [Equations (22)–(27)](outside.md) allow arbitrary adaptive interleaving. With $`s_*=o(m)`$ priced centers and $`h=o(m)`$, early success requires $`\Omega(m\log(m/s_*))`$ negative observations outside the priced set. These are genuine probes, which may be uncharged in the proof. One extra outside miss can already change the legality of a sixth star probe.

## Scope and comparison

* [Labelled degree profiles, (28)–(29)](profiles.md) compare SYNTH at `c7c803965`. Our test permits whole-graph choice of the winning entry. The paired comparison changes labelled leaf degrees. Identical degree profiles can give different legal next probes. The bounds also constrain degree-only choices in the **same** fixed-forest method. They provide no common profile for different center placements. The minimum-degree upper guarantee alone misses the higher-density exponent.
* [The control (30)](control.md) uses a fixed filling with visible roles for both laws. A globally sound answer of size $`O(V^6)`$ accepts all their samples with zero forest negatives. A paid ordinary fallback gives exact full-cube correctness under the standing premise. A zero-price proof need not exist elsewhere. This is why the new tests concern the history accounting, depth and early probes.
* The conditional implication to exact positive bands of span $`\lceil\sqrt{\log_2 N}\rceil`$ and the [previous charge for all copies and the selector](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md#pay-for-all-the-choices) are unchanged. No growing saving from ordinary size alone follows here.

**Next decision.** Check the proof truncation under sharing and the conditioning in (18) independently. The main unresolved case is a terminal using many deep positive paths on one matching, with a threshold or other summary validated for all outside graphs at only the one rejection gap. A route exploiting negative reads must explain which of their answers the successful proof can omit.

[Attribution, prior comparisons, checks and replay](evidence.md)
