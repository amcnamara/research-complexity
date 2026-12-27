# Pricing masks on raw inputs and small single-exit formulas

The [free batch control](batches.md) can decide when to erase a raw position. One direct implementation would compute each read as an AND of the raw bit and a control derived from the history. The following obstruction counts the cost even if those controls are available through a shared nonlinear network. It generalizes the marked-wire part of [CHARGE's pair argument](../mag-charge-hybrid/pairs.md), using the [independent check](../mag-check-hybrid/review.md) of the original argument. The extension here has no independent verdict.

Use the [same exact projections](reset.md), $d=o(N)$ observations, $S$ arbitrary ordinary binary gates and $Q$ arbitrary one-bit answers. In the ordinary observation graph cut the inputs of the queries, absorb unary operations into wire signs, remove inessential pins and simplify constants and repeated gate inputs. Every remaining binary gate is essential in each argument. A **private formula** on one pin consists of a raw wire or a binary formula with raw leaves, and every internal vertex has just one exit in the entire retained graph, the one along this formula to this pin. Include observation sinks in that count. Raw inputs may have other exits. Repetitions among leaves are allowed.

Fix a constant $k$. Select $M$ distinct binary gates, each with one such formula of at most $k$ leaf occurrences whose raw bits can be set to force the gate output for both settings of the other pin. Require **disjoint raw supports** among the selected formulas and a nonempty support for each. The supports are all the raw leaves, even if the function ignores some. No restriction applies to the other pins, and all the unselected gates may include XOR. For any fixed $`\epsilon\gt0`$,

```math
 S-M\le(2-\epsilon)N
 \quad\Longrightarrow\quad Q=\Omega_{\epsilon,k}(T\log\log n).
 \qquad (29)
```

In particular under $Q=O(T)$ and $`S\le2N+o(N)`$, even linearly many **different raw bits** each appearing directly on some essential non-affine gate would be impossible. Choose one gate per such bit and resolve duplications, losing a factor of at most two. Either pin of an essential non-affine binary table has a forcing value since the table has one or three ones. Thus the direct AND readers would already violate (29) if they remained at a linear number of observation sites. This is an ordinary-gate obstruction to the literal realization of the free model.

## One deletion per forcing formula

Remove the other incoming pin of each selected gate, label its tail with the removal, and call the graph $G$. No internal formula vertex becomes a marked tail. Its unique exit is along its formula, and no selected gate can lie in another selected formula since the raw supports would intersect. Thus every raw leaf has a retained path through the formula to the selected gate. The supports can be assigned their forcing values simultaneously.

Use [the laminar marking estimate (5)](../mag-charge-hybrid/pairs.md#tracking-unobserved-paths) on $G$. For clarity, a label reachable from source $i$ is dominated by a vertex if every path to that tail from $i$ passes through the vertex. For fixed $i$ the sets of reachable labels dominated by individual vertices are laminar by acyclicity. The estimate includes the empty set. With marking probability $`p=\min(\epsilon,1)/512`$ on each label, choose a constant $K$ so that for all but $`\epsilon N/32`$ sources, any vertex dominating all their reachable marks misses at most $K$ reachable labels. The empty set gives the same bound for sources reaching no marks. One can have at most $`\epsilon N/32`$ marks at the same time. Indeed, in (5) take $K$ large enough for bad probability at most $p$ per source, and use $M\le N$ and Markov on the two counts.

Attach one temporary observation at each marked tail and prune to observation ancestors for counting. Write $D$ for the new total observation count and $A$ for the number of used raw sources. If $S'$ original binary gates remain and $M'$ of them lost a pin, then $`S'-M'\le S-M`$. The incoming pin count minus one exit per used raw and per retained gate is at most $`S-M+D-A`$. This bounds the number of branching vertices. Thus at most $`S-M+2D-A`$ vertices can be first branches or sinks of used raw inputs. Pair sources with a common first branch or sink and take every unused source singly. As in [the checked count](../mag-check-hybrid/review.md), the number of units is at least

```math
 N-(S-M)/2-D\ge\epsilon N/2-D .
 \qquad (30)
```

After discarding units containing bad sources, linearly many remain.

## Moving an intercept before restoring the pins

For a pair use its first common vertex on the single-exit paths to the shared owner. It is an ordinary gate and lies on every path of either source to an observation. **If it is inside a selected private formula, move the intercept forward to that formula's selected gate.** The internal vertices have no other exit, no observation and no temporary observation. So every path to a terminal still passes through the new intercept. In particular the intercept dominates all reachable marked tails. The possible equality of the new intercept with a marked tail is harmless. This is the step requiring single exits throughout the formula. The new intercept is outside every selected private formula.

For each source at most $K$ removed tails, counted with their labels, are reachable in $G$ avoiding this intercept. Take all reachable labels for a singleton, which has no intercept. Work in the unpruned $G$. For the one or two sources of a unit, fix the forcing assignment for each such label **unless** its formula contains a raw input of this unit. This prescribes at most $2kK$ outside positions. Repeated requests agree because the supports are disjoint and we fixed a single assignment per label.

To verify the restoration, start with a path of differing values to an observation from a source of this unit, avoiding its intercept, with answers fixed. Up to its first formerly removed wire the path is in $G$, so that wire has a label in this unit's collection. If the formula was forced, the destination could not differ. Otherwise restart at a raw leaf of the unit inside that formula, follow its retained route to the same destination, then follow the old suffix. No internal vertex of that formula is the intercept, and the destination was already on the avoiding path. This restart preserves avoidance. As in [CHARGE's restart](../mag-charge-hybrid/pairs.md#restore-all-ordinary-gates), the new prefix need only be a path. All remaining formerly removed wires have destinations that differ and their number strictly decreases. A path entirely in $G$ would contradict the intercept property or the singleton being unused.

Use the [affine coloring and slice count](../mag-charge-hybrid/pairs.md#making-one-endpoint-fully-variable). Each unit requests stars on its sources and constants on at most $2kK$ other positions. A constant-width affine hash followed by random three-color labels satisfies a constant fraction simultaneously by the distinct-bin estimate, at cost $`O_{\epsilon,k}(n)`$ in a block. Varying the sources of successful units keeps their controls fixed. At fixed answers and intercepts any differing observation would trace back along differing values to a successful source, impossible by the restart. A linear number of singletons gives a linear fraction of the slice bits hidden. For a linear number of pairs expose arbitrary heads on the slices and sparse partners as in [equations (5)–(7)](reset.md#sampling-two-sparse-partners-per-head), XORing these bits into the background. The same calculation works with one partner and the additional linear inner cost. This proves (29).

## Counting the incidences at the stated budget

There is a useful further consequence of the [branching count](../../reports/2026-12-27-085444-reuse.md#count-the-places-where-information-can-branch). At a bounded ratio and $`S\le2N+o(N)`$, raw vertices with more than two exits have $o(N)$ exits altogether. Each raw exit can feed at most $k$ candidate private formulas of size at most $k$ on successive pins. Before reaching the designated pin the path must have no branch and each additional binary gate on that path requires one more leaf. Hence at most $o(N)$ candidates involve a high-exit raw. Each remaining formula uses at most $k$ raw positions, each occurring in candidates along at most two exits with at most $k$ choices per exit. A greedy disjoint packing thus loses at most a constant factor, taking one candidate pin per gate. By (29) there can only be $o(N)$ gates with a forcing private formula of fixed size. This applies even when the other pin has unbounded ancestry.

The estimate has a precise limitation for [the negative-control test](cuts.md#a-countermodel-to-three-structural-deductions). At an interior nonlinear update its first pin already mixes the raw bit with a branching predecessor and the second is another branching predecessor. Neither is a private raw formula. A programmable mask hidden after that mixing needs a different argument.
