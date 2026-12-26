# Restricting flag cones to the comparisons at their own labels

Consider all tournaments on $n$ labeled vertices, one independent Boolean input per unordered pair. There are $n$ possible winner flags and two oriented cycle flags for every triple. A deterministic DAG returns a bit for each. A finite law over these DAGs is chosen independently of the tournament. Test success on **each** tournament, with probability over that law. Success requires exactly one asserted bit in the whole output and its winner or directed cycle must be valid. Every kind of output is permitted on other draws.

Use arbitrary depth and sharing, free wires, constants and fan-out. Charge every binary AND, binary OR and unary NOT, including input complements, in total size. In one output cone let $`r_w`$ count just the **distinct binary ORs and NOTs other than direct input complements**. The argument will need a cap $r$ on $`r_w`$ only for the cycle flags. Winner flags can be arbitrarily expensive.

## One list of tests per flag

First AND each flag with its own validity condition. A star uses $`n-1`$ literals and a directed triangle uses three. This costs $`O(n^3)`$ gates overall, allowing both signs of a comparison and charging for every new AND. It adds zero to the specified count per cone and leaves every successful draw successful. A filtered draw may now succeed even when the original failed. We upper bound the probability of exactly one **filtered** flag on, which also bounds the original success.

Fix one circuit and one cone. Record the value of each special gate, meaning an OR or nonliteral NOT, in topological order. On each input wire to a special gate, expand through ANDs only, stopping at constants, literals and earlier special gates. This wire is a conjunction of one fixed cube of input literals and a fixed subset of the earlier special values. The same holds for the output wire. This follows by induction using union of sets of factors at an AND. Repeated uses of a wire require its value just once. Include the validity literals in the output cube.

Consequently each cycle flag is a Boolean function of at most

```math
t=2r+1 \qquad (1)
```

fixed, nonadaptive cube tests. Each test is a single conjunction of arbitrary comparisons, potentially empty or identically false. There is one per incoming slot of a special gate and one final slot. Its dependence on earlier special gates is handled by the Boolean function, so the tests do not depend on their answers. The number of paths after unfolding and the number of consumers outside this cone never enter (1). We will even permit an arbitrary function of these $t$ tests.

Separately, the [signed expansion of a cone (6)](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/gates.md#a-positive-implication-for-dags) charges at most $`2^{u_w}3^{o_w}`$ terms and absolute mass for $`u_w`$ such NOTs and $`o_w`$ ORs, by collapsing repeated factors before each substitution in reverse topological order. The validity cube costs no terms. That expansion prices **the flag itself**. Its sum over flags and expectation over draws represent the expected number of valid asserted flags, which can be large on inputs with many cycles.

## A common pool for all surviving flags

Take a uniform $m$-set $P$ of vertices, with $`8m\le n`$. Point all edges out of $P$ into the complement. Orient the complement by an independent uniform total order. Leave all comparisons internal to $P$ free. A surviving valid cycle must lie entirely inside $P$. For a cycle label $w$ let $W$ be its three vertices.

**Pool lemma.** With failure probability at most

```math
\delta_0=8t m^4/n, \qquad (2)
```

simultaneously for every cycle label inside $P$, each of its tests is constant or depends only on comparisons in $P$ having at least one endpoint in $W$. This is a statement about **all** orientations on $P$ for this one choice of outside comparisons. The probability bound is valid for each fixed DAG and therefore for an independent random draw.

Fix $w$ and condition on $`W\subseteq P`$. Consider one test. On the graph of its specified comparisons with **both** endpoints outside $W$, choose a maximal matching of size $q$ with endpoint set $A$. If there is an edge in this graph internal to $P$, at least one of $A$ lies in $P$ by maximality. For the test to be nonconstant it must also be compatible with every fixed comparison. Write $`S=A\cap P`$, $`a=|S|`$. Inclusion of $S$ costs probability at most $`z^a`$ where $`z=(m-3)/(n-3)`$, by sampling without replacement. Conditional on the pool, at least $`q-a`$ matched pairs are in the complement. These disjoint pairs have independent fair orientations in its uniform order by exchanging endpoints. Compatibility thus costs at most $`2^{a-q}`$, even if this bound exceeds one.

Using the [matching estimate from exact restrictions](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/transfer.md) only on the graph away from $W$, the offending probability is at most

```math
2^{-q}\sum_{\varnothing\ne S\subseteq A}(2z)^{|S|}
\le 8z\,2^{-q}\sum_{S\subseteq A}4^{-|S|}
=8z(25/32)^q\le 8m/n .
```

The inequality uses $`8z\le1`$. Remove conditioning and union bound over all tests and all labels. The sum over labels of $`\Pr[W\subseteq P]`$ is $`2\binom m3\le m^3`$. This proves (2).

The remaining tests can still read every comparison at the three vertices. The next argument controls whether those tests change for a **selected** output when additional vertices are put ahead of its block.
