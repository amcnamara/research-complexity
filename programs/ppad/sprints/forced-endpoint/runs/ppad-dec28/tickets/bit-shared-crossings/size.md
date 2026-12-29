# A total cost that survives free sharing

**Claim for review.** With the [printed records and programming tests](sections.md), every ordinary circuit separating the full locality-two descriptions with exactly one other endpoint needs

```math
 G\ \ge\ 5n-4r-2\ =\ (5/2-o(1))N .\qquad (4)
```

Here $G$ counts physical, genuinely binary gates. Allow all binary truth tables, free constants, free negations, arbitrary fan-out, any inspection of the input and any off-promise answers. There is no specified partition of the gates. The same lower bound holds on the larger common-colour promise since all tests have a unique other endpoint. The coefficient is for the stated encoding and all sufficiently large $m$.

The proof charges a different rate to each side of the printed input. This is a total gate bound independent of how many of these gates communicate. The conclusion remains linear. The [cut bound](tradeoff.md) and its small-cut redesign address a different question.

**Prior bounds.** At locality two the [earlier additive argument](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/stronger.md) gives coefficients $`3/2`$ for arbitrary binary gates and $`2`$ for AND/OR with free negations on ordered inputs along a subsequence. Its witnesses use paths of at most two edges. For a direct comparison, on that zero-based encoding with $`m=2^w`$ use $`\ell=w`$, reserve coordinate labels 0 through 29 instead of 1 through 30 and keep the blocks aligned at the same numerical multiples of $D$. The fixed header adds $`2w+1`$ bits. The proof below gives the coefficient $`5/2`$ on this subsequence too, also for the restricted gate basis. It uses paths of up to five edges. No claim about arbitrary changes of encoding follows.

We adapt [Paul, 1977, Theorems 1 and 3](https://sites.math.rutgers.edu/~zeilberg/EM11/WJpaul.pdf#page=3) and [Blum, 1984, Theorem 3.1 and Lemmas 3.3–3.9](https://sites.math.rutgers.edu/~zeilberg/akherim/blum83.pdf#page=4). They supply the gate-elimination and path arguments. The ternary test is motivated by Blum's Lemma 3.7. The controls here are arbitrary printed settings for each test. We allow **missing triples** when the third bit lies in either of two rows. The proof below accounts for this loss and for the different powers of the two maps. It does not assume that an ordinary separator executes any specific protocol.

## What must be preserved during elimination

There are $n$ bits $x$ on the successor side and $n$ bits $y$ on the predecessor side. Each successor row accounts for at most $`2r`$ of them. For each of the following tests some fixing of the other printed pins gives this answer for **every** assignment of $`x,y`$.

```math
 y_i,\qquad x_i,\qquad x_i\land x_j,\qquad x_i\oplus x_j,\qquad
 x_j\land(x_i\oplus x_l).
```

In the pair tests $`i\ne j`$. The last test is available for every such ordered pair and every $l$ outside both rows. [The constructions](sections.md) give these settings independently of all the data values. Thus one can replace a data variable by **any** function of the other inputs while keeping every test that omits that variable. This remains true even for functions using the control pins. Each substitution below has an acyclic implementation and all new gates count. We never restrict the answer outside the test cubes.

At each step take a minimum circuit for the surviving requirements, trimming dead gates, identifying duplicate inputs, absorbing unary operations into signed wires and removing degenerate gates. Reducing such a circuit by $k$ gates proves a lower bound of $k$ plus the minimum for the next requirements. Each genuinely binary gate has AND type or XOR type up to input and output negations. An AND-type gate has a value on either input forcing it constant. A gate receiving a constant can be deleted, retaining a signed wire or constant including at the output.

## Eliminate predecessor data at two gates each

If $`y_i`$ feeds at least two gates, fix it. Otherwise let its sole gate be $A$. For AND type fix $`y_i`$ to a forcing value. For XOR type identify $`y_i`$ with the signal on the other input of $A$, up to sign. That signal cannot depend on $`y_i`$ because the only direct use is $A$. Either substitution makes $A$ constant. The output cannot be $A$, since the substitution still permits a projection of any successor variable. Hence at least one more gate disappears. The one-variable projections ensure every predecessor pin was present when charged. Iterating pays $`2n`$ gates while keeping every successor test.

## Eliminate successor data at three gates where possible

Let $s$ be the number of remaining successor variables. Stop when $`s\le1`$. While $`s\ge2`$, keep the projection, pair and eligible triple tests on the survivors. In particular a substitution eliminating one variable cannot force a constant answer across all remaining tests.

1. At least three direct uses of $`x_i`$ pay three gates by a constant restriction. For exactly two direct uses with at least one AND-type gate $A$, force $A$ constant. The other direct gate also disappears. There is a successor of $A$ distinct from these gates. Otherwise $A$ is the output, which is impossible, or it feeds only the other direct gate. In the latter case their composite is a binary function of $`x_i`$ and the other input of $A$, contradicting minimality.
2. Suppose the one or two direct gates are all XOR type. The argument just below gives three gates.
3. This leaves one direct AND-type gate $`G_i`$ per variable. These gates are distinct. A common gate would lose one of the two variables when the other was fixed to a forcing value, contradicting the projection of the lost variable. If any $`G_i`$ feeds at least two gates, forcing it constant pays three. Otherwise all $`G_i`$ have one use and we do the path count.

**The XOR step.** In topological order take the earliest gate reachable from $`x_i`$ that branches, is AND type or is the output. Before this event every reachable gate is an unbranched XOR. Two paths from $`x_i`$ cannot first join at an XOR up to and including the event. They would have exhausted both direct uses with no preceding branches, and their two copies would cancel, contradicting dependence on $`x_i`$. Thus each XOR chain up to the event has side signals reached by no path from $`x_i`$.

If the event is AND type, take the chain up to the input of that gate. Otherwise include the event in the chain. In either case its $`q\ge1`$ gates produce $`x_i\oplus h`$, with $h$ the signed parity of $q$ side signals. Substituting $h$ or its complement for $`x_i`$ costs at most $`q-1`$ new gates, introduces no cycle and fixes the chain result to either desired constant. Delete the $q$ gates. For an AND event, force it constant and delete it and a successor. For an XOR event, its two or more successors disappear. An output event in either case is impossible because the substitution would make the entire answer constant. The net saving is at least three, even if the substituted signal is needed by the second direct use. This is the chain substitution in [Paul, Cases III–IV, pp. 434–437](https://sites.math.rutgers.edu/~zeilberg/EM11/WJpaul.pdf#page=8).

## Count the remaining gates

Assume $`s\ge2`$ and the last case above. Cut the incoming wires of the $`G_i`$ and retain the graph of paths from those nodes to the output that have no further $`G_k`$. Call it the free graph. Each $`G_i`$ has such a path. Indeed, fix every other variable to its forcing value and select $`x_i`$. All other first gates are constant and some dependence still reaches the output. The output itself cannot be a first gate, by a projection of another variable with that first gate forced constant.

A free split is a node with two or more successors **in this graph**. For every $`G_i`$ follow the unique path until the first free split or the output, denoting that stop by $`D_i`$. We show that outside at most two rows all these stops are distinct.

Suppose $`D_i=D_j`$ for distinct indices and order them so that $`G_i`$ is earlier in the original topological order. Let $C$ be the first meeting of their paths, including a meeting at the stop. There is no free split strictly before $C$ on either path. Fix all other variables to force their first gates constant. With controls also fixed, the two inputs at $C$ are unary functions of $`G_i`$ and $`G_j`$ respectively, and the output is a unary function of $C$. To see this, temporarily supply the two gates' actual values as independent sources. Any bypass, including a cross-feed to a side input before the meeting, would give an earlier free split. Paths through a killed first gate carry no dependence. In the original circuit $`G_j`$ may still depend on $`G_i`$ through its own second input.

* For the XOR test, $`G_j`$ cannot depend on $`x_i`$. Its other operand is now a unary function of $`x_i`$. If nonconstant, some value of $`x_i`$ forces $`G_j`$ constant and loses $`x_j`$, impossible for XOR. Thus $C$ combines unary functions of separate variables. Its type must be XOR since AND type cannot realize parity this way.
* For the AND test the same separation of variables at an XOR gate would be impossible. Hence $`G_j`$ must depend on $`x_i`$, which requires a path from $`G_i`$ to $`G_j`$ with no intermediate first gate.

Now take $l$ outside the rows of $i$ and $j$. There must be a path from $`G_l`$ to $`G_i`$ or $`G_j`$ with no intermediate first gate. Otherwise fix all remaining variables except these three to their forcing values and program $`x_j\land(x_i\oplus x_l)`$. The earlier $`G_i`$ is independent of $`x_l`$ and $`x_j`$. The other operand of $`G_j`$ is independent of $`x_l`$ and is a function only of $`x_i`$. It must be constant since killing $`x_j`$ at any one value of $`x_i`$ contradicts the triple test for the opposite value of $`x_l`$. Now set $`x_l`$ to its forcing value. The required bit is AND of $`x_j`$ and a literal of $`x_i`$. But the two paths now deliver separate unary functions to the XOR-type $C$, again impossible.

In particular every such $`G_l`$ precedes $`G_j`$. Among all colliding pairs choose one whose **second gate occurs first** in topological order. Discard its two rows. Any collision among the remaining variables would have its second gate strictly earlier, a contradiction. If there was no collision there is nothing to discard. This is where allowing missing triples costs at most $`4r`$ stops.

Write $d$ for the number of free splits and $h$ for the number of gates of the free graph other than its sources. Then

```math
 s\le d+1+4r,\qquad s+h-1+d\le 2h,\qquad
 G\ge 2n+3(n-s)+s+h.
```

The second inequality counts outgoing wires of every vertex except the output, with an extra wire at each split, against the two incoming slots per nonsource. The last inequality adds the two elimination charges and the surviving disjoint gate sets. They give (4). For $`s\le1`$ just the elimination charges and $`r\ge1`$ suffice.

## Verification

```sh
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings"
(cd lean && "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true --root="$work" "$work/Selectors.lean")
python3 -B "$work/full.py"
```

[Selectors.lean](Selectors.lean) checks the two feedback equivalences, the AND and XOR collector obstructions, loss of dependence in the triple test, the earliest-collision argument given the ordering consequence and the final arithmetic. Its seven axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. [The finite tests](sections.md#replay) check the printed graph constructions. The arbitrary-size graph construction, circuit reductions, path arguments and translation to gate counts are hand proofs. No independent verification is claimed.
