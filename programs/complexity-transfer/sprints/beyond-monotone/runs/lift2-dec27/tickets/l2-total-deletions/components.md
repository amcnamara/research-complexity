# A guard for each connected region using one inversion overall

The [total deletion proof](deletions.md) can also accommodate many more exceptional rows if their possible masks do not connect them. This refinement uses the same model and has the same $`O(v^5 2^{2K})`$ nonuniform price for a chosen parameter $K$. It still accepts the entire upward Alice side. It rejects every word below Bob with an empty row or with the following component bound. The single NOT is applied **after** combining the counts.

## The component bound

Use the 30 nonidle availability flags per vertex of the main proof. Optionally apply [support pruning](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#the-producer-of-the-single-negation) in the availability orientation. Keep a label only if it was present and for every required one-edge there is a label requiring that same edge at the opposite endpoint. Use $30v$ parallel rounds of positive gates. This deletes no label used in an actual witness and cannot create a witness. Use the resulting flags throughout, or the original flags if omitting pruning.

Let $`n_{w,e}`$ count available labels requiring one on the incidence of $e$ at $w$. Include $e$ in a graph $J$ if the counts are positive at **both** endpoints. Retain all vertices, even isolates. Define

```math
a_w=\left\lceil\log_2\max\left(1,\max_{e\ni w}n_{w,e}\right)\right\rceil,\qquad
A=\max_{C\ \mathrm{component\ of}\ J}\sum_{w\in C} a_w .
```

For nonempty rows $`a_w\le k_w`$ by the incidence calculation in the main proof. Hence $`A\le\sum_w k_w`$, and the original deletion budget still suffices at $`K=\min(3v,\lfloor3b/7\rfloor)`$.

**Why one component controls every live prefix.** In a simulation anchored at $u$, the first successful query writes just $u$, even if the starting edge is unsupported at its opposite end. Every later successful query writes a vertex joined to an already written one by an edge that is required at both ends. That edge belongs to $J$. A query across a one-sided edge may be attempted but cannot add a vertex. Dead histories need no successors, and padding introduces no vertex. Thus every written vertex belongs to the fixed component containing $u$. At $w$ there are at most $`2^{a_w}`$ choices per query. Apply the same prefix mass proof within that component. If $`A\le K`$, every layer has width at most $`2^K`$ regardless of the number of components.

**Positive computation of the violation.** For $`j=1,2,3,4`$, $`a_w\ge j`$ is the OR over incident edges of the threshold $`n_{w,e}\ge 2^{j-1}+1`$. This uses constant work per vertex. Four levels cover even the sixteen labels possible per incidence before the nonempty test. Compute reachability in $J$ by positive path extension for all sources in $v-1$ rounds, including paths of length zero. For each source $u$, count the pairs $`(w,j)`$ with $w$ reachable from $u$ and $`a_w\ge j`$. OR the tests for at least $K+1$ such pairs over sources. With prefix thresholds the price including reachability is $`O(v^3)`$ at degree four, truncating thresholds beyond $4v$ to false.

This gives a positive circuit on availability for $`A\gt K`$. Dualize it onto the physical removal flags to obtain $`Q=[A\le K]`$. Dualize the witness computation on the same flags as before. The output remains $`N\land(\neg Q\lor F)`$. Pruning, if used, is dualized as part of the shared producer. No location, absence flag or component decomposition is supplied externally.

## Arbitrarily many ambiguities at constant cost per component

Take any [four-clique replacement](https://github.com/amcnamara/research-complexity/blob/a01538b742c79b837962af7cd5c149b1ff773014/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/cliques.md) of a four-regular expander, preserving constant expansion by the cut calculation there. On the resulting $v$ vertices fix a four-cycle in each clique. Use slopes one exactly on these cycles, all offsets zero and one charged vertex. Pick one site in each cycle, and there keep only tuples assigning zero to a chosen cycle incidence.

Each changed row now has size four and the others have size eight. The vertex charges can be arbitrary with odd total. The stated tables cost $v$ deletions and **every** covering raw Bob word needs at least $v$, since no nonempty raw row has fewer than eight tuples. At each changed row the three nonidle masks are the pair of cycle incidences and its two singletons. Each is supported. The two counts along the cycle are both two. At unchanged sites only the cycle pair is available. Thus $J$ consists of the disjoint four-cycles and $A=1$ while the sum of all penalties is $v/4$. The refined circuit with $K=1$ rejects every such column with polynomial size, in addition to handling all columns with at most four total deletions. This example gives no polynomial guarantee for **arbitrary** columns using $v$ deletions.

[The replay](components.py) uses a five-vertex complete base. All 1,024 choices of the changed sites gave $A=1$ both before and after pruning. Moving the four edits at each site to fix its unused diagonal instead gave $A=0$ after pruning. A single altered crossing incidence also tested an attempted query into another component with no possible response. Altering all four sites of a single cycle on cycle incidences instead gave $A=4$. The replay checks these counts and representative histories on all starting edges. The component argument and cost are hand proofs.
