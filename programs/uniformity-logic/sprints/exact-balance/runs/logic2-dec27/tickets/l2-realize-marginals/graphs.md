# What transfers to one graph size

Use the reviewed [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) with its [ports](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) and [history rule](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). The [compiler check](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) covers the exact images for one-sided machines. Write $q$ for the product alphabet size here, $`p=q+10`$ for arm length and $`c=3+8(p+1)`$ for the number of positions off a cell's tail. Use **one** fixed machine, hence one fixed sentence and one fixed $c$. The square of side $s$ costs exactly

```math
n=2cs^2.
```

Each noncorner uses $2c$ positions, the corner uses $`2c-1`$, and one vertex is isolated. The time input $`s-1`$ in unary costs $`O_M(s^2)`$ to map, including writing. In the universal case $`s=2j+4+(j+2)^d`$, so $`n=\Theta(j^{2d})`$ and the binary output length is linear in the frame length plus one. The [CLOCK arithmetic](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#numeral-length) applies. We need the full soundness implication that **every** balanced graph at this size yields an accepting history of this side. Mere ability to build graphs from true histories would not exclude some other balanced graph.

## A graph marginal question without grid coordinates

Here is a concrete statement with truth values for the original singleton ballots. It is useful to specify the representation because agreement of spectra alone says nothing about local probabilities. All graphs are simple, undirected and subcubic on $`[n]`$. Work at even $`n\ge6`$, which includes the displayed images.

* A variable for each name $v$ gives its induced closed radius-$R$ ball, with the actual names of **all** vertices in the ball. Require a connected rooted graph on a subset of names containing $v$, of radius at most $R$ about $v$. No degrees from outside, stub labels or extra colours are supplied. In particular retain edges between vertices at distance exactly $R$. For fixed $R$ the domain size per name is at most $`O_R(n^{3\cdot2^R-3})`$ by the subcubic volume bound, a loose bound.
* For each ordered pair $v,u$ with $u$ visible in the ball at $v$, the neighbour list at the centre $u$ restricted to the names in that ball must equal the list there at $u$. If $u$ is strictly inside, require the entire list there. The condition for $`u=v`$ is automatic. One may additionally require that each observed set of balls extend together to an actual graph on these names, before testing ballots outside the set.
* Require name one to be the only isolate, and the first $`n/2`$ names to be exactly the successful starts. These are tests at individual centres with the agreed isolated count. In any such graph there are at least five nonisolates, hence two distinct nonadjacent ones by the degree bound. The global guards in the pinned sentence are automatic and the isolate votes true. Use the original nonisolated tail test elsewhere.

For the nonisolated test, let $W$ be the largest walk length in cells needed for any of the letter or equality checks, including one-step walks. Fix, for instance,

```math
R=10c(W+5).
```

Indeed the initial layer tests go to distance at most $`c+p+1`$ and candidate roots are within $c$ steps of the mark. A move between cell roots takes three hub connections of $`2p+1\lt c`$ steps apiece. Allow one more such move beyond a rule walk to check all neighbouring cells. A cell parse at any reached root uses at most $`4c`$ further steps for its hubs, terminal layers, arms, tail and complete incidence tests, including an extra step for leaf or exhaustion tests. All named sets are built within those distances, including unsuccessful branches on malformed inputs. Singleton and equality tests compare these very sets. The displayed radius is therefore sufficient. No bound on how far a general two-variable sentence can look is being assumed.

Use mutually consistent joint laws for every set of at most $h$ of these variables, with probability one on the indicated tests whenever observed. At the integral level these requirements are equivalent to balance at size $n$ for this sentence. In fact, centre lists give an undirected graph by reciprocity. Within each proposed ball the lists realize every displayed edge and exclude every other internal edge. Inducting on distance from its centre, completeness of the lists at distances below $R$ includes every vertex reachable in at most $R$ steps. Conversely every named vertex has a displayed path. So these really are the induced balls of the same graph. The ballots give exact half. Conversely the compiler forces exactly one isolate in every balanced graph, and it wins. Relabel to put it first and the other winners next. Names do not enter the sentence. This explains why fixing successful names is legitimate for this size question.

## Pushing the laws forward

Use the laws in [the two-mode example](streams.md) or [the universal example](universal.md) at level $k$. Their flags and corner are fixed. Reserve $2c$ names per coordinate, with the last tail slot of the corner reassigned to the isolate. Label the $`cs^2-1`$ genuine tail positions and the isolate first, the isolate at name one. All other slots are nonwinners. Use the same labels for every simultaneous observation. Only the attachment position of the side leaf coding the letter on the internal arm varies. The tip joins and the slot names of the paths, leaves and tails are fixed.

For any assignment of letters with these fixed flags this recipe produces a genuine graph, even if some history tests fail. In it every cell is geometrically checked, with checked neighbours, since all ports match. A successful nonisolated mark must lie on its own eligible tail by the disjointness argument in the compiler. In particular an off-tail slot cannot vote even in an illegal history. Every tail slot whose cell rule holds votes true. The walks in its test require geometric checks at the destinations and the payload rule at the **starting** cell.

A ball centred at a slot in a given block depends on at most

```math
A=(2R+1)^2
```

cell letters. Use the entire modular coordinate patch of offsets between $-R$ and $R$ on both axes. Each graph edge stays in a block or goes one grid step, so no path of length at most $R$ can escape this patch. All edges between reached vertices are also determined. The isolate ball is constant. The patch contains the scopes of every starting-cell test required above.

Observe $h$ names with $`Ah\le k`$. Sample their combined patch from the common letter law, and read the balls jointly. Restrictions agree by the same union argument as for letters. Every sampled patch of positive weight extends to a graph **as a graph** by filling unused cells with arbitrary letters having the prescribed flags. This proves even simultaneous extendibility of each observed family before requiring the missing ballots. The observed ballot tests hold because each required local rule scope is contained and thus has no illegal tuple of positive mass. The ballots are deterministic in these laws, so the exact total also holds after every conditioning of positive mass. Names can be forgotten for unmarked projections.

Consequently, on the rejected sizes in question there is **no** balanced graph, but all these joint tests pass through $`h=\lfloor k/A\rfloor`$. This yields a lower bound of order $`\sqrt n`$ for the two-mode family and $`n^{1/(2d)}`$ for the universal family on their respective sequences, with fixed positive constants chosen below the cutoffs. There is no assertion of a matching upper bound for arbitrary named-ball laws. The upper bounds used the indexed square.

## Other representations

The same pushforward works under the extra premise of the [single-exception recoding](https://github.com/amcnamara/research-complexity/blob/9cc336398f368b23c8dfb307558b8d3d1aaa77ef/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/clock.md#a-recoding-with-one-exceptional-type). Use its stated radius, two variable leaf attachments per cell, fixed corner fork, $2c$ names per cell and no isolate. Require allowed centre types and the exceptional type at name one only. Its fork position is fixed and all the tested walks fit the patch. This uses the recoding's local certification and exact converse, separately from the reviewed original compiler.

A joint distribution on every small set does not supply one distribution over globally legal graphs, or one prescribed integral histogram on which these laws are supported. In particular, the earlier [fixed Presburger inventory result](https://github.com/amcnamara/research-complexity/blob/a2156cbd64a4e30f4641fcef277c51c51894c85f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-relax/result.md) gives no common integer inventory for this construction. The claim concerns only the specified observations. No lower bound on deciding the unary spectrum follows.
