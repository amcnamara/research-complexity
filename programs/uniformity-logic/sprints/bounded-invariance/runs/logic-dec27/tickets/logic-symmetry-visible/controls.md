# Tests for one visible order

These are finite controls for the order insertion and for joint counting. The scripts have no logical or instance input.

## A query that sees all three kinds of contact

Write $`\prec`$ for the visible order and $J$ for its immediate successor. Change a foreign successor $T$, holding unary $P$ and binary $R$ fixed. The test says there is exactly one selected vertex with at least two incoming $R$ facts and a suitable outgoing $T$ arc.

```math
\begin{aligned}
 \theta(T)={}&\exists^{=1}x\left(P(x)\land \left(\exists^{\ge2}y\,R(y,x)\right)\right.\\[0pt]
 &\left.{}\land\exists y\left(T(x,y)\land\left((x\prec y\land R(x,y))\lor(J(y,x)\land R(y,x))\right)\right)\right).
\end{aligned}
```

A forward edge may be immediate or distant. A reverse edge qualifies only if immediate. Diagonal $R$ facts contribute to the incoming count. In two evaluations, a coincident pair must use exactly the same facts.

[direct_test.py](direct_test.py) enumerates all ordered traversal pairs. For sizes one through three it takes every interpretation of $`P,R`$. At four it fixes $R$ universal and takes every $P$. It repeats the calculation under **each** visible order. [visible_test.py](visible_test.py) computes the same histogram by the [signed recurrence](prefix.md). The scripts agree in every bin indexed by the two truth values and $`\lvert R\rvert`$, both before and after dividing the all-orders count by $`n!`$.

| Size | Shared bases per visible order | Ordered disagreements at natural order | Sum over visible orders | Sum with flag sign omitted |
|---|---:|---:|---:|---:|
| 1 | 4 | 0 | 0 | 0 |
| 2 | 64 | 20 | 40 | 40 |
| 3 | 4,096 | 30,656 | 183,936 | 183,936 |
| 4, universal binary relation | 16 | 3,652 | 87,648 | 101,856 |

In the last row even the incorrect sum divides by $24$, yielding $4244$. Testing divisibility alone would miss the error. At size three the correct total per fixed order comes from 2,180 bases with no true traversal, 1,224 with two and 692 with four.

**What was specialized.** For this query the needed data at one vertex reduce to the maximum flag, four foreign incoming and outgoing positions, the incoming $R$ count capped at two, and a two-bit mask of qualified outgoing arcs. When adding $v$ after all old vertices, the foreign arc from an old vertex $x$ to $v$ qualifies if $`R(x,v)`$ holds. The opposite arc qualifies if $x$ is flagged and the very same $`R(x,v)`$ holds. The code enumerates the two directions of $R$ together just once for this pair. Both evaluations share the choice. The code retains $`\lvert R\rvert`$ as an additional check. It can sum $P$ at the end because $P$ occurs only in the final vertex selection. It prunes impossible degrees and marks, and evaluates the terminal threshold from the records directly.

When exposing a pair the code skips predecessor coefficients that are zero in both the real calculation and the deliberately incorrect control. From a sorted unprocessed interval put each **distinct** possible first record into its first position, leaving the suffix sorted. Use the sign for crossing odd records. Keep the extension only if the processed interval is sorted. This generates the predecessors of sorted targets. In the change of flag the rule differs. Insert the former maximum at **each label** keeping the now unflagged prefix sorted, with its crossing sign. Distinct labels of equal data still represent different locations of the old maximum.

## Two bases and the single-count product

For $b$ shared bases let $`a_i`$ count the true traversals on base $i$, let $`N=n!`$ and put $`A=\sum_i a_i`$. The required count is $`D=2\sum_i a_i(N-a_i)`$. Using the mean single count for every base instead would give $`Q=2A(bN-A)/b`$. Expanding the squares gives

```math
 Q-D=\frac{2}{b}\left(b\sum_i a_i^2-A^2\right) =\frac{2}{b}\sum_{i\lt j}(a_i-a_j)^2 .
```

Thus pooling is exact precisely for a constant single count. For a concrete pair of bases at four points take universal $R$ and $`P=\{4\}`$ or $`P=\{3\}`$ in natural order. A traversal through $4$ needs its next point to be $3$. At $3$ it can use either $4$ or $2$. Each prescribed directed edge occurs in $`3!`$ traversals and the two edges from $3$ are exclusive. There are therefore six and twelve true traversals. The visible successor itself fails the first base and passes the second. Its reverse passes both.

Directly the pair counts are $216$ and $288$, totalling $504$. The pooled computation gives $540$. Across the full three-point experiment it even gives $`98615/2`$. This is the obstruction to applying the [single-input product](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/counts.md#two-routes-from-single-evaluations) after aggregation.

## Longer shared lists

For $`n\ge2`$ a second query asks whether $T$ starts with the two smallest visible points in that order and equals at least one of the $`h=k-1`$ shared foreign paths. With two names, test that a common first point of $T$ and the visible order has the same outgoing edge in $T$ and $J$. Use a separate disjunction of pointwise path equalities.

Write $`N=n!`$ and $`q=(n-2)!`$. Exactly $q$ paths pass the start test. With repeats allowed, the numbers of lists of length $h$ containing a specified one or both of two specified distinct paths are

```math
 A=N^h-(N-1)^h,\qquad C=N^h-2(N-1)^h+(N-2)^h.
```

For the cases tested $`h\ge1`$. Sum first over the true path and then over different false paths. A false path outside the start test imposes no extra condition on the shared list. For each of the other $`q-1`$ good starts, exclude lists containing both paths. Counting both orientations gives $`2q((N-1)A-(q-1)C)`$. [shared_test.py](shared_test.py) enumerates all ordered pairs independently. At size four it finds $92$, $4316$ and $151892$ pairs for two, three and four foreign symbols per evaluation. It also checks six symbols at size two and five at size three.

## Isolating the maximum flag

[prefix_test.py](prefix_test.py) fixes the new maximum label, tries all older orders and two foreign paths, and permits **arbitrary** arc markings. Unbalanced markings are retained because this tests an intermediate coefficient. The vertex data distinguish earlier counts up to a cap, foreign ports, immediate forward contacts and distant reverse contacts. For each sorted target compare the direct sum over old flags with transport to the end of the old interval. The correct rule agrees in every case.

| Size | Earlier-count cap | Histories | Target words tested | Errors without sign | Errors skipping equal records |
|---|---:|---:|---:|---:|---:|
| 2 | 1 | 16 | 16 | 0 | 0 |
| 3 | 1 | 1,152 | 576 | 72 | 0 |
| 4 | 1 | 221,184 | 36,784 | 6,144 | 36 |
| 4 | 2 | 221,184 | 36,864 | 6,144 | 0 |

At four points the cap of two singles out the old maximum among old points. This obscures the equal-record error. Lowering the cap exposes it.

The smallest sign probe uses a single marked arc $`1\to2`$ with point $3$ newly greatest and no other tokens. With just port data the two old orders each contribute $`-1`$. If the flag is at $1$, sorting it to the end reverses the token blocks, giving a stored coefficient $`+1`$. A signed lookup restores $`-1`$. Omitting the sign gives zero instead of $`-2`$ for the sum. This is a partial word, before balance. A later fourth point could close a triangle while leaving the third as isolated root.

## Replay

From the checkout root run

```sh
t=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-visible
python3 -B "$t/prefix_test.py"
python3 -B "$t/direct_test.py"
python3 -B "$t/visible_test.py"
python3 -B "$t/shared_test.py"
python3 -B "$t/bands_test.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$t/LastFlag.lean")
node graph/github_math.cjs "$t"/*.md
```

With Lean 4.19.0 and Std, [LastFlag.lean](LastFlag.lean) reports `propext` for `LastFlag.move` and `LastFlag.forget` and also `Quot.sound` for `LastFlag.cancel`. These prove transport through a suffix, equality of the sum over labels and the signed end lookups, and the cancellation for equal odd records, all assuming the local exchange law. The earlier [token lemmas](https://github.com/amcnamara/research-complexity/blob/88062acbc222962832b00c4aa91fa92ba4283fd3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-pairs/Tokens.lean) verify the sign on appending tokens and on exchanging adjacent numeric labels. Neither Lean file verifies the complete logical construction, the order-summed bijections or the complexity bound. The finite tests are author checks.
