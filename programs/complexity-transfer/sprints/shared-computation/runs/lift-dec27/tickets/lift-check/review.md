# Independent review of the projected node count

**Confirmed for the stated binary cover model.** This checks the opening statement linked to `lift-trace` in [BASELINE.md, lines 7–17](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/complexity-transfer/BASELINE.md#L7-L17). The pin covers only that file. The review excludes later TRACE claims, optimality, lower bounds and priority.

I had no prior exposure to the proof. I froze the test before disclosure, then built the finite certificate and local Lean check before reading the pinned proof. The concern was that reusing a premise after forgetting an address might leave a pair uncovered or admit an invalid answer.

## Test with six incoming edges

Resolve $x$ from $x\lor t$ and $x\lor\neg t$. Use this same node with $\neg x\lor y$ and $\neg x\lor\neg y$ to derive $y$ and $\neg y$, then resolve to the empty clause. Take the four address rows in $`(x,y,t)`$ order
```math
A=\{(1,1,1),(1,2,3),(1,3,1),(2,2,2)\}.
```

[The explicit graph](diamond.py) uses $m=3$. Its rectangles are given directly by row groups and table conditions. Projection counts are computed separately to test the charge.

| Clause | Pivot choices per entry | Nodes |
|---|---|---:|
| Empty | 3 | 5 |
| Each signed unit on $y$ | 1, 2, 1 | 5 each |
| Shared $x$ | 2, 1 | 4 |
| Two axioms using $x,t$ | sinks | 3 each |
| Two axioms using $x,y$ | sinks | 4 each |

All 2,048 input pairs pass. The graph has one source, 19 internal nodes and 14 sinks. The check tests acyclicity, coverage on every rectangle and validity on the whole product at each sink. The two $x$ entries have six and two incoming edges. Restricting the first to the history with address 1 on $y$ and decoded bit 0 breaks five covers, each by 128 pairs. This mutation isolates why the shared state must accommodate more than the first history.

## Why the test generalizes

For each proof node with clause $C$, partition $A$ by agreement on the variables of $C$. For a class $R$, use the entry
```math
R\times\{b:\ \forall r\in R,\ C((b_i[r_i])_{i=1}^n)=0\}.
```
All rows in $R$ read the same cells for the literals of $C$. Thus for any $a\in R$, falsity on $a$ alone implies membership of the table in the displayed column set. This equivalence checks the full product even if some pairs never arrive. The empty clause gives the entire domain, and each axiom entry has a valid constant answer. An initial empty clause needs just its own sink.

At a derived entry with pivot $i$, fix a pivot address $j$ attained in $R$ and choose any witness row $r\in R$ with $r_i=j$. Before any table is seen, select both child classes by restricting $r$ to the variables of the respective premises. Every row of $R$ with that pivot address belongs to both selected classes. Indeed, each premise variable is either the pivot or a variable of the resolvent. No combination of separately attained projections is needed.

For each table at this entry, set $d=b_i[j]$. In the premise whose pivot literal is false at $d$, every other literal survives in the resolvent and is false. The equivalence above now applies to the entire child class, including rows outside $R$. This proves the cover by two fixed children and explains exactly where allowing children to extend outside their parent matters.

If $k$ pivot addresses occur in the class, a full binary tree separating them has $k-1$ split nodes. At every split restrict the rows to the indicated addresses and keep the column set unchanged. Each of its $k$ leaves is itself the table test pointing directly at the child entries. The root doubles as the entry, even for $k=1$. Summing these fiber sizes counts each attained joint pattern once. With $`p(S)=|\pi_S A|`$, the total is at most
```math
\sum_{u\ \mathrm{axiom}}p(V_u)
+\sum_{u\ \mathrm{derived}}\bigl(2p(V_u\cup\{i_u\})-p(V_u)\bigr).
```
Every transition between classes at different proof nodes goes toward a premise in the refutation, so reuse creates no cycle. Removing unreachable nodes preserves the covers. This verifies the count in the pinned proof for every nonempty address set and full Bob tables, with no randomness or error.

## Verification and scope

Run from the repository root.

```sh
review=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check
python3 -B "$review/diamond.py"
(cd lean && "$HOME/.elan/bin/lean" "../$review/Reuse.lean")
```

[Reuse.lean](Reuse.lean) proves the class equivalence (`LiftCheck.entry_iff`) and the fixed pair of child entries (`LiftCheck.fixed_children`) for arbitrary row predicates. A literal is encoded by its variable and falsifying bit. The second lemma assumes the premise containment above and agreement of the selected representatives. Both `#print axioms` checks report no axioms under Lean 4.19.0. The existence of representatives, tree construction, global acyclicity and sum are checked by hand.

[Garg, Göös, Kamath and Sokolov, Theory of Computing 16(13), 2020, §§2–3](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=3) give the model and the full-product width comparison in Theorem 3.1 for a growing index gadget. The calculation here charges a supplied refutation on restricted rows and uses no lifting theorem. The local citation search covered the STOC version only partially (S2AG snapshot 2026-11-10, arXiv metadata through 2026-12-25) and did not resolve the journal DOI in that index. Priority remains open. A lower bound for arbitrary redesigned DAGs would need an argument independent of this construction.
