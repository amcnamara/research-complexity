# A bounded incidence source for two addresses

[Separation](proof.md) · [Minimality and routing](transfer.md)

## Imported lower bound

Use [McGuire's Lean repository, `PCL.Walsh.dag_exponential`](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L138-L147), pinned at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df`. Treat this as an external formal result. The following is the entire lower-bound premise used here.

* There exists **one** positive integer $q$ before the dimension and DAG quantifiers. For each natural $k$ with $`n=4^k\ge384`$, take the [specified Walsh incidence system](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L19-L48). It has $n$ vertices and $8n$ arc coordinates. Each check uses at most 16 distinct nonloop arcs. Each such arc enters two checks. Loops enter none. The origin has charge one, the others zero.
* Alice has an independent address in $[q]$ on every arc. Bob has unrestricted tables of $q$ bits on every arc. Return **a vertex** whose selected incident bits have parity different from its charge. A covering graph on this product needs more than $`2^{8n}`$ nodes. The bound counts all [rectangle vertices](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L23-L35), with [Index applied coordinatewise](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L15-L16). Ordering children earlier than parents costs nothing in a finite DAG.

This corollary uses the source's own degree calculation and lifting theorem. It saves choosing any new expander, estimating its degree lower bound, or applying a width theorem. We inspected these declarations without rebuilding the external project. The large value of $q$ enters all constants below. The theorem itself places no correlated row constraint and asserts no comparison of two row domains.

## Transfer to a new formula

We need a contradiction $S$ with $r$ used variables, $h$ clauses of lengths two and three, distinct variables within each clause and bounded occurrence. We will have $`n\le r,h\le Bn`$ for a fixed $B$. Its **full two-address lift** will need more than $`2^{8n}`$ nodes. The following construction is independent of the later regularization.

Give every arc $e$ a selector of $`b=\lceil\log_2(\max(2,q))\rceil`$ Boolean variables. Fix a surjection from its strings to $[q]$ and a section. Also give it data variables $`w_{e,j}`$ for $`j\in[q]`$. For convenience adjoin one fresh dummy coordinate per vertex, with its own selector and data. Ignore that coordinate in the parity test. Omit unused arc variables. This makes both lists of tests below nonempty, even for an empty original check.

At a vertex $v$, enumerate the selector strings for all incident coordinates including the dummy. For each such tuple and each data word on these coordinates of wrong parity at $v$, forbid the conjunction of the following two events.

1. The selectors match those strings, bit for bit.
2. The data variables at the **specified** addresses match the word, bit for bit. Use the address given by the surjection on the specified string, regardless of the current selector values.

Compute each event separately by a fresh binary tree of conjunctions with the signed tests as leaves. For each gate $`p=u\land w`$ use the clauses

```math
(\neg u\lor\neg w\lor p),\qquad (u\lor\neg p),\qquad(w\lor\neg p).
```

For one leaf use the literal directly. Forbid the two roots simultaneously by a binary clause. The two lists are disjoint, each uses distinct variables, and all internal variables are fresh. Discard unused inputs. Append one fresh, disjoint, satisfiable binary clause on two fresh variables per vertex to guarantee $`r,h\ge n`$. Choose both literals positive so all ones satisfy these padding clauses. They will also become indispensable in the final formula.

The dimension and literal incidence bounds follow from the constant $q$, the check arity bound and the two endpoints per used arc. Each arbitrary assignment either violates a gate clause, or represents a consistent evaluation. In the latter case every arc has one selected bit at both endpoints. Summing the parities cancels those bits, while the charges sum to one. A defective vertex forces one of the last binary clauses. This proves contradiction on unrestricted inputs including all gate variables.

### Local maps for the lower bound

Given a Walsh input pair, use the section to encode Alice's addresses and fix the dummy selectors. On every selector bit and every gate in a selector event, Alice supplies its intended value as the binary address. Bob uses table $(0,1)$. On all data bits and data-event gates, Bob repeats the intended value in both cells, using his original data, a fixed dummy bit and the specified strings of the event. Alice may put zero there. On padding, Bob supplies two ones. No gate value requires the other party's input.

All gate and padding clauses are satisfied on the image. Every remaining possible violation is a final binary clause with a fixed vertex label, and certifies its parity defect on the original pair. Decode impossible labels arbitrarily. In particular **every** legal answer suffices.

At every node take the product of the inverse images under the two maps. This preserves the root, both-child cover condition and terminal validity, even when several parents use the same node or children enlarge their parent. Relabel each sink once. Empty rectangles may be retained. Thus any graph for the binary lift gives a Walsh graph with the same node count, proving the required bound. The change costs $O(n)$ bits on both sides for fixed $q$, from $8nb,8nq$ in the direct encoding to $r,2r$.

## Attribution and scope

[The supervisor's fixed alphabet comparison](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md#recovery-at-0400-utc) and [SYNTH's source comparison](https://github.com/amcnamara/research-complexity/blob/c6c8286124d4a2d7b510ab2066f72ffdb48c31eb/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/degree.md) motivate this choice. The tailored parity graph there keeps a graph encoding. Here we can change the formula, so the last binary constraint can join the two events directly. SIGNED also identified the one-sided address and data conjunction construction for an all-field rank transfer on another family. We credit it as a shared method and claim no priority for it. The rank argument is unnecessary here. This transfer establishes no lower bound for arbitrary two-address lifts, prescribed graph hosts or unrestricted circuits.
