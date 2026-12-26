# Charging only the single-edge deletions that remain hard

Take the [general pair](flag.md#the-two-problems) $A,B$ on $N$ edge coordinates with $`|A|=t`$ and $`|B|=t+d`$, $`d\ge1`$. In particular these may be native yes and no graphs. Let $`P(A,B)`$ be their exact positive separation price, counting binary gates in a shared DAG, allowing free constants, inputs, wires and fan-out, arbitrary depth and nonuniform redesign for each pair.

At any price $s$ put

```math
U=\{e\in B:P(A,B-e)\gt s\},\qquad
u=|U|,\qquad M=\binom ud . \qquad (12)
```

Use zero if $`u\lt d`$. Count actual edge positions, even if some deletions lead to the same orbit. Let $R$ bound the **ordinary** price for each pair $`A,B-D`$ where $`D\subseteq U`$ and $`|D|=d`$. These are nonisomorphic graphs of equal weight. Take $`R=0`$ if there are no such pairs. I claim

```math
P(A,B)\le O\!\left((N+1)^3(s+1)
+(N+1)^4(M+1)^3(R+1)\right).
\qquad (13)
```

This can be much cheaper than using [all labelled subsets (3)](lift.md). In particular, if only $`O(\log N)`$ single-edge deletions remain hard at a common polynomial price, a polynomial bound on the indicated ordinary tests suffices. Without an ordinary hypothesis, fewer than $d$ hard deletions suffice to give a polynomial separator when $s$ is polynomial.

## Positive witnesses for omitting bits

Take the AND $V$ of separators at price $s$ for $A$ against each $B-e$ for $`e\in B\setminus U`$. Each separator works for all labellings. These are choices of circuits by existence, with no computation of the set of hard edges. For each coordinate $i$ on a word $x$ define a positive permission to omit that bit,

```math
a_i(x)=[|x\setminus\{i\}|\ge t]\ \land\ V(x\setminus\{i\}).
```

Use $N$ copies of $V$, hardwiring one bit to zero each time. With unary counters this fits the first summand of (13). On a positive word the flags are exactly the absent bits. On $`y=\pi B`$ each present flagged bit lies in $`\pi U`$, since clearing an easy edge forces one factor of $V$ to reject.

Call $z$ feasible on $x$ if it is a $t$-subset of $x$ and every position outside $z$ has its flag set. The positive word itself is its unique feasible word. On $y$ every feasible word deletes $d$ members of $`\pi U`$. Thus all feasible negatives lie in the $M$ indicated card orbits. Their existence is unnecessary. When $`M=0`$ test just feasibility as below.

## Identifying a feasible word using both signs

Take a residue modulus $`q=1+M^2`$. Use a family of $`N+1`$ additive labels $`h(z)=\sum_{i\in z}c_i\bmod q`$ so that for each $`\pi U`$ at least one label separates all its $d$-subsets. For two distinct subsets one coefficient occurs with difference one or minus one. With independent uniform coefficients the collision probability is therefore $`1/q`$, also for composite $q$. Union bound over fewer than $`M^2/2`$ pairs gives failure probability below one half for a fixed set. For $`M\le1`$ separation is automatic. Independent repetitions and a union bound over at most $`2^N`$ sets prove existence. Fix the labels nonuniformly. Compare [the modular block-count construction](https://github.com/amcnamara/research-complexity/blob/33c4c7a58ada7b8c78f9846fb5d3a37fa62c77dd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md#short-labels-of-count-vectors). Here the small set is supplied by other orbit separators and can move with the labelling.

For each label and residue compute existence of a feasible $z$ of that residue. Also compute, for each position, two existence flags imposing respectively inclusion or omission of that position. These are positive circuits. A table over prefixes records chosen count through $t$ and residue modulo $q$, starting at count and residue zero. At position $i$, keeping it requires $`x_i`$ and increments count and residue by one and $`c_i`$ respectively. Omitting it requires $`a_i(x)`$ and leaves the state unchanged. OR the incoming alternatives. For a forced choice disable the other transition. Each table produces all residues at price $`O((N+1)^2q)`$, and $`2N+1`$ tables suffice per label.

Take the ordinary AND of the $M$ card tests. It accepts every copy of $A$ and rejects every possible feasible negative. At each residue evaluate it on the two existence flags per position, propagating both signs by De Morgan's laws. Require the existence flag of the residue as well. OR over residues and AND over labels.

* Every positive word has a unique feasible word, giving true input signs at its residue for **every** label.
* For a negative $y$ take a label separating all the $d$-subsets of $`\pi U`$. By additivity, $`h(y\setminus z)=h(y)-h(z)`$ modulo $q$. At each occupied residue there is exactly one feasible $z$, so the signs are exact and the card test rejects. Empty residues fail their existence guard. Nothing is required of the other labels.

The tables for all labels cost $`O((N+1)^4 q)`$. The ordinary tests on positive wires cost $`O((N+1)q(M+1)(R+1))`$, including the final combination. This proves (13). The witnesses paid at price $s$ are only used to compute omission flags and are shared throughout the tables.

## The other direction and repeated edits

Duality on complements changes $`A,B`$ to $`\bar B,\bar A`$ at identical positive price. Thus the same statement holds with $U$ indexing **additions** $`e\notin A`$ for which $`P(A+e,B)\gt s`$, and ordinary tests on $`A+D,B`$. The complement transformation here uses gate duality with no NOT gates. For native inputs adding to the yes graph or deleting from the no graph preserves both original answers.

Here is a consequence for possible counterexamples. Suppose every pair of equal-weight native yes and no orbits has ordinary separation price at most $`N^a`$ for a fixed $a$. Consider an order with $`1\le d\le C\log_2 N`$ and $`P(A,B)\gt N^p`$, where $`p\ge 4a+40`$. For large enough $N$ independently of $p$, both choices of (12) with $`s=N^{p-5}`$ satisfy

```math
\binom ud\gt N^{p/8},\qquad
u\gt (p/8)\log_2 N. \qquad (14)
```

Indeed otherwise (13) costs $`O(N^{p-2}+N^{4+a+3p/8})\lt N^p`$. The second inequality follows from $`\binom ud\le2^u`$. This uses ordinary tests on precisely the equal-weight native pairs reached by the edits.

If a sequence has exponents $`p\to\infty`$ at this fixed $C$, apply (14) down to depth $`\lfloor p/10\rfloor`$ using exponent $`p-5j`$ at depth $j$. All remaining prices exceed $`N^{p/2}`$. No node can reach gap zero while this argument applies, since the ordinary hypothesis and [the slice bound](flag.md#equal-weights) would contradict that price for large $p$. At each preceding node **either** prescribed direction has more than $`(p/16)\log_2 N`$ possible next edits. Thus one may forbid any fixed multiple of $`\log N`$ positions at each step, chosen afresh, and still continue. This counts labelled choices at a node. It gives neither distinct descendant orbits for all branches nor compatible reverse links. Without the equal-weight premise a hard card is an alternative outcome.

## Checks

[Cards.lean](Cards.lean) proves containment and size of an omitted set and uniqueness given separation and cancellation of labels. Run the [Lean command](flag.md#prior-and-checks) with `Cards.lean`, and `python3 -B cards.py`. Both declarations passed Lean 4.19.0 with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [The table replay](cards.py) checks 4,371 small cases (4,091 injective, 280 with collisions) and compares the two signs with explicit unions at each residue. The averaging, wiring, prices and branching statement remain hand arguments.
