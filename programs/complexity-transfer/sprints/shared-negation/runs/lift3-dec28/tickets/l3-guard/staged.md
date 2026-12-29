# Pricing one circuit for all the corrections

**Additive comparison for the [first-error guard](guard.md).** A separate circuit for every split can also be avoided. Charge a *single* positive circuit with staged outputs, under the same physical convention. The price below optimizes the guard for the supplied circuit, order of NOTs, $j$, restriction and legal signs. It makes no optimality assumption about the separator.

## Two minima

Supply formal inputs $`p_1,\ldots,p_j`$ in addition to the raw ports. A positive circuit exposes its $i$-th output using the raw ports and at most $`p_1,\ldots,p_i`$. This is a syntactic restriction even on paths masked by constants. It may share gates across stages. In the physical use, these inputs are the successive readings of the old NOT producers under earlier replacements. No additional information is given at execution.

* Let $L$ minimize the cost of such a circuit giving replacements $`z_i`$ that work with sweep (4). A stage may use earlier replacement wires internally. Include all positive feature computation in this cost.
* Let $T$ minimize the cost of such a circuit giving tests $`t_i`$ with the following requirements **only when driven by the actual original word** on a legal input of sign $s'$.

```math
 p_i\ne s' \quad\Longrightarrow\quad t_i=s',\qquad 1\le i\le j. \qquad (11)
```

Thus a positive at a zero needs one, and a negative at a one needs zero. At a common earlier prefix, specializing $`p_i=0`$ gives a test of (1), by monotonicity on the negative. There is no need to expose all these specializations on separate wires. One can instead forbid the current producer as an input to each output in **both** minima. The bounds still hold. With a restricted feature interface, replace raw access by that same interface on both sides.

The costs here are for separate auxiliary DAGs with producer ports as the only taps into the old computation. Gates inside either DAG have free reuse. If a physical design shares raw gates across the two DAGs, taking their union can only reduce the constructive price. For a converse on such a design count the whole positive cone feeding the replacements up to the allowed taps, even where the old circuit also uses it. No lower bound on incremental gates follows by charging such a gate twice.

## Both directions

With the convention that infeasibility has infinite cost,

```math
 L\le T\le L+\max(0,6j-8). \qquad (12)
```

For the first inequality, use the tests as replacements. At the first equal producer and replacement, the readings through this stage are genuine. Equation (11) forces the pair to equal the sign. The entire continuation is used once. For a source of size $s$ this gives at most $`s+T+3j`$ gates with $`k-j`$ NOTs, including all four binary gates per sweep step. In particular there is no need for a prefix tree when the tests have the stated shared representation.

Conversely run the replacement DAG on formal producer bits, retaining all of its original internal wires and outputs. Set $`l=0,h=1`$. At each step expose $`t_i`$ and, except at the last step, update the two state bits.

```math
 t_i=l\lor(h\land z_i),\qquad
 l'=l\lor(p_i\land t_i),\qquad
 h'=t_i\lor(h\land p_i). \qquad (13)
```

Before the first collision the state is $`(0,1)`$, so the test passes the replacement. On an original legal word the first collision must have the correct sign, since otherwise the backward sweep fails regardless of the continuation. Earlier matching positions automatically satisfy (11). At the collision the state locks to the sign in both slots. Every later test returns that sign even if driving the replacement DAG by the true later inputs differs arbitrarily from the physical execution. This proves (11) at **all** reached splits on the original word. A single stage needs no extra gates. With at least two stages the first state update costs two, each intermediate stage six, and the last test two. There is no current-producer dependency in the test beyond that in the original replacement.

On an interval the same proof works for all interior inputs. To ensure the exterior behavior of [the interval comparison](guard.md#the-physical-guard-and-an-interval-price), one can impose (11) also on exterior inputs through their first missing child, with the missing child forced to lose the match there. The tree construction handles the exterior by the first error. Applying (13) to it gives these additional formal-word conditions, since an earlier collision also locks the state. No conclusion about correctness on an exterior follows from an interior-only version of (11).

**Comparison.** The two state bits adapt the [controlled comparison of Lift2](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/scalar.md#from-an-unrestricted-circuit-without-opening-shared-gates) at `c060812c806717c8acbca153a2de1d39121b3dfc`. There the circuit receives proposed complemented bits and normalizes the producer to search for a decision with negations. Here the formal inputs are the actual producer bits and the normalized outputs give simultaneous corrections to remove negations. Neither optimization ranges over all arbitrary redesigns in (12).

[Staged.lean](Staged.lean) checks the lock, the implication from a correct first collision to all demands under (13), and the converse first-collision property for tests. The interpretation of formal inputs and the gate price are by hand. Lean 4.19.0 with trust zero reports `propext` for `locked` and `normalize`, and `propext` and `Quot.sound` for `sufficient`.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-guard
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Staged.lean")
node graph/github_math.cjs "$d/staged.md"
```
