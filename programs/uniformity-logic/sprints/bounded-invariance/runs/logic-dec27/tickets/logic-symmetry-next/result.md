# Three names and one auxiliary successor suffice

**Candidate for symmetry and the bounded-inspection endpoint.** Let $E$ be an arbitrary finite digraph on the entire carrier. Let $S$ be a genuine immediate successor relation of a linear order of that carrier. The language has equality and just these two binary symbols. Only the successor is visible. For each fixed blank-input nondeterministic multitape machine $M$ one can effectively produce a single first-order sentence $`\eta_M`$ using only $`x,y,z`$ with the following properties.

1. For every allowed $S$, truth implies that $E$ consists exactly of a directed path visiting every vertex once.
2. The set of cardinalities at which **one and the same** $E$ admits two auxiliary successors giving different answers is exactly

```math
\{F_M(t):M\text{ accepts in exactly }t\text{ steps}\},
\qquad F_M(t)=K_M(t+1)(2t+1).
```

3. On a fixed path of size $`F_M(t)`$, satisfying successors correspond bijectively to histories of that length with transition choices indexed by the table. Exchanging the first two ranks of any satisfying traversal gives a rejecting traversal. Here they occupy the first two path positions.

The two-sided tapes start blank with heads at zero. A transition simultaneously reads all heads, writes, and moves each by at most one. A history stops in a designated state, possibly initially. For $d$ tapes, alphabet $`\Gamma`$, and $g$ transition indices including one stop choice per designated state, set $`\ell(j)=\min\{r\ge1:2^r\ge j\}`$. The block size is $`K_M=3(7+d(\ell(\lvert\Gamma\rvert)+1)+\ell(g))+3`$. It depends only on $M$.

## Why the successor suffices

The [direct proof](direct.md) replaces the single comparison used for horizontal progress in the [previous order construction](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/result.md). Write $C$ for immediate succession of complete blocks, $H$ for the horizontal link and $`d(H)`$ for its domain diagonal. Follow products from left to right. Impose

```math
d(H)\subseteq d(C),\qquad HC\subseteq CH.
```

A backward or stationary link would propagate until it left the final block. The domain condition forbids that. Conversely every old model obeys both conditions because its horizontal links jump exactly one column in column-major order. This proves equivalence on **each** expansion by a linear order and by its successor, even for malformed $E$. It uses no transitive closure. The converse of the shift lemma is specific to the geometry of the accepted models. It gives no general first-order definition of the hidden order.

The [pinned history argument](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/machine.md) then applies unchanged. A common tag checks the joint transition across each row. Two opposing markers force exactly $`2t+1`$ columns for $`t+1`$ rows. Any true instance decodes to one accepting run. Conversely the history determines all bits and their order within the path. The unique directed path enumeration fixes all vertex identities. The auxiliary successor determines its traversal uniquely on a nonempty finite carrier, so the old count is preserved. Changing the first two ranks destroys coverage at the new first vertex. Neither evaluation mentions the other's successor.

There is also a [second derivation through coloured texts](text.md). The [SYNTH two-stream argument](https://github.com/amcnamara/research-complexity/blob/9aca64aad798f00c6979001f80c2654646ea3a82/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-text/streams.md) supplies a timed text spectrum. A new initial segment of single starts and a test for two consecutive matching steps replace the earlier order-dependent code. For $q$ letters this gives a different scale and size map

```math
K=1+\min\{r\ge2:r!\ge q\},\qquad G_M(t)=2K(t+1)(t+2).
```

Use the full annotated alphabet for $q$. This alternative depends on the scan and stream hypotheses. It does not enter the direct proof or its history count.

## What is promised

* **All digraphs.** The formula itself forces path support. A path with another cycle is rejected for every genuine auxiliary successor. Tests separate each of the new conditions and the old row-end equation.
* **Path-only inspection.** The search may instead range only over paths, leaving truth elsewhere unrestricted. It agrees with all-graph inspection on the compiled family. The two questions can differ on other formulas.
* **Auxiliary input.** In both cases $S$ is by definition the successor of a whole linear order. Merely requiring a partial injection with a unique source and sink is insufficient. [A counterexample](control.md#boundary-tests) passes the direct formula under that weakening. There is no circular edge from last to first in the convention used here.

## Equivalence for one algorithm polynomial per fixed description

An inspector answers whether all structures through unary size $n$ are invariant, with one deterministic computable algorithm and a polynomial in $n$ for each fixed description. It need not produce that polynomial. The inspector is unrestricted in how it computes its answer.

**To full inspection from successor inspection.** Since $`F_M(t+1)-F_M(t)=K_M(4t+5)\gt0`$, disagreement through $`F_M(n)`$ holds exactly for acceptance through $n$, including $`n=0`$. Agreement is the negative answer to the acceptance question.

For each full least fixed-point sentence $`\varphi`$ over a finite relational vocabulary use the [synchronized clock construction](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/result.md#from-the-full-inspector-to-the-restricted-one-and-back). The resulting blank machine $`M_\varphi`$ guesses a positive unary size $j$, one structure and two orders of it. It checks the orders and evaluates the fixed sentence twice. A fixed point of arity $r$ takes at most $`j^r`$ strict increases and a final check. Fixed syntax gives a computable bound $`c(j+1)^a`$ for the verifier including all nested work. With the dedicated timer tapes, accepting branches take exactly

```math
T_\varphi(j)=2j+4+U_a(j),\qquad
U_0(j)=c,\qquad U_{i+1}(j)=(U_i(j)+2)(j+1).
```

The timer scans $`j+1`$ positions per level and restores each scanner. It dominates the verifier and the total is strictly increasing. A branch that never completes the prefix never accepts. Thus disagreement for $`\varphi`$ through $n$ is equivalent to disagreement for **one fixed** $`\eta_{M_\varphi}`$ through $`F_{M_\varphi}(T_\varphi(n))`$. Zero presents no exceptional witness, as there is only one empty order. All preprocessing is fixed per $`\varphi`$. Writing the new bound in unary and composing it with the inspector's polynomial uses polynomial time per $`\varphi`$. This direction works even if the inspector is guaranteed correct only on the compiler image.

**To successor inspection from full inspection.** In a successor sentence replace $`S(u,v)`$ by $`u\lt v`$ with no point strictly between. This gives exactly the legal successor expansions as the auxiliary order varies. For inspection on all graphs the same bound works immediately. For inspection only on paths conjoin an order-independent path predicate in the full logic. Require a partial injection, a vertex with no predecessor, and reachability of every vertex from it via the reflexive transitive closure of $E$, defined by a positive least fixed point. The resulting formula is always false on nonpaths. This step needs no recognition of a promise about the input sentence.

Hence the deterministic inspector existence question stays equivalent to that for full bounded order independence and, by [Chen and Flum, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5), to existence of a p-optimal proof system for TAUT. The bridge adds ordered evaluation to the full inspector. In reverse, for positive $n$ disjoin the two $`L_{\le}`$ model checks of the sentence and its negation on a size $n$ structure with empty relations. Both fail exactly when invariance fails through $n$. Agreement at zero is automatic. This equivalence leaves existence of the inspector open.

## Contrast in variable count

The [two-variable control](control.md) gives global decidability and therefore bounded inspection on both classes, even with counting. The earlier bound on the sizes of *all true models* under a support promise does not survive. Equality of $E$ and $S$ is expressible with two names. Global decidability nevertheless rules out an effective two-variable translation of the specified form with unbounded cutoffs per machine. This is minimality for that translation format and carries no time lower bound for arbitrary inspectors.

See [verification, prior work and follow-up](evidence.md). Separate independent review of these deductions is outstanding.
