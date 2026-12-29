# An exact test on incomparable gates

The [constant substitution test](full.md#a-stronger-test-on-the-entire-promise) asks for more than the given law at the **last** prefix. There is also an arbitrary substitution test **equivalent** to actual stability on $E$, if the substitutions are made on incomparable gates at appropriate intermediate prefixes. It yields a restriction on every near-optimal stable design.

Keep any physical DAG and the original [gate classifications](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/stable.md#what-a-single-difference-forces) on all of $D$. Let $F$ consist of all flipping gates. Order them by strict reachability in the physical graph, allowing paths through any gates, including guards and NOTs. Call a set $`J\subseteq F`$ an antichain if no two members are comparable. For each such $J$ form the following evaluation on $E$.

1. Use the flipping operations at the members of $F$ strictly preceding some member of $J$.
2. Substitute an arbitrary bit for each output in $J$, using the same bit at every use of that gate.
3. Evaluate every other gate ordinarily.

This is a Boolean evaluation with the classifications fixed once and for all. No substituted bit is used to reclassify a gate. In particular at the empty set the test is ordinary accuracy.

**Claim.** Output accuracy at all prefixes of all freezing orders on $E$ is equivalent to accuracy for all these antichains and substitutions on $E$.

For necessity freeze the set of all proper ancestors of $J$ first, then any subset of $J$. Both sets of frozen gates are downward closed and such a prefix can always be extended topologically. A gate in $J$ has the same already frozen inputs for every subset. Its two possibilities are complements. On any fixed row choose precisely those members whose current values must be changed to realize the requested bits. Although a single freezing order runs on the whole domain, the requirement is universal over rows and orders. One can use a different order to certify each row. Gates outside the ancestor set and $J$ are still ordinary. This proves necessity, including for arbitrary values given separately on each row.

Conversely take any actual prefix. Let $J$ be the maximal elements of its frozen flipping gates under strict reachability. Every other frozen flipping gate precedes some element of $J$ by finiteness. Conversely every flipping predecessor of $J$ has already frozen. The other frozen gates have ordinary local action on $E$, so the stated evaluation with the actual bits at $J$ gives exactly the current root. This includes prefixes with no flipping gate frozen.

[Frontier.lean](Frontier.lean) checks the downward closure and the arbitrary-bit deduction from the suffix hypotheses. The reduction of the actual rule to these hypotheses, extension to a topological order and the converse are hand arguments. The equivalence concerns $E$. Outside $`T'\cup E`$ the [token copies](full.md#a-sufficient-condition-with-shared-changing-signals) provide a separate sufficient treatment.

## How much computation must remain?

Let $`\delta`$ be the ordinary surplus of the physical circuit over the full optimum. Choose any $J$ as above. Fix its bits arbitrarily and delete their incoming edges. Trim to the output. In this evaluation one may also fix further outputs to constants if the required labels on all of $E$ survive. Count the **original** potentially flipping gates of $F$ still used in the resulting evaluation, calling their number $h$. Count them even where they use their ordinary operation at this prefix.

The port proof of [inequality (3)](full.md#what-a-separate-readout-must-retain) applies with $`d=0`$. The only facts about the local operations it needs are that they are Boolean functions of their own parents on the whole of $E$, and that any original plain gate fed by an original plain gate belongs to $F$. Both remain true at this intermediate prefix. The guard deletion bound still uses the unmodified ordinary circuit. Therefore

```math
2h+\delta+2\ge L,\qquad L=4(m-2)w . \qquad (7)
```

In particular if $b$ is the size of a largest antichain, then $`2(|F|-b)+\delta+2\ge L`$. The trimmed form (7) can be stronger since entire ancestor cones can become unused. Any stable circuit of cost $`C_N+o(N)`$ must retain at least $`N/2-o(N)`$ potentially flipping gates after **every** such cut. If the flipping gates themselves were all incomparable, one could cut them all. The resulting additive lower bound would be $`L-2`$. No size or depth restriction on paths through nonflipping gates was imposed.

The leading term for the surviving count is sharp if one only uses the common pairs and near-optimality on a family containing them. Take the [parent switched grid](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/switch.md) for $X$, whose surplus over $`C(X)`$ is $`O(m)`$. Take just its switch as $J$ and substitute zero. On $E$ only the row chains matter, so the column and join results may also be fixed to constants. Raw pair ORs are ordinary, the readout is guarded and there are at most $k$ potentially flipping gates in the row chains. Here $`k=N/2+O(m)`$. In this example an early column gate and a later row gate can be **comparable** even when they operate on different groups. The switch creates paths between them. Treating all of them as simultaneously arbitrary would lose that dependency and would wrongly exclude a valid stable circuit.
