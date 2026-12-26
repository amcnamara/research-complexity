# Removing a shared NOT with internal gates of both branches

**BAND · reuse · candidate.** The positions where the guard enters the two positive branches can determine whether shared partial separators have a short proof. Even with identical Boolean cofactors, the cost in the weighted proof model below can be three states or exponential. All these sources have linear positive redesigns. This leaves the [general reuse obligation](../../../../../../OBLIGATIONS.md) open.

## The criterion

Use binary positive gates, unrestricted depth and fan-out, and one NOT on the fixed balanced alternating tree $G$. Its leaves are independent. Freeze the NOT consistently at all uses to get positive $`A\le B`$. Require the total output $`F=A\lor(B\land\neg G)`$ to be increasing. A single positive $J$ must be one on $`U=\{B=1,G=0\}`$ and zero on $`V=\{A=0,G=1\}`$. Replace $`\neg G`$ by $J$. This is exact on the full cube.

In [the distribution test](votes.md), specify a pair of partial domains by any two conjunctions of tests on actual gates of either cofactor, the guard and inputs. All gates are evaluated on the original word. Each state supplies one positive bit with a one duty on the left and a zero duty on the right. A tap meeting both duties ends the proof there. For a nonterminal, every pair of distributions on its two domains must give some child a **sum of left and right coverage probabilities strictly above one**. The choice of child can depend on the distributions.

This condition is exact for combining the replies by a single nonnegative weighted threshold robust to arbitrary off-duty values. A polynomial-size acyclic system of such states and references suffices for polynomial elimination, with the explicit binary gate charge in (3). Pay once per distinct partial result even when branches reconverge. Guard subtrees permit partial duties combined by the dual of the remaining upper tree. The criterion needs no disjointness of proofs, fixed query menu or common wiring across sources. It is existential, deterministic and exact.

## The decisive test

In [the two-array construction](branches.md) the same $`G=C_{t+3}`$ on $`64k^2`$ inputs, $`k=2^t`$, guards the same two Boolean cofactors throughout. Every input is essential. On each array a complete choice with even parity in every row must miss the prescribed parity of some column. In one branch expose row parities on blocks of $u$ cells before inserting the guard. Independently expose column parities on blocks of $v$ cells in the other branch. Both block lengths are powers of two from one to $k$. Every original gate is available.

| Information before masking | Cost of a weighted proof |
| --- | --- |
| All rows of the first array and all columns of the second, with their aggregations | Exactly three states. The OR of two existing gates replaces the NOT at no net gate cost. |
| One parameter equal to one, even with the other equal to $k$ | $`2^{\Omega(k)}`$ states even with unlimited sharing and fan-in. |
| General schedules | Polynomial exactly when $`k/\min(u,v)=O(\log k)`$. |

This also works with **two essential uses of one complemented wire**. In (22) distribute the AND with that wire into the two inputs of the OR defining $B$, then take their OR before adjoining $A$. This costs one further gate. Low words with a single array row-even and the other empty require each use separately. Freezing introduces only copies of those two existing inputs or constants in addition to the original outputs. The same lower and upper proofs apply. Feed both uses from the one separator.

The upper bound names failed row patterns by conjunctions of visible block flags and successful column patterns by the opposite construction. For the lower bound, keep the other array empty. On this slice the earlier computation supplies at most block-size predicates of the data, while later masked gates inspect only one original line on the pertinent side. This is why full exposure in the other branch cannot repair a small block size here.

## Evidence and scope

* [First control](votes.md#first-control). The earlier [linear-size menu obstruction](https://github.com/amcnamara/research-complexity/blob/e23916a23cecb8b0796afe7f01c464d26b33e0fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-readonce/linear.md#a-whole-role-vector-in-linear-size) is settled by a single exposed tap.
* [Grid](grid.md), [binary obstruction](boxes.md) and [arity](arity.md). Local counting and guard composition work even when an OR or AND of flat votes needs exponentially many thresholds. On a grid with $`k+1`$ rows and $k$ columns, even arbitrary product covers with at most $`(1-\epsilon)k`$ children per state cost exponentially many states for fixed $`0\lt\epsilon\lt1`$. At $`k+1`$ children a linear-size proof works.
* [Parity](parity.md) and [additional data tests](width.md). Unbounded weighted merges fail on a second linear source. Allowing arbitrary predicates of $w$ cells **per conjunct**, in addition to all original tests, gives the sharp polynomial regime in (19). The proof first restricts entire lines, then individual cells. It couples adaptive transcripts for the particular child selected by the distribution inequality. This is the lower bound used for the two-array test.
* [Affine criterion](affine.md). With the same domains and terminal gates a different merge can suffice. Choose one forced string for each left word. If their binary affine hull misses the hull of **all possible** right strings, one parity equation works, and conversely. The positive computation costs at most six binary gates per position. It gives a linear proof and implementation on the parity controls at all mask positions.
* [Checks and prior work](checks.md) distinguish formal coverage, finite replays, comparisons and open priority. No independent review is claimed.

The original prediction was that reusable pairs of partial domains would handle exposed common computations but could require too many contexts despite a cheap positive answer. The two-array test isolates this loss separately in both branches. The next decision is whether a proposed general extraction accounts for **freshly computed** intermediate predicates, including the affine case. A necessary criterion confined to original gate tests and robust weighted merges is ruled out. No polynomial construction for all balanced-guard sources, or lower bound against arbitrary positive rewrites, follows.
